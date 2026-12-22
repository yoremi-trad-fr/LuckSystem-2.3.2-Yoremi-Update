# LuckSystem GUI (Windows) — Yoremi fork v3.35b

Graphical interface for [LuckSystem](https://github.com/wetor/LuckSystem), the Visual Art's/Key visual novel translation toolkit.

Interface graphique pour [LuckSystem](https://github.com/wetor/LuckSystem), l'outil de traduction de visual novels Visual Art's/Key.

In v3.35b, Luca Menu DLL updates the translation table, counts and file names when switching profiles. The RTWorkQ export controls wrap when necessary.

En 3.35b, la sélection d’un profil Luca actualise le tableau, les compteurs et les noms de fichiers. Les boutons d’export RTWorkQ restent accessibles dans la fenêtre par défaut.

## Architecture

The GUI is primarily a **standalone wrapper**. Most operations call `lucksystem.exe` via subprocess, exactly like they would from a terminal. A few focused workflows are embedded in the GUI, including the Vietnamese font patcher and the Luca menu DLL generator.

```
LuckSystemGUI.exe  ←→  lucksystem.exe (subprocess)
   (Wails/Go)              (CLI tool)
```

This design follows [wetor's recommendation](https://github.com/wetor/LuckSystem) to keep the GUI separated from the core tool for cross-platform compatibility and maintainability.

## Setup

1. Extract the complete Windows archive from the [Yoremi releases](https://github.com/yoremi-trad-fr/LuckSystem-2.3.2-Yoremi-Update/releases).
2. Keep `lucksystem.exe`, `data` and `proxy dll` next to `LuckSystemGUI.exe`.
3. Run `LuckSystemGUI.exe`.

Extrayez toute l'archive Windows puis lancez `LuckSystemGUI.exe`. Conservez la CLI et les dossiers `data` et `proxy dll` dans le même répertoire.

Expected Windows release layout:

```text
3.35b/
├── LuckSystemGUI.exe
├── lucksystem.exe
├── data/
└── proxy dll/
    ├── menu_catalog.json
    ├── src/
    │   ├── version.c
    │   ├── version.def
    │   ├── winmm.def
    │   └── winmm_steam_audio.inc
    ├── AIR/
    ├── HarmoniaHD/
    ├── Kanon/
    ├── LBEE/
    ├── Loopers/FR/
    └── LUNARiA/FR/
```

The GUI auto-detects `lucksystem.exe` in the same directory, current working directory, or system PATH. You can also manually locate it by clicking the path indicator in the title bar.

Use the **Interface** selector in the title bar to switch between **Français**
and **English**. The selection is stored locally and restored on the next run.

## Features

| Operation | Description |
|-----------|-------------|
| **Script Decompile** | Extract scripts from SCRIPT.PAK to text files |
| **Script Compile** | Repack translated scripts into a new SCRIPT.PAK |
| **Siglus -> Luca** | Import translated Siglus script text into Luca scripts and export Luca-only/review TSV files |
| **PAK Extract** | Extract all files from any .PAK archive |
| **PAK Replace** | Replace files inside a .PAK archive; Font Replace supports list, folder, single-file-by-internal-name, and target-compatible font-size alias modes |
| **BGMOVIE Extract** | Extract Luca Engine BGMOVIE.PAK videos to WebM |
| **Font Extract** | Export CZ font atlas to PNG + charset list |
| **Font Edit** | Redraw/append characters using a TTF font, with Arabic metrics preset, manual X/Y/advance offsets, and manual connector bleed |
| **Image Export** | Convert CZ images to PNG (single or batch) |
| **Image Import** | Convert PNG back to CZ format (single or batch) |
| **Dialogue Extract** | Extract translatable dialogue from decompiled scripts to TSV (single file or batch) |
| **Dialogue Import** | Reimport translated dialogue from TSV back into scripts (single file or batch) |
| **Luca Menu DLL** | Generate a Windows `version.dll` or `winmm.dll` hook for translated hardcoded Luca menu strings |
| **LBEE RTWorkQ.dll** | In **Tools**, export a community hook's JSON dictionary and create a translated copy of the DLL. [Workflow](../proxy%20dll/LBEE/README.md#community-rtworkq-hook) |

### Font size alias and CZ2 round-trip

Open `PAK (Font) -> Font Replace` and select `Alias de taille compatible` to
reuse one internal font size through another target size. The operation keeps
the target cell geometry, texture width, and PAK entry length. Version 3.28
also preserves CZ2 entry length during normal PNG image import, preventing
startup font-texture errors after a shorter recompression.

### Luca Menu DLL on Windows

Open `Tools -> Luca Menu DLL`, select the game EXE and output folder, then
choose two independent values:

- **Source slot:** English, Japanese, or Simplified Chinese. This is the menu
  language currently stored in the EXE and replaced by the hook.
- **Language to inject:** FR, FR (safe), ENG, ENG (safe), Arabic, Russian
  (LBEE), Japanese, or Chinese.

The safe presets only select catalogued strings shared by AIR, Kanon, Harmonia
HD, and LOOPERS that fit the byte budget of the chosen source slot. Individual
rows remain editable and can be enabled or disabled before generation.

The output folder receives `patches.py`, `patches.h`, `patches.csv`, the shared
proxy sources, and the selected proxy DLL when compilation succeeds. Python 3 is needed
for patch validation. The GUI automatically uses MinGW GCC or discovers Visual
Studio Build Tools through `vswhere`; `cl.exe` does not need to be in `PATH`.

AIR, Kanon, Harmonia HD, and LOOPERS generate x64 `version.dll` by default.
**LB/LBEE** uses x86 `winmm.dll` with mixed UTF-8 and UTF-16LE strings.
**LUNARiA Steam** uses x64 `winmm.dll`. Select **English** and **FR** for
the bundled French menu strings on Steam build `25983470`.

For LBEE, **Russian (LBEE)** uses the bundled complete preset. To use an
external table instead, select a Python `.py` file under **Custom PATCHES
file**. The file must define `PATCHES`; it is copied to the output kit as
`custom_patches.py` and becomes the actual source for the WinMM build. The
output folder itself is only a destination and is never scanned implicitly.

Install the generated proxy DLL next to the selected game EXE. The hook
patches strings in memory after SteamStub finishes and does not modify the EXE
on disk.

### BGMOVIE Extract

`BGMOVIE.PAK` is the Luca Engine video archive found across Visual Art's/Key games. The GUI extracts the raw `MVT` entries first, then writes the embedded VP9/WebM payloads to a `webm` subfolder.

### Siglus -> Luca

This workflow keeps decompiled Luca scripts as the master structure and imports matching translated lines from Siglus `.ss.txt` exports. Select the Luca scripts folder, the Siglus `Full` folder, an output folder, and the target language column. The GUI writes patched scripts plus `hd_candidates.tsv` and `review.tsv`.

### Dialogue Extract / Import

The Dialogue Extract and Import functions provide a streamlined translation workflow based on TSV files, replacing manual script editing.

**Extract** scans decompiled script files (`.txt`) for translatable lines (`MESSAGE`, `LOG_BEGIN`, and `SELECT` entries) and exports them to tab-separated `.tsv` files. The language columns are numbered (Lang 1, Lang 2, Lang 3, Lang 4) rather than named, since the order of languages varies between games. You select which columns to extract via checkboxes.

**Import** reads a translated `.tsv` file and reinjects the text back into the corresponding decompiled script. You select which column number contains the target language. Matching is done by sequential ID for robustness.

Both operations support single-file and batch modes. The format auto-detection scans the script to determine the number of available language columns.

Script decompile/compile also auto-selects the sibling Python plugin when the selected OPCODE file follows the standard `data/GAME.txt` + `data/GAME.py` layout. This avoids repacking translated script text with the generic fallback parser by mistake.

**TSV format example:**
```
ID	TAG	Lang 2
1	MESSAGE	`Rin@❝Stop bullying the weak!❞
2	MESSAGE	`Riki@❝Masato... where are you going?❞
3	LOG_BEGIN	Chapter 1
```

## Supported games

All games using the ProtoDB / LUCA System engine:
AIR, CLANNAD, Kanon, Little Busters, Summer Pockets, Harmonia, LOOPERS, LUNARiA, Planetarian, etc.

## Build from source

Requires: [Go 1.23+](https://go.dev/), [Node.js](https://nodejs.org/), [Wails CLI](https://wails.io/)

```bash
cd frontend && npm install && cd ..
go mod tidy
wails dev          # Development with hot-reload
wails build        # Build to build/bin/LuckSystemGUI.exe
```

> ⚠️ **Do NOT run `npm audit fix --force`** — it upgrades Svelte/Vite to incompatible major versions.

## Credits

- **[wetor](https://github.com/wetor)** — [LuckSystem](https://github.com/wetor/LuckSystem) core CLI tool
- **Yoremi** — GUI development, [Yoremi fork](https://github.com/yoremi-trad-fr/LuckSystem-2.3.2-Yoremi-Update) patches

## License

MIT
