package game

import (
	"bytes"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func testBattleTable(item bool) battleTable {
	name, count, kind := "SEEN8501", 746, byte(1)
	if item {
		name, count, kind = "SEEN8500", 142, 0
	}
	data := []byte{0, 0, 0x5b, 1, 1, 0, 0, 0, kind, 0}
	for i := 0; i < count; i++ {
		if item {
			data = append(data, byte(i), 0, 1)
		}
		data = append(data, 0x2b, 0x73, 0, 0, 'A', 0, 0, 0)
	}
	return battleTable{name, append(data, battleEnd...)}
}

func TestLBEETableRoundTrip(t *testing.T) {
	for _, item := range []bool{false, true} {
		table := testBattleTable(item)
		dir := t.TempDir()
		if err := table.export(dir); err != nil {
			t.Fatal(err)
		}
		src, err := os.ReadFile(filepath.Join(dir, table.name+".txt"))
		if err != nil {
			t.Fatal(err)
		}
		data, err := table.encode(src)
		if err != nil || !bytes.Equal(data, table.data) {
			t.Fatalf("%s changed on round trip: %v", table.name, err)
		}
		edited := strings.Replace(string(src), "1\t\"猫\"\t\"A\"\n", "1\t\"Été 🐈\"\t\"a\\tb\\\"\"\n", 1)
		data, err = table.encode([]byte("\uFEFF" + strings.ReplaceAll(edited, "\n", "\r\n")))
		if err != nil {
			t.Fatal(err)
		}
		rows, err := (battleTable{table.name, data}).decode()
		if err != nil || rows[0].text != [2]string{"Été 🐈", "a\tb\""} || rows[1].text != [2]string{"猫", "A"} {
			t.Fatalf("invalid edit: %v", err)
		}
		for i, r := range rows {
			if item && !bytes.Equal(r.attributes, []byte{byte(i), 0, 1}) {
				t.Fatal("item attributes changed")
			}
		}
		for _, bad := range []string{"", string(src) + "\n", "2" + string(src)[1:], strings.Replace(string(src), "猫", "\\x00", 1), strings.Replace(string(src), "猫", "\\uD800", 1), strings.Replace(string(src), "猫", "\xff", 1)} {
			if _, err = table.encode([]byte(bad)); err == nil {
				t.Fatal("malformed text accepted")
			}
		}
	}
}

func TestLBEETableRejectsDamagedData(t *testing.T) {
	for _, pos := range []int{0, 8, 11, -1} {
		table := testBattleTable(false)
		if pos < 0 {
			table.data = table.data[:len(table.data)-1]
		} else {
			table.data[pos] = 0xd8
		}
		if _, err := table.decode(); err == nil {
			t.Fatalf("corruption accepted at %d", pos)
		}
	}
	table := testBattleTable(true)
	table.data = append(table.data[:20], battleEnd...)
	if _, err := table.decode(); err == nil {
		t.Fatal("short table accepted")
	}
}

func TestLBEETableLegacyProject(t *testing.T) {
	g := Game{battleTables: []battleTable{testBattleTable(true), testBattleTable(false)}}
	if err := g.importBattleTables(t.TempDir()); err != nil {
		t.Fatal(err)
	}
}
