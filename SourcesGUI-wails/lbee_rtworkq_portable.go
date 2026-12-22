//go:build linux || rtworkq_portable

package main

import (
	"bytes"
	"debug/pe"
	"encoding/json"
	"fmt"
	"os"

	"github.com/tc-hib/winres"
)

// Follow the resource directory (the fixed hook uses .l2). Never execute the DLL.
func loadLBEEResources(data []byte) (*winres.ResourceSet, lbeeRTWorkQDictionary, error) {
	file, err := pe.NewFile(bytes.NewReader(data))
	if err != nil {
		return nil, nil, fmt.Errorf("open RTWorkQ DLL: %w", err)
	}
	defer file.Close()
	if file.Machine != pe.IMAGE_FILE_MACHINE_I386 || file.Characteristics&pe.IMAGE_FILE_DLL == 0 {
		return nil, nil, fmt.Errorf("RTWorkQ requires an x86 DLL for Little Busters! English Edition")
	}
	rs, err := winres.LoadFromEXE(bytes.NewReader(data))
	if err != nil {
		return nil, nil, fmt.Errorf("read RTWorkQ resources: %w", err)
	}
	raw := rs.Get(winres.RT_RCDATA, winres.ID(101), 1033)
	if len(raw) == 0 {
		return nil, nil, fmt.Errorf("missing RTWorkQ resource 10/101/1033")
	}
	d, err := parseLBEERTWorkQDictionary(raw)
	if err != nil {
		return nil, nil, err
	}
	if _, ok := d["training2"]; !ok {
		return nil, nil, fmt.Errorf("RTWorkQ resource is missing the LBEE training2 group")
	}
	return rs, d, nil
}

func readLBEERTWorkQDictionary(path string) (lbeeRTWorkQDictionary, error) {
	data, err := os.ReadFile(path)
	if err != nil {
		return nil, err
	}
	_, d, err := loadLBEEResources(data)
	return d, err
}

func buildLBEERTWorkQ(input, output string, edited lbeeRTWorkQDictionary) error {
	src, err := os.ReadFile(input)
	if err != nil {
		return err
	}
	rs, original, err := loadLBEEResources(src)
	if err != nil {
		return err
	}
	if err = checkLBEERTWorkQGroups(original, edited); err != nil {
		return err
	}
	data, err := json.Marshal(edited)
	if err != nil {
		return err
	}
	if err = rs.Set(winres.RT_RCDATA, winres.ID(101), 1033, data); err != nil {
		return err
	}
	var out bytes.Buffer
	if err = rs.WriteToEXE(&out, bytes.NewReader(src)); err != nil {
		return fmt.Errorf("write RTWorkQ resources: %w", err)
	}
	check, _, err := loadLBEEResources(out.Bytes())
	if err != nil {
		return err
	}
	if !bytes.Equal(check.Get(winres.RT_RCDATA, winres.ID(101), 1033), data) {
		return fmt.Errorf("verification failed after writing the RTWorkQ dictionary")
	}
	return createLBEERTWorkQExport(output, out.Bytes())
}

func createLBEERTWorkQExport(output string, data []byte) error {
	f, err := os.OpenFile(output, os.O_CREATE|os.O_EXCL|os.O_WRONLY, 0644)
	if os.IsExist(err) {
		return fmt.Errorf("output already exists, choose a new destination: %s", output)
	}
	if err != nil {
		return err
	}
	_, writeErr := f.Write(data)
	closeErr := f.Close()
	if writeErr != nil || closeErr != nil {
		os.Remove(output)
		if writeErr != nil {
			return writeErr
		}
		return closeErr
	}
	return nil
}
