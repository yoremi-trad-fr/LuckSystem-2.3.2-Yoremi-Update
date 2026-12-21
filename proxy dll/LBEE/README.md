# Little Busters! English Edition — mixed string proxy

LBEE differs from the other supported Luck Engine games in three important
ways:

- `LITBUS_WIN32.exe` is a 32-bit x86 executable.
- It imports `winmm.dll`, not `version.dll`.
- Its hardcoded strings mix UTF-8 and UTF-16LE, and one supplied patch is in
  `.rsrc` rather than `.rdata`.

The shared proxy builds as a 32-bit `winmm.dll` for LBEE. It forwards
the timer, mixer, and waveform functions required by the game and Steam to the
real Windows DLL. Keep `winmm_steam_audio.inc` with `version.c` when building a
Windows x86 kit manually.

## GUI workflow (v3.30+)

Select **LB/LBEE** in `DLL HOOK -> Luca Menu DLL`, then
select the exact `LITBUS_WIN32.exe` used to build the inventory. The GUI handles
UTF-8 and UTF-16LE budgets separately, computes RVAs from the PE section table,
selects the x86 compiler toolchain, and outputs `winmm.dll` automatically.
Choose **Russe (LBEE)** under **Langue à injecter** to load the validated menu
translations and build the complete bundled community preset automatically.
The GUI runs `mixed_patches.py` against `russian_preset.py`, producing 1,034
effective patches; no Russian strings need to be entered manually.

To use another table, select a Python file in **Custom PATCHES file**. It must
define a `PATCHES` variable in one of the formats accepted by
`mixed_patches.py`. The GUI copies it to the output kit as
`custom_patches.py` and uses it instead of the bundled Russian preset. Merely
placing a custom file in the output folder does not select it. For the bundled
French table, choose `LBEE/FR/french_preset.py` as the custom PATCHES file.

## French dual-language preset (v3.35)

For Steam build 2932384, select `LBEE/FR/french_dual.py` as the custom file.
Both **FR (EN)** and **FR (JP)** target French. Prefer FR (EN) for the longer
labels. Some Japanese slots allow only abbreviations. Three single-character
fields (Rin, pillow, cat) retain the original glyph. The original
`FR/french_preset.py` remains available for English-slot projects.

The dual preset contains 1,968 entries including 22 unchanged spellings.
It generates 1,946 replacements. Use the matching v3.35 generator.
An optional literal `EXACT_OFFSETS = True` in a PATCHES file restricts
replacement to the listed locations and rejects overflow and overlaps.
The default duplicate search still applies to presets without this flag.

WinMM handles native text. Install the matching translated SCRIPT.PAK
separately. The two tutorial sheets PT_ANN and PT_ANN__EN are in PT.PAK.
CONFIG_TAB1 and CONFIG_TAB2 and their _EN variants are in PARTS.PAK.

## Generate the complete Russian preset

The repository includes `russian_preset.py` (the former external `patches2.py`
table under a descriptive name). To run it manually, put it and the matching
`LITBUS_WIN32.exe` in one directory, open a terminal there, then run:

```powershell
python "<LuckSystem repo>\proxy dll\LBEE\mixed_patches.py"
```

The generator detects UTF-8 versus UTF-16LE, computes each RVA from the PE
section table, preserves two-byte UTF-16 terminators, and writes `patches.h`
plus a reviewable `patches.csv`.

It also repairs the original first-match search: duplicate source text is
expanded to every standalone UTF-8/UTF-16LE occurrence in the executable's
string-data sections. This avoids patching substrings such as `Close` inside
`CloseThreadpool` while missing the visible menu label. It corrects 36
non-standalone first-match offsets and removes 10 no-op source=target rows;
The current community table produces 1,034 effective patches.

`CROP_OVERSIZE` is enabled for the supplied proof-of-concept translations.
Rows shortened automatically are marked `cropped=True` in the CSV and should
be rewritten manually before release.

## Build

With 32-bit MinGW-w64:

```bash
make -C "<LuckSystem repo>/proxy dll" PATCH_DIR="<patch directory>" PROXY=winmm ARCH=x86
```

With Visual Studio Build Tools, use an x86 developer environment:

```bat
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\Common7\Tools\VsDevCmd.bat" -arch=x86 -host_arch=x64
cl /nologo /O2 /W3 /LD /D_CRT_SECURE_NO_WARNINGS /DLUCKPROXY_WINMM /I "<patch directory>" /Fe:"<patch directory>\winmm.dll" "<LuckSystem repo>\proxy dll\src\version.c" /link /DEF:"<LuckSystem repo>\proxy dll\src\winmm.def" /SUBSYSTEM:WINDOWS /NOLOGO
```

Copy the generated `winmm.dll` next to `LITBUS_WIN32.exe`. For diagnostics,
launch the game with `LUCKPROXY_LOG=1`; `luckproxy.log` will appear beside the
executable.

When the selected executable is already unpacked, all patches are applied
synchronously during DLL attach. This ensures startup menu strings are changed
before LBEE copies them into its runtime UI structures. Packed builds retain
the SteamStub polling worker.

## Community RTWorkQ hook

The hook shared by [dolamroth](https://github.com/dolamroth) in
[issue #4](https://github.com/yoremi-trad-fr/LuckSystem-2.3.2-Yoremi-Update/issues/4)
looks up translations when the game calls selected functions. This removes the
original string-slot byte budget for those lookups. Some game buffers and
interface elements still have size limits. The fixed DLL also corrects the
`training2` crash when the baseball hits Komari or Kud during practice.

1. In the Windows GUI, open **Tools → LBEE RTWorkQ.dll** and select your copy
   of the fixed community DLL.
2. Use **Export dictionary** to keep its translations, or **Export a
   source-text template** to start from the source text. The issue #4 sample has
   1,046 entries in 11 groups, including four in `training2`.
3. Edit the values in the UTF-8 JSON. Preserve the group names, source keys,
   and any game control codes or format placeholders in the text.
4. Select the edited JSON and choose **Create a new RTWorkQ.dll**. Pick a
   folder that has no existing `RTWorkQ.dll`. Use the community hook's
   installation procedure for your game build.

The tool updates resource `RT_RCDATA / 101 / 1033` in the output copy using the
Windows resource APIs. It reads the DLL as data, so you can work with the
dictionary without starting the game. Obtain the DLL and its installation
instructions from the community patch author. Test it by itself first, since
both it and the WinMM hook cover some of the same strings.
