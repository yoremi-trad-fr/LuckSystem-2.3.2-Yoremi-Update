#!/usr/bin/env bash
# Build the native CLI, DLL companion and Wails GUI on a Linux host.
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
[[ $(go env GOOS) == linux && $(go env GOARCH) == amd64 ]] || {
    echo 'Build on Linux x86_64.' >&2
    exit 1
}
tags=desktop,production
if pkg-config --exists webkit2gtk-4.1; then
    tags+=,webkit2_41
else
    pkg-config --exists webkit2gtk-4.0
fi
pkg-config --exists gtk+-3.0
export PYTHONDONTWRITEBYTECODE=1
stage=$(mktemp -d)
out=$stage/Linux
mkdir "$out"
printf 'Staging in %s\n' "$stage"
go test ./cmd -run '^Test(ForkVersion|LoggingFlags)'
go test ./game -run '^TestLBEETable'
go test ./game/operator -run '^Test(LBEN|OPRead)'
(cd "proxy dll/LBEE" && python3 -m unittest -v test_mixed_patches)
CGO_ENABLED=0 go build -trimpath -ldflags="-s -w" -o "$out/lucksystem" .
version=$("$out/lucksystem" --version | awk '{print $NF}')
[[ "$version" == 2.3.2-yoremi.3.35b ]]
(
    cd SourcesGUI-wails
    (cd frontend && npm ci --no-audit --no-fund && npm run build)
    go test -count=1 -v .
    CGO_ENABLED=1 go build -trimpath -tags "$tags" -ldflags="-s -w" -o "$out/LuckSystemGUI" .
    CGO_ENABLED=0 go build -trimpath -tags dllcli -ldflags="-s -w" -o "$out/lucksystem-dll" .
    GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go test -c -o "$stage/windows.test.exe" .
)
# Include tracked files only. Exclude local games, user dictionaries and binaries.
git ls-files -z -- data 'proxy dll' | while IFS= read -r -d '' path; do
    case "${path,,}" in
        *.dll|*.exe|*.pak|*.pyc) echo "Unexpected release file: $path" >&2; exit 1 ;;
    esac
    install -D -m 0644 "$path" "$out/$path"
done
sed 's|](SourcesGUI-wails/GUI-Linux-README.md)|](GUI-Linux-README.md)|g' README.md > "$out/README.md"
cp Fork-TECHNICAL.md Fork-CHANGELOG.md SourcesGUI-wails/GUI-Linux-README.md "$out/"
for path in data/LB_EN/OPCODE.txt 'proxy dll/src/version.c' 'proxy dll/src/winmm.def' \
        'proxy dll/LUNARiA/FR/patches.py' 'proxy dll/LBEE/FR/french_dual.py'; do
    test -s "$out/$path"
done
test -x "$out/lucksystem" && test -x "$out/LuckSystemGUI"
"$out/lucksystem-dll" --help | grep -F 'LuckSystem 3.35b' > /dev/null
(cd "$stage" && Linux/lucksystem-dll profiles | tee profiles.txt)
grep -q LUNARiA "$stage/profiles.txt"
grep -q LBEE "$stage/profiles.txt"
archive=LuckSystem.2.3.2-Yoremi-v3.35b-Linux-x86_64.tar.gz
mkdir -p "$root/dist"
tar -C "$stage" -czf "$stage/$archive" Linux
gzip -t "$stage/$archive"
install -m 0644 "$stage/$archive" "$root/dist/$archive"
(cd "$root/dist" && sha256sum "$archive" > "$archive.sha256")
printf 'Archive ready in %s/dist/%s\n' "$root" "$archive"
