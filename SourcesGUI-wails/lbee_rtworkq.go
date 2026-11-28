package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
	"slices"
	"strings"
	"unicode/utf8"
)

type lbeeRTWorkQDictionary map[string]map[string]string

func (a *App) ExportLBEERTWorkQ(dllPath, outputPath string, sourceTemplate bool) (int, error) {
	if !strings.EqualFold(filepath.Ext(outputPath), ".json") {
		return 0, fmt.Errorf("choose a .json output file")
	}
	dictionary, err := readLBEERTWorkQDictionary(dllPath)
	if err != nil {
		return 0, err
	}
	if sourceTemplate {
		for _, entries := range dictionary {
			for source := range entries {
				entries[source] = source
			}
		}
	}
	data, err := json.MarshalIndent(dictionary, "", "  ")
	if err != nil {
		return 0, err
	}
	if err := createLBEERTWorkQExport(outputPath, append(data, '\n')); err != nil {
		return 0, err
	}
	return dictionary.count(), nil
}

func (a *App) BuildLBEERTWorkQ(dllPath, jsonPath, outputDir string) (int, error) {
	if outputDir == "" {
		return 0, fmt.Errorf("choose a folder for the new RTWorkQ.dll")
	}
	data, err := os.ReadFile(jsonPath)
	if err != nil {
		return 0, err
	}
	edited, err := parseLBEERTWorkQDictionary(data)
	if err != nil {
		return 0, err
	}
	// The hook reads the named groups. Keep their names from the selected DLL.
	outputPath := filepath.Join(outputDir, "RTWorkQ.dll")
	if err := buildLBEERTWorkQ(dllPath, outputPath, edited); err != nil {
		return 0, err
	}
	return edited.count(), nil
}

func parseLBEERTWorkQDictionary(data []byte) (lbeeRTWorkQDictionary, error) {
	data = bytes.TrimPrefix(data, []byte{0xef, 0xbb, 0xbf})
	if !utf8.Valid(data) {
		return nil, fmt.Errorf("RTWorkQ dictionary must be UTF-8 JSON")
	}
	var dictionary lbeeRTWorkQDictionary
	if err := json.Unmarshal(data, &dictionary); err != nil {
		return nil, fmt.Errorf("invalid RTWorkQ dictionary: %w", err)
	}
	if len(dictionary) == 0 {
		return nil, fmt.Errorf("RTWorkQ dictionary needs named groups of source and translated strings")
	}
	for group, entries := range dictionary {
		if group == "" || entries == nil {
			return nil, fmt.Errorf("invalid RTWorkQ group %q", group)
		}
		for source, target := range entries {
			if source == "" || target == "" || strings.ContainsRune(source, 0) || strings.ContainsRune(target, 0) {
				return nil, fmt.Errorf("invalid RTWorkQ entry in %q for %q: expected nonempty strings without NUL", group, source)
			}
		}
	}
	return dictionary, nil
}

func (d lbeeRTWorkQDictionary) count() int {
	count := 0
	for _, entries := range d {
		count += len(entries)
	}
	return count
}

func checkLBEERTWorkQGroups(original, edited lbeeRTWorkQDictionary) error {
	var missing, unknown []string
	for group := range original {
		if _, ok := edited[group]; !ok {
			missing = append(missing, group)
		}
	}
	for group := range edited {
		if _, ok := original[group]; !ok {
			unknown = append(unknown, group)
		}
	}
	if len(missing)+len(unknown) > 0 {
		slices.Sort(missing)
		slices.Sort(unknown)
		return fmt.Errorf("RTWorkQ groups differ from the DLL (missing %v, unknown %v)", missing, unknown)
	}
	return nil
}
