package main

import (
	"context"
	"debug/pe"
	"os"
	"path/filepath"
	"testing"
)

func TestLinuxDLLToolchains(t *testing.T) {
	for arch, want := range map[string]string{"x86": "i686-w64-mingw32-gcc", "x64": "x86_64-w64-mingw32-gcc"} {
		if got := lucaCompilers("linux", arch); len(got) != 1 || got[0] != want {
			t.Fatalf("compiler for %s: %v", arch, got)
		}
	}
	if samePath("a/file.py", "A/file.py") {
		t.Fatal("Linux paths must preserve case")
	}
}

func TestLinuxProxyTargets(t *testing.T) {
	kit := testLucaKitDir(t)
	for _, test := range []struct {
		proxy, arch string
		machine     uint16
	}{
		{"winmm", "x86", pe.IMAGE_FILE_MACHINE_I386},
		{"winmm", "x64", pe.IMAGE_FILE_MACHINE_AMD64},
		{"version", "x64", pe.IMAGE_FILE_MACHINE_AMD64},
	} {
		t.Run(test.proxy+"-"+test.arch, func(t *testing.T) {
			dir := filepath.Join(t.TempDir(), "test kit")
			if err := os.Mkdir(dir, 0755); err != nil {
				t.Fatal(err)
			}
			for _, name := range []string{"version.c", "winmm_steam_audio.inc", test.proxy + ".def"} {
				if err := copyFile(lucaProxySource(kit, name), filepath.Join(dir, name)); err != nil {
					t.Fatal(err)
				}
			}
			input := filepath.Join(dir, "fixture.bin")
			if err := os.WriteFile(input, []byte("Play\x00\x00\x00\x00"), 0600); err != nil {
				t.Fatal(err)
			}
			req := LucaMenuGenerateRequest{GameExe: input, Slot: "en"}
			profile := LucaMenuProfile{ID: "test", RvaDelta: "0"}
			rows := []LucaMenuPatchEdit{{RawOffset: "0x0", Encoding: "utf-8", Source: "Play", Target: "Jouer"}}
			script := buildGeneratedLucaPatchesPy(profile, req, rows, "test", "1")
			if err := os.WriteFile(filepath.Join(dir, "patches.py"), []byte(script), 0600); err != nil {
				t.Fatal(err)
			}
			runFixtureTool(t, dir, "python3", "patches.py")
			runFixtureTool(t, dir, lucaCompilers("linux", test.arch)[0], "--version")
			app := &App{ctx: context.Background(), logWriter: os.Stderr}
			if err := app.buildLucaDLL(dir, test.proxy, test.arch); err != nil {
				t.Fatal(err)
			}
			p, err := pe.Open(filepath.Join(dir, test.proxy+".dll"))
			if err != nil {
				t.Fatal(err)
			}
			defer p.Close()
			if p.Machine != test.machine || p.Characteristics&pe.IMAGE_FILE_DLL == 0 {
				t.Fatalf("unexpected PE target: %#x", p.Machine)
			}
		})
	}
}
