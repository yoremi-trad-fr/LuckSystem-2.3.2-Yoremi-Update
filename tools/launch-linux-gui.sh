#!/usr/bin/env bash
# Launcher for the cross-built bundle only. All Go sources and Svelte assets are local.
set -euo pipefail
cd "$(dirname "$0")"
base=$PWD
src="$base/gui-src"
binary="$base/.LuckSystemGUI-native"
if [[ ! -x "$binary" || "$src/bundle.id" -nt "$binary" || ! -f "$binary.id" ]] || ! cmp -s "$src/bundle.id" "$binary.id"; then
    error() {
        printf '%s\n' "$1" >&2
        if command -v zenity >/dev/null; then zenity --error --text="$1" || true; fi
        exit 1
    }
    for tool in go gcc pkg-config; do
        command -v "$tool" >/dev/null || error "Missing $tool. See GUI-Linux-README.md (Go 1.23+, GCC, GTK 3 and WebKitGTK)."
    done
    pkg-config --exists gtk+-3.0 || error 'GTK 3 development files missing. See GUI-Linux-README.md.'
    tags=desktop,production
    if pkg-config --exists webkit2gtk-4.1; then
        tags+=,webkit2_41
    elif ! pkg-config --exists webkit2gtk-4.0; then
        error 'WebKitGTK 4.1 development files missing. See GUI-Linux-README.md.'
    fi
    echo 'Compiling LuckSystemGUI locally on first launch…'
    cd "$src"
    scratch=$(mktemp -d "$base/.LuckSystemGUI-build-XXXXXXXX")
    tmp="$scratch/gui"
    trap 'rm -f -- "$tmp"; rmdir -- "$scratch"' EXIT
    CGO_ENABLED=1 GOPROXY=off GOWORK=off GOTOOLCHAIN=local go build -mod=vendor -buildvcs=false -trimpath -tags "$tags" \
        -ldflags="-s -w" -o "$tmp" . || error 'GUI compilation failed. Rerun ./LuckSystemGUI in a terminal to see details.'
    chmod +x "$tmp"
    mv -f -- "$tmp" "$binary"
    rmdir -- "$scratch"
    trap - EXIT
    cp bundle.id "$binary.id"
    cd "$base"
fi
exec "$binary" "$@"
