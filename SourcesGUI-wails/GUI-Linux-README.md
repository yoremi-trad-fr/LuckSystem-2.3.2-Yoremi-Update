# LuckSystem GUI (Linux) — Yoremi fork v3.35b

Graphical interface for [LuckSystem](https://github.com/wetor/LuckSystem), the Visual Art's/Key visual novel translation toolkit.

Interface graphique pour [LuckSystem](https://github.com/wetor/LuckSystem), l'outil de traduction de visual novels Visual Art's/Key.

## Démarrage rapide

Extraire l’archive dans un dossier accessible en écriture. Conserver les
dossiers `data` et `proxy dll` à côté des exécutables. Depuis le dossier Linux,
lancer les commandes suivantes.

```bash
./lucksystem --version
./lucksystem-dll profiles
./LuckSystemGUI
```

Les trois programmes sont précompilés pour Linux x86_64. Le premier lancement
ne compile et ne télécharge rien. Aucun besoin de Go, GCC natif ou npm pour
utiliser cette archive. Les deux outils en ligne de commande fonctionnent
sans bureau graphique.

### Dépendances d’exécution

L’interface utilise GTK 3 et WebKitGTK 4.1. Si ces bibliothèques manquent,
installer le paquet suivant et ses dépendances sur Debian 12 ou Ubuntu 24.04.

```bash
sudo apt install libwebkit2gtk-4.1-0
```

La création des DLL de menus nécessite Python 3.10+ et le compilateur
MinGW-w64 correspondant au jeu Windows. Pour couvrir LBEE (x86) et
LUNARiA (x64), installer les deux compilateurs.

```bash
sudo apt install python3 gcc-mingw-w64-i686 gcc-mingw-w64-x86-64
```

L’éditeur RTWorkQ fonctionne sans ces compilateurs. La DLL communautaire
et les fichiers des jeux sont à fournir séparément.

## Les deux outils DLL

- **Luca Menu DLL** prépare les textes avec Python 3.10+ et compile une DLL
  Windows avec MinGW-w64. LBEE cible WinMM x86 et LUNARiA cible WinMM x64.
  Pour générer seulement les sources, décocher la DLL ou ajouter `-sources`.
- **LBEE RTWorkQ.dll** lit et réécrit le dictionnaire JSON UTF-8 d’une DLL
  communautaire fournie par l’utilisateur. Cette opération se fait sous Linux
  sans charger la DLL et sans Wine. Merci à dolamroth pour la version corrigée.
- **LB_EN** exporte les objets et titres des combats dans les tables
  SEEN8500 et SEEN8501. Les anciens projets restent compatibles.

Les commandes ci-dessous utilisent de nouveaux dossiers de sortie. Remplacer
les chemins d’exemple. Pour la DLL RTWorkQ, commencer par exporter le
dictionnaire, modifier le JSON, puis lancer l’import.

```bash
./lucksystem-dll export /chemin/RTWorkQ.dll traduction.json
./lucksystem-dll import /chemin/RTWorkQ.dll traduction.json sortie-rt
./lucksystem-dll menu -game LBEE -exe /chemin/LITBUS_WIN32.exe -out sortie-lb
./lucksystem-dll menu -game LBEE -exe /chemin/LITBUS_WIN32.exe -out sortie-dual -patch "proxy dll/LBEE/FR/french_dual.py"
./lucksystem-dll menu -game LUNARiA -exe /chemin/LUNARiA.exe -out sortie-lunaria
```

Les profils visent les versions Steam Windows LBEE 2932384 et LUNARiA
25983470. Sauvegarder toute DLL locale de même nom avant une installation.
Pour un jeu Windows sous Proton, placer seulement la DLL choisie à côté
de l’exécutable du jeu après avoir fermé le jeu. Si nécessaire, sélectionner
l’option de lancement Steam correspondante en conservant les autres options.

| Fichier choisi | Option pour le jeu sous Proton |
| --- | --- |
| winmm.dll | `WINEDLLOVERRIDES="winmm=n,b" %command%` |
| version.dll | `WINEDLLOVERRIDES="version=n,b" %command%` |
| RTWorkQ.dll | `WINEDLLOVERRIDES="rtworkq=n,b" %command%` |

Tester une seule DLL à la fois. En cas de problème, remettre les options
de lancement précédentes et restaurer le fichier local sauvegardé.
Le fonctionnement en jeu dépend de la version de Wine ou de Proton.
Les DLL ciblent exclusivement les exécutables Windows.

## English quick start

Keep both resource directories next to the Linux executables. Run
`./lucksystem-dll --help` for the headless workflow. The community RTWorkQ
DLL is supplied by the user. For Luca menus use Python 3.10+ and install
the MinGW-w64 C compiler matching the Windows game, i686 for LBEE or
x86_64 for LUNARiA. See the table above for per-game Proton settings.

All three binaries are prebuilt for x86_64 Linux. The GUI uses GTK 3
and WebKitGTK 4.1. On Debian 12 or Ubuntu 24.04, install
`libwebkit2gtk-4.1-0` with its dependencies if needed. No first-run build
is required. The CLI programs run without a desktop environment.
Extract to a filesystem that allows execution.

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

### Font size alias and CZ2 round-trip

Open `PAK (Font) -> Font Replace` and select `Alias de taille compatible` to
reuse one internal font size through another target size. The operation keeps
the target cell geometry, texture width, and PAK entry length. Version 3.28
also preserves CZ2 entry length during normal PNG image import, preventing
startup font-texture errors after a shorter recompression.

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

## Build from source (Linux)

From a clean checkout on Linux x86_64, install Go 1.23+, Node.js with npm,
Git, tar, Python 3.10+, GCC, pkg-config, GTK 3 and WebKitGTK 4.1 development
files. On Debian, the native development packages are `build-essential`,
`pkg-config`, `libgtk-3-dev` and `libwebkit2gtk-4.1-dev`. Install both MinGW-w64
compilers for the full DLL tests. Run `bash tools/build-linux.sh` from the root.
The script tests the CLI and GUI, builds the checked-in Wails bindings and
the frontend, and produces an archive plus its SHA-256 checksum in `dist/`.
Set `LUCA_REQUIRE_MINGW=1` to require both Windows targets in tests.

## Credits

- **[wetor](https://github.com/wetor)** — [LuckSystem](https://github.com/wetor/LuckSystem) core CLI tool
- **Yoremi** — GUI development, [Yoremi fork](https://github.com/yoremi-trad-fr/LuckSystem-2.3.2-Yoremi-Update) patches

## License

MIT
