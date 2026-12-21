package game

import (
	"bytes"
	"encoding/binary"
	"fmt"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"unicode/utf16"
	"unicode/utf8"
)

// LBEE stores these two tables in script slots, outside the opcode VM.
// Keep the original framing and item attributes, even for translated PAKs.
// Item records start at alternating byte alignments.
type battleTable struct {
	name string
	data []byte
}

type battleRow struct {
	attributes []byte
	text       [2]string
}

const battleEnd = "\x08\x00\x18\x03\x02\x00\x00\x80"

func (t battleTable) decode() ([]battleRow, error) {
	kind, count, attrSize := byte(0), 142, 3
	switch t.name {
	case "SEEN8500":
	case "SEEN8501":
		kind, count, attrSize = 1, 746, 0
	default:
		return nil, fmt.Errorf("unknown battle table %q", t.name)
	}
	header := []byte{0, 0, 0x5b, 1, 1, 0, 0, 0, kind, 0}
	if !bytes.HasPrefix(t.data, header) || !bytes.HasSuffix(t.data, []byte(battleEnd)) {
		return nil, fmt.Errorf("%s: unsupported battle table header or trailer", t.name)
	}
	rest := t.data[len(header) : len(t.data)-len(battleEnd)]
	rows := make([]battleRow, count)
	for i := range rows {
		if len(rest) < attrSize {
			return nil, fmt.Errorf("%s: missing attributes at row %d", t.name, i+1)
		}
		rows[i].attributes, rest = rest[:attrSize], rest[attrSize:]
		for j := range rows[i].text {
			var units []uint16
			for {
				if len(rest) < 2 {
					return nil, fmt.Errorf("%s: unterminated field at row %d", t.name, i+1)
				}
				u := binary.LittleEndian.Uint16(rest)
				rest = rest[2:]
				if u == 0 {
					break
				}
				units = append(units, u)
			}
			runes := utf16.Decode(units)
			// Decode replaces unpaired surrogates. Never silently change those bytes.
			for k, u := range utf16.Encode(runes) {
				if units[k] != u {
					return nil, fmt.Errorf("%s: invalid UTF-16 at row %d", t.name, i+1)
				}
			}
			rows[i].text[j] = string(runes)
		}
	}
	if len(rest) != 0 {
		return nil, fmt.Errorf("%s: %d unexpected payload bytes", t.name, len(rest))
	}
	return rows, nil
}

func (t battleTable) export(dir string) error {
	rows, err := t.decode()
	if err != nil {
		return err
	}
	var out bytes.Buffer
	for i, row := range rows {
		fmt.Fprintf(&out, "%d\t%q\t%q\n", i+1, row.text[0], row.text[1])
	}
	return os.WriteFile(filepath.Join(dir, t.name+ResScriptExt), out.Bytes(), 0644)
}

func (t battleTable) encode(src []byte) ([]byte, error) {
	rows, err := t.decode()
	if err != nil {
		return nil, err
	}
	lines := strings.Split(strings.TrimSuffix(strings.TrimPrefix(string(src), "\uFEFF"), "\n"), "\n")
	if len(lines) != len(rows) {
		return nil, fmt.Errorf("%s: expected %d rows, found %d", t.name, len(rows), len(lines))
	}
	var out bytes.Buffer
	out.Write(t.data[:10])
	for i, row := range rows {
		fields := strings.Split(strings.TrimSuffix(lines[i], "\r"), "\t")
		if len(fields) != 3 || fields[0] != strconv.Itoa(i+1) {
			return nil, fmt.Errorf("%s:%d: expected row number and two tab-separated quoted strings", t.name, i+1)
		}
		out.Write(row.attributes)
		for j, field := range fields[1:] {
			value, err := strconv.Unquote(field)
			if err != nil || !strings.HasPrefix(field, "\"") || !utf8.ValidString(field) || !utf8.ValidString(value) || strings.ContainsRune(value, 0) {
				return nil, fmt.Errorf("%s:%d: invalid quoted string in column %d", t.name, i+1, j+2)
			}
			for _, u := range utf16.Encode([]rune(value)) {
				out.WriteByte(byte(u))
				out.WriteByte(byte(u >> 8))
			}
			out.Write([]byte{0, 0})
		}
	}
	out.WriteString(battleEnd)
	return out.Bytes(), nil
}

func (g *Game) importBattleTables(dir string) error {
	for _, t := range g.battleTables {
		src, err := os.ReadFile(filepath.Join(dir, t.name+ResScriptExt))
		if os.IsNotExist(err) {
			continue
		} // Projects exported with v3.34 and earlier.
		if err != nil {
			return err
		}
		data, err := t.encode(src)
		if err != nil {
			return err
		}
		if err := g.Resources[ResScript].Set(t.name, bytes.NewReader(data)); err != nil {
			return err
		}
	}
	return nil
}
