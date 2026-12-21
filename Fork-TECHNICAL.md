# V3.35 — Tables de combat de Little Busters! English Edition

Avec le profil LB_EN, le chargeur intercepte les deux tables après filtrage
des entrées exclues et avant la lecture des opcodes. Les autres profils
conservent leur chemin habituel. Le format testé est celui du build 2932384.

| Entrée | Lignes | Attributs avant chaque paire |
|---|---:|---|
| SEEN8500 | 142 | 3 octets conservés depuis la source |
| SEEN8501 | 746 | aucun |

Après l'en-tête de 10 octets, les deux chaînes de chaque ligne sont stockées
en UTF-16LE, terminées par un mot nul. La lecture repart du début de chaque
champ, y compris aux positions impaires de SEEN8500. Les huit derniers octets
sont conservés. Une structure inconnue, un champ tronqué ou de l'UTF-16
invalide provoquent une erreur.

Les fichiers TXT sont en UTF-8. Chaque ligne commence par son numéro à
partir de 1, suivi du texte JP puis du texte EN. Les séparateurs sont des
tabulations et les deux chaînes utilisent les guillemets doubles et les
échappements de Go. LF, CRLF et la marque UTF-8 initiale sont acceptés.
L'import refuse les lignes manquantes, décalées, mal échappées ou contenant
un caractère nul. L'absence d'un fichier entier conserve la table du PAK
d'entrée, pour les anciens projets à 161 fichiers.

Les tests ciblés s'exécutent avec `go test ./game -run LBEETable` et
`python "proxy dll/LBEE/test_mixed_patches.py"`. Le préréglage
`FR/french_dual.py` déclare `EXACT_OFFSETS = True`. Il vérifie la source,
refuse les chevauchements et les traductions trop longues, puis écarte les
entrées identiques. Ce réglage évite de reporter un nom complet sur un
emplacement homonyme plus court.

# V3.29 — Proxy WinMM x86 et chaînes mixtes UTF-8/UTF-16LE pour LBEE

La v3.29 étend le moteur de patch mémoire à Little Busters! English Edition.
`LITBUS_WIN32.exe` est un PE32 et n'importe pas `version.dll` : le hook est donc
construit sous le nom `winmm.dll` avec une chaîne d'outils x86. Les fonctions
WinMM utilisées par le jeu et le pilote graphique (`timeBeginPeriod`,
`timeEndPeriod`, `timeGetDevCaps`, `timeGetTime`) sont résolues dynamiquement
depuis la DLL système réelle.

Le générateur ne suppose plus que toutes les chaînes sont UTF-8. Chaque entrée
porte son encodage, son budget est calculé dans cet encodage et les chaînes
UTF-16LE conservent un terminateur de deux octets. Le mode RVA `pe` lit la table
des sections de l'exécutable et convertit chaque offset brut séparément, ce qui
évite l'hypothèse incorrecte d'un delta unique entre `.rdata` et `.rsrc`.

Le GUI Windows expose un profil LBEE de 41 chaînes de menu liées au catalogue,
affiche les budgets UTF-8/UTF-16LE et produit automatiquement `winmm.dll` en
x86. Les profils AIR, Kanon, Harmonia HD et LOOPERS restent sur le chemin
historique `version.dll` x64.

Pour la table externe, la recherche historique gardait uniquement la première
occurrence d'un texte et privilégiait UTF-16LE. Elle sélectionnait ainsi des
sous-chaînes techniques (`CloseThreadpool`, `Task::LanguageIndicator`,
`English Edition`) au lieu des libellés autonomes du menu. La v3.29 remplace ces
offsets par les occurrences autonomes trouvées dans les sections de chaînes.
Trente-six premiers résultats non autonomes sont corrigés et dix lignes sans
changement source=cible sont omises, pour 1 034 patches effectifs.

Si la sentinelle est déjà en clair lors de `DLL_PROCESS_ATTACH`, les patches
sont appliqués immédiatement sous le verrou du chargeur avant l'initialisation
du jeu. Les libellés précoces ne peuvent plus être copiés en anglais dans les
structures UI. Le thread de polling reste utilisé lorsque SteamStub doit encore
déchiffrer les sections.

Validation : génération GUI LBEE FR sûre, compilation MSVC x86, contrôle PE32,
et test d'intégration de la table externe de 1 033 chaînes avec application
complète des patches en mémoire.

---

# V3.28 — Alias de taille Font PAK et round-trip CZ2 compatible préchargement

## Portée

La v3.28 ajoute une copie de taille de fonte compatible avec la structure de
la cible et termine la correction de l'ancien workflow CZ2. L'objectif est de
permettre à une taille demandée par le moteur de réutiliser des glyphes validés
d'une autre taille sans rendre le PAK invalide au prochain démarrage.

Le cas de validation est Kanon arabe : le dialogue utilise la taille 30, tandis
que les choix et certaines fenêtres demandent la taille 32. Une copie brute de
`明朝30` vers `明朝32` fonctionne lors d'un changement de fonte à chaud, mais
échoue pendant le préchargement initial des textures.

## Fichiers principaux

- `font/alias.go` — adaptation des entrées info et image, remaillage des
  cellules et conservation de la longueur cible.
- `font/alias_test.go` — tests des métriques cibles, des pixels, des marges et
  de la longueur binaire.
- `cmd/pakFontAlias.go` — commande CLI `pak font-alias`.
- `czimage/cz2.go` — inversion palette PNG -> index CZ2 et conservation de la
  longueur originale au `Write()`.
- `czimage/cz2_test.go` — tests palette et padding de longueur.
- `SourcesGUI-wails/app.go` et `frontend/src/App.svelte` — mode GUI
  `Alias de taille compatible`.
- `cmd/root.go`, titre Wails et package frontend — version `3.28`.

## Algorithme d'alias

Pour `info30 -> info32`, la table Unicode, les métriques et le nombre de
caractères proviennent de la source. `FontSize` et `BlockSize` restent ceux de
la cible (`32` et `33`).

Pour `明朝30 -> 明朝32`, l'atlas source est découpé en 100 cellules par ligne.
Chaque cellule 31 px est copiée sans mise à l'échelle dans une cellule 33 px.
La largeur de texture vient du CZ2 cible et la hauteur est recalculée selon le
nombre réel de lignes. Les marges ajoutées restent transparentes.

Après recompression, les données sont complétées par des zéros ignorés jusqu'à
la longueur originale de l'entrée cible si elles sont plus courtes. Cette
longueur stable est nécessaire au `PreLoad2` groupé de Kanon; le chargement à
chaud était plus permissif.

## Correction générale du round-trip CZ2

À l'export, un octet stocké est résolu via `ColorPanel`. L'ancien import
réutilisait directement l'alpha visible comme index, ce qui appliquait la
palette une seconde fois. L'import construit maintenant une table inverse :
correspondance couleur exacte, table rapide pour les niveaux d'alpha noirs,
puis recherche de la couleur de palette la plus proche en secours.

`Cz2Image.Load()` mémorise également la longueur de l'entrée source et
`Cz2Image.Write()` la restaure par padding si la recompression est plus courte.
Cette protection s'applique à tous les imports CZ2, pas seulement à l'alias.
La largeur `3136` observée sur `明朝30` est déjà présente dans l'en-tête CZ2
original de Kanon; elle n'est pas une colonne ajoutée par l'export.

## Validation

- Alias réel `info30 -> info32` et `明朝30 -> 明朝32` : `info32` final avec
  `FontSize=32`, `BlockSize=33`, `CharNum=7318`; CZ2 `3328x2442`.
- Comparaison des 7 400 cellules : zéro pixel différent, marges ajoutées
  entièrement transparentes.
- Reproduction de l'échec : entrée `明朝32` raccourcie, arrêt après
  `PreLoad2 FONT_MINCHO.PAK/明朝30～明朝38`.
- Correction : longueur `明朝32` conservée à `3 071 619` octets, démarrage
  avec Mincho déjà sélectionnée, préchargement complet et tâches système
  atteintes.
- Test général demandé dans l'ancienne issue : export de `明朝30`, PNG plein
  modifié, réimport CZ2 et remplacement PAK. La sortie conserve exactement la
  longueur `2 809 153`, passe le préchargement et démarre le jeu.
- Tests ciblés `czimage`, `font`, `cmd`, `script` et `siglusluca` : OK.
- `go test ./...` dans `SourcesGUI-wails` et `wails build` Windows/amd64 : OK.
- Retour utilisateur final : problème de relance résolu.

---

# V3.27 — Générateur GUI Windows du hook menu Luca (`version.dll`)

## Portée

La v3.27 ajoute un workflow Windows complet pour remplacer en mémoire les
chaînes codées en dur des menus Luck/Luca Engine. Le jeu charge un proxy
`version.dll`, qui transfère les exports vers la DLL système puis applique les
patches après le déchiffrement SteamStub.

Cette fonction reste volontairement absente de la GUI Linux native. Le cœur du
hook dépend de la résolution Windows de `version.dll`, de `VirtualProtect`, de
`FlushInstructionCache` et des exports de la DLL système. Aucun packaging Wine
n'est annoncé en 3.27.

## Fichiers principaux

### Version et GUI

- `cmd/root.go` — version CLI `2.3.2-yoremi.3.27`; configuration des flags
  glog déplacée vers `PersistentPreRun` afin que Cobra puisse traiter
  correctement `--version`, `--log` et `--log_level`.
- `SourcesGUI-wails/main.go` — titre Wails `v3.27`.
- `SourcesGUI-wails/frontend/package.json` et `package-lock.json` — version
  frontend `3.27`.
- `SourcesGUI-wails/frontend/src/App.svelte` — écran `DLL HOOK -> Luca Menu
  DLL`, choix du jeu, du slot source, de la langue cible et édition des lignes.
- `SourcesGUI-wails/frontend/src/style.css` — table compacte, budgets et états
  de risque.

### Backend

- `SourcesGUI-wails/luca_menu_dll.go` — inventaire des profils, chargement du
  catalogue, validation des offsets/budgets, génération de `patches.py`,
  `patches.h`, `patches.csv` et compilation du proxy adapté au profil.
- `SourcesGUI-wails/luca_menu_dll_test.go` — tests du catalogue et des profils
  EN/JP/CN des quatre jeux, plus test d'intégration AIR optionnel.

La compilation cherche d'abord MinGW GCC. Si GCC est absent, le backend utilise
`vswhere` pour localiser Visual Studio Build Tools, crée un script de build
temporaire qui initialise `VsDevCmd.bat`, puis lance MSVC. `cl.exe` n'a donc pas
besoin d'être exposé dans `PATH`.

### Ressources `proxy dll`

- `menu_catalog.json` — 86 concepts communs avec cibles EN, FR, Arabic-B, JP
  et CN; 84 entrées sont marquées sûres pour le preset français.
- `AIR/Slots-JP`, `AIR/Slots-CN`, `Kanon/Slots-JP`, `Kanon/Slots-CN`,
  `HarmoniaHD/Slots-JP`, `HarmoniaHD/Slots-CN`, `Loopers/Slots-JP` et
  `Loopers/Slots-CN` — tables d'offsets par slot source.
- `tools/build_slot_profiles.py` — régénération mécanique du catalogue et des
  tables JP/CN à partir des quatre EXE installés.
- `src/` et `Makefile` — code C, exports et compilation des DLL.
- `<jeu>/FR/` — tables françaises. LUNARiA Steam utilise un profil x64
  `winmm.dll`, avec offsets PE et validation des chaînes UTF-8 dans `.rdata`.

Le dossier `proxy dll` doit être distribué à côté de `LuckSystemGUI.exe` et de
`lucksystem.exe`, comme `data`. Le backend accepte encore
`LuckEngine_proxy_DLL.-KIT` comme ancien nom de secours.

## Modèle GUI

Le slot et la langue cible sont indépendants :

```text
slot source : English / Japanese / Simplified Chinese
langue cible : FR / FR (sûr) / ENG / ENG (sûr) / Arabe / Japonais / Chinois
```

Les modes sûrs limitent la sélection aux concepts communs aux quatre jeux et
aux cibles qui tiennent dans le budget UTF-8 du slot source. Les autres modes
restent éditables ligne par ligne et refusent également les dépassements lors
de la génération.

Couverture des inventaires générés :

| Jeu | Slot JP | Slot CN |
|---|---:|---:|
| AIR | 85 | 76 |
| Kanon | 85 | 76 |
| Harmonia HD | 84 | 76 |
| LOOPERS | 81 | 75 |

## Validation

- Parsing des quatre EXE Steam installés et vérification des sources des tables
  EN/JP/CN.
- Test AIR : injection `FR (sûr)` sur le slot japonais, 59 chaînes retenues,
  validation des offsets et budgets, génération des fichiers intermédiaires,
  puis compilation réelle de `version.dll` avec Visual Studio Build Tools.
- `go test ./...` dans `SourcesGUI-wails` : OK.
- `LUCA_DLL_INTEGRATION=1 go test -run
  TestAIRJapaneseFrenchDLLIntegration -v` : OK.
- `wails build` Windows/amd64 : OK.

---

# V3.26 — Conservation de l'en-tête étendu CZ3/CZ4 pour les images LBEE

## Fichiers modifiés

### CLI
- `cmd/root.go` — bump de version CLI vers `2.3.2-yoremi.3.26`.

### Bibliothèque image
- `czimage/util.go` — helpers communs pour conserver et réécrire les octets
  situés entre le sous-en-tête fixe CZ et `HeaderLength`.
- `czimage/cz3.go` — conservation de `ExtraHeader` au `Load()` et réécriture
  avant la table de blocs LZW au `Write()`.
- `czimage/cz4.go` — même protection que CZ3, car CZ4 réutilise le même
  sous-en-tête fixe.
- `czimage/cz3_test.go` — tests de régression pour la conservation des octets
  supplémentaires et le placement de `CzOutputInfo` à `HeaderLength`.

### GUI
- `SourcesGUI-wails/app.go` — le batch import image accepte les PNG
  `*.cz3.png` même si les entrées PAK extraites n'ont pas d'extension `.cz3`.
- `SourcesGUI-wails/app_image_test.go` — tests du matching exact et du fallback
  sans extension CZ.
- `SourcesGUI-wails/main.go` — titre de fenêtre `v3.26`.
- `SourcesGUI-wails/frontend/src/App.svelte` — libellés GUI `v3.26`.
- `SourcesGUI-wails/frontend/package.json` — version frontend `3.26`.
- `SourcesGUI-wails/frontend/package-lock.json` — version frontend `3.26`.
- `SourcesGUI-wails/GUI-Windows-README.md`
- `SourcesGUI-wails/GUI-Linux-README.md`

### Documentation
- `README.md`
- `Fork-CHANGELOG.md`
- `Fork-TECHNICAL.md`

## Contexte

L'issue GitHub #2 signale un crash après repack de certaines images de Little
Busters English Edition dans `OTHCG.PAK`, notamment les fichiers
`ET_YK00_MOJI**_EN` et `NYEF_SS**_EN`.

Les CZ3 originaux concernés ont :

```text
HeaderLength = 0x24 / 36 bytes
taille fixe CzHeader + Cz3Header = 15 + 13 = 28 bytes
extra header = 8 bytes
```

Exemple observé :

```text
BA 00 21 00 00 00 00 00
```

Ces 8 octets se trouvent entre le sous-en-tête CZ3 fixe et la table de blocs
LZW (`CzOutputInfo`). Ils semblent contenir des métadonnées propres aux sprites
LBEE; les deux premiers mots correspondent aux dimensions secondaires divisées
par deux dans les exemples fournis, puis quatre octets valent zéro.

## Diagnostic

Avant ce patch, `Cz3Image.Write()` écrivait directement :

```go
WriteStruct(w, &cz.CzHeader, &cz.Cz3Header, cz.OutputInfo)
```

Donc la table de blocs était écrite juste après les 28 octets fixes. Or
`HeaderLength` restait à 36. Tout lecteur strict relisait donc `CzOutputInfo`
à l'offset 36, c'est-à-dire au milieu de la table/donnée réellement écrite.

Résultat : CZ3 valide seulement en apparence, mais décalé. Le jeu et le PAK
Explorer LBEE pouvaient planter dès que l'image était chargée.

## Correction

Un helper commun extrait les octets raw compris entre la fin du header fixe et
`HeaderLength` :

```go
preserveExtraHeader(raw, headerLength, fixedLength)
```

Puis `Write()` réécrit explicitement :

```text
CzHeader
Cz3Header
ExtraHeader / padding
CzOutputInfo
compressed data
```

Si l'en-tête source ne contient pas d'octets supplémentaires, rien n'est ajouté.
Si `HeaderLength` réserve un espace plus grand que les octets conservés, la
sortie est paddée avec des zéros afin de garder la table exactement à
`HeaderLength`.

La correction est appliquée à CZ3 et CZ4. Même si le cas reporté concerne CZ3,
CZ4 partage le même sous-en-tête fixe et pouvait perdre le même type de données
si un jeu en stockait entre l'en-tête fixe et la table LZW.

## Batch import GUI

Les PNG fournis pour l'issue sont nommés avec une double extension, par exemple :

```text
ET_YK00_MOJI01_EN.cz3.png
```

Mais les entrées extraites depuis `OTHCG.PAK` peuvent être nommées sans
extension :

```text
ET_YK00_MOJI01_EN
```

Avant ce patch, le batch import cherchait uniquement `ET_YK00_MOJI01_EN.cz3`
et ignorait donc tous les PNG avec le message `no matching CZ`.

La résolution teste maintenant le nom exact, puis une variante sans suffixe
`.cz0`/`.cz1`/`.cz2`/`.cz3`/`.cz4`. La sortie reprend le nom du CZ source
trouvé, ce qui permet ensuite à `pak replace --dir` de retrouver le bon nom
interne dans le PAK.

## Validation

- `go test ./czimage ./cmd` : OK.
- `go test ./...` dans `SourcesGUI-wails` : OK.
- Import des 36 PNG russes fournis dans le dossier local `Help with LBEE images`.
- Vérification binaire de chaque sortie :
  - `HeaderLength = 36`;
  - les 8 octets supplémentaires sont identiques à l'original;
  - `FileCount` est lu à l'offset `HeaderLength`, pas à l'offset 28.
- Réexport PNG de tous les CZ3 générés : OK.
- `go test ./...` à la racine reste bloqué par des fixtures historiques absentes
  dans ce checkout (`FONT.PAK`, chemins `C:/Users/wetor/...`, `D:/Game/...`).

# V3.25 — Extraction PAK audio MUSIC/VOICE + conversion Ogg/MP3

## Fichiers modifiés

### CLI
- `cmd/root.go` — bump de version CLI vers `2.3.2-yoremi.3.25`.
- `cmd/audio.go` — commande racine `audio` et flags partagés `-i/-o`.
- `cmd/audioExtract.go` — commandes `music-extract` et `voice-extract`.
- `cmd/audioConvert.go` — commande `convert --to mp3|native`.

### Bibliothèque
- `audio/audio.go` — lecture directe des tables PAK Luca, extraction Ogg,
  génération de liste `id:path`, résolution FFmpeg et conversion Ogg/MP3.
- `audio/hidewindow_windows.go` — lancement FFmpeg sans fenêtre console sous Windows.
- `audio/hidewindow_other.go` — no-op portable hors Windows.

### GUI
- `SourcesGUI-wails/app.go` — méthodes `MusicPakExtract()`,
  `VoicePakExtract()` et `AudioConvert()`.
- `SourcesGUI-wails/hidewindow_windows.go` — ajout de `CREATE_NO_WINDOW` aux
  subprocess GUI existants.
- `SourcesGUI-wails/frontend/src/App.svelte` — section `PAK (Audio)` avec
  `Music Extract`, `Voice Extract` et `Ogg / MP3 Convert`; libellés `v3.25`.
- `SourcesGUI-wails/frontend/wailsjs/go/main/App.js`
- `SourcesGUI-wails/frontend/wailsjs/go/main/App.d.ts`
- `SourcesGUI-wails/frontend/package.json` — version frontend `3.25`.
- `SourcesGUI-wails/frontend/package-lock.json` — version frontend `3.25`.
- `SourcesGUI-wails/main.go` — titre de fenêtre `v3.25`.
- `SourcesGUI-wails/GUI-Windows-README.md`
- `SourcesGUI-wails/GUI-Linux-README.md`

### Documentation
- `README.md`
- `Fork-CHANGELOG.md`
- `Fork-TECHNICAL.md`

### AIO
- `../AIO-VA-Key-Games-Tools/GUI-Sources/app.go` — intégration directe des
  méthodes audio LuckSystem v3.25.
- `../AIO-VA-Key-Games-Tools/GUI-Sources/frontend/src/App.svelte` — panneau
  `PAK (Audio)` et libellés LuckSystem v3.25.
- `../AIO-VA-Key-Games-Tools/GUI-Sources/wails.json` — version AIO `1.0.2`.

## Contexte

Les archives fournies pour AIR, KANON, Harmonia HD et LOOPERS montrent que les
PAK musique et voix Luca utilisent le PAK standard du moteur. Les entrées audio
elles-mêmes commencent directement par `OggS` : le format natif utile pour
l'extraction et le repack est donc Ogg Vorbis.

## Correction

L'extracteur audio lit uniquement l'en-tête et la table d'entrées, puis copie
chaque entrée via un `SectionReader`. Les gros `VOICE.PAK` ne sont donc pas
chargés intégralement en mémoire.

La sortie est organisée ainsi :

```text
out/
  ogg/
    1.ogg
    2.ogg
  mp3/              # optionnel
    1.mp3
    2.mp3
  VOICE_audio_list.txt
```

Le fichier liste utilise le même format `id:path` que `pak extract --all`, ce
qui permet de réutiliser le workflow `pak replace --list` après modification.

La conversion s'appuie sur FFmpeg déjà installé sur la machine. Le sens
`--to mp3` convertit les Ogg natifs en MP3 pour écoute/review; le sens
`--to native` reconvertit des MP3 en Ogg Vorbis avant repack.

Sous Windows, les appels FFmpeg du module audio passent par `SysProcAttr` avec
`HideWindow` et `CREATE_NO_WINDOW`, afin d'éviter les fenêtres `cmd` pendant les
conversions GUI.

## Validation

- Inspection des PAK audio AIR/KANON/HarmoniaHD/LOOPERS : entrées `OggS`.
- `go test ./audio ./cmd`
- `go test ./...` dans `SourcesGUI-wails`
- Extraction + MP3 depuis un petit `SYSVOICE.PAK`.
- Conversion MP3 -> Ogg sur le dossier de test.

# V3.24 — Réglages de métriques arabes pour Font Edit + PAK Font Replace fichier unique

## Fichiers modifiés

### CLI
- `cmd/root.go` — bump de version CLI vers `2.3.2-yoremi.3.24`.
- `cmd/fontEdit.go` — nouveaux flags `--arabic-metrics`, `--metric-set-y`, `--metric-y-offset`, `--metric-x-offset`, `--metric-w-offset`, `--arabic-connector-bleed`.
- `cmd/fontEdit_test.go` — test du défaut `Connector bleed = 0` quand le preset arabe est activé.

### GUI
- `SourcesGUI-wails/app.go` — passage des nouvelles options métriques au subprocess `font edit`; extension de `PakFontReplace()` au mode fichier unique avec `--name`.
- `SourcesGUI-wails/frontend/src/App.svelte` — section `Metrics adjustment` dans Font Edit; mode `Fichier unique par nom` dans PAK Font Replace; libellés `v3.24`.
- `SourcesGUI-wails/frontend/wailsjs/go/main/App.js`
- `SourcesGUI-wails/frontend/wailsjs/go/main/App.d.ts`
- `SourcesGUI-wails/frontend/package.json` — version frontend `3.24`.
- `SourcesGUI-wails/frontend/package-lock.json` — version frontend `3.24`.
- `SourcesGUI-wails/main.go` — titre de fenêtre `v3.24`.
- `SourcesGUI-wails/GUI-Windows-README.md`
- `SourcesGUI-wails/GUI-Linux-README.md`

### Bibliothèque
- `font/info.go` — `MetricAdjustOptions`, `Info.AdjustMetrics()`, helpers de métriques signées.
- `font/font.go` — preview string interne utilisant `draw_x` / `draw_y` comme octets signés; `BleedGlyphEdges()` manuel, crop-safe, pour les connecteurs arabes.
- `font/metrics_test.go` — tests ciblés métriques signées, clamp, charset avec doublons, bleed crop-safe, côtés de connexion et rejet des rangées isolées.

### Documentation
- `README.md`
- `Fork-CHANGELOG.md`
- `Fork-TECHNICAL.md`

## Contexte

L'issue GitHub #1 portait sur l'injection de glyphes arabes via `font edit`. Les données de font fournies (`FONT__INFO.PAK`, `FONT_MINCHO.PAK`, `info30_glyphs.txt`) et les échantillons arabes montraient deux symptômes :

- les glyphes arabes étaient placés trop haut par rapport au point final et aux glyphes latins;
- les mots arabes gardaient des espacements visibles entre certaines formes.

Le cas ressemble au correctif vietnamien v3.1.7/v3.1.8 : les métriques sorties par la TTF ne sont pas directement adaptées au renderer bitmap du Luck Engine.

Différence importante avec le vietnamien : le script arabe fourni utilise déjà des formes de présentation Unicode (`U+FE70..U+FEFF`, `U+FB50..U+FDFF`). Le problème n'était donc pas de faire du shaping RTL dans LuckSystem, mais d'ajuster les métriques écrites dans le `info`.

## Diagnostic

Pour `info30`, `font_size=30` et `block_size=31` sont normaux. `block_size` correspond à la cellule de l'atlas bitmap; le ramener à `30` casse le mapping attendu et peut rendre la taille 30 invisible en jeu.

Les métriques arabes injectées contenaient par exemple :

```text
U+FE91 idx=7210 draw_x=-1 draw_w=9  draw_y=-15
U+FE92 idx=7211 draw_x=-1 draw_w=11 draw_y=-13
U+FEB3 idx=7244 draw_x=-1 draw_w=23 draw_y=-13
```

Alors que les glyphes latins de référence de la même taille utilisent une baseline autour de `draw_y=3`.

Autre piège confirmé : `DrawSize.X` et `DrawSize.Y` sont stockés comme `uint8`, mais doivent être interprétés comme des valeurs signées (`255 == -1`). Le code d'aperçu `GetStringImage()` utilisait auparavant `int(draws[i].X)` et `int(draws[i].Y)`, ce qui produisait une interprétation incorrecte pour les offsets négatifs.

## Correction

### 1. Ajustement post-import des métriques

`font.Info.AdjustMetrics()` applique des réglages sur les glyphes édités :

```go
type MetricAdjustOptions struct {
    SetY    bool
    Y       int
    YOffset int
    XOffset int
    WOffset int
}
```

Les offsets X/Y sont clampés dans la plage signée `[-128, 127]`; l'offset d'avance `WOffset` est clampé dans `[1, 255]`.

Point important confirmé par le retour utilisateur : `WOffset` cible `UnicodeSize.W` / `usize_w`, pas `DrawSize.W` / `draw_w`. `draw_w` reste la largeur de crop du glyphe; le réduire mange la lettre à droite. `usize_w` sert d'avance caractère et peut donc réduire l'espace sans rétrécir le dessin.

Les index de glyphes sont dédupliqués pour X/Y. Les caractères Unicode sont dédupliqués séparément pour l'avance. Cela évite qu'un charset contenant deux fois le même caractère applique deux fois `W offset = -1`.

Retour de test final : la hauteur est correcte et les glyphes ne sont plus rognés. Les offsets d'avance négatifs supplémentaires (`Advance offset = -1`, `-2`, `-4`) serrent parfois un peu les raccords, mais rendent le rendu plus compact, plus lourd ou plus sale. Le réglage final retenu ne met donc pas d'offset d'avance manuel en plus du resserrage interne du preset arabe.

### 2. Preset arabe

`font edit --arabic-metrics` :

- filtre uniquement les caractères arabes, y compris Arabic Presentation Forms;
- cherche une baseline latine de référence parmi `a`, `o`, `A`, `O`;
- cherche le `draw_y` arabe le plus fréquent parmi les glyphes édités;
- applique un `YOffset` commun pour rapprocher le groupe arabe de la baseline latine, sans écraser les différences verticales propres à chaque glyphe;
- réduit l'avance `usize_w` de 1 pixel sans toucher `draw_w`;
- laisse `Connector bleed` désactivé par défaut. Le testeur peut forcer `--arabic-connector-bleed 1`, `2`, ou une autre valeur pour comparer.

Les options manuelles sont appliquées ensuite. Dans la GUI, un testeur peut donc garder `Arabic preset` activé puis ajuster `Connector bleed`. Pour le cas Kanon testé dans l'issue #1, le meilleur compromis est `Arabic preset` ON, `Connector bleed = 1`, `Advance offset = 0`.

### 3. Options manuelles

Flags CLI ajoutés :

```text
--metric-set-y N
--metric-y-offset N
--metric-x-offset N
--metric-w-offset N
--arabic-connector-bleed N
```

Ces options ciblent les glyphes édités par `font edit` :

- charset fourni avec `-c` en mode append/insert;
- charset original en mode redraw.

`--arabic-connector-bleed N` est volontairement séparé des métriques. Il modifie les pixels des cellules arabes éditées dans l'atlas CZ : pour chaque rangée contenant un trait horizontal suffisamment large et opaque, les pixels de bord sont prolongés de `N` pixels uniquement du côté connecteur de la forme arabe. C'est une option de test pour fermer les petits trous de connexion quand les offsets de métrique ne suffisent pas.

Le bleed final est volontairement conservateur :

- il ignore les pixels d'antialiasing doux (`alpha < 192`);
- il ignore les traits trop courts (`run width < 3`) et les rangées isolées sans support vertical au-dessus et au-dessous, ce qui évite de grossir les points et diacritiques;
- il utilise les formes Arabic Presentation Forms-B pour déterminer les côtés connecteurs : initial = gauche, final = droite, medial = deux côtés, isolated = aucun;
- il reste à l'intérieur du `draw_w` original du glyphe et ne modifie jamais `DrawSize.W`;
- il copie uniquement des pixels déjà présents dans l'atlas, sans créer de nouvelles valeurs alpha.

Le dernier point est important pour les CZ2 : lors de l'import CZ2, le canal alpha de l'image NRGBA est utilisé comme valeur d'index/palette. Une variante de test avec alpha artificiel pouvait rendre le font PAK invalide au démarrage. Le code final évite donc tout alpha inventé et ne fait que recopier des pixels source existants.

Tests visuels finaux : `Connector bleed = 2` ferme parfois un peu plus les raccords, mais il rend le texte plus lourd ou plus sale. Les offsets `Advance offset = -1`, `-2`, puis `-4` dégradent aussi la propreté. Le meilleur compromis retenu pour l'issue Kanon est `Arabic preset` ON, `Connector bleed = 1`, `Advance offset = 0`.

Ce traitement n'est pas utilisé par le patch vietnamien dédié. Le workflow vietnamien continue à passer par `SourcesGUI-wails/vietnamese_font.go` / `tools/vietfontpatch` et ne reçoit aucun bleed bitmap.

## PAK Font Replace : fichier unique par nom interne

Le workflow GUI `PAK (Font) -> Font Replace` propose maintenant trois modes d'entrée exclusifs :

```text
Fichier liste
Dossier de fichiers
Fichier unique par nom
```

Le mode fichier unique ajoute deux champs :

- fichier de remplacement local;
- nom interne exact dans le PAK.

Côté backend, `PakFontReplace()` reçoit maintenant `singleFile` et `singleName`, vérifie qu'un seul mode est actif, puis lance :

```text
lucksystem pak replace -s source.PAK -i replacement --name internalName -o output.PAK -c charset
```

Ce mode sert aux remplacements ciblés où préparer un `_list.txt` ou un dossier complet serait inutile, par exemple une entrée `info30` dans `FONT__INFO.PAK` ou une entrée `明朝30` dans `FONT_MINCHO.PAK`.

## Limites connues

LuckSystem ne fait pas de shaping arabe automatique. Le script doit rester pré-shapé en formes de présentation, comme dans les fichiers fournis par l'utilisateur.

Selon la TTF, certaines formes arabes peuvent garder un raccord imparfait malgré le bleed. Pour le cas testé, c'est la limite du repack de glyphes bitmap : une correction parfaite demanderait probablement un traitement côté renderer, shaping/kerning/espacement contextuel, et pas seulement une retouche d'atlas.

Le réglage conseillé pour ce cas est `Arabic preset` ON, `Connector bleed = 1`, `Advance offset = 0`. Pour une autre police, tester d'abord sans offset manuel; les valeurs négatives d'`Advance offset` doivent rester des essais visuels ponctuels, car elles peuvent rapidement rendre le texte compact et sale.

## Validation

- Reproduction locale avec les données de font et `info30_glyphs.txt` fournis dans l'issue.
- Génération `font edit --arabic-metrics` sur `明朝30` / `info30`.
- Vérification binaire : les glyphes arabes gardent leur `draw_w`, leur groupe Y est déplacé par offset commun, et `usize_w` est resserré pour réduire l'avance.
- Round-trip `font extract` du CZ2 généré : OK.
- Tests visuels avec `NotoNaskhArabic-Regular.ttf` et `ios15.ttf`.
- Comparaison finale : no bleed, bleed 1, bleed 2, `Advance offset = -1`, `-2`, `-4`.
- Réglage final retenu pour l'issue Kanon : `Arabic preset` ON, `Connector bleed = 1`, `Advance offset = 0`.
- Résultat attendu documenté : quelques micro-coupures peuvent rester, mais les réglages plus agressifs rendent le texte plus flou, plus compact ou plus sale.
- Vérification du mode PAK Font Replace fichier unique : binding Wails étendu à sept arguments, validation d'un mode unique, appel CLI avec `--name internalName`.
- `go test ./font -run "TestAdjustMetrics|TestGetStringImageUsesUnicodeAdvance|TestBleedGlyphEdges|TestArabicPresentationFormBleedSides"` : OK.
- `go test ./cmd ./czimage ./charset ./utils ./tools/vietfontpatch ./tools/fontdiag` : OK.
- `go build .` : OK.
- `go test ./...` depuis `SourcesGUI-wails` : OK.
- `npm run build` depuis `SourcesGUI-wails/frontend` : OK, uniquement les warnings Svelte d'accessibilité déjà existants.
- `go build .` depuis `SourcesGUI-wails` : OK.

---

# V3.23 — Garde-fou CZ3 contre PNG rognés

## Fichiers modifiés

### CLI
- `cmd/root.go` — bump de version CLI vers `2.3.2-yoremi.3.23`.
- `cmd/imageImport.go` — arrêt propre en cas d'échec d'import/écriture, fermeture et suppression du fichier de sortie incomplet.

### GUI
- `SourcesGUI-wails/frontend/src/App.svelte` — libellés `v3.23`.
- `SourcesGUI-wails/frontend/package.json` — version frontend `3.23`.
- `SourcesGUI-wails/frontend/package-lock.json` — version frontend `3.23`.
- `SourcesGUI-wails/main.go` — titre de fenêtre `v3.23`.
- `SourcesGUI-wails/GUI-Windows-README.md`
- `SourcesGUI-wails/GUI-Linux-README.md`

### Bibliothèque
- `czimage/cz3.go` — validation des dimensions PNG avant calcul du diff CZ3, et refus d'un diff vide.

### Documentation
- `README.md`
- `Fork-CHANGELOG.md`
- `Fork-TECHNICAL.md`

## Contexte

Les images CZ3 conservent dans leur en-tête une largeur/hauteur attendue. Certains assets Luck Engine utilisent des variantes proches, par exemple une image normale et une variante floutée, mais la variante floutée peut avoir une toile transparente légèrement différente.

Si un éditeur d'image rogne automatiquement les zones transparentes, le PNG exporté peut garder le même texte visible tout en perdant quelques pixels de toile. Avant cette version, `image import` acceptait ce cas et `DiffLine()` pouvait retourner une donnée vide. La compression écrivait alors un CZ3 minimal de 32 octets, valide seulement en apparence, qui pouvait provoquer un crash du jeu au chargement de l'asset.

## Correction

`czimage/cz3.go` vérifie maintenant que la taille réelle du PNG décodé correspond exactement à la taille déclarée dans le CZ3 source :

```text
PNG width/height == CZ3 header width/height
```

En cas d'écart, l'import échoue avec une erreur explicite :

```text
CZ3 import size mismatch: PNG is 848x136, expected 856x136
```

Une seconde sécurité refuse aussi un import CZ3 qui produirait un bloc de pixels vide après `DiffLine()`.

`cmd/imageImport.go` nettoie maintenant correctement les sorties partielles : si l'import ou l'écriture échoue, le fichier `.cz` en cours de génération est fermé puis supprimé. Cela évite de laisser dans le dossier de sortie un asset incomplet qui pourrait être repacké par erreur.

## Validation

- Cas vérifié : un PNG trop petit est refusé, aucun CZ3 partiel n'est conservé, et l'erreur indique les dimensions attendues.
- `go test ./czimage ./cmd` : OK.
- `go build -o .\lucksystem.exe .` : OK.

---

# V3.22 — Pont Siglus -> Luca pour scripts

## Fichiers modifiés

### CLI
- `cmd/root.go` — bump de version CLI vers `2.3.2-yoremi.3.22`.
- `cmd/scriptSiglusLuca.go` — nouvelle commande `script siglus-luca`.
- `cmd/script.go` — suppression de l'obligation globale `--source` pour les sous-commandes `script` qui ne lisent pas directement un `SCRIPT.PAK`.

### GUI
- `SourcesGUI-wails/app.go` — méthode Wails `SiglusLucaBridge()` branchée sur le moteur `siglusluca`.
- `SourcesGUI-wails/frontend/src/App.svelte` — nouvel outil `SCRIPT -> Siglus -> Luca`.
- `SourcesGUI-wails/frontend/wailsjs/go/main/App.js`
- `SourcesGUI-wails/frontend/wailsjs/go/main/App.d.ts`
- `SourcesGUI-wails/frontend/package.json` — version frontend `3.22`.
- `SourcesGUI-wails/frontend/package-lock.json` — version frontend `3.22`.
- `SourcesGUI-wails/main.go` — titre de fenêtre `v3.22`.
- `SourcesGUI-wails/GUI-Windows-README.md`
- `SourcesGUI-wails/GUI-Linux-README.md`

### Bibliothèque
- `siglusluca/bridge.go` — alignement Siglus/Luca, injection FR, rapports HD/revue.
- `siglusluca/bridge_test.go` — tests ciblés import normal, bloc fusionné, ligne HD, et reformulation anglaise.

### Documentation
- `README.md`
- `Fork-CHANGELOG.md`
- `Fork-TECHNICAL.md`

## Objectif

Le format Siglus n'est pas converti opcode par opcode vers Luca. Le pont garde les scripts Luca décompilés comme structure maître et remplace seulement le slot texte choisi par les traductions issues des exports Siglus.

Flux attendu :

```text
Siglus .ss.txt traduits -> script siglus-luca -> scripts Luca .txt patchés -> script import -> SCRIPT_TRAD.PAK
```

## Commande

```text
lucksystem script siglus-luca ^
  --luca "...\SCRIPT.PAK" ^
  --siglus "...\TRAD-silgus\Full" ^
  -o "...\Luca_from_Siglus_FR"
```

Options principales :

| Option | Rôle |
|---|---|
| `--luca` | dossier des scripts Luca décompilés `.txt` |
| `--siglus` | dossier Siglus `Full` contenant les `.ss.txt` |
| `--output` / `-o` | dossier des scripts Luca patchés |
| `--target-col` | chaîne entre guillemets à remplacer, défaut `2` |
| `--hd-output` | TSV des lignes candidates HD-only |
| `--review-output` | TSV des lignes à vérifier |
| `--min-score` | score minimum pour importer une ligne alignée, défaut `0` |

## GUI

L'interface propose maintenant :

```text
SCRIPT -> Siglus -> Luca
```

Elle demande le dossier des scripts Luca décompilés, le dossier Siglus `Full`, le dossier de sortie et la colonne cible. Par défaut, la colonne cible est `Lang 2`, ce qui correspond aux scripts Luca où le deuxième slot texte est la langue à remplacer.

## Alignement

Le pont extrait :

- côté Luca : `MESSAGE`, `LOG_BEGIN`, `SELECT`, avec support des préfixes `labelN:` / `globalN:`;
- côté Siglus : les couples `○ID○source` / `●ID●traduction`.

Les entrées techniques sont filtrées : speakers simples, marqueurs de langue, assets (`bgm`, `fg`, `si`, `tp`, etc.), identifiants `$...`, trophées et lignes sans cible en écriture latine.

L'alignement utilise une programmation dynamique avec trois opérations :

- match Siglus/Luca;
- ligne Siglus absente de Luca;
- ligne Luca absente de Siglus.

Le score combine les mots significatifs partagés, la similarité cosinus, Jaccard et une couverture partielle. Une petite normalisation anglaise rapproche aussi les variations simples comme `good sound` / `nice sound`, `helpful` / `helping`, ou `cleaning` / `cleaned`. Le score n'est pas destiné à juger la qualité de traduction ; il sert seulement à garder l'ordre des scènes stable.

## Garde-fous d'import

Une ligne alignée remplace le slot Luca choisi avec échappement de `\`, `"`, tabulations et retours ligne.

Les cas suivants ne sont pas importés automatiquement :

1. lignes Luca non alignées et substantielles -> `hd_candidates.tsv`;
2. lignes Siglus sans équivalent Luca -> `review.tsv`;
3. longues lignes Siglus qui couvrent plusieurs lignes Luca voisines -> `review.tsv`, raison `siglus_merged_or_luca_split`;
4. lignes Luca proches d'une entrée Siglus sautée -> `review.tsv`, raison `siglus_luca_split_or_rewrite`;
5. petites lignes Luca isolées ou ponctuation pure -> `review.tsv`, raison `luca_only_short_or_punctuation`;
6. lignes sous `--min-score` -> `review.tsv`, raison `below_min_score_not_imported`.

Les lignes faibles mais importées avec le réglage par défaut sont aussi listées dans `review.tsv` sous `low_confidence_imported`.

## Validation

- `go test ./siglusluca ./cmd` : OK.
- `go test ./...` depuis `SourcesGUI-wails` : OK.
- `npm run build` depuis `SourcesGUI-wails/frontend` : OK, avec les avertissements Svelte d'accessibilité déjà connus.
- `wails build` depuis `SourcesGUI-wails` : OK.

Cas vérifié : une longue entrée Siglus couvrant plusieurs lignes Luca n'est pas injectée dans une seule ligne Luca ; les lignes correspondantes restent dans le script et sont listées pour découpage manuel.

Cas vérifié : les reformulations simples autour de mots anglais proches, par exemple `good sound` / `nice sound` ou `helpful` / `helping`, restent alignées au lieu d'être classées en Luca-only.

---

# V3.21 — Extraction vidéo BGMOVIE.PAK / MVT + garde-fous export image

## Fichiers modifiés

### CLI
- `cmd/root.go` — bump de version CLI vers `2.3.2-yoremi.3.21`.
- `cmd/movie.go` — nouveau groupe de commandes `movie`.
- `cmd/movieExport.go` — nouvelle commande `movie export`.
- `movie/mvt.go` — extraction du flux WebM depuis un wrapper Luca `MVT`.
- `movie/mvt_test.go` — tests unitaires de validation `MVT` / payload EBML.
- `cmd/imageExport.go` — gestion propre du cas non-CZ avant création du PNG de sortie.

### GUI
- `SourcesGUI-wails/app.go` — workflow `BGMOVIEExtract()` et détection de signature CZ/MVT en batch image.
- `SourcesGUI-wails/frontend/src/App.svelte` — nouvel onglet `PAK (Video) -> BGMOVIE Extract`, libellés `v3.21`.
- `SourcesGUI-wails/frontend/wailsjs/go/main/App.js`
- `SourcesGUI-wails/frontend/wailsjs/go/main/App.d.ts`
- `SourcesGUI-wails/frontend/package.json` — version frontend `3.21`.
- `SourcesGUI-wails/frontend/package-lock.json` — version frontend `3.21`.
- `SourcesGUI-wails/main.go` — titre de fenêtre `v3.21`.
- `SourcesGUI-wails/GUI-Windows-README.md`
- `SourcesGUI-wails/GUI-Linux-README.md`

### Documentation
- `README.md`
- `Fork-CHANGELOG.md`
- `Fork-TECHNICAL.md`

## Contexte

Pendant l'extraction de LOOPERS, le dossier `BCGMOVIE` issu du PAK vidéo contenait des fichiers sans extension (`ef_gate`, `ef_ty_vanish`, etc.). Le batch d'export image les traitait comme des images CZ et appelait :

```text
lucksystem.exe image export -i ...\BCGMOVIE\ef_gate -o ...\BCGMOVIE\png\ef_gate.png
```

Le chargeur CZ rejetait correctement le fichier :

```text
Not a CZ file (magic: 0x4d56), skipping
```

mais `cmd/imageExport.go` appelait ensuite `cz.Export(out)` alors que `cz == nil`, provoquant un panic. Comme le PNG de sortie était créé avant l'appel `Export()`, le dossier se remplissait de fichiers `.png` de 0 octet.

## Diagnostic format

L'en-tête des fichiers `BCGMOVIE` commence par :

```text
4D 56 54 00 ... 1A 45 DF A3 ...
M  V  T  \0     EBML/WebM
```

Le payload WebM démarre à l'octet 34 dans les 11 fichiers LOOPERS testés. Les fichiers sont donc des wrappers Luca `MVT` autour d'un flux WebM VP9, et non des images CZ.

## Implémentation CLI

Le nouveau paquet `movie` expose :

```go
ExtractWebMFromMVT(inputPath, outputPath string) error
WebMPayload(data []byte) ([]byte, error)
```

Règles :

1. vérifier la signature `MVT\0`;
2. chercher la signature EBML `1A 45 DF A3`;
3. écrire tous les octets à partir de cette signature dans le fichier `.webm`;
4. créer le dossier parent de la sortie si nécessaire.

La nouvelle commande CLI :

```text
lucksystem movie export -i input.mvt -o output.webm
```

reste volontairement simple : elle ne réencode pas la vidéo, elle retire seulement l'enveloppe propriétaire.

## Garde-fou image export

`cmd/imageExport.go` vérifie maintenant le retour de `czimage.LoadCzImageFile()` :

```go
cz := czimage.LoadCzImageFile(CzInput)
if cz == nil {
    glog.Fatalf("%s is not a supported CZ image", CzInput)
}
```

Le fichier PNG de sortie n'est donc plus créé pour les sources non-CZ.

## Implémentation GUI

Nouvel onglet :

```text
PAK (Video) -> BGMOVIE Extract
```

Workflow :

1. l'utilisateur sélectionne `BGMOVIE.PAK`;
2. la GUI extrait le PAK dans un dossier nommé comme le PAK;
3. le fichier liste `<PAK>_list.txt` est conservé;
4. chaque entrée `MVT` est exportée en `.webm`;
5. les vidéos finales sont écrites dans `webm/`.

Le batch `Image Export` a aussi été durci pour les dossiers mixtes :

| Signature | Action |
|---|---|
| `CZ` | `image export` -> `.png` |
| `MVT\0` | `movie export` -> `.webm` |
| autre | skip |

## Validation

- Export des 11 entrées `BCGMOVIE` de LOOPERS : OK.
- Vérification `ffprobe` sur les 11 fichiers `.webm` : codec VP9, dimensions et durées détectées.
- `go test ./movie` : OK.
- `go test ./...` depuis `SourcesGUI-wails` : OK.
- `npm run build` depuis `SourcesGUI-wails/frontend` : OK, avec les avertissements Svelte d'accessibilité déjà connus.
- `wails build` depuis `SourcesGUI-wails` : OK.
- `lucksystem movie export -i ef_gate -o ef_gate.webm` avec l'exécutable final : OK.
- `lucksystem image export` sur un fichier `MVT` : échec propre, aucun PNG vide créé.

## Nettoyage dépôt

- Aucun fichier temporaire suivi par Git n'a été trouvé.
- Les sorties `SourcesGUI-wails/build/bin/`, `SourcesGUI-wails/frontend/dist/`, `SourcesGUI-wails/frontend/node_modules/` restent ignorées par `.gitignore`.
- Le binaire GUI construit reste utile pour test local, mais n'entre pas dans le diff Git.

---

# V3.20 — Auto-sélection du plugin script + durcissement LOG_BEGIN + fix AIR chaîne vide

## Fichiers modifiés

### CLI
- `cmd/scriptDecompile.go` — ajout de `resolvePluginFile()`, appelée avant `game.NewGame()`.
- `cmd/scriptImport.go` — même auto-sélection en mode import/repack.
- `cmd/root.go` — bump de version CLI vers `2.3.2-yoremi.3.20`.
- `game/operator/util.go` — lecture correcte d'une `lstring` vide quand le terminateur est présent.
- `game/operator/util_test.go` — test du cas AIR `00 00 00`.
- `script/script.go` — réécriture du terminateur sur les `lstring` vides.
- `script/script_test.go` — test de round-trip writer pour une `lstring` UTF-8 vide.

### GUI
- `SourcesGUI-wails/app.go` — reconnaissance d'opcodes Dialogue plus stricte et compatible `labelN:` / `globalN:`.
- `SourcesGUI-wails/app_dialogue_test.go` — test ciblé d'extraction/import `LOG_BEGIN`.
- `SourcesGUI-wails/frontend/package.json` — scripts npm robustes sous Linux (`node .../vite.js` au lieu du shim `.bin/vite`).
- `SourcesGUI-wails/frontend/package-lock.json` — version frontend `3.20`.
- `SourcesGUI-wails/frontend/package.json.md5` — empreinte mise à jour.
- `SourcesGUI-wails/frontend/src/App.svelte` — libellés `v3.20`, aide Dialogue mise à jour pour `MESSAGE`, `LOG_BEGIN`, `SELECT`.
- `SourcesGUI-wails/main.go` — titre de fenêtre `v3.20`.
- `SourcesGUI-wails/GUI-Windows-README.md`
- `SourcesGUI-wails/GUI-Linux-README.md`

### Documentation
- `README.md`
- `Fork-CHANGELOG.md`
- `Fork-TECHNICAL.md`

## Contexte

Un utilisateur Discord a signalé que les lignes `LOG_BEGIN` ne semblaient pas être prises en compte après repack CartagraHD. Le dossier fourni contenait :

- le `SCRIPT.PAK` original;
- un dossier `06_READY-TO-PACK` avec les scripts déjà modifiés;
- deux captures montrant la ligne japonaise originale et la ligne anglaise prête à repacker.

La ligne incriminée était bien présente dans le `.txt` prêt à importer :

```text
LOG_BEGIN ("The roar of water fills my ears.")
```

Le premier diagnostic important : l'extraction/import GUI des TSV n'était pas la cause directe. Les fichiers prêts à packer avaient déjà reçu la traduction.

## Diagnostic

Le round-trip réel a été reproduit avec le dossier fourni :

```text
go run . script import -s SCRIPT.PAK -O data\CartagraHD.txt -p data\CartagraHD.py -g CartagraHD -i 06_READY-TO-PACK -o SCRIPT_repacked.PAK
go run . script decompile -s SCRIPT_repacked.PAK -O data\CartagraHD.txt -p data\CartagraHD.py -g CartagraHD -o redecoded
```

Après redécompilation, `0000-op0_HD.txt:144` contenait toujours :

```text
LOG_BEGIN ("The roar of water fills my ears.")
```

Conclusion : pas de bug moteur confirmé sur `LOG_BEGIN` quand le plugin CartagraHD est chargé.

Le risque réel est une mauvaise manipulation utilisateur : sélectionner l'OPCODE `CartagraHD.txt`, mais oublier le plugin `CartagraHD.py`. Dans ce cas, la VM tombe sur le fallback générique. Le texte peut sembler correctement présent dans les `.txt`, mais le repack n'utilise pas le parseur spécifique au jeu pour réencoder les opcodes texte.

## Implémentation du garde-fou CLI

Ajout de `resolvePluginFile()` dans `cmd/scriptDecompile.go`, réutilisé par `script import`.

Règles :

| OPCODE sélectionné | Plugin auto-sélectionné |
|---|---|
| `data/CartagraHD.txt` | `data/CartagraHD.py` |
| `data/LB_EN/OPCODE.txt` | `data/LB_EN.py` si présent |
| Plugin déjà fourni via `-p` | aucun override |
| Aucun plugin frère trouvé | comportement existant conservé |

La CLI affiche l'auto-sélection :

```text
[INFO] Auto-selected plugin: data\CartagraHD.py
```

Cette logique protège les workflows GUI aussi, car la GUI appelle toujours la CLI en subprocess.

## Durcissement GUI Dialogue

La détection précédente utilisait des `strings.HasPrefix()` directs après retrait d'un préfixe `labelN:` simple.

Deux limites ont été corrigées :

1. `globalN:` n'était pas retiré, donc une ligne `global2: LOG_BEGIN (...)` pouvait être ignorée par l'extracteur Dialogue.
2. `MESSAGE_CLEAR`, `MESSAGE_WAIT`, etc. commençaient par `MESSAGE` et pouvaient être comptés comme lignes de dialogue alors qu'ils ne contiennent pas de texte traduisible.

La nouvelle détection :

- retire en boucle les préfixes `labelN:` et `globalN:`;
- reconnaît seulement les opcodes exacts `MESSAGE`, `LOG_BEGIN`, `SELECT`;
- exige que le nom d'opcode soit suivi d'un espace, d'une tabulation, d'une parenthèse ou de la fin de ligne.

## Test ajouté

`SourcesGUI-wails/app_dialogue_test.go` vérifie :

- extraction de `LOG_BEGIN` normal;
- extraction de `label1: LOG_BEGIN`;
- extraction de `global2: LOG_BEGIN`;
- extraction de `global3: label4: LOG_BEGIN`;
- non-extraction de `MESSAGE_CLEAR` et `MESSAGE_WAIT`;
- réimport de la colonne cible sur les cinq lignes traduisibles (`LOG_BEGIN`, `MESSAGE`, `SELECT`).

## Fix build Linux GUI

Sous Ubuntu, `wails build -tags webkit2_41` peut échouer pendant l'étape frontend avec :

```text
> frontend@3.1.8 build
> vite build

sh: 1: vite: Permission denied
```

Ce cas arrive quand le shim `node_modules/.bin/vite` existe mais n'a pas le bit exécutable, souvent après copie/extraction d'un dossier `node_modules` depuis Windows ou depuis une archive qui ne préserve pas les permissions Unix.

Le script npm ne lance plus `vite` directement :

```json
"build": "node ./node_modules/vite/bin/vite.js build"
```

Même logique pour `dev` et `preview`. Node ouvre le fichier JavaScript de Vite lui-même, donc le build ne dépend plus du mode exécutable du shim `.bin`.

## Fix extraction AIR : `lstring` UTF-8 vide

Le PAK AIR Steam fourni reproduisait un crash en décompilation :

```text
panic: [seen203] line 6498 (MESSAGE): runtime error: slice bounds out of range
```

La ligne `seen203` contient un `MESSAGE` avec :

- une chaîne japonaise UTF-16 valide;
- une chaîne UTF-8 vide;
- une chaîne chinoise UTF-16 juste après.

Dans ce fichier, la chaîne UTF-8 vide est encodée `00 00 00` : longueur zéro, puis terminateur `00`. L'ancien lecteur avançait seulement de 2 octets sur une `lstring` vide. Le terminateur restait donc dans le flux, et la lecture suivante interprétait les deux mauvais octets comme longueur UTF-16, ce qui produisait une taille impossible et le panic.

Correction :

- `GetParam()` avance maintenant aussi sur le terminateur présent pour les `lstring` vides (`UTF-8`/`ShiftJIS` : `00`, `Unicode` : `00 00`).
- `CodeString()` réécrit ce terminateur pour les `lstring` vides, afin que l'import conserve le format attendu par AIR.

## Validation

- `go test ./... -count=1` depuis `SourcesGUI-wails` : OK.
- `go test ./cmd ./script` : OK.
- `go test ./cmd ./game/operator ./script` : OK.
- `go test ./... -run "TestGetParamEmptyUTF8LStringConsumesTerminator|TestCodeStringEmptyUTF8LStringWritesTerminator"` : OK.
- `go test ./... -run '^$'` depuis la racine : OK.
- `npm run build` depuis `SourcesGUI-wails/frontend` : OK.
- Repack du cas Discord sans `-p` :

```text
[INFO] Auto-selected plugin: data\CartagraHD.py
```

- Redécompilation du PAK repacké : `LOG_BEGIN ("The roar of water fills my ears.")` conservé à la ligne attendue.
- Décompilation du PAK AIR Steam original avec `data\AIR.py` : OK, y compris `seen203`.
- Import des scripts AIR exportés puis redécompilation du PAK reconstruit : OK.

## Compatibilité

- Aucun changement de format `.txt` ou TSV.
- Aucun changement de signature publique.
- Si l'utilisateur fournit explicitement `-p`, ce choix reste prioritaire.
- Si aucun plugin frère n'existe, le fallback existant reste inchangé.

---

# V3.1.9 — CartagraHD ONGOTO fix + multi-goto support + zero-length string dump fix

## Fichiers modifiés

### CLI (lucksystem)
- `data/base/cartagrahd.py` — ajout du handler `ONGOTO` avec parsing N-cibles.
- `script/model.go` — extension du modèle `JumpParam` pour stocker plusieurs cibles de saut par ligne.
- `script/script.go` — `Export()` et `Import()` mis à jour pour itérer sur toutes les cibles d'une ligne ; `Import()` recalcule chaque offset indépendamment.
- `game/operator/util.go` — correction du cas limite chaîne longueur zéro dans le helper de dump.

### Documentation
- `README.md`
- `Fork-CHANGELOG.md`
- `Fork-TECHNICAL.md`

## Contexte

La traduction de CartagraHD nécessitait d'injecter des scripts dont certaines lignes de dialogue précédant des choix avaient grossi. L'outil ré-exportait les scripts correctement, mais les sauts restaient figés car ONGOTO n'était pas reconnu comme opcode à labels recalculables.

En exportant ONGOTO via `UNDEFINED()`, les offsets de branches étaient écrits comme entiers bruts (ex. `65530, 12835`). La phase d'import, ne voyant pas de token `{goto label}`, traitait ces valeurs comme des paramètres littéraux et les réinjait inchangés — quel que soit l'allongement des lignes précédentes. Résultat : les choix en jeu pointaient vers des positions absolues obsolètes.

## Diagnostic des bugs

### Bug 1 — ONGOTO absent de cartagrahd.py

Le fichier `data/base/cartagrahd.py` ne déclarait aucun handler `ONGOTO`. La VM le routait vers `UNDEFINED()`, qui appelait `AllToUint16()` et dumpait les deux octets de chaque offset cible comme entiers indépendants.

Comparaison avec un opcode branching correct (`IFN`) :

| Aspect | IFN (correct) | ONGOTO (avant fix) |
|---|---|---|
| Export | `{goto label_3730}` | `65530, 12835` (bruts) |
| Import | recalcule l'offset | réinjecte les entiers tels quels |
| Résultat après trad. | branches correctes | branches figées |

### Bug 2 — Parser de labels limité à un token par ligne

Le code d'export construisait les labels de saut en cherchant **un seul** token `{goto ...}` par ligne. Pour ONGOTO (N branches), seul le premier token était encodé ; les autres N-1 labels étaient perdus, et l'import ne disposait que d'un seul offset à recalculer sur N.

### Bug 3 — Caractère parasite sur chaîne longueur zéro (util.go)

La fonction de dump de chaînes dans `game/operator/util.go` avançait le curseur d'un octet avant de vérifier la longueur. Pour une entrée de longueur zéro, cela émettait le premier octet de l'entrée suivante comme contenu de la chaîne courante — un caractère parasite dans le fichier texte exporté, susceptible de décaler l'import si la ligne était retouchée.

## Implémentation du fix

### 1. Handler ONGOTO — `data/base/cartagrahd.py`

```python
def ONGOTO(ctx):
    code = ctx.Code()
    n = code.ParamUint16(0)          # nombre de branches
    labels = []
    for i in range(n):
        offset = code.ParamUint16(1 + i)
        labels.append(ctx.GotoLabel(offset))
    ctx.ExportLine(f"ONGOTO ({n}, {', '.join(labels)})")
    ctx.ChanEIP <- 0
```

Le handler lit le compte N puis les N offsets, et les transforme en `{goto label_NNNN}` via `ctx.GotoLabel()`, qui est la même primitive utilisée par `IFN` et `IFY`.

### 2. Multi-goto dans model.go / script.go

**`script/model.go`** — `JumpParam` passe de `Target int` à `Targets []int` pour pouvoir stocker N offsets sur une même ligne.

**`script/script.go`**

Export : le formateur de ligne itère `len(jp.Targets)` fois et émet un token `{goto label_NNNN}` par cible.

Import : le scanner de ligne reconnaît tous les tokens `{goto ...}` présents et recalcule chaque offset cible indépendamment, dans l'ordre :

```go
for i, label := range jp.Targets {
    jp.Targets[i] = resolveLabel(label, lineOffsets)
}
```

Les offsets sont ensuite réinjectés dans les bytes du paramètre dans le même ordre que lors de l'export.

### 3. Fix chaîne longueur zéro — `game/operator/util.go`

```go
// AVANT (bugged)
cursor++           // avance avant vérification
n := data[cursor]  // lit la longueur

// APRÈS (fixed)
n := data[cursor]  // lit la longueur d'abord
if n == 0 {
    cursor++
    continue       // entrée vide, pas de contenu à émettre
}
cursor++
```

### Cas de test — régression ligne 46 allongée

Script de test : ligne 46 de SEEN0100, dialogue original remplacé par une version française ~28 octets plus longue (deux tokens ONGOTO : branches A et B).

| Mesure | Avant trad. | Après trad. (fix) | Après trad. (sans fix) |
|---|---|---|---|
| Offset branche A | 3730 | 3758 | 3730 (figé) |
| Offset branche B | 8104 | 8132 | 8104 (figé) |
| Delta attendu | — | +28 | — |

Avec le fix, les deux offsets sont bien recalculés à +28 octets. Sans le fix, ils restaient aux valeurs pre-traduction.

## Compatibilité

- Aucune signature de fonction publique modifiée.
- Le format d'export est rétrocompatible pour tous les opcodes autres qu'ONGOTO — les scripts déjà traduits d'autres jeux (AIR, Kanon, LB_EN…) ne sont pas affectés.
- Les anciens dumps CartagraHD contenant des ONGOTO en entiers bruts **doivent être ré-extraits** avec le plugin corrigé avant tout réimport.

---

# V3.1.8 — Dedicated Vietnamese font GUI patcher + Latin redraw test mode

## Fichiers modifiés

### CLI / core
- `cmd/root.go` — bump de version CLI vers `2.3.2-yoremi.3.1.8`.

### GUI
- `SourcesGUI-wails/vietnamese_font.go` — workflow AIR / Planetarian SG intégré dans la GUI, avec mode sûr et mode expérimental de redraw latin.
- `SourcesGUI-wails/frontend/src/App.svelte` — ajout de la case `Experimental: redraw Latin alphabet from TTF`, passage du nouveau paramètre au backend et libellés `v3.1.8`.
- `SourcesGUI-wails/frontend/wailsjs/go/main/App.js`
- `SourcesGUI-wails/frontend/wailsjs/go/main/App.d.ts`
- `SourcesGUI-wails/main.go`
- `SourcesGUI-wails/frontend/package.json`
- `SourcesGUI-wails/frontend/package-lock.json`
- `SourcesGUI-wails/frontend/package.json.md5`
- `SourcesGUI-wails/GUI-Windows-README.md`
- `SourcesGUI-wails/GUI-Linux-README.md`

### Documentation
- `README.md`
- `Fork-CHANGELOG.md`
- `Fork-TECHNICAL.md`

## Contexte

Le patch v3.1.7 injectait uniquement les caractères vietnamiens absents et conservait volontairement les glyphes déjà présents dans le jeu. C'était le choix le plus sûr pour éviter les régressions de menu.

Le retour du testeur vietnamien soulève un vrai problème visuel : une phrase vietnamienne peut mélanger des glyphes latins originaux du jeu avec des glyphes vietnamiens nouvellement dessinés depuis la TTF. Si les deux fontes n'ont pas exactement la même baseline ou le même style, un léger désalignement peut rester perceptible.

## Détail du nouveau mode

La GUI propose maintenant une case expérimentale :

```text
Experimental: redraw Latin alphabet from TTF
```

Mode désactivé :

- comportement sûr existant;
- les glyphes déjà présents restent dans leurs cellules originales;
- seuls les caractères vietnamiens manquants sont injectés dans les cellules de fin.

Mode activé :

- les caractères `A-Z` et `a-z` déjà mappés sont redessinés dans leurs cellules originales avec la TTF sélectionnée;
- les caractères vietnamiens du charset demandé qui existaient déjà dans le jeu sont aussi redessinés en place;
- les caractères vietnamiens manquants sont toujours injectés dans les cellules de fin;
- les mappings Unicode ne changent pas pour les lettres latines existantes.

## Pourquoi ne pas append un deuxième alphabet latin ?

Ajouter un second `A-Z/a-z` en fin de charset ne garantit pas que le moteur l'utilise. Comme les lettres latines existent déjà dans la table, le moteur continuera très probablement à lire les index originaux.

Le mode expérimental redessine donc les cellules existantes au lieu d'ajouter des doublons. Cela teste l'hypothèse du testeur sans modifier la logique de mapping du moteur.

## Sorties générées

Les sorties expérimentales ajoutent `_LATIN` au nom du dossier :

```text
FontName_en_GOTHIC1_Y+2
FontName_en_GOTHIC1_LATIN_Y+2
```

Cela permet de comparer le mode sûr et le mode expérimental sans écraser les PAK.

## Tests réalisés

- `go test ./... -run '^$'`
- `go test ./... -run '^$'` depuis `SourcesGUI-wails`
- `npm run build` depuis `SourcesGUI-wails/frontend`
- `wails build` depuis `SourcesGUI-wails`

---

# V3.1.7 — AIR Vietnamese font rebuild / compact PAK fix

## Fichiers modifiés

### CLI / core
- `font/info.go` — préservation du layout AIR `CharNum=100 + CharNum2` lors de l'écriture des tables `info`.
- `font/font.go` — remplacement partiel sans réduction des dimensions d'atlas, copie de l'atlas original puis redraw des cellules remplacées uniquement.
- `czimage/cz2.go` / `czimage/util.go` — recompression CZ2 capable de conserver les tailles brutes de blocs d'origine quand la taille raw totale ne change pas.
- `pak/pak.go` — rebuild PAK compact avec offsets recalculés et troncature explicite à la vraie fin alignée.
- `tools/fontdiag/main.go` — outil diagnostic de round-trip d'une famille de fonte.
- `tools/vietfontpatch/main.go` — outil de patch AIR/Vietnamien avec filtres de slot/famille et réglage vertical.
- `game/runtime/global_goto.go` — correction mineure de formats de logs (`%d` au lieu de `%s`) pour Go vet.

### GUI
- `SourcesGUI-wails/main.go`
- `SourcesGUI-wails/frontend/src/App.svelte`
- `SourcesGUI-wails/frontend/src/dialogue.go` — suppression d'un ancien doublon Go non utilisé; l'implémentation active est dans `app.go`.
- `SourcesGUI-wails/GUI-Windows-README.md`
- `SourcesGUI-wails/GUI-Linux-README.md`

La GUI passe en affichage `v3.1.7`. Aucun changement de workflow n'est nécessaire côté interface : elle continue d'appeler `lucksystem`/`lucksystem.exe` en subprocess. Les corrections de fonte sont donc disponibles dès que la CLI reconstruite est placée à côté de la GUI.

## Contexte

Objectif initial : utiliser le slot anglais d'AIR Steam pour afficher une traduction vietnamienne. Le jeu propose trois slots de langue (anglais/chinois/japonais), mais certains caractères vietnamiens manquaient en jeu malgré la présence partielle de caractères accentués dans les tables de fonte.

Les essais ont montré trois faits importants :

1. Remplacer seulement `FONT__INFO.PAK` ne fait pas crasher AIR.
2. Un round-trip sans changement de `FONT_GOTHIC1.PAK` faisait crasher AIR avant ce patch.
3. Le round-trip `FONTZC_GOTHIC1.PAK` chinois était toléré, ce qui isolait le problème sur la grosse famille Gothic du slot anglais/japonais et sur la manière dont le PAK/CZ2 était réécrit.

## Détail des corrections

### 1. Préservation du layout `CharNum2` — `font/info.go`

AIR encode ses tables de fonte avec `CharNum=100`, suivi d'un champ conditionnel `CharNum2` contenant le nombre réel de glyphes. LuckSystem normalisait `CharNum` en mémoire après lecture, puis écrivait une table différente au moment de l'export.

Un booléen interne `UseCharNum2` mémorise maintenant que le layout d'origine utilisait ce mode. À l'écriture, une copie de la structure est packée avec :

```go
out.CharNum = 100
out.CharNum2 = i.CharNum
```

Le nombre réel de glyphes reste donc inchangé, mais la forme binaire attendue par AIR est conservée.

### 2. Remplacement partiel sans shrink d'atlas — `font/font.go`

L'ancien `ReplaceChars()` recalculait la taille d'image à partir de `CharNum`. Pour AIR, cela pouvait produire une image valide mais différente de l'atlas original attendu par le moteur.

Le patch garde les dimensions existantes si elles sont plus grandes que le minimum calculé. En mode remplacement partiel, l'atlas original est copié dans la nouvelle image et seules les cellules à partir de `startIndex` sont effacées/redessinées. Les glyphes non concernés restent donc byte-stables autant que possible.

### 3. Préservation des blocs CZ2 — `czimage/cz2.go`, `czimage/util.go`

Pour les atlas dont les dimensions ne changent pas, la taille raw totale (`width * height`) reste identique à l'original. Le patch récupère alors les `RawSize` des blocs CZ2 d'origine et recompresse bloc par bloc avec ces mêmes frontières.

```go
if targetRawTotal == len(data) {
    cz.Raw, cz.OutputInfo = Compress2WithRawSizes(data, targetRawSizes)
} else {
    cz.Raw, cz.OutputInfo = Compress2(data, blockSize)
}
```

Cette approche évite de changer la structure logique des blocs quand AIR attend une disposition très proche de l'original.

### 4. Rebuild PAK compact + troncature — `pak/pak.go`

Le crash principal venait du PAK réécrit plus que du charset lui-même. Quand une entrée remplacée était plus petite que l'entrée d'origine, LuckSystem pouvait laisser des trous internes dans le PAK. En mode rebuild, comme `Write()` commençait par copier le fichier source entier, une queue obsolète pouvait aussi rester à la fin du fichier si le résultat compact était plus court.

Le patch force les outils de fonte à utiliser `familyPak.Rebuild = true`, puis `pak.Write()` tronque le writer si celui-ci supporte `Truncate()` :

```go
if p.Rebuild {
    if truncater, ok := w.(interface{ Truncate(int64) error }); ok {
        err = truncater.Truncate(int64(alignedEnd))
    }
}
```

Résultat attendu : offsets recalculés, aucun trou interne, aucune queue de l'ancien PAK.

### 5. Outil diagnostic — `tools/fontdiag`

`fontdiag` permet de réécrire une famille de fonte sans changer le charset :

```bash
go run ./tools/fontdiag <AIR/files> <output-dir> FONT_GOTHIC1.PAK
```

Il sert à distinguer un problème de writer/PAK/CZ2 d'un problème de glyphes. Le round-trip compact de `FONT_GOTHIC1.PAK` ne fait plus crasher AIR.

### 6. Outil patch vietnamien — `tools/vietfontpatch`

`vietfontpatch` automatise le patch AIR :

```bash
go run ./tools/vietfontpatch -slot en -family GOTHIC1 -yoffset 2 <AIR/files> <charset.txt> <font.ttf> <output-dir>
```

Fonctions importantes :

- `-slot all|en|zc` pour limiter la génération au slot voulu.
- `-family all|GOTHIC1|GOTHIC2|GOTHIC3|MINCHO|MODERN` pour itérer rapidement sur une seule famille.
- `-yoffset N` pour ajuster verticalement les glyphes injectés.
- Les caractères déjà présents dans AIR restent mappés vers leur index original.
- Seuls les caractères manquants sont injectés dans les dernières cellules disponibles.

Pour le charset vietnamien testé :

- 134 caractères demandés.
- 32 déjà présents dans AIR.
- 102 injectés.
- Slot anglais/japonais : remplacement à partir de l'index 7091.
- Réglage visuel retenu : `Y+2` sur `FONT_GOTHIC1`.

## Tests réalisés

- `INFO only` : le jeu démarre.
- Round-trip non compact : crash reproduit.
- Round-trip compact `FONT_GOTHIC1` : le jeu démarre.
- Patch vietnamien complet compact : plus de crash et plus de bugs visuels menus.
- Comparaison `Y+1`, `Y+2`, `Y+3` : différences faibles mais réelles; `Y+2` retenu.
- Contrôles binaires :
  - dimensions d'atlas inchangées;
  - tailles brutes des blocs CZ2 inchangées;
  - PAK sans trous internes;
  - mappings vietnamiens présents.

## Compatibilité

- Pas de changement d'API publique du core.
- Les commandes existantes `font edit`, `font extract`, `pak replace`, etc. restent compatibles.
- Les nouveaux outils sous `tools/` sont des utilitaires de release/diagnostic et ne changent pas l'interface Cobra principale.
- La GUI n'embarque pas LuckSystem : elle profite de ces corrections dès que le binaire CLI `3.1.7` est placé à côté d'elle.

---

# V3.1.6 — `font edit` / `font extract` panic fix for AIR & planetarian CZ2 fonts

17/05/2026

## Bug fixed: `Cz2Image.decompress` panics with `index out of range` on round-trip and silently corrupts pixels on load

### Problem

Running `font edit` on the Gothic fonts of AIR and planetarian (and re-extracting the resulting CZ2) crashed with:

```
panic: runtime error: index out of range [2143615] with length 2143615
goroutine 1 [running]:
lucksystem/czimage.(*Cz2Image).decompress
        czimage/cz2.go:69 +0x24d
```

The decompressed alpha buffer was shorter than `Width × Height`, so the inner `for y { for x { pic.SetNRGBA(x, y, cz.ColorPanel[buf[i]]) }}` loop indexed past the end of the slice. Reproduces on every Gothic size from 22 onwards (12 and 16 happened to fit under the threshold described below).

The same root cause was silently corrupting the *load* path too: extracting a Gothic font produced a PNG whose bytes drifted slightly from the source CZ2 (typically a few dozen bytes per file, visually undetectable but byte-different — confirmed by md5sum on the pre- vs. post-patch extract of `ゴシック32`).

### Root cause — two independent bugs in the LZW codec, both in `czimage/lzw.go`

**Bug 1 — slice-aliasing corruption in `decompressLZW2`:**

```go
dataSize := len(data)
data = append(data, []byte{0, 0}...)
```

`Decompress2` slices the full compressed buffer into per-block sub-slices via `compressed[offsetTemp:offset]`. Those sub-slices share the underlying array with the parent, and their *capacity* extends to the end of the parent buffer. So `append(data, 0, 0)` doesn't allocate; it writes two zero bytes directly into the parent at `parent[offset]` and `parent[offset+1]` — i.e. into the **first two bytes of the next block's bitstream**.

Every block after the first was reading a corrupted 16-bit prefix: the LZW code that should have been emitted as the first symbol of the block (the encoder's carry-over byte from the previous block) was overwritten with `00 00`. On `Decompress2(original_file)` the corruption was small (one byte per block boundary, plus dictionary drift of a few bytes). On the `Compress2` → `Decompress2` round-trip used by `font edit`, the corruption compounded across all five blocks and the total decoded length fell short of `W×H`, triggering the panic.

**Bug 2 — silent 18-bit truncation in `compressLZW2`:**

```go
writeBit := func(code uint64) {
    if code > 0x7FFF {
        bitIO.WriteBit(1, 1)
        bitIO.WriteBit(code, 18)  // <-- writes low 18 bits only
    } else { ... }
}
// ... main loop ...
dictionary[entry] = dictionaryCount
dictionaryCount++  // <-- never capped
```

The wire format encodes long codes in 18 bits, so the maximum representable code is `0x3FFFF` (= 262143). The encoder's dictionary, however, was incremented unconditionally. On large blocks (default `0x87BDF` ≈ 555 KiB target compressed size, the value `Compress2` uses when no hint is given) `dictionaryCount` overflows past `0x40000` and assigns codes that no longer fit in 18 bits. When such a code is later emitted, `WriteBit(code, 18)` silently truncates to the low 18 bits, producing a completely different value. The decoder reads that truncated value, finds it in *its* dictionary pointing to a much shorter byte sequence, and the per-block decoded output ends up several bytes shorter than the encoder's `RawSize` claimed.

Per-block traces on `ゴシック32` after Bug 1 was fixed:

```
block[0]: maxEmit=261664  overflows=0   loss=0
block[1]: maxEmit=261978  overflows=0   loss=0
block[2]: maxEmit=262532  overflows=16  loss=179
block[3]: maxEmit=262149  overflows=1   loss=5
block[4]: (last, small)                 loss=0
```

The 184-byte shortfall (179 + 5) matched the gap between the decoded buffer and `W×H` exactly.

### Fix (1 file — CLI)

**`czimage/lzw.go`**

- `decompressLZW2()`: copy the compressed sub-slice into a freshly allocated buffer with explicit `len = dataSize + 2` *before* feeding it to `NewBitIO`. The append never aliases the parent, so the next block's first two bytes stay intact.

  ```go
  padded := make([]byte, dataSize+2, dataSize+2)
  copy(padded, data)
  bitIO := NewBitIO(padded)
  ```

- `compressLZW2()`: freeze the dictionary once it reaches `0x40000` entries — codes already assigned keep being used for lookups, no new entries are added. This is the standard LZW behaviour when no clear-code is available in the wire format. Block sizes don't change in practice (the per-block byte target is unaffected); the only effect is that the encoder stops emitting un-decodable codes on very large blocks.

  ```go
  if dictionaryCount < 0x40000 {
      dictionary[entry] = dictionaryCount
      dictionaryCount++
  }
  ```

### Why this matters

`font edit -r` (redraw current font in a different TTF) and `font edit -c` (append/replace charset) were both unusable on the larger Gothic sizes for Visual Art's/Key Luck Engine games — i.e. exactly the sizes used for in-game dialogue. Any French/accented build that touched the font produced a CZ2 that silently re-loaded with a too-short buffer and crashed at extract or in-game.

Beyond the panic, the silent on-load pixel drift in Bug 1 also meant that any extracted PNG used as a reference (e.g. for diffing two patches, or for hand-pixel-art touch-ups) had a few wrong bytes near block boundaries. After this patch, `extract → compare` is byte-stable.

### Backward compatibility

- No exported function signatures changed.
- CZ2 files produced by the patched encoder remain decodable by the patched decoder; on the round-trip test (alpha bytes → `Compress2` → `Decompress2`) all 13 Gothic sizes (12 → 38) now decode byte-for-byte identical to the input.
- CZ2 files produced by the *unpatched* encoder are decoded correctly by the patched decoder, since the dictionary cap only changes what the encoder emits and the slice-aliasing fix is purely a defensive copy on read.
- The same overflow window exists in `compressLZW`/`Compress` (CZ1/CZ3): `dictionaryCount` is a `uint16` that wraps at 65536, and the default block size of `0xFEFD` (= 65277) keeps codes just under the wraparound for normal-sized images. It has not been observed to fire in practice on Key fonts but should be revisited if a CZ1/CZ3 round-trip ever produces short output.

### Testing

On AIR's Gothic font (`FONT_GOTHIC1.PAK`, 13 sizes from 12 to 38):

- `pak extract` of both `FONT__INFO.PAK` and `FONT_GOTHIC1.PAK`: OK.
- `font extract` on each of the 13 sizes: OK before *and* after the patch (no panic on load), but post-patch PNG md5 differs from pre-patch — the patched extract is the byte-correct one.
- `font edit -r` (redraw with DejaVu Sans) on sizes 12 / 22 / 32 / 38 followed by `font extract` on the result: OK on all four; pre-patch panicked from size 22 upward.
- Round-trip `Compress2(data) → Decompress2 → data'` on all 13 sizes: byte-exact on every size.
- Full `Cz2Image.Import(PNG) → Cz2Image.Write → LoadCzImage → GetImage` chain (the exact path `font edit` uses) on all 13 sizes: dimensions and decode succeed on every size.

---

# V3.1.5 — Amélioration du reporting d'erreurs à l'import de scripts et suppression du log raw-bytes

## Fichiers modifiés

### CLI (lucksystem)
- `script/script.go` — `Import()` : messages d'erreur enrichis avec nom du script et numéro de ligne ; détection des lignes excédentaires en fin de fichier ; `SetOperateParams()` : assertions de type sécurisées avec `ok`-check et messages d'erreur contextuels ; `CodeParamsToBytes()` : log des raw bytes déplacé de `V(4)` à `V(8)`
- `game/VM/vm.go` — `Run()` : ajout d'un `defer/recover` pour capturer les panics et les reformater avec le contexte du script (nom, ligne, opcode)
- `game/operator/opcode.go` — `SetOperateParams()` : propagation de l'erreur retournée par `script.SetOperateParams()` (était ignorée avec `_ =`)

## Contexte

Lors de la traduction de Kanon, un retour à la ligne accidentel dans un dialogue (entre `autres` et `❞` dans seen110.txt ligne 1137) a créé une ligne excédentaire dans le fichier. LuckSystem lit exactement N lignes (une par opcode du script binaire), donc toutes les lignes suivantes étaient décalées d'un rang. Le décalage provoquait un panic Go cryptique sur un SELECT/IFN, sans aucune indication du fichier ou de la ligne fautive :

```
panic: interface conversion: interface {} is *script.JumpParam, not string
```

Le diagnostic nécessitait une recherche manuelle dans 3000+ lignes de script avec un diff entre version originale et traduite.

## Détail des corrections

### 1. Détection des lignes excédentaires — `Import()`

Après avoir lu les N lignes attendues, `Import()` tente de lire une ligne supplémentaire. Si elle existe et n'est pas vide, l'erreur est signalée immédiatement :

```
[seen110] file has 1 extra line(s) beyond expected 3206 (check for stray newlines in translated text)
```

Cela attrape la cause la plus courante (un `\n` parasite dans un texte traduit) avant même que l'import ne tente de recompiler les opcodes.

### 2. Assertions de type sécurisées — `SetOperateParams()`

Les trois casts `code.Params[i].(string)` dans la boucle de conversion de types (`byte`, `uint16`, `uint32`) et le cast dans la boucle de merge (`*StringParam`) étaient des assertions non vérifiées. Si le paramètre importé n'était pas du type attendu (à cause du décalage de lignes), Go faisait un panic avec un message générique.

Chaque assertion est maintenant un `str, ok := code.Params[pi].(string)` avec un message d'erreur contextuel :

```
[seen110] line 1137 (MESSAGE): parameter 2 type mismatch: expected string, got *script.JumpParam
(likely a stray newline in the script file shifted all lines)
```

### 3. Recover au niveau VM — `Run()`

Un `defer/recover` dans `VM.Run()` capture tout panic non géré pendant l'exécution d'un script et le reformate avec le nom du script, l'index de la ligne et l'opcode courant :

```go
defer func() {
    if r := recover(); r != nil {
        panic(fmt.Sprintf("[%s] line %d (%s): %v", scriptName, codeIndex+1, opStr, r))
    }
}()
```

### 4. Propagation d'erreur — `opcode.go`

`SetOperateParams()` dans `opcode.go` ignorait le retour d'erreur de `script.SetOperateParams()` avec `_ =`. L'erreur est maintenant vérifiée et propagée via `panic(err)`, permettant au recover de la capturer et de l'afficher avec le contexte.

### 5. Suppression du log raw-bytes — `CodeParamsToBytes()`

Le log à `V(4)` dans `CodeParamsToBytes()` dumpait les tableaux d'octets complets (paramètres + RawBytes) pour chaque opcode dont la taille changeait après import. Comme chaque ligne traduite a une taille différente de l'original, ce log se déclenchait sur **chaque MESSAGE, SELECT, LOG_BEGIN** traduit, produisant des milliers de lignes de nombres bruts dans la console. Ce volume rendait impossible la lecture des vrais messages d'erreur.

Le log est déplacé à `V(8)` avec un format réduit (`MESSAGE: size 120 -> 145`) pour un diagnostic bas-niveau si nécessaire.

## Compatibilité

- Aucune signature de fonction modifiée
- Aucune nouvelle dépendance
- Format d'export/import des scripts inchangé
- Sortie PAK identique
- Le log `V(4)` est désormais silencieux sur les changements de taille attendus ; `V(8)` restaure le détail complet

---

# V3.1.4 — Patch 1 : Résolution des imports plugins et fix du crash nil-module

## Fichiers modifiés

### CLI (lucksystem)
- `game/operator/plugin.go` — `NewPlugin()` : résolution absolue du chemin + ajout du dossier plugin à `sys.path` + correction de `CurDir` ; `Init()` et `UNDEFINED()` : nil-guard sur `g.module` ; nouveau log d'erreur lisible en cas d'échec de chargement

## Contexte

Le décompilateur de scripts plantait avec un panic Go (`nil pointer dereference`) sur tous les jeux dont le plugin Python utilise des imports de type package (`from base.xxx import *`). Seuls AIR (inliné en patch 7) et les jeux à opérateur Go (LB_EN, SP) fonctionnaient. Le panic masquait l'erreur Python réelle (`FileNotFoundError: 'Failed to resolve "base/kanon"'`) derrière une stack trace Go, rendant le diagnostic difficile.

## Architecture des plugins Python

Le dossier `data/` mélange deux types de fichiers :

```
data/
├── KANON.txt              ← définitions OPCODE
├── KANON.py               ← plugin (point d'entrée)
├── AIR.txt
├── AIR.py                 ← plugin inliné (pas d'import base/)
├── ...
└── base/                  ← modules partagés
    ├── kanon.py           ← importé par KANON.py
    ├── air.py
    └── ...
```

`KANON.py` commence par :

```python
import core
from base.kanon import *
```

L'import `from base.kanon import *` exige que le dossier contenant `base/` soit dans `sys.path` au moment où gpython résout l'import.

## Diagnostic des deux bugs

### Bug 1 — `sys.path` mal configuré dans `NewPlugin()`

Code original :

```go
func NewPlugin(file string) *Plugin {
    p := &Plugin{
        file: file,
        ctx: py.NewContext(py.ContextOpts{
            SysPaths: []string{"."},        // ← cwd du process, pas du plugin
        }),
    }
    var err error
    p.module, err = py.RunFile(p.ctx, p.file, py.CompileOpts{
        CurDir: "/",                        // ← invalide sous Windows
    }, nil)
    ...
}
```

Deux problèmes :
1. `SysPaths: []string{"."}` → gpython cherche `base/kanon.py` dans le **cwd du process** (généralement le dossier d'où `lucksystem.exe` a été lancé), pas dans le dossier du plugin (`data/`)
2. `CurDir: "/"` → la racine du système ; sous Windows c'est invalide, sous Linux c'est inutile

Conséquence : l'import échoue sauf si l'utilisateur lance lucksystem depuis le dossier `data/` lui-même — ce qui n'arrive jamais en pratique (la GUI lance depuis le dossier du binaire, et la CLI est typiquement lancée depuis le dossier de travail du patch).

### Bug 2 — Pas de nil-check sur `g.module` après échec

Code original :

```go
p.module, err = py.RunFile(p.ctx, p.file, ...)
if err != nil {
    py.TracebackDump(err)               // ← log uniquement, pas de return
}
return p                                // ← retourne *Plugin avec module == nil
```

Puis dans `Init()` :

```go
func (g *Plugin) Init(ctx *runtime.Runtime) {
    ctx.Init(charset.ShiftJIS, charset.Unicode, true)
    pluginContext.ctx = ctx
    call, ok := g.module.Globals["Init"] // ← PANIC si g.module == nil
    ...
}
```

Le panic se produit ligne 40 de `plugin.go`, en aval de l'erreur Python, ce qui masque la cause réelle.

## Implémentation du fix

### Diff conceptuel

```diff
+import (
+    "fmt"
+    "path/filepath"
+    ...
+)

 func NewPlugin(file string) *Plugin {
+    absFile, err := filepath.Abs(file)
+    if err != nil {
+        absFile = file
+    }
+    pluginDir := filepath.Dir(absFile)
+
     p := &Plugin{
-        file: file,
+        file: absFile,
         ctx: py.NewContext(py.ContextOpts{
-            SysPaths: []string{"."},
+            SysPaths: []string{pluginDir, "."},
         }),
     }
-    var err error
     p.module, err = py.RunFile(p.ctx, p.file, py.CompileOpts{
-        CurDir: "/",
+        CurDir: pluginDir,
     }, nil)
     if err != nil {
         py.TracebackDump(err)
+        fmt.Printf("[ERROR] Failed to load plugin %q: %v\n", p.file, err)
     }
     return p
 }

 func (g *Plugin) Init(ctx *runtime.Runtime) {
     ctx.Init(charset.ShiftJIS, charset.Unicode, true)
     pluginContext.ctx = ctx
+    if g.module == nil {
+        return
+    }
     call, ok := g.module.Globals["Init"]
     ...
 }

 func (g *Plugin) UNDEFINED(ctx *runtime.Runtime, opcode string) engine.HandlerFunc {
+    if g.module == nil {
+        return func() { ctx.ChanEIP <- 0 }
+    }
     if strings.HasPrefix(opcode, "0x") {
     ...
 }
```

### Choix de design

| Décision | Raison |
|---|---|
| `SysPaths: [pluginDir, "."]` (plugin en premier) | Priorité au dossier du plugin pour les imports `base/` ; `"."` conservé en fallback pour rétrocompat |
| `filepath.Abs()` avec fallback gracieux | Garantit un chemin absolu pour `CurDir` même si l'utilisateur passe un chemin relatif ; ne casse jamais si la résolution échoue |
| `CurDir: pluginDir` (au lieu de `"/"`) | Cohérent avec le `sys.path` ; valide sous Windows et Linux |
| `fmt.Printf` en plus de `py.TracebackDump` | Le traceback gpython est verbeux et peut être ignoré ; le `[ERROR]` une-ligne est immédiatement visible dans la GUI et la console |
| Nil-guard `return` (au lieu de panic) | Permet à l'utilisateur de voir l'erreur Python plutôt qu'une stack trace Go ; le VM continue (mais ne fait rien d'utile) |
| Pas de marqueur `PATCH YOREMI` | Code prêt pour merge upstream chez wetor |

### Pourquoi conserver `"."` dans `SysPaths`

Théoriquement le dossier du plugin suffit. Mais certaines configurations historiques de wetor (cf. `game_test.go`) utilisent des chemins absolus complets et s'attendaient peut-être à pouvoir trouver des modules dans le cwd. Garder `"."` en deuxième position préserve cette possibilité sans interférer avec la nouvelle résolution.

## Validation

### Avant le fix
```
$ lucksystem.exe script decompile -s SCRIPT.PAK -p data/KANON.py -g KANON ...
[INFO] Using game: KANON (from --game flag)
Traceback (most recent call last):
  File "data/KANON.py", line 2, in <module>
FileNotFoundError: 'Failed to resolve "base/kanon"'
panic: runtime error: invalid memory address or nil pointer dereference
        game/operator/plugin.go:40 +0x82
```

### Après le fix (cas nominal)
```
$ lucksystem.exe script decompile -s SCRIPT.PAK -p data/KANON.py -g KANON ...
[INFO] Using game: KANON (from --game flag)
scriptExtract called
[décompilation normale...]
```

### Après le fix (cas d'erreur Python — ex. plugin avec syntaxe cassée)
```
$ lucksystem.exe script decompile -s SCRIPT.PAK -p data/BROKEN.py -g BROKEN ...
[INFO] Using game: BROKEN (from --game flag)
Traceback (most recent call last):
  File "data/BROKEN.py", line 5, in <module>
SyntaxError: invalid syntax
[ERROR] Failed to load plugin "C:\...\data\BROKEN.py": ...
[le VM continue mais ne fait rien — pas de panic Go]
```

## Jeux concernés

Tous les jeux dont le plugin utilise `from base.xxx import *` :
- Kanon
- HARMONIA
- LOOPERS
- LUNARiA
- PlanetarianSG
- CartagraHD

AIR n'était pas affecté car son plugin avait été inliné en patch 7. LB_EN et SP n'étaient pas affectés car ils utilisent un opérateur Go, pas de plugin Python.

## Compatibilité upstream

Le patch est rédigé pour merge direct dans le dépôt de wetor :
- Aucun marqueur `PATCH YOREMI`
- Commentaires en anglais, orientés mainteneur
- Signatures publiques inchangées
- Aucune nouvelle dépendance externe (`path/filepath` est stdlib)
- Comportement antérieur préservé via le fallback `"."` dans `SysPaths`

---

# V3.1.3 — Patch 3 : GUI — Détection automatique des presets de jeu depuis data/

## Fichiers modifiés

### GUI (LuckSystemGUI)
- `app.go` — ajout `GamePreset` struct + `ScanGameData()`, import `sort`
- `frontend/src/App.svelte` — import `ScanGameData`, variables `gamePresets`/`selectedPreset`, dropdown dynamique dans Decompile/Compile, rescan au changement de chemin lucksystem
- `frontend/wailsjs/go/main/App.js` — binding `ScanGameData()`
- `frontend/wailsjs/go/main/App.d.ts` — déclaration TypeScript

## Contexte

Patch 2 introduisait un dropdown statique avec seulement LB_EN / SP / Auto-detect. Or le dossier `data/` contient les fichiers OPCODE/plugin de 9 jeux (AIR, CartagraHD, HARMONIA, KANON, LB_EN, LOOPERS, LUNARiA, PlanetarianSG, SP). L'utilisateur devait manuellement parcourir les fichiers pour chaque jeu.

## Structure du dossier data/

```
data/
├── AIR.txt              ← OPCODE (racine)
├── AIR.py               ← plugin Python
├── CartagraHD.txt
├── CartagraHD.py
├── HARMONIA.txt
├── HARMONIA.py
├── KANON.txt
├── KANON.py
├── LB_EN/
│   └── OPCODE.txt       ← OPCODE (sous-dossier)
├── LOOPERS.txt
├── LOOPERS.py
├── LUNARiA.txt
├── LUNARiA.py
├── PlanetarianSG.txt
├── PlanetarianSG.py
├── SP/
│   └── OPCODE.txt       ← OPCODE (sous-dossier)
├── SP.py                ← plugin Python (au niveau racine)
└── base/                ← modules Python internes (EXCLU du scan)
    ├── air.py
    ├── cartagrahd.py
    └── ...
```

Deux conventions coexistent :
- Jeux avec plugin Python : `data/GAME.txt` + `data/GAME.py` (AIR, KANON, HARMONIA, LOOPERS, LUNARiA, PlanetarianSG, CartagraHD)
- Jeux avec opérateur Go uniquement : `data/GAME/OPCODE.txt` (LB_EN, SP — SP a aussi un plugin)

## Implémentation : ScanGameData()

```go
type GamePreset struct {
    Name       string `json:"name"`       // "AIR", "LB_EN", etc.
    OpcodeFile string `json:"opcodeFile"` // Chemin absolu vers le .txt
    PluginFile string `json:"pluginFile"` // Chemin absolu vers le .py (peut être vide)
    GameFlag   string `json:"gameFlag"`   // Valeur pour le flag -g
}

func (a *App) ScanGameData() []GamePreset {
    dataDir = filepath.Dir(a.lucksystem) + "/data"

    // 1) Scan des sous-dossiers (LB_EN/, SP/)
    //    Pour chaque sous-dossier (sauf base/), cherche les .txt
    //    → GamePreset{Name: "LB_EN", OpcodeFile: ".../data/LB_EN/OPCODE.txt", ...}

    // 2) Scan des .txt à la racine (AIR.txt, KANON.txt...)
    //    → GamePreset{Name: "AIR", OpcodeFile: ".../data/AIR.txt", ...}

    // Pour chaque preset : vérifie l'existence de data/GAME.py → PluginFile

    // Tri alphabétique par nom
    sort.Slice(presets, ...)
}
```

### Résultat du scan sur data/

| Preset | OpcodeFile | PluginFile | GameFlag |
|---|---|---|---|
| AIR | `data/AIR.txt` | `data/AIR.py` | AIR |
| CartagraHD | `data/CartagraHD.txt` | `data/CartagraHD.py` | CartagraHD |
| HARMONIA | `data/HARMONIA.txt` | `data/HARMONIA.py` | HARMONIA |
| KANON | `data/KANON.txt` | `data/KANON.py` | KANON |
| LB_EN | `data/LB_EN/OPCODE.txt` | *(aucun)* | LB_EN |
| LOOPERS | `data/LOOPERS.txt` | `data/LOOPERS.py` | LOOPERS |
| LUNARiA | `data/LUNARiA.txt` | `data/LUNARiA.py` | LUNARiA |
| PlanetarianSG | `data/PlanetarianSG.txt` | `data/PlanetarianSG.py` | PlanetarianSG |
| SP | `data/SP/OPCODE.txt` | `data/SP.py` | SP |

### Frontend : dropdown dynamique

Le dropdown "Game preset" remplace le dropdown statique LB_EN/SP/Auto-detect. Il est affiché uniquement si `gamePresets.length > 0`. Chaque entrée montre `(plugin)` si un fichier .py est associé.

La sélection d'un preset appelle `applyPreset()` qui remplit automatiquement les champs `opcodeFile`, `pluginFile` et `gameName`. Le mode "— Manual —" vide les champs et laisse l'utilisateur parcourir manuellement.

Les boutons "Select" manuels restent disponibles et réinitialisent `selectedPreset = ''` en cas d'override.

Les presets sont re-scannés quand l'utilisateur change le chemin lucksystem via "Locate".

---

# V3.1.3 — Patch 2 : Flag `--game` / `-g` pour forcer le type de jeu (CLI + GUI)

## Fichiers modifiés

### CLI (lucksystem)
- `cmd/script.go` — ajout `ScriptGameName` + flag persistant `--game`/`-g`
- `cmd/scriptDecompile.go` — `resolveGameName()` : priorité flag > auto-detect > Custom ; `detectGameName()` étendu avec Strategy 2 (recherche dans tout le chemin)
- `cmd/scriptImport.go` — utilise `resolveGameName()` partagé, suppression logique dupliquée et import `fmt` inutilisé

### GUI (LuckSystemGUI)
- `app.go` — paramètre `gameName` ajouté à `ScriptDecompile()` et `ScriptCompile()`, passé en `-g` si non vide
- `frontend/src/App.svelte` — variable `gameName`, dropdown Game dans les formulaires Decompile/Compile
- `frontend/wailsjs/go/main/App.js` — signatures mises à jour (6 args → 7 pour ScriptCompile, 5 → 6 pour ScriptDecompile)
- `frontend/wailsjs/go/main/App.d.ts` — déclarations TypeScript mises à jour

## Problème résolu

Sous Linux, l'auto-détection du GameName depuis le chemin OPCODE (Patch 1) ne fonctionnait que si le dossier parent s'appelait exactement `LB_EN` ou `SP`. Si le fichier OPCODE était placé dans un dossier arbitraire (ex: `~/Bureau/OPCODE.txt`), le jeu retombait en "Custom" → opérateur générique → MESSAGE en codepoints bruts.

## Implémentation CLI

### Nouveau flag persistant (cmd/script.go)
```go
var ScriptGameName string
scriptCmd.PersistentFlags().StringVarP(&ScriptGameName, "game", "g", "",
    "Game name (e.g. LB_EN, SP). Overrides auto-detection from OPCODE path")
```

### resolveGameName() (cmd/scriptDecompile.go)
```go
func resolveGameName() string {
    // Priority 1: Explicit --game flag (always wins)
    if ScriptGameName != "" {
        return ScriptGameName
    }
    // Priority 2: Auto-detect from OPCODE path
    if ScriptPlugin == "" && ScriptOpcode != "" {
        gameName := detectGameName(ScriptOpcode)
        if gameName != "Custom" { return gameName }
    }
    return "Custom"
}
```

### detectGameName() étendu — 2 stratégies
```go
func detectGameName(opcodePath string) string {
    knownGames := []string{"LB_EN", "SP"}

    // Strategy 1: Check parent directory (original — most precise)
    dir := filepath.Dir(opcodePath)
    name := filepath.Base(dir)
    for _, g := range knownGames {
        if strings.EqualFold(name, g) { return g }
    }

    // Strategy 2: Search anywhere in path (NEW — catches LB_EN in any position)
    normalizedPath := filepath.ToSlash(opcodePath)
    upperPath := strings.ToUpper(normalizedPath)
    for _, g := range knownGames {
        if strings.Contains(upperPath, strings.ToUpper(g)) { return g }
    }

    return "Custom"
}
```

### Cas testés

| Scénario | Résultat |
|---|---|
| `-O /tmp/opcode_plain/OPCODE.txt` (pas de LB_EN dans chemin) | `Custom` (bug reproduit) |
| `-O /tmp/opcode_plain/OPCODE.txt -g LB_EN` | `LB_EN` (flag explicite) |
| `-O /tmp/LB_EN/OPCODE.txt` | `LB_EN` (Strategy 1 : parent dir) |
| `-O /tmp/project_LB_EN_scripts/opcodes/OPCODE.txt` | `LB_EN` (Strategy 2 : dans le chemin) |

## Implémentation GUI

### Backend (app.go)
```go
// Signatures modifiées — ajout du paramètre gameName
func (a *App) ScriptDecompile(pakFile, opcodeFile, pluginFile, charsetStr, outputDir, gameName string) string {
    // ...
    if gameName != "" {
        args = append(args, "-g", gameName)
    }
}

func (a *App) ScriptCompile(pakFile, opcodeFile, pluginFile, charsetStr, importDir, outputPak, gameName string) string {
    // même ajout de -g
}
```

### Frontend (App.svelte)
Dropdown "Game" ajouté entre Plugin et Charset dans les deux formulaires, avec les options Auto-detect / LB_EN / SP. La variable `gameName` est passée aux appels `ScriptDecompile()` et `ScriptCompile()`.

---

# V3.1.3 — Patch 1 : Correction auto-détection GameName (scripts LB_EN/SP)

## Fichiers modifiés
- `cmd/scriptDecompile.go` — ajout `detectGameName()` + remplacement `GameName: "Custom"` → dynamique
- `cmd/scriptImport.go` — même auto-détection via `detectGameName()`

## Contexte : architecture opérateur/VM

Le système de décompilation de scripts fonctionne avec des **opérateurs** spécifiques à chaque jeu :

```
vm.go NewVM() — switch sur GameName :
  "LB_EN" → operator.NewLB_EN()    ← MESSAGE(), SELECT(), BATTLE(), TASK(), SAYAVOICETEXT(), VARSTR_SET()
  "SP"    → operator.NewSP()       ← MESSAGE(), SELECT()
  autre   → operator.NewGeneric()  ← IFN, IFY, GOTO, JUMP, EQU... mais pas MESSAGE
```

Chaque opérateur définit des méthodes Go correspondant aux opcodes du jeu. La VM utilise la réflexion (`reflect.ValueOf(vm.Operate).MethodByName(opname)`) pour dispatcher chaque opcode vers la bonne méthode. Si la méthode n'existe pas, `UNDEFINED()` est appelé en fallback.

L'opérateur `LB_EN.go` contient le parsing complet de MESSAGE :
```go
func (g *LB_EN) MESSAGE(ctx *runtime.Runtime) engine.HandlerFunc {
    // ...
    next = GetParam(code.ParamBytes, &msgStr_jp, next, 0, ctx.TextCharset)
    next = GetParam(code.ParamBytes, &msgStr_en, next, 0, ctx.TextCharset)
    // GetParam → DecodeString() → charset.ToUTF8(Unicode, bytes) → texte lisible
}
```

## Bug : GameName jamais détecté

### Flux avant patch
```go
// cmd/scriptDecompile.go (AVANT)
g := game.NewGame(&game.GameOptions{
    GameName: "Custom",        // ← TOUJOURS "Custom", même avec -O data/LB_EN/OPCODE.txt
    // ...
})
```

Résultat : `NewVM()` ne matche ni `"LB_EN"` ni `"SP"` → `NewGeneric()` → MESSAGE n'est pas défini → `UNDEFINED()` → `AllToUint16()` → codepoints bruts :
```
MESSAGE (0, 12502, 12523, 12523, 12523, 12523, 8230, ...)
         ↑   ↑ブ    ↑ル    ↑ル    ↑ル    ↑ル    ↑…
```

### Flux après patch
```go
// cmd/scriptDecompile.go (APRÈS)
gameName := "Custom"
if ScriptPlugin == "" && ScriptOpcode != "" {
    gameName = detectGameName(ScriptOpcode)
}
g := game.NewGame(&game.GameOptions{
    GameName: gameName,        // ← "LB_EN" détecté depuis le chemin OPCODE
    // ...
})
```

## Implémentation de detectGameName()

```go
func detectGameName(opcodePath string) string {
    if opcodePath == "" {
        return "Custom"
    }
    dir := filepath.Dir(opcodePath)       // "data/LB_EN/OPCODE.txt" → "data/LB_EN"
    name := filepath.Base(dir)            // "data/LB_EN" → "LB_EN"

    knownGames := []string{"LB_EN", "SP"}
    for _, g := range knownGames {
        if strings.EqualFold(name, g) {   // comparaison insensible à la casse
            return g
        }
    }
    return "Custom"
}
```

### Cas testés

| Chemin OPCODE | `filepath.Dir()` | `filepath.Base()` | Résultat |
|---|---|---|---|
| `data/LB_EN/OPCODE.txt` | `data/LB_EN` | `LB_EN` | **LB_EN** |
| `data\LB_EN\OPCODE.txt` | `data\LB_EN` | `LB_EN` | **LB_EN** |
| `C:\...\data\LB_EN\OPCODE.txt` | `C:\...\data\LB_EN` | `LB_EN` | **LB_EN** |
| `data/SP/OPCODE.txt` | `data/SP` | `SP` | **SP** |
| `data/AIR.txt` | `data` | `data` | Custom (pas de match → plugin `.py` utilisé) |
| `` (vide) | — | — | Custom |

### Garde : priorité du plugin
```go
if ScriptPlugin == "" && ScriptOpcode != "" {
    gameName = detectGameName(ScriptOpcode)
}
```
Si un plugin `.py` est fourni (`-p data/AIR.py`), l'auto-détection est court-circuitée. Le plugin est toujours prioritaire car c'est lui qui fournit l'opérateur via gpython, indépendamment du GameName.

### Note sur le patch 15
Le patch 15 (v3.1) documentait l'auto-détection comme implémentée, mais les fichiers livrés contenaient encore `GameName: "Custom"`. Le fallback `NewGeneric()` ajouté au patch 15 empêchait le crash nil pointer (ce qui était l'objectif principal), mais ne résolvait pas le décodage des chaînes dans MESSAGE. Ce patch complète le travail.

### Portée
Affecte LB_EN et SP (jeux avec opérateur Go natif). Les jeux utilisant des plugins Python (AIR, LOOPERS, KANON, HARMONIA, etc.) ne sont pas affectés car le plugin crée son propre opérateur indépendamment du GameName.

---

# V3.1.2 — Patch 1 : Correction séparateurs de chemins PAK (Windows)

## Fichiers modifiés
- `pak/pak.go` — `path.Base`/`path.Join` → `filepath.Base`/`filepath.Join` + fuite err/fd

## Bug 1 : crash `pak replace` mode dossier — `path.Base` vs `filepath.Base`

### Contexte
La commande `pak replace` en mode dossier (`-i <folder>`) utilise `utils.GetDirFileList()` qui appelle `filepath.Walk()` pour lister les fichiers. Sous Windows, les chemins retournés utilisent `\` comme séparateur.

### Mécanisme du crash
```go
// pak.go ligne 532 (original)
name := path.Base(file)
// file = "C:\Users\jeuxpc\Desktop\WORK\CG FR\OTHCG\Nouveau dossier\msg_01k_en"
// path.Base (package "path", POSIX) ne reconnaît que '/' comme séparateur
// → name = "C:\Users\jeuxpc\Desktop\WORK\CG FR\OTHCG\Nouveau dossier\msg_01k_en"
//   (chemin complet retourné tel quel !)

p.CheckName(name)           // → false (aucun fichier PAK ne porte ce nom)
id, err = strconv.Atoi(name) // → strconv.Atoi("C:\Users\...") → erreur
glog.V(2).Infof("Skip File: %s\n", name)  // → skip
continue
// ... après le dernier fichier, la boucle se termine
// → return err  ← err contient encore l'erreur strconv.Atoi du dernier skip
```

Le `return err` en ligne 559 propage l'erreur au lieu de `nil` car `err` est la variable du scope externe, écrasée par `strconv.Atoi`.

### Stack trace
```
F0226 17:47:57.895715 pakReplace.go:38] strconv.Atoi: parsing "C:\Users\...\msg_01k_en": invalid syntax
```
Le `glog.Fatalln(err)` dans `pakReplace.go:38` capture l'erreur retournée par `p.Import()`.

### Fix
```go
// AVANT (bugged)
name := path.Base(file)         // POSIX seulement
fs, _ := os.Open(file)          // erreur ignorée, fd jamais fermé si skip
id, err = strconv.Atoi(name)    // écrase err du scope externe

// APRÈS (fixed)
name := filepath.Base(file)     // séparateur natif OS
fs, openErr := os.Open(file)    // erreur gérée
if openErr != nil {
    glog.V(2).Infof("Skip File (open error): %s — %v\n", name, openErr)
    continue
}
// ...
id, parseErr := strconv.Atoi(name)  // variable locale, pas de fuite
if parseErr != nil {
    glog.V(2).Infof("Skip File: %s\n", name)
    fs.Close()                       // fd fermé avant continue
    continue
}
```

## Bug 2 : corruption CZ via fichiers liste à chemins mixtes — `path.Join` vs `filepath.Join`

### Contexte
La commande `pak extract --all` génère un fichier liste (txt) avec un chemin par ligne :
```
name:aug_01,C:\Users\jeuxpc\Desktop\WORK\OTHCG_extracted/aug_01
```

Le `/` en fin de chemin vient de `path.Join()` (POSIX) utilisé dans `Export()` lignes 412/415, alors que le préfixe du chemin utilise `\` (Windows natif via `filepath.Abs()`).

### Mécanisme de la corruption
Lors du `pak replace -l` avec ce fichier liste, `os.Open(mixedPath)` réussit (Windows tolère les `/`), mais le matching avec les entrées PAK produit des incohérences subtiles dans le calcul des offsets lors du rebuild, corrompant les données des fichiers voisins non-remplacés.

### Fix
```go
// AVANT
file = path.Join(dir, e.Name)              // → "C:\...\extracted/aug_01" (mixte)

// APRÈS
file = filepath.Join(dir, e.Name)           // → "C:\...\extracted\aug_01" (natif)
```

### Bugs secondaires corrigés

**Fuite de descripteur de fichier** : `fs, _ := os.Open(file)` était appelé avant toute vérification. Si le fichier était skippé via `continue`, le fd n'était jamais fermé → fuite de ressources proportionnelle au nombre de fichiers skippés.

**Import `"path"` inutile** : Après remplacement de tous les `path.X` par `filepath.X`, l'import `"path"` a été supprimé.

### Portée
Affecte **uniquement Windows** — sur Linux/macOS, `path.Base` et `filepath.Base` produisent le même résultat car le séparateur est `/` dans les deux cas. Le bug était présent depuis l'écriture originale de pak.go par wetor (toutes les versions).

---

# V3.1.1 — Patch 1 : Réduction verbosité warnings opcodes indéfinis

## Fichiers modifiés
- `game/operator/undefined_operate.go` — remplacement logging per-opcode par compteur silencieux + résumé
- `cmd/scriptDecompile.go` — appel résumé après RunScript()
- `cmd/scriptImport.go` — même appel résumé

## Problème : fausse boucle infinie lors de la décompilation LB_EN

### Contexte
La méthode `UNDEFINED()` dans `undefined_operate.go` est appelée par la VM pour chaque opcode non reconnu par l'opérateur du jeu. Pour LB_EN, 1 461 opcodes visuels/audio (HAIKEI_SET, INIT, DRAW, WAIT, BGM, SE, etc.) ne sont pas implémentés et transitent tous par `UNDEFINED()`.

### Mécanisme du problème
```go
func (g *LucaOperateUndefined) UNDEFINED(ctx *runtime.Runtime, opcode string) engine.HandlerFunc {
    glog.V(5).Infoln(ctx.CIndex, "Operation不存在", opcode)  // ← 1461 appels
    // ...
}
```

Chaque appel à `glog.V(5).Infoln()` produit une ligne de log. Avec 1 461 opcodes indéfinis, cela représente 89% du log total (1 461 lignes sur 1 642). Sur une machine lente ou via la GUI (qui capture stdout en temps réel), le défilement des warnings prend plus de 2 minutes, créant l'illusion d'une boucle infinie.

L'extraction réelle (parsing PAK + exécution VM + export fichiers) ne prend que ~5 secondes.

### Fix

**`game/operator/undefined_operate.go` — opcodeTracker**

Remplacement du logging immédiat par un accumulateur thread-safe :

```go
var undefinedTracker = &opcodeTracker{
    counts: make(map[string]int),
}

type opcodeTracker struct {
    mu     sync.Mutex
    counts map[string]int  // opcode name → occurrence count
    total  int
}

func (t *opcodeTracker) Track(opcode string) {
    t.mu.Lock()
    defer t.mu.Unlock()
    t.counts[opcode]++
    t.total++
}
```

La méthode `Summary()` produit un bloc formaté trié par fréquence décroissante :
```go
func (t *opcodeTracker) Summary() string {
    // Sort by count descending
    // Format: "[INFO] 1461 undefined opcodes skipped (15 unique types):\n"
    //         "  HAIKEI_SET            x312\n"
    //         "  WAIT                  x245\n"
    //         ...
}
```

La fonction exportée `PrintUndefinedOpcodeSummary()` affiche le résumé puis réinitialise le tracker :
```go
func PrintUndefinedOpcodeSummary() {
    summary := undefinedTracker.Summary()
    if summary != "" {
        fmt.Println(summary)
    }
    undefinedTracker.Reset()
}
```

La méthode `UNDEFINED()` ne log plus rien, elle accumule silencieusement :
```go
func (g *LucaOperateUndefined) UNDEFINED(ctx *runtime.Runtime, opcode string) engine.HandlerFunc {
    code := ctx.Code()
    if len(opcode) == 0 {
        opcode = ToString("%X", code.Opcode)
    }
    undefinedTracker.Track(opcode)  // silencieux
    // ... reste du traitement identique
}
```

**`cmd/scriptDecompile.go` et `cmd/scriptImport.go`**

Ajout de l'import `"lucksystem/game/operator"` et appel après `g.RunScript()` :
```go
g.RunScript()
operator.PrintUndefinedOpcodeSummary()  // ← nouveau
g.ExportScript(ScriptExportDir, ScriptNoSubDir)
```

### Thread safety
Le `sync.Mutex` est nécessaire car `UNDEFINED()` peut être appelé depuis plusieurs goroutines si la VM exécute des scripts en parallèle. En pratique, l'exécution actuelle est séquentielle (`RunScript()` itère les scripts un par un), mais la protection est préventive.

### Sortie console résultante
```
[INFO] 1461 undefined opcodes skipped (15 unique types):
  HAIKEI_SET            x312
  WAIT                  x245
  DRAW                  x198
  BGM                   x87
  SE                    x74
  ...
These are non-text opcodes (visual/audio/system) and can be safely ignored for translation work.
```

### Portée
Affecte toute décompilation/import produisant des opcodes indéfinis. Le comportement fonctionnel est identique — seul l'affichage change (1 bloc résumé au lieu de N lignes individuelles).

---

# V3.1 — Patch 1 : Correction décompilation scripts Little Busters EN

## Fichiers modifiés
- `game/operator/generic.go` — **nouveau** : opérateur fallback générique
- `game/VM/vm.go` — nil guard + instanciation fallback
- `cmd/scriptDecompile.go` — auto-détection GameName depuis chemin OPCODE
- `cmd/scriptImport.go` — même auto-détection
- `game/game.go` — validation des entrées scripts + panic recovery

## Bug 1 : nil pointer dereference dans `NewVM()` (vm.go:48)

### Contexte
La commande `script decompile` sans flag `-p` (plugin Python) passe par `scriptDecompile.go` qui construit les options VM avec `GameName: "Custom"`. La chaîne d'appel :

```
scriptDecompile.go → game.LoadGame() → game.load() → VM.NewVM(opts)
                                                          ↓
                                                   switch opts.GameName {
                                                   case "LB_EN": vm.Operate = operator.NewLB_EN()
                                                   case "SP":    vm.Operate = operator.NewSP()
                                                   }
                                                   // "Custom" → aucun case → vm.Operate = nil
                                                   vm.Operate.Init(vm.Runtime)  ← PANIC
```

### Stack trace
```
goroutine 1 [running]:
lucksystem/game/VM.(*VM).NewVM(...)
    game/VM/vm.go:48
lucksystem/game.(*Game).load(...)
    game/game.go:53
lucksystem/cmd.scriptDecompile(...)
    cmd/scriptDecompile.go:26
```

### Fix

**`cmd/scriptDecompile.go` — auto-détection**
```go
func detectGameName(opcodePath string) string {
    if opcodePath == "" { return "Custom" }
    dir := filepath.Dir(opcodePath)
    dirName := strings.ToUpper(filepath.Base(dir))
    knownGames := []string{"LB_EN", "SP"}
    for _, g := range knownGames {
        if dirName == g { return g }
    }
    return "Custom"
}
```
Avec `data\LB_EN\OPCODE.txt` → `filepath.Dir` = `data\LB_EN` → `filepath.Base` = `LB_EN` → match → utilise opérateur LB_EN (MESSAGE, SELECT, BATTLE, TASK, SAYAVOICETEXT, VARSTR_SET, IMAGELOAD, MOVE).

**`game/VM/vm.go` — nil guard**
```go
if vm.Operate == nil {
    glog.Warningf("No game-specific operator for '%s', using generic fallback\n", opts.GameName)
    vm.Operate = operator.NewGeneric()
}
vm.Runtime = runtime.NewRuntime(opts.Mode)
vm.Operate.Init(vm.Runtime)
```

**`game/operator/generic.go` — opérateur générique**
```go
type Generic struct {
    LucaOperateUndefined  // UNDEFINED dump pour opcodes inconnus
    LucaOperateDefault    // IFN, IFY, GOTO, JUMP, FARCALL, GOSUB
    LucaOperateExpr       // EQU, EQUN, ADD, RANDOM
}

func (g *Generic) Init(ctx *runtime.Runtime) {
    ctx.Init(charset.ShiftJIS, charset.Unicode, true)
}
```
Implémente l'interface `api.Operator` (seule méthode requise : `Init`). Les opcodes courants sont gérés par les structs embarquées, les opcodes inconnus sont dumpés via `LucaOperateUndefined`.

## Bug 2 : SEEN8500/SEEN8501 — tables de données parsées comme scripts

### Contexte
SCRIPT.PAK de Little Busters contient 169 entrées dans sa table d'index (2916 slots, dont 169 non-nuls). Parmi elles, SEEN8500 et SEEN8501 ne sont **pas** des scripts mais des tables de données du mini-jeu de baseball.

### Analyse du format PAK
```
SCRIPT.PAK header: 2916 entries, block_size=4, flags=0x200

Script normal (SEEN0513):
  offset=0, length=49052, data: [25 00 5b 01 ...]
  → firstLen = 0x0025 = 37 bytes (longueur de la première CodeLine)

Table de données (SEEN8500):
  offset=17210032, length=7962, data: [00 00 5b 01 ...]
  → firstLen = 0x0000 = 0 (pas un script!)

Table de données (SEEN8501):
  offset=17217996, length=52724, data: [00 00 5b 01 ...]
  → firstLen = 0x0000 = 0 (pas un script!)
```

### Mécanisme du crash
Dans `script.LoadScript()`, le parsing d'une CodeLine lit `Len` (uint16) en premiers 2 octets, puis appelle `restruct.Unpack` avec une taille calculée comme `size = Len - 4`. Avec `Len = 0` :
```
size = uint16(0) - 4 = 65532 (underflow uint16)
→ restruct.Unpack tente de lire 65532 bytes → panic
```

### Fix

**`game/game.go` — validation + recovery**
```go
func isValidScript(data []byte) bool {
    if len(data) < 4 { return false }
    firstLen := binary.LittleEndian.Uint16(data[0:2])
    if firstLen < 4 { return false }  // Minimum CodeLine = 4 bytes (len + opcode + flag)
    return true
}

func safeLoadScript(opts *script.LoadOptions) (scr *script.Script, err error) {
    defer func() {
        if r := recover(); r != nil {
            err = fmt.Errorf("failed to parse script '%s': %v", opts.Entry.Name, r)
            scr = nil
        }
    }()
    scr = script.LoadScript(opts)
    return scr, nil
}
```

Dans `load()` :
```go
if !isValidScript(entry.Data) {
    glog.Warningf("Skipping invalid script entry '%s' (firstLen < 4, likely data table)\n", entry.Name)
    continue
}
scr, loadErr := safeLoadScript(&script.LoadOptions{Entry: entry})
if loadErr != nil {
    glog.Warningf("Skipping script '%s': %v\n", entry.Name, loadErr)
    continue
}
```
Double protection : validation structurelle + panic recovery pour les cas imprévus.

## Résultat extraction Little Busters EN

| Métrique | Valeur |
|----------|--------|
| Entrées PAK | 169 (sur 2916 slots) |
| Scripts valides | 167 |
| Scripts skippés | 2 (SEEN8500, SEEN8501) |
| Scripts exportés | 161 (+ 6 scripts utilitaires : _ARFLAG, _VARSTR, _QUAKE, _SAYAVOICE, _KEYWORD, et scripts sans MESSAGE) |
| Lignes MESSAGE | 102 795 |
| Warnings opcodes | 1 461 (HAIKEI_SET, INIT, DRAW, WAIT, BGM, SE, FARRETURN, END, BTFUNC, KOEP, etc.) |

Les warnings sont des opcodes visuels/audio non implémentés dans l'opérateur LB_EN. Ils n'affectent pas l'extraction du texte — les scripts sont exportés correctement avec toutes les lignes MESSAGE au format bilingue `MESSAGE (id, "日本語", "English")`.

### Portée
Affecte tout jeu LucaSystem sans fichier plugin Python dédié. La protection est double :
1. **Auto-détection** : évite 99% des cas (l'utilisateur spécifie le bon chemin OPCODE)
2. **Generic fallback** : empêche le crash pour tout jeu inconnu (opérateur minimal)
3. **Validation scripts** : protège contre les entrées PAK non-script dans tout jeu

---

# V3 — Patch 3 : Correction import CZ2 (fonts)

## Fichiers modifiés
- `czimage/cz2.go` — `Import()` : gestion correcte du redimensionnement + assertion de type sûre
- `czimage/cz2.go` — ajout de `SetDimensions(w, h uint16)`
- `font/font.go` — `Write()` : synchronisation du `CzHeader` avant `Import()`

## Bug : crash `invalid argument` dans `font edit` (modes append/insert)

### Contexte
`lucksystem font edit` avec les modes `-a` (append) ou `-i N` (insert) modifie une police CZ2 en ajoutant de nouveaux glyphes. La chaîne d'appel complète est :

```
fontEdit.go → LucaFont.Import() → LucaFont.ReplaceChars() → LucaFont.Write()
                                                                     ↓
                                                         CzImage.Import(img, fillSize=true)
                                                                     ↓
                                                              CzImage.Write()
```

### Cause racine (3 bugs imbriqués)

**Bug 1 — Dimensions non synchronisées**
`ReplaceChars()` crée une nouvelle image de dimensions :
```go
imageW := size*100 + 4
imageH := size * int(math.Ceil(float64(f.Info.CharNum) / 100.0))  // augmente si CharNum > old
```
Mais `CzHeader.Width` et `CzHeader.Heigth` conservent les valeurs du fichier original. Lors de l'appel `f.CzImage.Import(img, true)`, ces vieilles dimensions sont utilisées comme cible.

**Bug 2 — Retour nil silencieux dans Cz2Image.Import()**
```go
func (cz *Cz2Image) Import(r io.Reader, fillSize bool) error {
    var err error          // err = nil, jamais assigné sur ce chemin
    // ...
    pic = FillImage(pic, oldWidth, oldHeight)  // tronque la nouvelle image !
    if width != pic.Rect.Size().X || height != pic.Rect.Size().Y {
        return err         // retourne nil — silencieusement
    }
    // Le reste (compression) n'est jamais atteint
    // Raw et OutputInfo restent nil/vides
```
La fonction retourne `nil` (succès apparent) mais `cz.Raw` et `cz.OutputInfo` restent dans leur état initial non-compressé.

**Bug 3 — WriteStruct sur OutputInfo vide**
```go
func (cz *Cz2Image) Write(w io.Writer) error {
    err = WriteStruct(w, &cz.CzHeader, cz.Cz2Header, cz.ColorPanel, cz.OutputInfo)
    // cz.OutputInfo = nil → restruct.Pack → "invalid argument"
```

### Fix

**`czimage/cz2.go` — Import()**
```go
// AVANT : retour silencieux si dimensions différentes
if width != pic.Rect.Size().X || height != pic.Rect.Size().Y {
    glog.V(2).Infof("图片大小不匹配...")
    return err  // err = nil, Raw reste vide → crash dans Write()
}

// APRÈS : mise à jour du header pour accepter les nouvelles dimensions
if width != pic.Rect.Size().X || height != pic.Rect.Size().Y {
    // Cas légitime : ReplaceChars a agrandi l'image (append/insert)
    cz.Width  = uint16(pic.Rect.Size().X)
    cz.Heigth = uint16(pic.Rect.Size().Y)
    width  = pic.Rect.Size().X
    height = pic.Rect.Size().Y
    glog.V(2).Infof("CZ2 dimensions updated: %dx%d -> %dx%d", ...)
}
// → suite du code : compression normale, Raw et OutputInfo correctement remplis
```

**`czimage/cz2.go` — SetDimensions()**
```go
func (cz *Cz2Image) SetDimensions(w, h uint16) {
    cz.CzHeader.Width  = w
    cz.CzHeader.Heigth = h
}
```

**`font/font.go` — Write()**
```go
// Sync CzHeader avec les dimensions de l'image AVANT Import()
if setter, ok := f.CzImage.(interface {
    SetDimensions(w, h uint16)
}); ok {
    setter.SetDimensions(
        uint16(f.Image.Bounds().Size().X),
        uint16(f.Image.Bounds().Size().Y),
    )
}
err = f.CzImage.Import(img, true)
```

**`czimage/cz2.go` — safe type assertion**
```go
// AVANT : assertion directe, panic si PNG n'est pas NRGBA
pic := cz.PngImage.(*image.NRGBA)

// APRÈS : conversion sûre pour tout format PNG
var pic *image.NRGBA
switch src := cz.PngImage.(type) {
case *image.NRGBA:
    pic = src
default:
    // Conversion explicite pixel par pixel
    dst := image.NewNRGBA(src.Bounds())
    // ...
    pic = dst
}
```

### Portée
Affecte uniquement `font edit` en modes append (`-a`) et insert (`-i N`). Le mode redraw (`-r`) ne change pas les dimensions et n'est pas impacté. Le format CZ2 est utilisé exclusivement pour les polices de caractères (FONT.PAK, FONT__INFO.PAK).

### Jeux concernés
Tous les jeux Visual Art's/Key utilisant des polices CZ2 (AIR, Kanon, CLANNAD, Little Busters, etc.).

---



# V3 — Patch 1 : CZ1 32-bit Import/Export + CZ0 logging

## Fichiers modifiés
- `czimage/cz1.go` — réécriture Import/Export/Write
- `czimage/cz.go` — gestion gracieuse des fichiers non-CZ
- `czimage/cz0.go` — ajout log V(0) dans decompress()

## Bugs corrigés

### 1. Extended header manquant dans Write()
Le `Write()` original n'écrivait que les 15 bytes du `CzHeader` struct, ignorant les 13 bytes d'extended header (offsets, crop, bounds). Le fichier produit avait la block table à l'offset 15 au lieu de 28 → crash à la relecture.

**Fix** : Sauvegarde des bytes raw 15→HeaderLength dans `ExtendedHeader` au `Load()`, réécriture dans `Write()`.

### 2. Import() ne gérait que l'alpha
L'Import 32-bit ne compressait que le canal A (`data[i] = pic.A`), jetant RGB. Résultat : écran blanc/transparent en jeu.

**Fix** : Import multi-mode selon Colorbits (4, 8, 24, 32). Le mode 32-bit fait une copie directe de `pic.Pix` (RGBA).

### 3. Colorbits > 32 (palette 8-bit)
Les fichiers CZ1 palette utilisent Colorbits=248 (0xF8), un marqueur propriétaire Visual Art's. LuckSystem ne le reconnaissait pas → palette ignorée → `GetOutputInfo()` lisait la palette comme block table → crash (`slice bounds out of range`).

**Fix** : Normalisation `if Colorbits > 32 → Colorbits = 8` (même approche que lbee-utils).

### 4. Fichiers non-CZ dans les PAK
Les fichiers sans magic "CZ" (ex: トーンカーブ_夕/夜, des LUTs 768 bytes) causaient un `glog.Fatalln("Unknown Cz image type")`.

**Fix** : Vérification du magic avant unpacking, retour `nil` avec warning au lieu de crash.

### 5. Palette BGRA dans Write()
La palette est lue en BGRA (fichier) et stockée en NRGBA (Go). L'ancien Write via `restruct` sérialisait en RGBA → couleurs inversées R↔B. 

**Fix** : Écriture manuelle de chaque entrée palette en [B,G,R,A].

### 6. CZ0 invisible dans les logs d'extraction
Les fichiers CZ0 n'avaient que du logging `V(6)` (debug profond), alors que CZ4 log en `V(0)` (toujours visible). Lors de l'extraction d'un PAK contenant un mix CZ0/CZ4, les dernières lignes visibles avant un CZ0 provenaient du CZ4 précédent, donnant l'impression que les CZ0 étaient traités comme CZ4.

**Fix** : Ajout d'un `glog.V(0).Infof("Decompress CZ0: %dx%d, Colorbits=%d")` dans `cz0.go:decompress()` (ligne 78) pour identifier clairement le format dans les logs.

## Format CZ1 confirmé
- 32-bit : pixels stockés en **RGBA** (pas BGRA comme CZ3)
- 8-bit palette : entrées stockées en **BGRA**, données = 1 byte/pixel (index)
- Extended header : 13 bytes obligatoires (même structure que Cz3Header)

## Statut
- ✅ CZ1 32-bit : round-trip OK, testé en jeu (systemmenu FR)
- ⏳ CZ1 8-bit palette : code prêt, à tester (system_icon, NUM files)
- ✅ Fichiers non-CZ : warning au lieu de crash
- ✅ CZ0 : correctement identifié dans les logs d'extraction


# Technical Analysis — LuckSystem-Yoremi-version 2

Technical document detailing the 7 patches applied to LuckSystem 2.3.2 for visual novel translation support.

---

## Patch 1 — Variable-length script import

### Modified file
`script/script.go` — lines 172-243

### Problem
The `VMRun()` function in import mode strictly checked that the imported parameter count (`code.Params`) matched the expected count (`expectedExportCount`). This check failed with translations of different length, because variable-length `StringParam` entries were not properly accounted for.

```go
// BEFORE: panic if lengths differ
if expectedExportCount != len(code.Params) {
    panic("导入参数数量不匹配...")
}
```

### Fix
- Removed the strict parameter count check (lines 175-194 of original)
- Replaced `for i := 0; i < len(paramList)` with `for i := 0; i < maxLen` where `maxLen = min(len(paramList), len(code.Params))`
- Added bounds checking (`if pi < len(code.Params)`) in the merge of `StringParam`, `JumpParam` and `[]uint16`

### Impact
Translations can now be longer or shorter than the original. Jump offsets are automatically recalculated by existing downstream code.

---

## Patch 2 — CZ3 pipeline fixes (PNG export/import)

### Modified files
`czimage/cz3.go`, `czimage/imagefix.go`

### Problem 1 — Magic byte overwritten (cz3.go, line 185)
The `Write()` function let the `CzHeader.Magic` field get corrupted from "CZ3" to "CZ0", making the file unreadable by the game engine.

```go
// FIX: force magic before write
cz.CzHeader.Magic = []byte{'C', 'Z', '3', 0}
```

### Problem 2 — NRGBA format not guaranteed (cz3.go, lines 84-99, 120-125)
The CZ3 format encodes pixels as BGRA 32-bit. Go's PNG library can decode to RGB, RGBA, NRGBA or paletted depending on the source file. Without forced conversion, a 24-bit RGB PNG is processed as 32-bit, shifting all pixels.

```go
// FIX: systematic conversion to NRGBA 32-bit
pic = ImageToNRGBA(cz.PngImage)
```

### Problem 3 — Buffer aliasing in DiffLine/LineDiff (imagefix.go)
The original code created a slice alias (`currLine = pic.Pix[i:...]`) instead of a copy. The delta operation (`currLine[x] -= preLine[x]`) modified `pic.Pix` directly, corrupting the source data for subsequent lines.

```go
// BEFORE (bugged): alias, modifies pic.Pix
currLine = pic.Pix[i : i+lineByteCount]

// AFTER (fixed): copy into separate buffer
copy(currLine, pic.Pix[i:i+lineByteCount])
```

Same issue in `LineDiff()`: `preLine = currLine` created an alias instead of a copy.

---

## Patch 3 — LZW decompressor memory corruption

### Modified file
`czimage/lzw.go` — functions `decompressLZW()` and `decompressLZW2()`

### Problem
The LZW dictionary added entries using `dictionary[dictionaryCount] = append(w, entry[0])`. In Go, `append()` can return the same underlying slice if capacity allows. When `w` was later reassigned (`w = entry`), old dictionary entries could point to modified data.

### Fix
Explicit allocation of a new slice before adding to dictionary:

```go
// BEFORE (bugged):
dictionary[dictionaryCount] = append(w, entry[0])

// AFTER (fixed):
newEntry := make([]byte, len(w)+1)
copy(newEntry, w)
newEntry[len(w)] = entry[0]
dictionary[dictionaryCount] = newEntry
```

---

## Patch 4 — Incorrect RawSize in CZ block table

### Modified file
`czimage/util.go` — functions `Compress()` and `Compress2()`

### Context
The CZ3 format stores pixels as LZW-compressed blocks. Each block declares a `CompressedSize` and `RawSize` in a header table. The game engine relies strictly on the declared `RawSize` to allocate buffers and position data during decompression.

### Problem 1 — LZW carry-over not compensated

The `compressLZW()` function operates in blocks of `size` maximum codes. When the limit is reached, it keeps a `lastElement` (the entry being built in the dictionary) that is carried over to the next block. The `count` value returned includes the bytes of this element:

```
Block N: reads 502 bytes, produces 500 codes, keeps 1 byte as carry-over
  → count = 502, lastElement = 1 byte
  → RawSize SHOULD be 501 (502 read - 1 carried over)
  → RawSize WAS 502 (bugged)
```

Effect: the first block declares a `RawSize` too large by 1, the last block too small by 1. The game engine reads 1 byte too many from the first block and 1 byte too few from the last, causing a cascading offset shift.

### Problem 2 — Go UTF-8 encoding

LuckSystem uses Go `string` values as LZW dictionary keys. The carry-over element is built using `element = string(c)` where `c` is a `byte` (0-255).

In Go, `string(byte(c))` performs a `byte → rune → UTF-8` conversion. For bytes 0-127, the result has length 1. For bytes 128-255, Go produces a **2-byte** UTF-8 string:

```go
string(byte(127)) // len = 1 (ASCII)
string(byte(128)) // len = 2 (UTF-8: 0xC2 0x80)
string(byte(255)) // len = 2 (UTF-8: 0xC3 0xBF)
```

An early fix attempt used `len(last)` to count carry-over data bytes. For a carry value of 200, `len(last) = 2` in Go while it represents only 1 data byte. This caused ±1 errors on blocks whose carry-over fell on a byte > 127.

### Final fix

The carry-over from `compressLZW()` is **always 0 or 1 data byte**, regardless of `len(last)` in Go:

```go
// BEFORE (bugged) — original version:
RawSize: uint32(count) // includes carry-over

// ATTEMPT 1 (partially bugged):
rawSize := prevCarryLen + count - len(last) // len(last) ≠ 1 for bytes > 127

// AFTER (fixed):
carry := 0
if len(last) > 0 {
    carry = 1  // always 1 DATA byte, regardless of len(last) in Go
}
rawSize := prevCarry + count - carry
```

### Verification
Round-trip test on original AIR CZ3 (`title1a`, 1280×720, 32-bit, 10 blocks): all 10 `RawSize` values produced by the fixed version match **exactly** those of the original file created by Visual Art's tools.

### Scope
This bug affects **all games** supported by LuckSystem that use multi-block CZ images (i.e., any image whose compressed data exceeds 0xFEFD LZW codes — the vast majority of CGs). Single-block CZ images (small UI elements) are not affected because there is no carry-over.

---

## Patch 5 — CZ4 image format support

### New/modified files
`czimage/cz4.go` (new), `czimage/imagefix.go`, `czimage/cz.go`

### CZ4 format specification

CZ4 is used in newer LUCA System games (Little Busters English Edition, LOOPERS, Harmonia, Kanon 2024). It differs from CZ3 in the pixel data layout:

| Aspect | CZ3 | CZ4 |
|--------|-----|-----|
| Pixel storage | Interleaved RGBA (4 bytes/pixel) | Separated channels: [RGB w×h×3] [Alpha w×h] |
| Delta encoding | Full RGBA lines together | RGB and Alpha independently |
| LZW compression | Same | Same |
| Block height | `(h+2)/3` | `(h+2)/3` |
| Header | CzHeader + Cz3Header (28 bytes) | Identical to CZ3 |

### File structure
```
[Magic "CZ4\x00"] [CzHeader 15 bytes] [Cz3Header 13 bytes]
[Block count (uint32)] [Block table: {CompressedSize, RawSize} × N]
[LZW compressed data]
```

### Decode algorithm (LineDiff4)
1. LZW decompress → raw data `[RGB section: w×h×3 bytes][Alpha section: w×h bytes]`
2. Delta decode RGB section: for each line, if `y % blockHeight != 0`, `curr[x] += prev[x]`
3. Delta decode Alpha section: same algorithm, independent
4. Interleave RGB + Alpha → NRGBA output

### Encode algorithm (DiffLine4)
1. Split NRGBA → `[RGB section][Alpha section]`
2. Delta encode RGB: for each line, if `y % blockHeight != 0`, `curr[x] -= prev[x]`; `prev[x] += curr[x]`
3. Delta encode Alpha: same algorithm
4. LZW compress concatenated `[RGB][Alpha]`

### Verification
Round-trip test on all 7 CZ4 files from AIR SYSCG.pak: 7/7 perfect (0 bytes differ). Full SYSCG.pak: 51/51 files exported and re-imported without errors (CZ3 + CZ4 combined).

### Reference
Based on [lbee-utils](https://github.com/G2-Games/lbee-utils) by G2-Games (Rust implementation).

---

## Patch 6 — PAK block alignment padding

### Modified file
`pak/pak.go` — function `Write()`

### Problem
When rebuilding a PAK file with replaced entries (larger files), the total file size was not aligned to `BlockSize`. Some game engines check this alignment when loading PAK archives, causing read errors.

### Fix
After writing all file data, compute the position of the last byte written and pad with zero bytes to the next `BlockSize` boundary:

```go
if lastFileEnd%p.BlockSize != 0 {
    paddingSize := p.BlockSize - (lastFileEnd % p.BlockSize)
    padding := make([]byte, paddingSize)
    _, err = file.WriteAt(padding, int64(lastFileEnd))
}
```

---

## Patch 7 — AIR.py module resolution fix

### Modified file
`data/AIR.py`

### Problem
The original `AIR.py` used `from base.air import *` to import jump-related functions (IFN, IFY, FARCALL, GOTO, GOSUB, JUMP, etc.) from `data/base/air.py`. This import failed when running the `script import` command because LuckSystem's embedded Python runtime does not set the working directory to `data/`, so the relative path `base/air` cannot be resolved.

Reproduced with the command documented in usage.md:
```
lucksystem script import -p "data/AIR.py" ...
→ FileNotFoundError: 'Failed to resolve "base/air"'
→ panic: runtime error: invalid memory address or nil pointer dereference
```

Using `data/base/air.py` directly as the `-p` argument avoids the import error, but then the text-parsing functions (MESSAGE, VARSTR_SET, DIALOG, LOG_BEGIN, SELECT) are missing, causing the import to fail later when encountering these opcodes.

### Fix
- Merged all functions from `base/air.py` directly into `AIR.py` (IFN, IFY, FARCALL, GOTO, ONGOTO, GOSUB, JUMP, JUMPPOINT, RETURN, FARRETURN)
- Added the `ONGOTO` function which was missing from both files
- Removed the `from base.air import *` dependency
- The file is now fully self-contained and works regardless of working directory

---

## Modified files (summary)

| File | Patch | Description |
|------|-------|-------------|
| `game/operator/undefined_operate.go` | 16 | Silent opcode tracker + summary |
| `pak/pak.go` | 6, 17 | Block alignment padding + path separator fix (filepath.Base/Join) |
| `cmd/scriptDecompile.go` | 15, 16, 18 | Auto-detection GameName + opcode summary call |
| `cmd/scriptImport.go` | 15, 16, 18 | Auto-detection GameName + opcode summary call |
| `game/operator/generic.go` | 15 | New: generic fallback operator |
| `game/VM/vm.go` | 15 | Nil guard + generic fallback instantiation |
| `game/game.go` | 15 | isValidScript() + safeLoadScript() |
| `czimage/cz2.go` | 13 | CZ2 Import() resize fix + SetDimensions() |
| `font/font.go` | 13 | Write() header sync before Import() |
| `czimage/cz1.go` | 8-10 | CZ1 32-bit + 8-bit Import/Export rewrite |
| `czimage/cz.go` | 10, 5 | Non-CZ graceful handling + CZ4 dispatcher |
| `czimage/cz0.go` | 11 | CZ0 logging visibility |
| `script/script.go` | 1 | Variable-length script import |
| `czimage/cz3.go` | 2 | Magic byte, NRGBA conversion, logging |
| `czimage/imagefix.go` | 2, 5 | Buffer aliasing fix + CZ4 delta encode/decode |
| `czimage/lzw.go` | 3 | LZW dictionary memory corruption |
| `czimage/util.go` | 4 | RawSize carry-over + UTF-8 length |
| `czimage/cz4.go` | 5 | New: CZ4 format support |
| `data/AIR.py` | 7 | Self-contained module, no base/ dependency |

## Known remaining issues

- **CZ1 8-bit palette**: `GetOutputInfo()` does not account for the 1024-byte color palette between the header and block table for CZ1 images with `Colorbits=8` or `Colorbits=4`. This causes a panic on palette-indexed CZ1 files (e.g., `system_icon_*` in PARTS.pak).
- **CZ1 32-bit import**: `cz1.go Import()` only exports the alpha channel (`data[i] = A`), discarding RGB. Re-importing a CZ1 32-bit RGBA image produces a blank/white result (e.g., `systemmenu` in PARTS.pak).
- **Non-CZ files in PAK**: Some files extracted from PAK archives are not CZ images (e.g., トーンカーブ_夕/夜 are 768-byte RGB tone curve LUTs). These should be detected and skipped gracefully instead of crashing with "Unknown CZ image type".
