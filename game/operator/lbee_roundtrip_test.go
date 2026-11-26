package operator

import (
	"bytes"
	"encoding/binary"
	"strings"
	"testing"
	"unicode/utf16"

	"github.com/go-restruct/restruct"
	"lucksystem/game/engine"
	"lucksystem/game/enum"
	"lucksystem/game/runtime"
	"lucksystem/pak"
	"lucksystem/script"
)

func TestOPReadConsumesFinalByte(t *testing.T) {
	op := NewOP(nil, []byte{1, 0, 7}, 0)
	op.Read(true)
	if op.CanRead() {
		t.Fatalf("reader stopped at %d, expected %d", op.offset, len(op.data))
	}
}

func TestLBENONGOTORelocatesEveryDestination(t *testing.T) {
	restruct.EnableExprBeta()
	var source bytes.Buffer
	binary.Write(&source, binary.LittleEndian, uint16(18))
	source.Write([]byte{15, 0})
	source.WriteString("(#12)\x00")
	binary.Write(&source, binary.LittleEndian, []uint32{18, 42})
	binary.Write(&source, binary.LittleEndian, uint16(24))
	source.Write([]byte{92, 0})
	binary.Write(&source, binary.LittleEndian, uint16(102))
	for _, text := range []string{"A", "Before"} {
		binary.Write(&source, binary.LittleEndian, utf16.Encode([]rune(text)))
		source.Write([]byte{0, 0})
	}
	source.Write([]byte{4, 0, 24, 0})
	ctx := runtime.NewRuntime(enum.VMRunExport)
	g := NewLB_EN()
	g.Init(ctx)
	ctx.Script = script.LoadScript(&script.LoadOptions{Entry: &pak.Entry{Name: "SEEN8590", Data: source.Bytes()}})
	ctx.Script.Codes[0].OpStr = "ONGOTO"
	ctx.Script.Codes[1].OpStr = "BATTLE"
	ctx.Script.Codes[2].OpStr = "END"
	for index := range ctx.Script.Codes {
		ctx.CIndex = index
		switch index {
		case 0:
			g.ONGOTO(ctx)
		case 1:
			g.BATTLE(ctx)
		default:
			ctx.Script.SetOperateParams(index, ctx.RunMode)
		}
	}
	var exported bytes.Buffer
	if err := ctx.Script.Export(&exported); err != nil {
		t.Fatal(err)
	}
	translated := strings.Replace(exported.String(), `"Before"`, `"Longer translated text"`, 1)
	if err := ctx.Script.Import(strings.NewReader(translated)); err != nil {
		t.Fatal(err)
	}
	ctx.RunMode = enum.VMRunImport
	for index := range ctx.Script.Codes {
		ctx.CIndex = index
		switch index {
		case 0:
			g.ONGOTO(ctx)
		case 1:
			g.BATTLE(ctx)
		default:
			ctx.Script.SetOperateParams(index, ctx.RunMode)
		}
	}
	var rebuilt bytes.Buffer
	if err := ctx.Script.Write(&rebuilt); err != nil {
		t.Fatal(err)
	}
	first := binary.LittleEndian.Uint32(rebuilt.Bytes()[10:])
	second := binary.LittleEndian.Uint32(rebuilt.Bytes()[14:])
	if first != 18 || int(second) != rebuilt.Len()-4 || second == 42 {
		t.Fatalf("destinations = %d, %d, expected 18 and %d", first, second, rebuilt.Len()-4)
	}
}

func TestLBENPreservesExtendedPayloads(t *testing.T) {
	restruct.EnableExprBeta()
	var battle bytes.Buffer
	binary.Write(&battle, binary.LittleEndian, []uint16{102, 0, 0})
	battle.WriteString("#6168[#6226]\x00")
	for _, pair := range [][2]string{{"Premier", "First"}, {"Second", "Second"}} {
		for _, text := range pair {
			binary.Write(&battle, binary.LittleEndian, utf16.Encode([]rune(text)))
			battle.Write([]byte{0, 0})
		}
		if pair[0] == "Premier" {
			battle.WriteString("#6168[#6227]\x00")
		}
	}
	var mixed bytes.Buffer
	binary.Write(&mixed, binary.LittleEndian, uint16(103))
	for _, text := range []string{"Avant", "Before"} {
		binary.Write(&mixed, binary.LittleEndian, utf16.Encode([]rune(text)))
		mixed.Write([]byte{0, 0})
	}
	mixed.WriteString("#205\x00")
	for _, text := range []string{"Après", "After"} {
		binary.Write(&mixed, binary.LittleEndian, utf16.Encode([]rune(text)))
		mixed.Write([]byte{0, 0})
	}

	var message bytes.Buffer
	binary.Write(&message, binary.LittleEndian, uint16(0))
	for _, text := range []string{"Texte", "Text"} {
		binary.Write(&message, binary.LittleEndian, utf16.Encode([]rune(text)))
		message.Write([]byte{0, 0})
	}
	message.Write([]byte{5, 0x12, 0x0c, 0xff, 0})

	tests := []struct {
		name    string
		payload []byte
		handle  func(*LB_EN, *runtime.Runtime) engine.HandlerFunc
	}{
		{"BATTLE", battle.Bytes(), (*LB_EN).BATTLE},
		{"BATTLE", mixed.Bytes(), (*LB_EN).BATTLE},
		{"BATTLE", []byte{0x2c, 1, '#', '1', 0, '0', 0}, (*LB_EN).BATTLE},
		{"BATTLE", []byte{0x67, 0, 8, 0xff, 3}, (*LB_EN).BATTLE},
		{"MESSAGE", message.Bytes(), (*LB_EN).MESSAGE},
		{"MOVE", []byte{1, 0, 0, 8, 0, 0x16, 2, 0xd0, 2}, (*LB_EN).MOVE},
	}
	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			var source bytes.Buffer
			size := uint16(4 + len(tc.payload))
			binary.Write(&source, binary.LittleEndian, size)
			source.Write([]byte{92, 0})
			source.Write(tc.payload)
			if size&1 != 0 {
				source.WriteByte(0)
			}
			raw := source.Bytes()
			ctx := runtime.NewRuntime(enum.VMRunExport)
			g := NewLB_EN()
			g.Init(ctx)
			ctx.Script = script.LoadScript(&script.LoadOptions{Entry: &pak.Entry{Name: "SEEN8590", Data: raw}})
			ctx.Code().OpStr = tc.name
			tc.handle(g, ctx)
			var exported bytes.Buffer
			if err := ctx.Script.Export(&exported); err != nil {
				t.Fatal(err)
			}
			if tc.name == "BATTLE" && bytes.Equal(tc.payload, battle.Bytes()) && !strings.Contains(exported.String(), `"Second"`) {
				t.Fatal("second translated segment is missing from the export")
			}
			if bytes.Equal(tc.payload, mixed.Bytes()) && !strings.Contains(exported.String(), `"After"`) {
				t.Fatal("subtype 103 did not export the text after the expression")
			}
			if err := ctx.Script.Import(&exported); err != nil {
				t.Fatal(err)
			}
			ctx.RunMode = enum.VMRunImport
			tc.handle(g, ctx)
			var rebuilt bytes.Buffer
			if err := ctx.Script.Write(&rebuilt); err != nil {
				t.Fatal(err)
			}
			if !bytes.Equal(raw, rebuilt.Bytes()) {
				t.Fatalf("payload changed\nsource %x\nresult %x", raw, rebuilt.Bytes())
			}
		})
	}
}
