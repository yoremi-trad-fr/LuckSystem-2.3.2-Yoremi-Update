//go:build linux || windows

package main

import (
	"bytes"
	"encoding/json"
	"os"
	"os/exec"
	"path/filepath"
	"reflect"
	"runtime"
	"strings"
	"testing"
)

func TestDictionaryRoundTrip(t *testing.T) {
	dir := t.TempDir()
	dll := os.Getenv("RTWORKQ_TEST_DLL")
	if dll == "" {
		if runtime.GOOS != "linux" {
			t.Skip("set RTWORKQ_TEST_DLL to the user-provided community DLL")
		}
		// Generate a minimal DLL with a dictionary and a separate resource.
		dll = filepath.Join(dir, "source.dll")
		for name, content := range map[string]string{
			"fixture.c":   "int test_fixture(void) { return 7; }\n",
			"resource.rc": "LANGUAGE 9, 1\n101 RCDATA \"test.json\"\n102 RCDATA \"other.txt\"\n",
			"other.txt":   "preserve",
			"test.json":   `{"training2":{"Start":"Début"},"other":{"終了":"Fin"}}`,
		} {
			if err := os.WriteFile(filepath.Join(dir, name), []byte(content), 0600); err != nil {
				t.Fatal(err)
			}
		}
		runFixtureTool(t, dir, "i686-w64-mingw32-windres", "resource.rc", "-O", "coff", "-o", "resource.o")
		runFixtureTool(t, dir, "i686-w64-mingw32-gcc", "-shared", "-s", "fixture.c", "resource.o", "-o", dll)
	}
	before, err := os.ReadFile(dll)
	if err != nil {
		t.Fatal(err)
	}
	app := NewApp()
	path := filepath.Join(dir, "équipe test.json")
	n, err := app.ExportLBEERTWorkQ(dll, path, true)
	if n < 2 || err != nil {
		t.Fatalf("export: %d %v", n, err)
	}
	raw, err := os.ReadFile(path)
	if err != nil {
		t.Fatal(err)
	}
	dict, err := parseLBEERTWorkQDictionary(raw)
	if err != nil || len(dict["training2"]) == 0 {
		t.Fatalf("template: %v", err)
	}
	for _, group := range dict {
		for key, value := range group {
			if key != value {
				t.Fatal("expected source template")
			}
		}
	}
	if _, err := app.ExportLBEERTWorkQ(dll, path, false); err == nil {
		t.Fatal("overwriting a JSON file must fail")
	}
	for key := range dict["training2"] {
		dict["training2"][key] = strings.Repeat("L'été à côté du terrain. 走る ", 3000)
		break
	}
	edited, err := json.Marshal(dict)
	if err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(path, edited, 0600); err != nil {
		t.Fatal(err)
	}
	if count, err := app.BuildLBEERTWorkQ(dll, path, dir); err != nil || count != n {
		t.Fatalf("build: %d %v", count, err)
	}
	if _, err := app.BuildLBEERTWorkQ(dll, path, dir); err == nil {
		t.Fatal("overwriting a DLL must fail")
	}
	output := filepath.Join(dir, "RTWorkQ.dll")
	got, err := readLBEERTWorkQDictionary(output)
	if err != nil || !reflect.DeepEqual(got, dict) {
		t.Fatalf("dictionary read-back failed: %v", err)
	}
	t.Logf("%d groups, %d entries", len(got), n)
	delete(dict, "training2")
	if err := buildLBEERTWorkQ(dll, filepath.Join(dir, "bad.dll"), dict); err == nil {
		t.Fatal("missing group accepted")
	}
	if after, err := os.ReadFile(dll); err != nil || !bytes.Equal(before, after) {
		t.Fatal("input modified")
	}
}

func runFixtureTool(t *testing.T, dir, name string, args ...string) {
	t.Helper()
	if _, err := exec.LookPath(name); err != nil {
		if os.Getenv("LUCA_REQUIRE_MINGW") == "1" {
			t.Fatal(err)
		}
		t.Skipf("missing %s", name)
	}
	cmd := exec.Command(name, args...)
	cmd.Dir = dir
	if out, err := cmd.CombinedOutput(); err != nil {
		t.Fatalf("%s: %v\n%s", name, err, out)
	}
}
