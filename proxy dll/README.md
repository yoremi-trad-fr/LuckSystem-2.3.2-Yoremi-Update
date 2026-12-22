# LuckEngine Proxy DLL — In-Memory String Patch Toolkit

A system-DLL proxy for Steam releases of **Visual Art's / Key** games running
on the Luck Engine. It patches hardcoded strings in RAM at runtime, with **zero
modifications to the on-disk exe** — SteamStub DRM and file integrity remain
intact. Most supported games use `version.dll`; 32-bit Little Busters! English
Edition and 64-bit LUNARiA Steam use `winmm.dll`.

Tested on: **Kanon** (Steam), **AIR** (Steam), **Harmonia Full HD Edition**
(Steam), **LOOPERS** (Steam), **Little Busters! English Edition**. The default
`version.dll` mode should work on other Luck Engine titles that import
`VERSION.dll` and use the same supported architecture.

> The generator runs on Windows and Linux. For Linux, install Python 3.10+
> and MinGW-w64 for the Windows game's architecture. The result is a PE DLL
> for Wine or Proton. See GUI-Linux-README.md in the Linux distribution.

---

## How it works

1. Windows resolves the selected non-Known DLL import from the exe's own
   directory before `System32`, so our proxy is loaded first.
2. On attach, a worker thread polls a sentinel byte in `.rdata` until SteamStub
   finishes decrypting the section (~200 ms typically, 30 s timeout).
3. Each patch is applied via `VirtualProtect` + `memcpy`, then protection is
   restored. The sentinel is the first entry in `patches.h` — make sure it is
   a reliable, unique string.
4. The required exports are forwarded at runtime to the real DLL in the
   Windows system directory.

LBEE is the special case: `LITBUS_WIN32.exe` is x86, imports `winmm.dll` rather
than `version.dll`, and mixes UTF-8 with UTF-16LE strings. See
[`LBEE/README.md`](LBEE/README.md) for its generator and build procedure.

---

## Repository layout

| Path | Contents |
|---|---|
| `src/` | Shared C proxy, Windows export definitions, WinMM forwarding |
| `Makefile` | Build recipe for each proxy and architecture |
| `menu_catalog.json` | Shared EN/FR/Arabic/JP/CN menu catalog |
| `<game>/FR/` | French patch tables and any published review files |
| `<game>/Slots-JP/`, `<game>/Slots-CN/` | Japanese and Chinese source inventories for the four original games |
| `Kanon/Arabic-B*/` | Kanon Arabic presets |
| `LBEE/` | Mixed-encoding generator, Russian presets, and instructions |
| `tools/build_slot_profiles.py` | Regenerates inventories from the installed games |
| `patches.py` | Template for a new game |

---

## Workflow

### GUI workflow

Keep this complete `proxy dll` folder next to `LuckSystemGUI.exe` and
`lucksystem.exe`, then open `DLL HOOK -> Luca Menu DLL`.

1. Select AIR, Kanon, Harmonia HD, LOOPERS, LB/LBEE, or LUNARiA Steam.
2. Select the real game EXE so source offsets and slot budgets can be checked.
3. Select the source slot to replace: English, Japanese, or Chinese.
4. Select the language to inject: FR, FR (safe), ENG, ENG (safe), Arabic,
   Japanese, or Chinese.
5. Review/edit the selected rows and generate the kit.

The GUI writes reviewable Python/CSV/header files and compiles x64 `version.dll`
for the four original profiles, x86 `winmm.dll` for LBEE, or x64
`winmm.dll` for LUNARiA Steam.
It prefers MinGW GCC and otherwise discovers Visual Studio Build Tools through
`vswhere`, including installations where `cl.exe` is not in `PATH`.

The safe presets are based on the shared 86-concept catalog. They keep common
four-game strings only and reject target text that exceeds the selected source
slot's byte budget.

### LUNARiA Steam

The French preset covers the options and the quit prompt in Steam build
`25983470`. In the GUI, choose **LUNARiA Steam**, **English** source slot,
and **FR**. The GUI defaults to x64 `winmm.dll`.

To generate manually from the `proxy dll` folder:

```powershell
py -3 .\LUNARiA\FR\patches.py --exe "C:\path\to\LUNARiA.exe" --output-dir .\LUNARiA\FR
make PATCH_DIR=LUNARiA/FR PROXY=winmm ARCH=x64
```

With Visual Studio Build Tools, open an x64 developer command prompt in the
same folder after running `patches.py`:

```bat
cl /nologo /O2 /W3 /LD /MT /utf-8 /DLUCKPROXY_WINMM /I LUNARiA\FR /Fe:LUNARiA\FR\winmm.dll src\version.c /link /DEF:src\winmm.def /SUBSYSTEM:WINDOWS /NOLOGO
```

Copy `winmm.dll` next to `LUNARiA.exe` and choose the English language slot
(shown as **FR** with the DLL installed).

### Regenerating JP/CN profiles

When a game update moves strings, edit the EXE paths if necessary and run:

```powershell
py -3 ".\proxy dll\tools\build_slot_profiles.py"
```

The helper verifies the strings in the installed AIR, Kanon, Harmonia HD, and
LOOPERS executables, refreshes `menu_catalog.json`, and rewrites each game's
`Slots-JP/patches.py` and `Slots-CN/patches.py`.

### Manual workflow

#### 1. Configure `patches.py`

Open `patches.py` and set the variables at the top:

```python
GAME_EXE        = 'Kanon.exe'   # exe to read offsets from
RVA_DELTA       = 0xC00         # raw_offset + RVA_DELTA = RVA (see below)
PATCH_GAME_NAME = 'Kanon'       # appears in the log
PATCH_VERSION   = '0.1'         # appears in the log
```

#### 2. Find `RVA_DELTA` for a new game

```python
python3 -c "
import pefile, sys
pe = pefile.PE(sys.argv[1])
for s in pe.sections:
    if b'.rdata' in s.Name:
        print(f'.rdata  raw=0x{s.PointerToRawData:X}  va=0x{s.VirtualAddress:X}  delta=0x{s.VirtualAddress - s.PointerToRawData:X}')
" GameName.exe
```

#### 3. Add patches

Each entry in `PATCHES` is a 5-tuple:

```python
(raw_offset, src_bytes, target_str, context, note)
```

| Field | Type | Description |
|---|---|---|
| `raw_offset` | `int` | Byte offset of the source string in the exe |
| `src_bytes` | `bytes` | Original bytes to match (e.g. `b'Close'`) |
| `target_str` | `str` | Replacement string (UTF-8) |
| `context` | `str` | Label for the CSV (tab name, element) |
| `note` | `str` | Slot/budget info or translator notes |

**Budget rule:** `len(target_str.encode('utf-8')) <= slot_size - 1`

The slot size is auto-detected from the exe (source string + contiguous null
padding). If your translation is longer than the budget, the script exits with
an error.

#### 4. Generate and build

```bash
# From the game subfolder (where patches.py and the exe live):
python3 patches.py        # validates offsets, writes patches.h + patches.csv
make -C ../.. PATCH_DIR=Kanon/FR # compiles Kanon/FR/version.dll  (requires mingw-w64)
```

Or from the root:
```bash
cd Kanon/FR && python3 patches.py && cd ../.. && make PATCH_DIR=Kanon/FR
```

For another game folder, replace `Kanon` with the folder name, for example:

```bash
cd HarmoniaHD/FR && python3 patches.py && cd ../.. && make PATCH_DIR=HarmoniaHD/FR
```

```bash
cd Loopers/FR && python3 patches.py && cd ../.. && make PATCH_DIR=Loopers/FR
```

If MinGW `make` is not available but Visual Studio Build Tools are installed,
the DLL can also be built from the kit root with:

```bat
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\Common7\Tools\VsDevCmd.bat" -arch=x64 -host_arch=x64
cl /nologo /O2 /W3 /LD /I Loopers\FR /Fe:Loopers\FR\version.dll src\version.c /link /DEF:src\version.def /SUBSYSTEM:WINDOWS /NOLOGO
```

#### 5. Install

1. Back up any existing `version.dll` in the game folder.
2. Copy the newly built `version.dll` into the game folder (next to the `.exe`).
3. Launch via Steam.

---

## Build requirements

- `x86_64-w64-mingw32-gcc` (mingw-w64 cross-compiler), or Visual Studio Build Tools for the MSVC fallback
- Python 3.8+ (for `patches.py`)
- `pefile` Python package if using the RVA delta helper (`pip install pefile`)

On Debian/Ubuntu:
```bash
sudo apt install mingw-w64
pip install pefile
```

---

## Enabling logs

Set the Steam launch option:

```
LUCKPROXY_LOG=1 %command%
```

A `luckproxy.log` file appears next to the exe with timestamped events:

```
[HH:MM:SS.mmm] DLL_PROCESS_ATTACH (Kanon proxy v0.1, 42 patches)
[HH:MM:SS.mmm] Loaded real version.dll from C:\WINDOWS\system32\version.dll
[HH:MM:SS.mmm] Sentinel ready, applying 42 patch(es)
[HH:MM:SS.mmm] Patched RVA 0x... (5 bytes): bottom-right button: Close
...
[HH:MM:SS.mmm] Patch thread done.
```

If the sentinel never matches after 30 s, the log shows the raw bytes found
at that address — useful for diagnosing a wrong `RVA_DELTA` or a game update
that shifted offsets.

---

## Strings that cannot be patched

Some slots are too small for common target-language equivalents. Document them
in `patches.py` as commented-out entries with an explanation:

```python
# (0x499204, b'All', '???', 'Basic/Skip value', 'SKIP: slot 4B / budget 3B — no short equivalent')
```

---

## Iterating

1. Edit `patches.py` (the only file you need to touch for string changes).
2. `python3 patches.py` → regenerates `patches.h` + `patches.csv`.
3. `make` → recompiles `version.dll`.
4. Copy the new `version.dll` to the game folder and relaunch.

---

## Adding a new game

1. Create a subfolder: `mkdir NewGame && cd NewGame`.
2. Copy `patches.py` from an existing game folder (or the root template).
3. Update `GAME_EXE`, `RVA_DELTA`, `PATCH_GAME_NAME`, `PATCH_VERSION`.
4. Clear `PATCHES = []` and start adding entries.
5. Run `python3 patches.py` and `make -C ..`.

---

## Credits

Toolkit developed as part of the [LuckSystem](https://github.com/Yoremi/LuckSystem)
translation toolchain for Visual Art's / Key games.
