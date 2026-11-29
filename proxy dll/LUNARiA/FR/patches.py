#!/usr/bin/env python3
"""Generate the French menu patch for LUNARiA Steam (build 25983470)."""

import argparse
import csv
import struct
from pathlib import Path

GAME_EXE = 'LUNARiA.exe'
RVA_DELTA = 0
RVA_MODE = 'pe'
PROXY_DLL = 'winmm'
ARCHITECTURE = 'x64'
PATCH_GAME_NAME = 'LUNARiA Steam'
PATCH_VERSION = '3.34-lunaria-fr'

# File offset, exact source, French text, menu area, slot budget, encoding.
# The first entry serves as the runtime sentinel.
PATCHES = [
    # Confirmation
    (0x48C078, 'Are you sure you wish to quit the game?', 'Veux-tu vraiment quitter le jeu ?', 'Confirmation', "budget 39", "utf-8"),
    (0x48BF50, '$A1There is unsaved data.\n$A1Are you sure you wish to quit the game?', '$A1La partie n’a pas été sauvegardée.\n$A1Veux-tu vraiment quitter le jeu ?', 'Confirmation', "budget 79", "utf-8"),
    (0x47F098, 'Yes', 'Oui', 'Confirmation', "budget 3", "utf-8"),
    (0x47F0AC, 'No', 'Non', 'Confirmation', "budget 3", "utf-8"),
    # Système
    (0x49460C, 'System', 'Écran', 'Système', "budget 7", "utf-8"),
    (0x494688, 'Screen Mode', 'Affichage', 'Système', "budget 11", "utf-8"),
    (0x494614, 'Window', 'Fenêtre', 'Système', "budget 11", "utf-8"),
    (0x494668, 'Full Screen', 'Plein écran', 'Système', "budget 15", "utf-8"),
    (0x4946E0, 'Window Size', 'Échelle', 'Système', "budget 11", "utf-8"),
    (0x494980, 'Changing the setting to ❝Auto❞ will open the window at a scale based on the Windows ❝Display❞ setting.\nChanging ❝%%❞ will scale the display, with the default resolution being %d×%d pixels.\n (Scale cannot be increased beyond the maximum resolution of your display.)', 'En mode « Auto », la fenêtre suit l’échelle définie dans les paramètres d’affichage de Windows.\nLe réglage en %% s’applique à la résolution de référence de %d×%d pixels, dans la limite de la résolution de l’écran.', 'Système', "budget 279", "utf-8"),
    # Gestes tactiles
    (0x4926F8, 'Touch', 'Tactile', 'Gestes tactiles', "budget 7", "utf-8"),
    (0x491F94, 'Skip', 'Avance', 'Gestes tactiles', "budget 11", "utf-8"),
    (0x492728, 'Rewind', 'Retour', 'Gestes tactiles', "budget 7", "utf-8"),
    (0x492780, 'Jump (Forward)', 'Saut avant', 'Gestes tactiles', "budget 15", "utf-8"),
    (0x492790, 'Jump (Backward)', 'Saut arrière', 'Gestes tactiles', "budget 15", "utf-8"),
    (0x4928C0, 'Drag in the message window to Skip.\nAuto skip by swiping (stop by tapping).', 'Glisse dans le texte pour avancer. Effleure pour continuer, tape pour arrêter.', 'Gestes tactiles', "budget 79", "utf-8"),
    (0x492910, 'Drag in the message window to Rewind.\nAuto rewind by swiping (stop by tapping).', 'Glisse dans le texte pour reculer. Effleure pour continuer, tape pour arrêter.', 'Gestes tactiles', "budget 79", "utf-8"),
    (0x492B50, 'Swipe outside the message window jumps to next choice/chapter, or the end of previously read text.', 'Glisse hors du texte pour aller au choix ou chapitre suivant, ou à la fin du texte déjà lu.', 'Gestes tactiles', "budget 111", "utf-8"),
    (0x492BC0, 'Swipe outside the message window to jump to previous choice/chapter.', 'Glisse hors du texte pour revenir au choix ou chapitre précédent.', 'Gestes tactiles', "budget 79", "utf-8"),
    (0x492E00, 'Swipe outside the message window to jump to the start of the next chapter or the end of previously read text.', 'Glisse hors du texte pour aller au début du chapitre suivant ou à la fin du texte déjà lu.', 'Gestes tactiles', "budget 111", "utf-8"),
    (0x492E70, 'Swipe outside the message window to jump to the previous chapter.', 'Glisse hors du texte pour revenir au chapitre précédent.', 'Gestes tactiles', "budget 79", "utf-8"),
    (0x493060, 'Swipe outside the message window to jump to the start of the next choice or to the latest previously read message.', 'Glisse hors du texte pour aller au choix suivant ou à la dernière réplique déjà lue.', 'Gestes tactiles', "budget 127", "utf-8"),
    (0x4930E0, 'Swipe outside the message window to jump to the previous choice.', 'Glisse hors du texte pour revenir au choix précédent.', 'Gestes tactiles', "budget 79", "utf-8"),
    # Souris
    (0x493ED4, 'Mouse', 'Souris', 'Souris', "budget 11", "utf-8"),
    (0x493F60, 'Right Click', 'Clic droit', 'Souris', "budget 15", "utf-8"),
    (0x493EE0, 'System Menu', 'Menu système', 'Souris', "budget 15", "utf-8"),
    (0x493F50, 'Hide Window', 'Masquer texte', 'Souris', "budget 15", "utf-8"),
    (0x493F80, 'Left+Right Click', 'Clic gauche + droit', 'Souris', "budget 19", "utf-8"),
    (0x492108, 'Disable', 'Inactif', 'Souris', "budget 7", "utf-8"),
    (0x493DE8, 'Switch Language', 'Changer langue', 'Souris', "budget 15", "utf-8"),
    (0x493FD8, 'Mouse Wheel Button', 'Clic molette', 'Souris', "budget 23", "utf-8"),
    (0x494050, 'Wheel Up', 'Molette haut', 'Souris', "budget 15", "utf-8"),
    (0x4809A0, 'Message Log', 'Historique', 'Souris', "budget 11", "utf-8"),
    (0x493FF0, 'Rewind Once', 'Retour (1)', 'Souris', "budget 15", "utf-8"),
    (0x4940C0, 'Wheel Down', 'Molette bas', 'Souris', "budget 15", "utf-8"),
    (0x494060, 'Forward Once', 'Avance (1)', 'Souris', "budget 15", "utf-8"),
    (0x494160, 'Return/Proceed Button', 'Bouton retour/avance', 'Souris', "budget 23", "utf-8"),
    (0x4940D0, 'Jump and Switch Pages', 'Sauter et tourner page', 'Souris', "budget 23", "utf-8"),
    (0x494188, 'Gestures', 'Gestes', 'Souris', "budget 11", "utf-8"),
    (0x494178, 'Enable', 'Actif', 'Souris', "budget 7", "utf-8"),
    (0x494218, 'Snap Pointer', 'Placer curseur', 'Souris', "budget 15", "utf-8"),
    (0x494208, 'Dialogue Only', 'Dialogue seul', 'Souris', "budget 15", "utf-8"),
    (0x494390, 'Gestures: Moving the cursor while holding the left button works the same way as Touch controls.', 'Gestes : déplacer la souris en maintenant le clic gauche reproduit les gestes tactiles.', 'Souris', "budget 95", "utf-8"),
    (0x4943F0, 'Left+Right Click: Hold left button then right click to switch between languages (English/Simplified Chinese/Japanese).', 'Clic gauche + droit : maintiens le clic gauche puis clique à droite pour changer de langue.', 'Souris', "budget 127", "utf-8"),
    # Clavier
    (0x493C50, 'keyboard', 'Clavier', 'Clavier', "budget 15", "utf-8"),
    (0x493CC8, 'C (Skip)', 'C (Avance)', 'Clavier', "budget 15", "utf-8"),
    (0x493D28, 'Z (Rewind)', 'Z (Retour)', 'Clavier', "budget 15", "utf-8"),
    (0x493C60, 'While Pressed', 'Touche tenue', 'Clavier', "budget 15", "utf-8"),
    (0x493CB8, 'Start/Stop', 'Marche/arrêt', 'Clavier', "budget 15", "utf-8"),
    (0x493D38, '  Disable  ', '  Inactif  ', 'Clavier', "budget 15", "utf-8"),
    (0x493D90, 'Quick Save', 'Sauv. rap.', 'Clavier', "budget 11", "utf-8"),
    (0x493DD8, 'Quick Load', 'Charg. rapide', 'Clavier', "budget 15", "utf-8"),
    (0x493E50, 'Up Arrow', 'Flèche haut', 'Clavier', "budget 15", "utf-8"),
    # Son
    (0x493988, 'Sound', 'Son', 'Son', "budget 7", "utf-8"),
    (0x4939D0, 'Master Volume', 'Volume global', 'Son', "budget 15", "utf-8"),
    (0x492074, 'Voice', 'Voix', 'Son', "budget 11", "utf-8"),
    (0x4845D8, 'BGM', 'Musique', 'Son', "budget 7", "utf-8"),
    (0x493A1C, 'SFX', 'FX', 'Son', "budget 3", "utf-8"),
    (0x493A20, 'System Sounds', 'Sons système', 'Son', "budget 15", "utf-8"),
    # Défilement
    (0x493818, 'Text2', 'Texte 2', 'Défilement', "budget 7", "utf-8"),
    (0x493848, 'Text Speed', 'Vitesse texte', 'Défilement', "budget 15", "utf-8"),
    (0x493820, 'Slow', 'Lent', 'Défilement', "budget 7", "utf-8"),
    (0x493840, 'Fast', 'Rapide', 'Défilement', "budget 7", "utf-8"),
    (0x4938D0, 'Wait Time Per Character', 'Délai par caractère', 'Défilement', "budget 23", "utf-8"),
    (0x4938A0, '0 sec/char', '0 s/car.', 'Défilement', "budget 15", "utf-8"),
    (0x4938B0, '0.1 sec/char', '0,1 s/car.', 'Défilement', "budget 15", "utf-8"),
    (0x493978, 'Base Wait Time', 'Délai de base', 'Défilement', "budget 15", "utf-8"),
    (0x493918, '0 sec', '0 s', 'Défilement', "budget 7", "utf-8"),
    (0x493928, '1 sec', '1 s', 'Défilement', "budget 7", "utf-8"),
    (0x493938, '2 sec', '2 s', 'Défilement', "budget 7", "utf-8"),
    (0x493954, '3 sec', '3 s', 'Défilement', "budget 11", "utf-8"),
    (0x493470, 'Wait Time Per Character: In Auto Mode, this sets the wait time until the next message is displayed based on the number of characters in text.', 'En mode auto, le délai avant la prochaine réplique dépend du nombre de caractères affichés.', 'Défilement', "budget 143", "utf-8"),
    (0x493790, 'Base Wait Time: You can set a Base Wait Time to add to ❝Wait Time Per Character❞.', 'Le délai de base s’ajoute au délai calculé selon le nombre de caractères.', 'Défilement', "budget 87", "utf-8"),
    # Texte
    (0x4931FC, 'Text1', 'Texte 1', 'Texte', "budget 11", "utf-8"),
    (0x493230, 'Language', 'Langue', 'Texte', "budget 15", "utf-8"),
    (0x47F078, 'English', 'FR', 'Texte', "budget 7", "utf-8"),
    (0x4932C4, 'Font', 'Police', 'Texte', "budget 11", "utf-8"),
    (0x493240, 'Gothic1', 'Goth. 1', 'Texte', "budget 7", "utf-8"),
    (0x493258, 'Gothic2', 'Goth. 2', 'Texte', "budget 7", "utf-8"),
    (0x493278, 'Gothic3', 'Goth. 3', 'Texte', "budget 7", "utf-8"),
    (0x4932AC, 'Modern', 'Moderne', 'Texte', "budget 11", "utf-8"),
    (0x493330, 'Window Transparency', 'Transp. de la fenêtre', 'Texte', "budget 23", "utf-8"),
    (0x493304, 'Solid', 'Opaque', 'Texte', "budget 11", "utf-8"),
    (0x49331C, 'Clear', 'Transp.', 'Texte', "budget 7", "utf-8"),
    (0x4933F8, '$S(44,0,-3)Color of', '$S(44,0,-3)Couleur', 'Texte', "budget 19", "utf-8"),
    (0x4933C0, 'Previously Read Text', 'du texte déjà lu', 'Texte', "budget 23", "utf-8"),
    (0x4909F8, 'Off', 'Non', 'Texte', "budget 7", "utf-8"),
    (0x4933A0, 'On', 'Oui', 'Texte', "budget 7", "utf-8"),
    (0x493460, 'Read Text Color', 'Teinte texte lu', 'Texte', "budget 15", "utf-8"),
    # Général
    (0x491EF0, 'Basic', 'Divers', 'Général', "budget 7", "utf-8"),
    (0x491F38, 'Previously Read Only', 'Texte déjà lu', 'Général', "budget 23", "utf-8"),
    (0x491F50, 'All', 'Tout', 'Général', "budget 7", "utf-8"),
    (0x491FA0, 'Stop on New Message', 'Arrêt au texte suivant', 'Général', "budget 23", "utf-8"),
    (0x492040, '      No Stops      ', '    En continu    ', 'Général', "budget 23", "utf-8"),
    (0x4920E0, 'Initial Cursor Position', 'Position du curseur', 'Général', "budget 23", "utf-8"),
    (0x492090, 'Positioned at ❝Yes❞', 'Sur « Oui »', 'Général', "budget 23", "utf-8"),
    (0x4920A8, 'Positioned at ❝No❞', 'Sur « Non »', 'Général', "budget 23", "utf-8"),
    (0x492160, 'Controller Rumble Function', 'Vibrations de la manette', 'Général', "budget 31", "utf-8"),
    (0x49213C, 'Mid', 'Moy', 'Général', "budget 3", "utf-8"),
    (0x492180, 'Voice: If you select No Stops, sound will continue to play even if you advance the text during voice playback. (It stops if there is sound on the next message.)', 'Voix : en continu, la voix se poursuit quand tu avances le texte. Elle s’arrête si la réplique suivante contient une voix.', 'Général', "budget 175", "utf-8"),
    (0x4924A0, 'Initial Cursor Position: Sets the initial position of the cursor when a Yes/No choice is available.', 'Position du curseur : choix sélectionné par défaut quand une question propose Oui ou Non.', 'Général', "budget 111", "utf-8"),
    (0x492510, 'Controller Rumble Function: Plug in a controller to use the controller Rumble function.', 'Vibrations : branche une manette compatible pour activer cette fonction.', 'Général', "budget 95", "utf-8"),
]



def read_string_section(data):
    if data[:2] != b'MZ':
        raise ValueError('expected a Windows executable')
    pe = struct.unpack_from('<I', data, 0x3C)[0]
    if data[pe:pe + 4] != b'PE\0\0':
        raise ValueError('missing PE signature')
    machine, count = struct.unpack_from('<HH', data, pe + 4)
    optional_size, = struct.unpack_from('<H', data, pe + 20)
    if machine != 0x8664 or struct.unpack_from('<H', data, pe + 24)[0] != 0x20B:
        raise ValueError('LUNARiA Steam requires a PE32+ x64 executable')
    table = pe + 24 + optional_size
    for index in range(count):
        header = table + index * 40
        if data[header:header + 8] != b'.rdata\0\0':
            continue
        virtual_size, rva, raw_size, offset = struct.unpack_from('<IIII', data, header + 8)
        return offset, rva, offset + min(virtual_size, raw_size)
    raise ValueError('missing .rdata section')


def prepare_rows(data):
    start, section_rva, end = read_string_section(data)
    rows = []
    intervals = []
    for offset, source, target, context, note, encoding in PATCHES:
        budget = int(note.split()[1])
        limit = offset + budget + 1
        source_bytes = source.encode(encoding)
        target_bytes = target.encode(encoding)
        label = f'0x{offset:X} {source!r}'
        if not start <= offset < limit <= end:
            raise ValueError(f'{label}: slot is outside .rdata')
        if len(source_bytes) > budget or data[offset:limit] != source_bytes.ljust(budget + 1, b'\0'):
            raise ValueError(f'{label}: original string or padding differs from build 25983470')
        if len(target_bytes) > budget:
            raise ValueError(f'{label}: French text uses {len(target_bytes)} bytes, budget {budget}')
        intervals.append((offset, limit))
        rows.append((offset, section_rva + offset - start, source, target, context, budget,
                     data[offset:limit], target_bytes.ljust(budget + 1, b'\0')))
    intervals.sort()
    if any(left[1] > right[0] for left, right in zip(intervals, intervals[1:])):
        raise ValueError('patch slots overlap')
    return rows


def c_bytes(data):
    return ', '.join(f'0x{byte:02X}' for byte in data)


def write_outputs(output, rows):
    output.mkdir(parents=True, exist_ok=True)
    with (output / 'patches.h').open('w', encoding='utf-8', newline='\n') as header:
        header.write('/* Generated by LUNARiA/FR/patches.py. */\n')
        header.write('#ifndef LUCKPROXY_PATCHES_H\n#define LUCKPROXY_PATCHES_H\n')
        header.write(f'#define PATCH_GAME_NAME "{PATCH_GAME_NAME}"\n')
        header.write(f'#define PATCH_VERSION "{PATCH_VERSION}"\n\n')
        for index, (*_, original, replacement) in enumerate(rows):
            header.write(f'static const BYTE src_{index}[] = {{ {c_bytes(original)} }};\n')
            header.write(f'static const BYTE fr_{index}[] = {{ {c_bytes(replacement)} }};\n')
        header.write('\nstatic const LuckPatch g_patches[] = {\n')
        for index, (offset, rva, *_) in enumerate(rows):
            header.write(f'    {{ 0x{rva:X}, sizeof(src_{index}), src_{index}, fr_{index}, "LUNARiA 0x{offset:X}" }},\n')
        header.write('};\n#define N_PATCHES (sizeof(g_patches)/sizeof(g_patches[0]))\n#endif\n')

    with (output / 'patches.csv').open('w', encoding='utf-8-sig', newline='') as review:
        writer = csv.writer(review)
        writer.writerow(('raw_offset', 'rva', 'budget', 'source', 'french', 'context'))
        for offset, rva, source, target, context, budget, *_ in rows:
            writer.writerow((f'0x{offset:X}', f'0x{rva:X}', budget, source, target, context))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--exe', type=Path, default=Path(GAME_EXE))
    parser.add_argument('--output-dir', type=Path, default=Path('.'))
    args = parser.parse_args()
    try:
        rows = prepare_rows(args.exe.read_bytes())
        write_outputs(args.output_dir, rows)
    except (OSError, ValueError, struct.error) as error:
        parser.exit(1, f'ERROR: {error}\n')
    print(f'Generated patches.h and patches.csv with {len(rows)} French strings.')


if __name__ == '__main__':
    main()
