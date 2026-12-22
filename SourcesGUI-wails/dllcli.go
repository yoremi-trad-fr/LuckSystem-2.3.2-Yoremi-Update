//go:build dllcli

package main

import (
	"context"
	"flag"
	"fmt"
	"os"
	"path/filepath"
	"strings"
)

// Run the same generators on systems without a graphical desktop.
func main() {
	app := &App{ctx: context.Background(), logWriter: os.Stderr}
	if err := app.runDLLTool(os.Args[1:]); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}

const dllHelp = `LuckSystem 3.35b - Windows game translation tools
  lucksystem-dll profiles
  lucksystem-dll menu -game ID -exe FILE -out NEW_DIR [-patch FILE.py] [-sources]
  lucksystem-dll export RTWorkQ.dll NEW.json
  lucksystem-dll template RTWorkQ.dll NEW.json
  lucksystem-dll import RTWorkQ.dll EDITED.json NEW_DIR

menu uses the English-slot French preset. LBEE defaults to french_preset.py.
Use -patch "proxy dll/LBEE/FR/french_dual.py" for the two-slot LBEE table.
The source DLL, game EXE and existing output files are never replaced.`

func (a *App) runDLLTool(args []string) error {
	if len(args) == 0 || args[0] == "--help" || args[0] == "-h" {
		fmt.Println(dllHelp)
		return nil
	}
	switch args[0] {
	case "profiles":
		profiles := a.ScanLucaMenuKit().Profiles
		if len(profiles) == 0 {
			return fmt.Errorf("no profiles found in proxy dll")
		}
		for _, p := range profiles {
			if !strings.Contains(p.ID, "/") {
				exe := filepath.Base(strings.ReplaceAll(p.GameExe, "\\", "/"))
				fmt.Printf("%s\t%s.dll\t%s\t%s\n", p.ID, p.ProxyDLL, p.Architecture, exe)
			}
		}
		return nil
	case "menu":
		return a.menuCLI(args[1:])
	case "export", "template":
		if len(args) == 3 {
			n, err := a.ExportLBEERTWorkQ(args[1], args[2], args[0] == "template")
			if err == nil {
				fmt.Printf("%d entries exported\n", n)
			}
			return err
		}
	case "import":
		if len(args) == 4 {
			if err := os.Mkdir(args[3], 0755); err != nil {
				return err
			}
			n, err := a.BuildLBEERTWorkQ(args[1], args[2], args[3])
			if err == nil {
				fmt.Printf("%d entries verified\n", n)
			}
			return err
		}
	}
	return fmt.Errorf("invalid command or arguments\n%s", dllHelp)
}

func (a *App) menuCLI(args []string) error {
	var req LucaMenuGenerateRequest
	fs := flag.NewFlagSet("menu", flag.ContinueOnError)
	fs.StringVar(&req.ProfileID, "game", "", "profile ID (see profiles)")
	fs.StringVar(&req.GameExe, "exe", "", "path to the original game executable")
	fs.StringVar(&req.OutputDir, "out", "", "new output directory")
	fs.StringVar(&req.CustomPatch, "patch", "", "LBEE PATCHES file")
	sources := fs.Bool("sources", false, "generate a kit without compiling the DLL")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() != 0 || req.ProfileID == "" || req.GameExe == "" || req.OutputDir == "" {
		return fmt.Errorf("expected -game, -exe and -out")
	}
	var err error
	req.GameExe, err = filepath.Abs(req.GameExe)
	if err != nil {
		return err
	}
	if info, err := os.Stat(req.GameExe); err != nil || !info.Mode().IsRegular() {
		return fmt.Errorf("missing game file: %s", req.GameExe)
	}
	req.OutputDir, err = filepath.Abs(req.OutputDir)
	if err != nil {
		return err
	}
	inv := a.ScanLucaMenuKit()
	req.BuildDLL, req.Slot, req.Preset = !*sources, "en", "fr"
	if req.ProfileID == "LBEE" {
		if req.CustomPatch == "" {
			req.CustomPatch = filepath.Join(inv.KitDir, "LBEE", "FR", "french_preset.py")
		}
		req.CustomPatch, err = validateLucaCustomPatchFile(req.CustomPatch)
		if err != nil {
			return err
		}
	} else if req.CustomPatch != "" {
		return fmt.Errorf("-patch requires LBEE")
	} else {
		for _, p := range inv.Profiles {
			if p.ID != req.ProfileID || strings.Contains(p.ID, "/") {
				continue
			}
			for _, e := range p.Entries {
				if e.Slot != req.Slot || e.SuggestedFr == "" || e.Source == e.SuggestedFr {
					continue
				}
				req.Entries = append(req.Entries, LucaMenuPatchEdit{
					RawOffset: e.RawOffset, Source: e.Source, Target: e.SuggestedFr,
					Context: e.Context, Note: e.Note, Encoding: e.Encoding, Include: true, Budget: e.Budget,
				})
			}
		}
		if len(req.Entries) == 0 {
			return fmt.Errorf("no matching English-slot French preset for %q", req.ProfileID)
		}
	}
	if err := os.Mkdir(req.OutputDir, 0755); err != nil {
		return err
	}
	if a.LucaMenuGenerate(req) != "OK" {
		return fmt.Errorf("menu generation failed")
	}
	return nil
}
