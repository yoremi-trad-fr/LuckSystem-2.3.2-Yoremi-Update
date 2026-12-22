//go:build !rtworkq_portable

package main

import (
	"bytes"
	"debug/pe"
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
	"unsafe"

	"golang.org/x/sys/windows"
)

const (
	lbeeRTWorkQResourceType = 10 // RT_RCDATA
	lbeeRTWorkQResourceID   = 101
	lbeeRTWorkQResourceLang = 1033
)

var (
	lbeeKernel32       = windows.NewLazySystemDLL("kernel32.dll")
	lbeeFindResourceEx = lbeeKernel32.NewProc("FindResourceExW")
	lbeeBeginUpdate    = lbeeKernel32.NewProc("BeginUpdateResourceW")
	lbeeUpdateResource = lbeeKernel32.NewProc("UpdateResourceW")
	lbeeEndUpdate      = lbeeKernel32.NewProc("EndUpdateResourceW")
)

func readLBEERTWorkQDictionary(path string) (lbeeRTWorkQDictionary, error) {
	file, err := pe.Open(path)
	if err != nil {
		return nil, fmt.Errorf("open RTWorkQ DLL: %w", err)
	}
	defer file.Close()
	if file.Machine != pe.IMAGE_FILE_MACHINE_I386 || file.Characteristics&pe.IMAGE_FILE_DLL == 0 {
		return nil, fmt.Errorf("RTWorkQ requires an x86 DLL for Little Busters! English Edition")
	}

	data, err := readLBEERTWorkQResource(path)
	if err != nil {
		return nil, err
	}
	dictionary, err := parseLBEERTWorkQDictionary(data)
	if err != nil {
		return nil, err
	}
	if _, ok := dictionary["training2"]; !ok {
		return nil, fmt.Errorf("RTWorkQ resource is missing the LBEE training2 group")
	}
	return dictionary, nil
}

func readLBEERTWorkQResource(path string) ([]byte, error) {
	path, err := filepath.Abs(path)
	if err != nil {
		return nil, err
	}
	// Map the file for resource access only, without executing its entry point.
	module, err := windows.LoadLibraryEx(path, 0, windows.LOAD_LIBRARY_AS_DATAFILE_EXCLUSIVE|windows.LOAD_LIBRARY_AS_IMAGE_RESOURCE)
	if err != nil {
		return nil, fmt.Errorf("map RTWorkQ resources: %w", err)
	}
	defer windows.FreeLibrary(module)
	if module&3 == 0 {
		return nil, fmt.Errorf("RTWorkQ was already loaded as an executable module")
	}
	resource, _, callErr := lbeeFindResourceEx.Call(uintptr(module), lbeeRTWorkQResourceType, lbeeRTWorkQResourceID, lbeeRTWorkQResourceLang)
	if resource == 0 {
		return nil, fmt.Errorf("find RTWorkQ resource 10/101/1033: %w", callErr)
	}
	data, err := windows.LoadResourceData(module, windows.Handle(resource))
	if err != nil {
		return nil, fmt.Errorf("read RTWorkQ resource: %w", err)
	}
	return bytes.Clone(data), nil
}

func buildLBEERTWorkQ(input, output string, edited lbeeRTWorkQDictionary) error {
	originalBytes, err := os.ReadFile(input)
	if err != nil {
		return err
	}
	staged, err := stageLBEERTWorkQFile(output, originalBytes)
	if err != nil {
		return err
	}
	defer os.Remove(staged)

	original, err := readLBEERTWorkQDictionary(staged)
	if err != nil {
		return err
	}
	if err := checkLBEERTWorkQGroups(original, edited); err != nil {
		return err
	}
	data, err := json.Marshal(edited)
	if err != nil {
		return err
	}
	if err := updateLBEERTWorkQResource(staged, data); err != nil {
		return err
	}
	repacked, err := readLBEERTWorkQResource(staged)
	if err != nil {
		return err
	}
	if !bytes.Equal(repacked, data) {
		return fmt.Errorf("verification failed after writing the RTWorkQ dictionary")
	}
	return publishLBEERTWorkQFile(staged, output)
}

func updateLBEERTWorkQResource(path string, data []byte) error {
	name, err := windows.UTF16PtrFromString(path)
	if err != nil {
		return err
	}
	handle, _, callErr := lbeeBeginUpdate.Call(uintptr(unsafe.Pointer(name)), 0)
	if handle == 0 {
		return fmt.Errorf("open RTWorkQ resource for editing: %w", callErr)
	}
	ok, _, callErr := lbeeUpdateResource.Call(handle, lbeeRTWorkQResourceType, lbeeRTWorkQResourceID, lbeeRTWorkQResourceLang, uintptr(unsafe.Pointer(&data[0])), uintptr(len(data)))
	if ok == 0 {
		lbeeEndUpdate.Call(handle, 1)
		return fmt.Errorf("replace RTWorkQ resource: %w", callErr)
	}
	ok, _, callErr = lbeeEndUpdate.Call(handle, 0)
	if ok == 0 {
		return fmt.Errorf("save RTWorkQ resource: %w", callErr)
	}
	return nil
}

func createLBEERTWorkQExport(output string, data []byte) error {
	staged, err := stageLBEERTWorkQFile(output, data)
	if err != nil {
		return err
	}
	defer os.Remove(staged)
	return publishLBEERTWorkQFile(staged, output)
}

func stageLBEERTWorkQFile(output string, data []byte) (string, error) {
	dir, err := filepath.Abs(filepath.Dir(output))
	if err != nil {
		return "", err
	}
	file, err := os.CreateTemp(dir, ".lbee-rtworkq-*"+filepath.Ext(output))
	if err != nil {
		return "", err
	}
	_, writeErr := file.Write(data)
	closeErr := file.Close()
	if writeErr != nil || closeErr != nil {
		os.Remove(file.Name())
		if writeErr != nil {
			return "", writeErr
		}
		return "", closeErr
	}
	return file.Name(), nil
}

func publishLBEERTWorkQFile(staged, output string) error {
	output, err := filepath.Abs(output)
	if err != nil {
		return err
	}
	from, err := windows.UTF16PtrFromString(staged)
	if err != nil {
		return err
	}
	to, err := windows.UTF16PtrFromString(output)
	if err != nil {
		return err
	}
	if err := windows.MoveFile(from, to); err != nil {
		if os.IsExist(err) {
			return fmt.Errorf("output already exists, choose a new destination: %s", output)
		}
		return fmt.Errorf("save %s: %w", output, err)
	}
	return nil
}
