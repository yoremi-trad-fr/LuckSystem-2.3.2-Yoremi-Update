# LuckSystem 2.3.2 — Yoremi Fork (v3.35b)

Fork de [LuckSystem](https://github.com/wetor/LuckSystem) avec corrections de bugs, support de nouveaux formats, et interface graphique pour la traduction de visual novels Visual Art's/Key.

Fork of [LuckSystem](https://github.com/wetor/LuckSystem) with bug fixes, new format support, and graphical interface for Visual Art's/Key visual novel translation.

---

## Supported engines / Moteurs supportés

ProtoDB / LUCA System — AIR, CLANNAD, Kanon, Little Busters, Summer Pockets, Harmonia, LOOPERS, LUNARiA, Planetarian, etc.

---

## Release layout / Organisation des releases

The graphical and command-line versions now share the same platform folder.
Keep the complete folder together so the GUI can find the CLI and game data.

La version graphique et la version en ligne de commande partagent désormais
le même dossier de plateforme. Conservez tout le dossier afin que l'interface
retrouve la CLI et les données de jeux.

```text
Windows/                       Linux/
├── LuckSystemGUI.exe          ├── LuckSystemGUI
├── lucksystem.exe             ├── lucksystem
├── data/                      ├── data/
├── proxy dll/                 ├── proxy dll/
├── README.md                  ├── lucksystem-dll
├── Fork-CHANGELOG.md          ├── README.md
└── Fork-TECHNICAL.md          ├── GUI-Linux-README.md
                               ├── Fork-CHANGELOG.md
                               └── Fork-TECHNICAL.md
```

On Windows, keep `proxy dll` for the Luca menu hook and double-click
`LuckSystemGUI.exe`. On Linux, run `chmod +x LuckSystemGUI lucksystem lucksystem-dll` once,
then start the interface with `./LuckSystemGUI`. The interface language can be
changed between **Français** and **English** in the application header.

---

## GUI

A graphical interface is available in this fork, built with Wails (Go + Svelte). Most workflows call `lucksystem.exe` via subprocess; the AIR / Planetarian SG Vietnamese font patcher and the Windows Luca menu DLL generator are embedded directly in the GUI.

### GUI Features
- **Modern category-based interface:** redesigned header, Scripts / Archives PAK / Fonts / Images / Dialogues / Tools navigation, responsive workflow panels, and a compact collapsible activity log
- **Game presets** / Auto-detect available games from data/ folder (OPCODE + plugin auto-fill)
- Dialogue Extract / Extract translatable dialogue from decompiled scripts to TSV (single file or batch)
- Dialogue Import / Reimport translated dialogue from TSV back into scripts (single file or batch)
- GUI + CLI Siglus -> Luca bridge / Import translated Siglus script text into Luca decompiled scripts while exporting Luca-only candidates to TSV
- Script Decompile / Compile
- PAK Extract / Replace (CG and Font workflows separated; Font Replace supports list, folder, single-file-by-internal-name, and target-compatible font-size alias modes)
- BGMOVIE.PAK video extraction to WebM
- MUSIC/VOICE/SYSVOICE PAK audio extraction to native Ogg, with optional MP3 copies and Ogg/MP3 conversion
- Font Extract / Edit (append, insert, redraw modes, Arabic metrics preset, manual X/Y/advance offsets, manual connector bleed)
- Vietnamese Font Patch for AIR / Planetarian SG (slot/family selectors, TTF/OTF selection, Y-offset test folders, optional Latin redraw test mode)
- **Windows / Linux:** Luca Menu DLL hook generator for AIR, Kanon, Harmonia HD, LOOPERS, Little Busters! English Edition, and LUNARiA Steam, with UTF-8/UTF-16LE budget checks and automatic proxy and architecture selection
- **LBEE Russian preset:** the GUI can preload the validated Russian menu text and build the bundled 1,034-patch `russian_preset.py` WinMM hook without manual entry
- **LBEE custom PATCHES import:** the Luca DLL page can load a Python `.py` file that defines `PATCHES`, copy it as `custom_patches.py`, and generate the x86 `winmm.dll` directly from that table
- **LBEE RTWorkQ dictionary editor (Windows / Linux):** export and replace the UTF-8 JSON dictionary in a user-supplied community `RTWorkQ.dll` hook. [Workflow](proxy%20dll/LBEE/README.md#community-rtworkq-hook)
- **Bilingual GUI:** the title bar provides a persistent **Français / English** interface selector, including the Luca/LBEE workflow, help text, dialogs, and console controls
- Image Export / Import (single file + batch folder mode)
- Real-time console output with automatic expansion while a task is running
- **Stop button** to cancel any running operation
- No CMD popup window during batch operations
- Auto-detection of `lucksystem.exe`

> Place `LuckSystemGUI.exe` in the same folder as `lucksystem.exe`. On Windows,
> keep the complete `proxy dll` resource folder beside both executables to use
> `DLL HOOK -> Luca Menu DLL`.

### Linux

Une version Linux est disponible en binaires séparés (GUI + CLI). Voir les releases pour le téléchargement.

A Linux version is available as separate binaries (GUI + CLI). See the releases for download.

La version Linux inclut l’éditeur RTWorkQ et le générateur de DLL Windows
pour Wine et Proton. Conservez le dossier `proxy dll` à côté des exécutables.
Voir le [guide Linux](SourcesGUI-wails/GUI-Linux-README.md). Utilisez
`bash tools/build-linux.sh` pour reconstruire les binaires depuis le dépôt.

Linux can edit LBEE RTWorkQ dictionaries directly. Install Python 3.10+
and MinGW-w64 for Windows menu DLLs. Run `./lucksystem-dll --help` for
the headless workflow. See GUI-Linux-README.md for the GUI requirements.

---

## Patches

### Version 3.35b — *(latest)*

54. **Luca Menu DLL on Windows and Linux** — Switching games or slots refreshes the text table, counters, executable hint and proxy file names. Filtering and editing update the selection count. The translation table uses the full panel width. RTWorkQ export buttons wrap on smaller windows.
55. **Prebuilt Linux x86_64 release** — The Wails GUI, engine and `lucksystem-dll` are ready to run after extraction. The GUI uses GTK 3 and WebKitGTK 4.1. Install Python 3.10+ and MinGW-w64 to generate Windows menu DLLs for Wine or Proton.

Sous Windows et Linux, le tableau et les compteurs suivent désormais le jeu et le slot sélectionnés. Les boutons RTWorkQ restent lisibles à la taille de fenêtre par défaut. Sous Linux, l’interface est précompilée. Voir le [guide Linux](SourcesGUI-wails/GUI-Linux-README.md).

### Version 3.35

52. **LBEE battle tables** — The LB_EN script export now includes
    `SEEN8500.txt` (142 items) and `SEEN8501.txt` (746 titles). Each line
    contains the row number, Japanese text and English text separated by tabs.
    Edit the two quoted fields independently. Keep the numbers and tabs.
    Importing a legacy project without these files preserves the source tables.
53. **French LBEE preset for both language settings** — Choose the custom
    PATCHES file `proxy dll/LBEE/FR/french_dual.py` in Luca Menu DLL for the
    Windows Steam build 2932384. See [the LBEE instructions](proxy%20dll/LBEE/README.md).

En mode **LB_EN**, décompilez puis recompilez les scripts comme d'habitude.
Pour traduire les combats dans les deux langues, modifiez les deux textes
entre guillemets de chaque ligne des tables 8500 et 8501. Les attributs
d'objets sont conservés dans le PAK. Le tutoriel graphique du baseball et
les onglets de configuration restent dans PT.PAK et PARTS.PAK.

### Version 3.34

50. **LUNARiA Steam menu proxy** — `DLL HOOK → Luca Menu DLL` generates a 64-bit
    `winmm.dll` with 102 French menu strings for Steam build `25983470`. Select
    the **English** slot and **FR**. [Build and installation](proxy%20dll/README.md#lunaria-steam)
51. **Proxy kit layout** — shared C sources moved to `proxy dll/src/` and French
    tables to each game's `FR/` folder. The Little Busters profile is listed as **LB/LBEE**.

### Version 3.33

49. **LBEE RTWorkQ dictionary editor** in **Tools → LBEE RTWorkQ.dll** exports
    the existing translations or a source-text template as UTF-8 JSON. Import
    the edited JSON to create a new DLL from the fixed community hook.
    Thanks to [dolamroth](https://github.com/dolamroth) for sharing the hook
    and documenting the dictionary format in [issue #4](https://github.com/yoremi-trad-fr/LuckSystem-2.3.2-Yoremi-Update/issues/4).

### Version 3.32

47. **LBEE script round trips** preserve compound combat text and relocate jump tables when translated strings change length.

48. **LBEE WinMM proxy** forwards the audio imports required by Steam and checks the original text before replacing it.

The scripts supplied with the French mini-game translation pack can be recompiled against French `SCRIPT.PAK` using the `LB_EN` preset. The separate baseball test uses the Windows x86 custom `PATCHES` workflow.

### Version 3.31

45. **Modern LuckSystem GUI redesign** — `SourcesGUI-wails/frontend/src/App.svelte`, `SourcesGUI-wails/frontend/src/style.css`, `SourcesGUI-wails/frontend/src/Icon.svelte`
    - Replaces the long legacy sidebar with six clear categories and contextual operation tabs.
    - Adds a modern application header, responsive two-column workflow panels, updated controls, clearer status states, and a compact collapsible activity log.
    - Keeps every existing Go/Wails operation, validation rule, stop action, console shortcut, and persistent Français / English selector unchanged.

46. **Modern Windows application icon and v3.31 release identity** — `SourcesGUI-wails/build/appicon.png`, `SourcesGUI-wails/build/windows/icon.ico`
    - Replaces the former `LS` icon with a blue four-spark mark matching the redesigned GUI.
    - Provides transparent PNG artwork and a multi-resolution Windows ICO covering 16 to 256 pixels.
    - Updates CLI, GUI, package, documentation, and generated patch labels to `v3.31`; `lucksystem --version` reports `2.3.2-yoremi.3.31`.

### Version 3.30

43. **LBEE custom PATCHES import** — `SourcesGUI-wails/luca_menu_dll.go`, `SourcesGUI-wails/frontend/src/App.svelte`
    - Adds an optional `.py` file picker for external tables that define `PATCHES`.
    - Validates and copies the selected table as `custom_patches.py`, then uses it as the actual input for the x86 `winmm.dll` build.
    - Keeps the output folder as a destination only; placing a file there no longer needs to be confused with selecting an input table.

44. **Français / English GUI selector** — `SourcesGUI-wails/frontend/src/App.svelte`, `SourcesGUI-wails/frontend/src/style.css`
    - Adds a persistent interface-language selector to the Windows GUI title bar.
    - Provides English text for the remaining French-only Luca, PAK, font, dialogue, console, help, and file-dialog content.

### Version 3.29

41. **Little Busters English Edition x86 WinMM proxy** — `proxy dll/LBEE/`, `proxy dll/src/version.c`, `proxy dll/src/winmm.def`
    - Adds a 32-bit `winmm.dll` proxy because `LITBUS_WIN32.exe` does not import `version.dll`.
    - Supports mixed UTF-8 and UTF-16LE replacement tables, two-byte wide-string terminators, and PE section-aware RVA conversion.
    - Forwards `timeBeginPeriod`, `timeEndPeriod`, `timeGetDevCaps`, and `timeGetTime`; `timeGetDevCaps` is required by dynamically loaded NVIDIA graphics drivers.

42. **LBEE support in the Windows Luca DLL GUI** — `SourcesGUI-wails/luca_menu_dll.go`, `SourcesGUI-wails/frontend/src/App.svelte`
    - Adds Little Busters! English Edition to the game profiles with 41 catalogued English menu strings.
    - Tracks each entry's encoding and byte budget, selects the x86 compiler environment, and generates `winmm.dll` automatically.
    - Keeps the existing x64 `version.dll` workflow unchanged for AIR, Kanon, Harmonia HD, and LOOPERS.

### Version 3.28

39. **Target-compatible PAK Font size alias** — `font/alias.go`, `cmd/pakFontAlias.go`, `SourcesGUI-wails/app.go`, `SourcesGUI-wails/frontend/src/App.svelte`
    - Adds `pak font-alias` and an optional GUI mode that adapts one internal font-size entry to another instead of copying incompatible bytes directly.
    - Validated for Kanon Arabic `info30 -> info32` and `明朝30 -> 明朝32`: source glyph mappings and pixels are retained, while `info32` keeps its size-32 fields and the CZ2 atlas keeps the target cell layout, width, and PAK entry length required by startup preloading.
    - Existing list, folder, and single-file Font Replace modes are unchanged.

40. **CZ2 font round-trip and startup preload fix** — `czimage/cz2.go`, `czimage/cz2_test.go`
    - Reverses the exported CZ2 color/alpha palette back to its stored index during PNG import, preventing the palette from being applied twice.
    - Preserves the original binary entry length when recompressed CZ2 data is shorter, fixing Kanon's `Failed to initialize font texture` error during grouped startup preload.
    - The historical `image export -> PNG edit -> image import -> PAK replace` workflow was retested with a modified full-size Kanon CZ2 font: dimensions, entry length, and block layout remain loadable, and the game starts with Mincho already selected.

### Version 3.27

37. **Windows GUI Luca Menu DLL generator** — `SourcesGUI-wails/luca_menu_dll.go`, `SourcesGUI-wails/frontend/src/App.svelte`, `proxy dll/`
    - Adds `DLL HOOK -> Luca Menu DLL` for runtime translation of hardcoded Luck/Luca Engine menus without modifying the game EXE.
    - Supports AIR, Kanon, Harmonia Full HD Edition, and LOOPERS with separate English, Japanese, and Simplified Chinese source slots.
    - Replaces the former ambiguous filling buttons with one target-language list: FR, FR (safe), ENG, ENG (safe), Arabic, Japanese, and Chinese.
    - The 86-entry shared catalog provides 84 safe French presets and preserves the tested Arabic-B/ASCII fallback behavior.
    - Generates review files and a ready-to-install `version.dll`; detects MinGW GCC or Visual Studio Build Tools automatically.
    - Uses the `proxy dll` resource folder beside the Windows executables. Linux support was added for v3.35b.
    - Fixes `lucksystem --version`, which now reports `2.3.2-yoremi.3.27` instead of being rejected by the legacy log flag parser.

38. **Reusable Japanese/Chinese slot inventories** — `proxy dll/menu_catalog.json`, `proxy dll/tools/build_slot_profiles.py`
    - Adds catalog-backed JP/CN inventories for the four supported games.
    - The regeneration helper scans installed EXEs and rebuilds slot profiles for updated game versions.
    - AIR Japanese-slot French generation was validated end to end, including source checks, byte budgets, and MSVC compilation of `version.dll`.
    - GUI and CLI version labels updated to `v3.27`.

### Version 3.26

36. **CZ3/CZ4 extended header preservation for LBEE image repack** — `czimage/cz3.go`, `czimage/cz4.go`, `czimage/util.go`, `czimage/cz3_test.go`
    - Preserves extra bytes between the fixed CZ3/CZ4 header and `HeaderLength` when importing PNGs back into CZ images.
    - Fixes Little Busters English Edition `OTHCG.PAK` assets such as `ET_YK00_MOJI**_EN` and `NYEF_SS**_EN`, whose original CZ3 files store 8 extra header bytes before the LZW block table.
    - Repacked CZ3 files now keep the block table at `HeaderLength` instead of accidentally shifting it to the end of the fixed 28-byte header.
    - GUI batch image import now matches PNG names like `ET_YK00_MOJI01_EN.cz3.png` to extensionless PAK entries like `ET_YK00_MOJI01_EN`.
    - Prevents game/PakExplorer crashes caused by malformed CZ3 output after image import.
    - GUI and CLI version labels updated to `v3.26`.

### Version 3.25

33. **MUSIC / VOICE PAK audio extraction** — `audio/audio.go`, `cmd/audio*.go`, `SourcesGUI-wails/app.go`, `SourcesGUI-wails/frontend/src/App.svelte`
    - Added `lucksystem audio music-extract` and `lucksystem audio voice-extract`.
    - Added GUI entries under `PAK (Audio)`: `Music Extract` and `Voice Extract`.
    - Extracted audio is written as native Ogg Vorbis under an `ogg` subfolder.
    - A `<PAK>_audio_list.txt` file is generated with `id:path` rows so edited native files can be fed back through the normal PAK Replace list workflow.

34. **Native Ogg / MP3 conversion** — `audio/audio.go`, `cmd/audioConvert.go`, `SourcesGUI-wails/frontend/src/App.svelte`
    - Added optional MP3 generation during MUSIC/VOICE extraction when FFmpeg is available.
    - Added `lucksystem audio convert --to mp3|native` for folder conversion.
    - Added GUI entry `Ogg / MP3 Convert` for native Ogg -> MP3 and MP3 -> native Ogg preparation.
    - FFmpeg conversion is launched without a Windows CMD popup from the GUI.
    - GUI and CLI version labels updated to `v3.25`.

### Version 3.24

31. **Arabic font metrics controls for Font Edit** — `font/info.go`, `font/font.go`, `cmd/fontEdit.go`, `SourcesGUI-wails/app.go`, `SourcesGUI-wails/frontend/src/App.svelte`
    - Added an Arabic metrics preset for `font edit` and the GUI Font Edit page.
    - The preset shifts Arabic presentation-form glyphs toward the Latin baseline while preserving per-glyph vertical metrics and tightens glyph advance by 1 px.
    - Added manual signed metric controls for edited glyphs: set Y, Y offset, X offset, and advance/usize_w offset.
    - Added manual Arabic connector bleed to reduce small connector gaps by extending only high-alpha connector-side pixels inside the original glyph crop; it keeps `draw_w` unchanged and avoids isolated dots/diacritics.
    - Final Kanon issue #1 visual testing selected `Arabic preset` ON, `Connector bleed` 1, and `Advance offset` 0 as the cleanest current compromise. Stronger bleed or extra negative advance offsets made the text visibly dirtier.
    - Fixed internal string preview rendering so signed `draw_x` / `draw_y` values are interpreted correctly.
    - GUI and CLI version labels updated to `v3.24`.

32. **PAK Font Replace single-file mode** — `SourcesGUI-wails/app.go`, `SourcesGUI-wails/frontend/src/App.svelte`, `SourcesGUI-wails/frontend/wailsjs/go/main/App.js`, `SourcesGUI-wails/frontend/wailsjs/go/main/App.d.ts`
    - Added a GUI input mode for replacing one file inside a font PAK by exact internal name.
    - The Font Replace workflow now supports list file, folder, or single-file-by-name mode, with validation that exactly one mode is selected.
    - Single-file mode passes `--name internalName` to `lucksystem pak replace`, useful for targeted entries such as `info30` or `明朝30`.

### Version 3.23

30. **CZ3 PNG canvas guard for safer image import** — `czimage/cz3.go`, `cmd/imageImport.go`
    - `image import` now rejects CZ3 PNGs whose canvas size does not match the source CZ dimensions instead of silently creating an empty 32-byte CZ3.
    - Incomplete output files are removed when import/write fails, and the CLI reports a clear mismatch such as `PNG is 848x136, expected 856x136`.
    - This protects Luck Engine image PAK workflows where transparent padding around normal/blurred text variants can be accidentally cropped by image editors.
    - GUI and CLI version labels updated to `v3.23`.

### Version 3.22

29. **Siglus -> Luca script bridge** — `siglusluca/bridge.go`, `cmd/scriptSiglusLuca.go`, `SourcesGUI-wails/app.go`, `SourcesGUI-wails/frontend/src/App.svelte`
    - Added `lucksystem script siglus-luca` to keep Luca scripts as the master structure while importing matching translated text from Siglus `.ss.txt` exports.
    - Added a dedicated GUI entry under `SCRIPT -> Siglus -> Luca`.
    - Matching lines replace the selected Luca quoted string column, defaulting to `Lang 2`.
    - Substantial Luca-only candidate lines are exported to `hd_candidates.tsv` for manual translation.
    - Merged/split/reworded cases, where one Siglus line covers several Luca lines or a Luca line has a nearby Siglus counterpart, are left untouched and exported to `review.tsv` instead of being injected into the wrong slot.
    - The generated Luca `.txt` folder can then be repacked with the normal `script import` workflow.
    - GUI and CLI version labels updated to `v3.22`.

### Version 3.21

28. **BGMOVIE.PAK / MVT video extraction + safer mixed media export** — `movie/mvt.go`, `cmd/movie.go`, `cmd/movieExport.go`, `cmd/imageExport.go`, `SourcesGUI-wails/app.go`, `SourcesGUI-wails/frontend/src/App.svelte`
    - Added `lucksystem movie export -i input.mvt -o output.webm` for Luca Engine `MVT` movie files.
    - `BGMOVIE.PAK` entries are raw `MVT` wrappers containing VP9/WebM payloads; the exporter strips the wrapper and writes playable `.webm` files.
    - Added a dedicated GUI tab: `PAK (Video) -> BGMOVIE Extract`. It extracts the PAK, keeps the raw `MVT` files, and writes final videos into a `webm` subfolder.
    - Image batch export now recognizes mixed CZ/MVT folders: CZ files become PNG, MVT files become WebM, and unrelated files are skipped.
    - `image export` now fails cleanly on non-CZ files instead of panicking after creating empty PNG outputs.
    - GUI and CLI version labels updated to `v3.21`.

### Version 3.20

27. **Script plugin auto-selection + Dialogue GUI LOG_BEGIN hardening + Linux GUI build fix + AIR empty string fix** — `cmd/scriptDecompile.go`, `cmd/scriptImport.go`, `SourcesGUI-wails/app.go`, `SourcesGUI-wails/frontend/package.json`, `game/operator/util.go`, `script/script.go`
    - CLI: when an OPCODE file is selected but `-p` is omitted, LuckSystem now auto-selects the sibling Python plugin from the standard `data/GAME.txt` / `data/GAME.py` or `data/GAME/OPCODE.txt` / `data/GAME.py` layout.
    - This prevents user-side repack mistakes where CartagraHD `LOG_BEGIN` lines were present in the edited `.txt` files but could be ignored during binary import because the game plugin was not loaded.
    - GUI dialogue extract/import now recognizes `LOG_BEGIN` behind `labelN:` and `globalN:` prefixes and avoids treating non-dialogue opcodes such as `MESSAGE_CLEAR` / `MESSAGE_WAIT` as translatable `MESSAGE` lines.
    - The reported CartagraHD Discord case was verified as a workflow/configuration issue rather than a confirmed engine import bug: repack + redecompile preserves `LOG_BEGIN ("The roar of water fills my ears.")` when the CartagraHD plugin is loaded.
    - Linux GUI builds no longer depend on the executable bit of `node_modules/.bin/vite`; npm scripts now invoke Vite through `node ./node_modules/vite/bin/vite.js`.
    - AIR script decompile/import now handles empty UTF-8 length-prefixed strings encoded as `00 00 00`, fixing the `seen203` slice-bounds crash while preserving the terminator on repack.
    - GUI and CLI version labels updated to `v3.20`.

### Version 3.1.9

26. **CartagraHD ONGOTO fix + multi-goto support + zero-length string dump fix** — `data/base/cartagrahd.py`, `script/model.go`, `script/script.go`, `game/operator/util.go`
    - `cartagrahd.py`: added `ONGOTO` handler that reads N branch targets and emits them as `{goto label_NNNN}` references instead of falling through to `UNDEFINED()` with raw uint16 dumps.
    - `script/model.go`: extended `JumpParam` to hold a slice of targets per line, enabling a single script line to carry N `{goto ...}` tokens.
    - `script/script.go`: updated `Export()` and `Import()` to iterate over all targets on a line; `Import()` recalculates each branch offset independently so all N ONGOTO branches are correctly repointed after line-size changes.
    - `game/operator/util.go`: fixed zero-length string edge case — a zero-length entry no longer emits a spurious character before the closing delimiter.
    - Existing CartagraHD dumps containing raw ONGOTO integers must be re-extracted with the corrected plugin before reimport.

### Version 3.1.8

25. **Dedicated AIR / Planetarian SG Vietnamese font GUI patcher + Latin redraw test mode** — `SourcesGUI-wails/vietnamese_font.go`, `SourcesGUI-wails/frontend/src/App.svelte`, `SourcesGUI-wails/frontend/wailsjs/go/main/App.js`, `SourcesGUI-wails/frontend/wailsjs/go/main/App.d.ts`
    - Adds `VIET FONT -> AIR / SG Patch`, a beginner-safe GUI workflow for generating Vietnamese font PAKs from the original game `files` folder.
    - Embeds the corrected Vietnamese font patch logic directly in the GUI so users do not need separate `vietnamesefont.exe` / `vietfontpatch.exe` helpers.
    - Supports slot selection (`English`, `Chinese`, `All`), family selection (`GOTHIC1` quick test or all families), TTF/OTF selection, and Y-offset checkboxes from `Y-2` to `Y+3`.
    - Adds an experimental checkbox: `Redraw Latin alphabet from TTF`. This redraws existing `A-Z/a-z` cells and already-present Vietnamese glyphs from the selected TTF while still injecting only missing Vietnamese glyphs into the tail cells.
    - Generates a separate output folder for the experimental mode with `_LATIN` in the folder name, so safe and Latin-redraw tests cannot overwrite each other.
    - GUI and CLI version labels updated to `v3.1.8`.

### Version 3.1.7

24. **AIR Vietnamese font workflow fix** — `font/info.go`, `font/font.go`, `czimage/cz2.go`, `czimage/util.go`, `pak/pak.go`, `tools/fontdiag`, `tools/vietfontpatch`
    - Preserves AIR's legacy `CharNum=100 + CharNum2` font-info layout when writing edited font tables.
    - Keeps original CZ2 atlas dimensions during partial charset replacement and preserves original CZ2 raw block boundaries whenever possible.
    - Forces compact PAK rebuilds for rewritten font families and truncates rebuilt PAKs to the aligned real end, avoiding internal gaps and stale copied tails that caused AIR startup failures.
    - Adds diagnostic and Vietnamese font patch helper tools; `vietfontpatch` can patch only selected slots/families (`-slot en`, `-family GOTHIC1`) and adjust injected glyph vertical metrics (`-yoffset`, AIR English slot validated with `Y+2`).
    - Keeps already-present Vietnamese characters mapped to their original glyphs and injects only missing characters, preventing regressions on existing accented glyphs.
    - Minor Go vet cleanup in `game/runtime/global_goto.go`.
    - GUI source version labels updated to `v3.1.7` and stale duplicate frontend Go file removed; no GUI workflow regression expected because the GUI still calls the CLI as a subprocess.

### Version 3.1.6
Patch 1 : Bug fixed: `Cz2Image.decompress` panics with `index out of range` on round-trip and silently corrupts pixels on load

Patch 2 : silent 18-bit truncation in `compressLZW2`

### Version 3.1.5 — Patch 1

22. **Improved error reporting for script import + silent raw-byte log removal** — `script/script.go`, `game/VM/vm.go`, `game/operator/opcode.go`
    - `Import()`: error messages now include script name and line number; detects extra lines in translated files and reports: `[seen110] file has 1 extra line(s) beyond expected 3206 (check for stray newlines)`
    - `SetOperateParams()`: all unsafe `.(string)` casts replaced with safe type assertions; on mismatch, returns `[script] line N (OPCODE): type mismatch` instead of a cryptic Go panic
    - `VM.Run()`: `defer/recover` catches any panic during import and reformats it with script name, line number, and opcode
    - `opcode.go`: error from `SetOperateParams()` is now propagated (was silently discarded with `_ =`)
    - `CodeParamsToBytes()`: raw-byte dump moved from `V(4)` to `V(8)` — removes thousands of noisy log lines during normal import (fired on every translated line due to size changes)

### Version 3.1.4 — Patch 1

21. **Plugin import resolution and nil-module crash fix** — `game/operator/plugin.go`
    - `NewPlugin()`: resolve plugin file to absolute path; add plugin's directory to gpython `SysPaths` so `from base.xxx import *` resolves correctly; replace hardcoded `CurDir: "/"` with the plugin's directory; emit a readable `[ERROR]` log line on load failure
    - `Init()` and `UNDEFINED()`: nil-guard on `g.module` — replaces a Go panic (`nil pointer dereference`) with a clean error path when a plugin fails to load
    - Fixes `script decompile` / `script import` crash on Kanon, HARMONIA, LOOPERS, LUNARiA, PlanetarianSG, CartagraHD (every plugin using `base/` shared modules)
    - Upstream-ready (no fork-specific markers, no API change, no new dependency)

### Version 3.1.3 — Patch 3

20. **GUI: Game preset auto-scan from data/ folder** — `app.go`, `frontend/src/App.svelte`, `wailsjs/go/main/App.js`, `App.d.ts`
    - `ScanGameData()` scans `data/` next to lucksystem, discovers all OPCODE `.txt` files (recursive, excluding `base/`)
    - Dynamic "Game preset" dropdown replaces static LB_EN/SP selector — auto-fills Opcode, Plugin and Game fields
    - 9 presets detected: AIR, CartagraHD, HARMONIA, KANON, LB_EN, LOOPERS, LUNARiA, PlanetarianSG, SP

### Version 3.1.3 — Patch 2

19. **`--game`/`-g` flag for forced game type (CLI + GUI)** — `cmd/script.go`, `cmd/scriptDecompile.go`, `cmd/scriptImport.go`, `app.go`, `frontend/src/App.svelte`
    - CLI: new persistent flag `--game`/`-g` overrides auto-detection; `resolveGameName()` priority chain: flag > auto-detect > fallback
    - CLI: `detectGameName()` improved with 2 strategies: parent dir match + search anywhere in path
    - GUI: `gameName` parameter added to ScriptDecompile/ScriptCompile, passed as `-g` to lucksystem

### Version 3.1.3 — Patch 1

18. **Script decompile GameName auto-detection** — `cmd/scriptDecompile.go`, `cmd/scriptImport.go`
    - Added `detectGameName()`: extracts game name from OPCODE path (e.g. `data/LB_EN/OPCODE.txt` → `LB_EN`)
    - Ensures `LB_EN` operator is used instead of generic fallback → MESSAGE/SELECT/BATTLE decoded as text, not raw codepoints
    - Priority: plugin `.py` > auto-detect from `-O` path > `"Custom"` generic fallback

### Version 3.1.2 — Patch 1

17. **PAK Import/Export path separator fix (Windows)** — `pak/pak.go`
    - `path.Base()` → `filepath.Base()` in Import dir mode: fixed crash `strconv.Atoi` on full Windows paths
    - `path.Join()` → `filepath.Join()` in Export: fixed mixed `/`+`\` separators in list files causing CZ corruption on re-import
    - Fixed error variable leak (`err` scope) and file handle leak on skipped files

### Version 3.1.1 — Patch 1

16. **Undefined opcode warning verbosity reduction** — `game/operator/undefined_operate.go`, `cmd/scriptDecompile.go`, `cmd/scriptImport.go`
    - Replaced per-opcode `glog.V(5).Infoln()` (1,461 lines for LB_EN) with silent `opcodeTracker` accumulator
    - Single sorted summary block printed after `RunScript()` completes
    - Eliminates false "infinite loop" appearance on slow machines and in GUI

### Version 3.1 — Patch 1

15. **Little Busters EN script decompile fix** — `game/VM/vm.go`, `game/game.go`, `game/operator/generic.go` (new), `cmd/scriptDecompile.go`, `cmd/scriptImport.go`
    - `NewVM()`: nil pointer crash when no game-specific operator matched (e.g., `GameName: "Custom"`) — added nil guard + generic fallback operator
    - `game.go:load()`: SEEN8500/SEEN8501 (battle data tables with `firstLen=0`) caused underflow panic in `restruct.Unpack` — added `isValidScript()` pre-check + `safeLoadScript()` panic recovery
    - `scriptDecompile.go` / `scriptImport.go`: auto-detection of `GameName` from OPCODE path (e.g., `data\LB_EN\OPCODE.txt` → `LB_EN`)
    - Generic operator handles common opcodes (IFN, IFY, GOTO, JUMP, FARCALL, GOSUB, EQU, ADD, RANDOM); unknown opcodes → `UNDEFINED` dump

### Version 3 — Patch 3

13. **CZ2 font import resize fix** — `czimage/cz2.go`, `font/font.go`
    - `Import()`: update `CzHeader` dimensions instead of silent `nil` return when image is resized (append/insert modes)
    - Added `SetDimensions()` method on `Cz2Image`
    - `Write()`: sync header before `Import()` call
14. **GUI improvements** — hidden CMD window, Stop button, free-text output fields for font edit, PAK Font Replace list mode

### Version 3 — Patch 2

- **Graphical Interface** — Wails + Svelte GUI (separate repository)

### Version 3 — Patch 1

8. **CZ1 32-bit Import/Export rewrite** — `czimage/cz1.go`
9. **CZ1 8-bit palette support** (Colorbits > 32 normalization) — `czimage/cz1.go`
10. **Non-CZ files graceful handling** — `czimage/cz.go`
11. **CZ0 logging visibility** — `czimage/cz0.go`

### Merged upstream (PR #35)

12. **CZ2 font decompressor crash fix** — `czimage/lzw.go` (boundary check in `decompressLZW2`)

### Version 2 (7 patches)

1. **Variable-length script import** — `script/script.go`
2. **CZ3 pipeline fixes** (magic byte, NRGBA, buffer aliasing) — `czimage/cz3.go`, `imagefix.go`
3. **LZW decompressor memory corruption** — `czimage/lzw.go`
4. **RawSize carry-over + UTF-8 length** — `czimage/util.go`
5. **CZ4 format support** (new) — `czimage/cz4.go`
6. **PAK block alignment padding** — `pak/pak.go`
7. **AIR.py module resolution** — `data/AIR.py`

---

## Features / Fonctionnalités

| Feature | Format | Status |
|---------|--------|--------|
| Script decompile/compile | SCRIPT.PAK | ✅ |
| CZ0 image export | CZ0 | ✅ |
| CZ1 image export/import (32-bit + 8-bit palette) | CZ1 | ✅ |
| CZ3 image export/import | CZ3 | ✅ |
| CZ4 image export/import | CZ4 | ✅ |
| Font extract/edit (append, insert, redraw) | FONT.PAK (CZ2) | ✅ |
| BGMOVIE video extract | BGMOVIE.PAK / MVT / WebM | ✅ |
| PAK extract/replace | *.PAK | ✅ |
| Graphical interface (GUI) | — | ✅ |

---

## Documentation

| Document | Description |
|----------|-------------|
| [Fork-CHANGELOG.md](Fork-CHANGELOG.md) | Full changelog — all versions (EN + FR) |
| [Fork-TECHNICAL.md](Fork-TECHNICAL.md) | Technical analysis — all patches |
| [AIR_VIETNAMESE_FONT_GUI_GUIDE.md](AIR_VIETNAMESE_FONT_GUI_GUIDE.md) | Practical GUI procedure for AIR Vietnamese font tests |
| [AIR_VIETNAMESE_FONT_WINDOWS_TECHNICAL_GUIDE.md](AIR_VIETNAMESE_FONT_WINDOWS_TECHNICAL_GUIDE.md) | Windows technical procedure for TTF/Y-offset tests and tool builds |
| [VIETNAMESE_FONT_PATCH_GUI_BEGINNER_GUIDE.md](VIETNAMESE_FONT_PATCH_GUI_BEGINNER_GUIDE.md) | Beginner guide for the dedicated Vietnamese font GUI patcher |
| `LuckSystem --help` | CLI command reference |

---

## Usage

```bash
# Decompile scripts
lucksystem script decompile -s SCRIPT.PAK -c UTF-8 -O data/AIR.txt -p data/AIR.py -o Export

# Import translated scripts
lucksystem script import -s SCRIPT.PAK -c UTF-8 -O data/AIR.txt -p data/AIR.py -i Export -o SCRIPT_FR.PAK

# Export CZ image to PNG
lucksystem image export -i image.cz3 -o image.png

# Export Luca Engine MVT movie to WebM
lucksystem movie export -i ef_gate -o ef_gate.webm

# Extract FONT.PAK
lucksystem pak extract -i FONT.PAK -o list.txt --all ./fonts/

# Edit font with TTF (append French accents)
lucksystem font edit -s 明朝32 -S info32 -f Arial.ttf -o 明朝32_out -O info32_out -c accents_fr.txt -a
```

---

## Tested games / Jeux testés

- **AIR** (Steam) — French translation complete (scripts + CG + UI); Vietnamese font injection validated on English slot with `FONT_GOTHIC1` / `Y+2`; optional Latin-redraw test mode available in the dedicated GUI patcher
- **Summer Pockets** — RawSize fix confirmed
- **Kanon** (Steam) — CZ2 font fix confirmed; script decompile confirmed (plugin import fix v3.1.4)
- **Little Busters English** — CZ4 confirmed, script decompile confirmed (161 scripts, 102k+ MESSAGE lines, text properly decoded)

---

## Credits

- **[wetor](https://github.com/wetor)** — LuckSystem original
- **masagrator** — RawSize bug identification (CZ3 layers)
- **[G2-Games](https://github.com/G2-Games)** — CZ4 reference ([lbee-utils](https://github.com/G2-Games/lbee-utils))
- **Yoremi** — patches 1-28, AIR French translation, GUI
--------------------
# Important
This project only accepts **bug issues** and **pull requests**, and does not provide assistance in use  
此项目仅接受现有功能的BUG反馈和Pull requests，不提供使用上的帮助

# Luck System

LucaSystem 引擎解析工具

## 使用方法：运行 `LuckSystem --help`
## 插件：参考 `data/*.py` 与 `data/base/*.py`

## LucaSystem解析完成进度

### Luca Pak 封包文件

- 导出完成
- 导入完成
    - 仅支持替换文件数据

### Luca CZImage 图片文件

#### CZ0

- 导出完成 32位
- 导入完成 32位

#### CZ1

- 导出完成 8位
- 导入完成 8位

#### CZ2

- 导出完成 8位
- 导入完成 8位

#### CZ3

- 导出完成 32位 24位
- 导入完成 32位 24位

#### CZ4

- LucaSystemTools中完成

#### CZ5

- 未遇到

### Luca Script 脚本文件

- 导出完成
- 导入完成
- ~~简单的模拟执行~~
- 支持插件扩展（gpython）
  - 非标准的Python，语法类似Python3.4，缺少大量的内置库和一些特性，基本使用没有问题
  - 插件示例：`data/*.py` 与 `data/base/*.py`

#### 笔记

根据时间，可以LucaSystem的脚本类型分为三个版本，目前仅研究V3版本，即最新版本。LucaSystemTools支持V2版本的脚本解析

| 类型  |  长度 | 名称 | 说明                                 | 
|-----|-------|-----|------------------------------------|
| uint16 |  2  | len | 代码长度                               |
| uint8 |  1  | opcode | 指令索引                               |
| uint8 |  1  | flag | 一个标志，值0~3                          |
| []uint16 |  2 * n  | data0 | 未知参数，其中n=flag(flag<3),n=2(flag==3) |
| params |  len -4 -2*n  | params | 参数                                 |
| uint8 |  k  | align | 补齐位，其中k=len%2                      |

### Luca Font 字体文件

- 解析完成
- 能够简单使用，生成指定文本的图像
- 导出完成
- 导入、制作完成

#### info文件

- 导出完成
- 导入完成

### Luca OggPak 音频封包

- 导出完成

## 目前支持的游戏
1. 《LOOPERS》 Steam
2. LB_EN:《Little Busters! English Edition》 Steam
3. SP:《Summer Pockets》 Nintendo Switch
4. CartagraHD
5. KANON
6. HARMONIA

## 目前支持的指令

- MESSAGE (LB_EN、SP、LOOPERS)
- SELECT (LB_EN、SP)
- IMAGELOAD (LB_EN、SP)

- BATTLE (LB_EN)
- EQU
- EQUN
- EQUV
- ADD
- RANDOM
- IFN
- IFY
- GOTO
- JUMP
- FARCALL
- GOSUB


## 更新日志

### 2.3.2
- 支持 LUNARiA Steam version [@thedanill](https://github.com/thedanill)
- 支持 AIR Steam version [@thedanill](https://github.com/thedanill)
- 支持 Planetarian SG Steam version [@thedanill](https://github.com/thedanill)

### 2.3.1
- 支持 Harmonia FULL HD Steam version [@Mishalac](https://github.com/MishaIac)

### 2.3.0
- 支持 Kanon [@Mishalac](https://github.com/MishaIac)

### 2.2.3
- 支持`-blacklist`命令，添加额外的脚本名黑名单

### 2.2.1 (2023.12.4)
- 支持[CartagraHD](https://vndb.org/r78712)脚本导入导出（未测试）

### 2.2.0 (2023.12.3)
- 支持CZ2的导入（未实际测试）

### 2.1.0 (2023.11.28)
- 支持CZ2的导出

### 2023.10.7
- 支持LOOPERS导入和导出(已测试)
- 支持Plugin扩展以支持任意游戏
- 内置SummerPockets(未测试)和LOOPERS默认Plugin插件和OPCODE
- 移除模拟器相关代码


### 6.26
- 完全重构cmd使用方式
  - 暂不支持script脚本的cmd调用
- 支持24位cz3图像，修复缺少Colorblock值导致的错误
- font插入新字符改为追加替换模式，总字符数增加或保持不变

### 3.15
- 修复cz图像导出时alpha通道异常的问题

### 3.11
- 修复script导入导出交互bug
- 测试部分交互
- 新增Usage文档

### 3.03
- 完整的控制台交互接口（未测试）
- 帮助文档

### 2.17
- 统一cz、info、font、pak、script的接口
- 完善测试用例

### 2.10 
- 统一接口规范

### 2.9
- 修复script导入导出中换行、空行的问题
- Merge AEBus pr
  - 1. Fixed situation when LuckSystem would stop parsing scripts after finding END opcode
  - 2. Added handling of TASK, SAYAVOICETEXT, VARSTR_SET opcodes, and fixed handling of BATTLE opcode.
  - 3. Added opcode names for LB_EN, changed first three opcodes to EQU, EQUN, EQUV as specified in LITBUS_WIN32.exe, added handling of these opcodes in LB_EN.go

### 1.25
- 完成pak导入导出交互

### 1.22
- 完成CZ1导入
- 完成CZ0导出导入
- 支持LB_EN BATTLE指令
- 修正PAK文件ID，与脚本中的ID对应
- 更换日志库为glog
- 引入tui库tview

### 1.21
- 完成LZW压缩
- 完成图像拆分算法
- 支持CZ3格式替换图像

### 2022.1.19

- 支持替换pak文件内容并打包
    - 不支持修改文件名和增加文件
- 不再以LucaSystem引擎模拟器为目标，现以替代LucaSystemTools项目为目标

### 8.13

- 项目更名为LuckSystem
    - 目标为实现LucaSystem引擎的模拟器

### 8.12

- 支持字库的加载
    - 字库info文件的解析与应用
    - 字库CZ1图像的解析
- 现已支持根据文字内容，按指定字体生成文字图像

### 8.11

- 支持动态加载pak中的文件
    - 加载pak仅加载pak文件头，内部文件需要时读取
- 支持音频文件的oggpak的解包
- 开始编写CZ图像解析
    - 完成通用lzw解压
    - 支持CZ3图像的加载

### 8.7

- 完美支持脚本导出为文本、导入为脚本
- 开始设计与编写模拟器主体

### 8.3

- 支持pak文件的加载

### 8.1

- 完成大部分导出模式功能
    - 解析文本
    - 合并导出参数和原脚本参数
    - 将文本中的数据合并到原脚本，并转为字节数据

### 7.28

- 完善导出模式，支持更多指令

### 7.27 累积

- 为虚拟机增加导入模式和导出模式
    - 导出模式：不执行引擎层代码，将脚本转为字符串并导出
    - 导入模式：开始设计与编写

### 7.13

- 增加engine结构，即引擎层，与虚拟机做区分
    - 虚拟机：执行脚本内容，保存、计算变量等逻辑相关操作
    - 引擎：执行模拟器的显示、交互等

### 7.12

- 支持表达式计算
    - 表达式的读取以及中缀表达式转后缀表达式
    - 后缀表达式的计算
- 引擎中使用内置数据类型，不在使用包装数据类型

### 7.11

- 重构代码结构，使用vm来处理脚本执行相关
- 增加context，在执行中传递变量表等数据
- 增加变量表，储存运行时变量
- 优化参数的读取
- 统一接口代码，虚拟机与引擎前端交互接口

### 6.30

- 支持多游戏
- 设计参数、函数等结构

### 6.28

- 框架设计与编写
- 第三方包的选择与测试
- 支持LB_EN基本解析

### 计划

- 支持更多LucaSystem引擎的游戏脚本解析
- 完善引擎函数
- 引擎层交互的初步实现
