//go:build !windows && !linux

package main

import "errors"

var errLBEERTWorkQWindows = errors.New("LBEE RTWorkQ is available in the Windows and Linux GUIs")

func readLBEERTWorkQDictionary(string) (lbeeRTWorkQDictionary, error) {
	return nil, errLBEERTWorkQWindows
}

func createLBEERTWorkQExport(string, []byte) error {
	return errLBEERTWorkQWindows
}

func buildLBEERTWorkQ(string, string, lbeeRTWorkQDictionary) error {
	return errLBEERTWorkQWindows
}
