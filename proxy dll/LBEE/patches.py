# Little Busters! English Edition Steam, build 2932384.
# Original text is repeated above every record for easy searching.
PATCHES = [
    # Would you like to start the game from the selected message?
    (0x393D80, b'Would you like to start the game from the selected message?', 'Reprendre la partie à partir du message sélectionné ?', 'utf-8', 'Menu système - Historique', 'Steam 2932384'),
    # Clear information (system data) was saved.
    (0x39405C, b'Clear information (system data) was saved.', 'Données de fin de partie enregistrées.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Yes
    (0x3941E0, b'Yes', 'Oui', 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # No
    (0x3941E4, b'No', 'Non', 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # Return to the title screen?
    (0x3943E4, b'Return to the title screen?', "Retour à l'écran titre ?", 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # System data is being saved.
    (0x394428, b'System data is being saved.', 'Sauvegarde du système…', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Close
    (0x39457C, b'Close', 'Fermer', 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # Initialize
    (0x39459C, b'Initialize', 'Remise à 0', 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # Delete
    (0x394820, b'Delete', 'Effacer', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Latest
    (0x394834, b'Latest', 'Réc.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Do you wish to load this?
    (0x394848, b'Do you wish to load this?', 'Charger cette partie ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # The saved data is corrupted and can not be loaded.
    (0x394880, b'The saved data is corrupted and can not be loaded.', 'Sauvegarde corrompue. Chargement impossible.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # A reading error occurred.\nThe file may be corrupted.
    (0x394904, b'A reading error occurred.\nThe file may be corrupted.', 'Erreur de lecture.\nLe fichier est peut-être corrompu.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Do you wish to save?
    (0x3949A8, b'Do you wish to save?', 'Sauvegarder ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Are you sure you wish to overwrite?
    (0x3949DC, b'Are you sure you wish to overwrite?', 'Écraser cette sauvegarde ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Are you sure you wish to delete this?
    (0x394A1C, b'Are you sure you wish to delete this?', 'Supprimer cette sauvegarde ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # It can not be deleted.
    (0x394A5C, b'It can not be deleted.', 'Suppression impossible.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Save is complete.
    (0x394A90, b'Save is complete.', 'Partie enregistrée', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Switching fonts ...
    (0x394BE4, b'Switching fonts ...', 'Police en cours…', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # Do you wish to jump to the beginning of this chapter?
    (0x394C18, b'Do you wish to jump to the beginning of this chapter?', 'Revenir au début de ce chapitre ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Do you wish to jump to the previous chapter?
    (0x394C90, b'Do you wish to jump to the previous chapter?', 'Revenir au chapitre précédent ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Do you wish to jump to the previous choice?
    (0x394CF8, b'Do you wish to jump to the previous choice?', 'Revenir au choix précédent ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Do you wish to jump to the next choice or chapter?
    (0x394D58, b'Do you wish to jump to the next choice or chapter?', 'Aller au prochain choix ou chapitre ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Do you wish to jump to the next chapter?
    (0x394DDC, b'Do you wish to jump to the next chapter?', 'Aller au chapitre suivant ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Do you wish to jump to the next choice?
    (0x394E3C, b'Do you wish to jump to the next choice?', 'Aller au choix suivant ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Quick save can not be used.
    (0x39501C, b'Quick save can not be used.', 'Sauv. rapide indisponible', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Quick save is in progress.
    (0x3951D0, b'Quick save is in progress.', 'Sauvegarde rapide en cours.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Voice Collection Data
    (0x395358, b'Voice Collection Data', 'Archives vocales', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # System Data
    (0x395398, b'System Data', 'Système', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Because there is unread text,$djump stopped at that position.
    (0x39570C, b'Because there is unread text,$djump stopped at that position.', 'Texte non lu.$dSaut arrêté à cet endroit.', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Jumping to the next choices ...
    (0x3957FC, b'Jumping to the next choices ...', 'Saut au prochain choix…', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Do you wish to jump to the next option or chapter?
    (0x39595C, b'Do you wish to jump to the next option or chapter?', 'Aller au prochain choix ou chapitre ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Would you like to return this page to the default settings?
    (0x395A98, b'Would you like to return this page to the default settings?', 'Rétablir les réglages par défaut de cette page ?', 'utf-8', 'Menu système - Paramètres', 'Steam 2932384'),
    # $K1Text$K0 preview.
    (0x395B38, b'$K1Text$K0 preview.', '$K1Aperçu$K0 du texte.', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # $K1Settings$K0 such as character feed speed are reflected.
    (0x395B90, b'$K1Settings$K0 such as character feed speed are reflected.', '$K1Réglages$K0 appliqués à cet aperçu.', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Defaults
    (0x395BCC, b'Defaults', 'Par défaut', 'utf-8', 'Menu système - Paramètres', 'Steam 2932384'),
    # Sample Voice
    (0x395BD8, b'Sample Voice', 'Test de voix', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # Are you sure you wish to quit the game?
    (0x398E1C, b'Are you sure you wish to quit the game?', 'Voulez-vous quitter le jeu ?', 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # $A1Delete all saved data\n$A1Exit
    (0x399430, b'$A1Delete all saved data\n$A1Exit', '$A1Vider les sauvegardes\n$A1Sortie', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Do you delete all saved data including system data from the cloud and return the game to the initial state? (Deleting it can not be undone)
    (0x399480, b'Do you delete all saved data including system data from the cloud and return the game to the initial state? (Deleting it can not be undone)', 'Supprimer toutes les sauvegardes et données système du cloud, puis réinitialiser le jeu ? Cette action est irréversible.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Deleting save data ...
    (0x3995C0, b'Deleting save data ...', 'Effacement en cours…', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Deletion is completed.
    (0x3995FC, b'Deletion is completed.', 'Suppression terminée.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Delete system data?
    (0x399634, b'Delete system data?', 'Effacer système ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Deleting system data ...
    (0x399678, b'Deleting system data ...', 'Effacement du système…', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Reset all Achievements. Is it OK?
    (0x3996BC, b'Reset all Achievements. Is it OK?', 'Réinitialiser tous les succès ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # $A1The system data is corrupted and can not be loaded. \n$A1Do you want to try again?
    (0x399728, b'$A1The system data is corrupted and can not be loaded. \n$A1Do you want to try again?', '$A1Données système corrompues. Chargement impossible.\n$A1Réessayer ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # Play Voice
    (0x39A32C, b'Play Voice', 'Jouer voix', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # Game Start
    (0x39A348, b'Game Start', 'Commencer', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # English
    (0x39A8F0, b'English', 'FR', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Select BGM
    (0x39B730, b'Select BGM', 'Musique', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # All
    (0x39B8F4, b'All', 'Tt.', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Read Only
    (0x39B8F8, b'Read Only', 'Texte lu', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Skip
    (0x39B904, b'Skip', 'Saut', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Bottom
    (0x39B90C, b'Bottom', 'En bas', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Center
    (0x39B914, b'Center', 'Centre', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 　　　　Choices
    (0x39B91C, b'\xe3\x80\x80\xe3\x80\x80\xe3\x80\x80\xe3\x80\x80Choices', '\u3000\u3000\u3000\u3000choix', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Position of　　　
    (0x39B930, b'Position of\xe3\x80\x80\xe3\x80\x80\xe3\x80\x80', 'Placement des\u3000', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Continue
    (0x39B948, b'Continue', 'Continuer', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Stop on New Page
    (0x39B954, b'Stop on New Page', 'Arrêt à la page', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Voice
    (0x39B968, b'Voice', 'Voix', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # Off
    (0x39B970, b'Off', 'Non', 'utf-8', 'Menu système - Paramètres', 'Steam 2932384'),
    # On
    (0x39B974, b'On', 'Oui', 'utf-8', 'Menu système - Paramètres', 'Steam 2932384'),
    # Display date
    (0x39B978, b'Display date', 'Afficher date', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 【Voice】If you select ❝Continue❞, voice will continue to flow even if you send a page during voice playback.$S024$C[606060]（It stops if there is voice on the next page）
    (0x39BA50, b'\xe3\x80\x90Voice\xe3\x80\x91If you select \xe2\x9d\x9dContinue\xe2\x9d\x9e, voice will continue to flow even if you send a page during voice playback.$S024$C[606060]\xef\xbc\x88It stops if there is voice on the next page\xef\xbc\x89', "【Voix】Avec ❝Continuer❞, la voix continue à la page suivante.$S024$C[606060]（Elle s'arrête si une autre voix démarre.）", 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Language
    (0x39BC10, b'Language', 'Langue', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Modern
    (0x39BC1C, b'Modern', 'Moderne', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Gothic 2
    (0x39BC2C, b'Gothic 2', 'Gothique 2', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Gothic 1
    (0x39BC38, b'Gothic 1', 'Gothique 1', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Font
    (0x39BC44, b'Font', 'Police', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 　　Transparency
    (0x39BC4C, b'\xe3\x80\x80\xe3\x80\x80Transparency', '\u3000de la fenêtre', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Window　　　　　
    (0x39BC60, b'Window\xe3\x80\x80\xe3\x80\x80\xe3\x80\x80\xe3\x80\x80\xe3\x80\x80', 'Transparence\u3000\u3000', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Only choices
    (0x39BC78, b'Only choices', 'Choix seuls', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 　　　Read Text
    (0x39BC88, b'\xe3\x80\x80\xe3\x80\x80\xe3\x80\x80Read Text', '\u3000\u3000\u3000texte lu', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Color of　　　
    (0x39BC9C, b'Color of\xe3\x80\x80\xe3\x80\x80\xe3\x80\x80', 'Couleur du\u3000\u3000', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Keyword
    (0x39BCB0, b'Keyword', 'Mot cle', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Yellow
    (0x39BCC4, b'Yellow', 'Jaune', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Red
    (0x39BCCC, b'Red', 'Rg.', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Purple
    (0x39BCD0, b'Purple', 'Violet', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Blue
    (0x39BCD8, b'Blue', 'Bleu', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Green
    (0x39BCE0, b'Green', 'Vert', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Color
    (0x39BCE8, b'Color', 'Teinte', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 【Wait Time Per Character】In auto mode, this sets the wait time until the next message is displayed based on the number of characters in text.
    (0x39BE48, b'\xe3\x80\x90Wait Time Per Character\xe3\x80\x91In auto mode, this sets the wait time until the next message is displayed based on the number of characters in text.', '【Délai par caractère】En mode auto, le délai avant le message suivant dépend du nombre de caractères.', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 【Base Wait Time】You can set a Base Wait Time to add to ❝Wait Time Per Character❞.
    (0x39BEE0, b"\x100B\x00a\x00s\x00e\x00 \x00W\x00a\x00i\x00t\x00 \x00T\x00i\x00m\x00e\x00\x110Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00s\x00e\x00t\x00 \x00a\x00 \x00B\x00a\x00s\x00e\x00 \x00W\x00a\x00i\x00t\x00 \x00T\x00i\x00m\x00e\x00 \x00t\x00o\x00 \x00a\x00d\x00d\x00 \x00t\x00o\x00 \x00]'W\x00a\x00i\x00t\x00 \x00T\x00i\x00m\x00e\x00 \x00P\x00e\x00r\x00 \x00C\x00h\x00a\x00r\x00a\x00c\x00t\x00e\x00r\x00^'.\x00", "【Délai de base】Ce délai s'ajoute au ❝Délai par caractère❞.", 'utf-16-le', 'Menu système - Texte', 'Steam 2932384'),
    # Fast
    (0x39C010, b'Fast', 'Vite', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Slow
    (0x39C018, b'Slow', 'Lent', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Text Speed
    (0x39C020, b'Text Speed', 'Débit', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 0.2 sec/char
    (0x39C02C, b'0.2 sec/char', '0,2 s/car.', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 0 sec/char
    (0x39C03C, b'0 sec/char', '0 s/car.', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 　Per Character
    (0x39C048, b'\xe3\x80\x80Per Character', '\u3000par caractère', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Wait Time　　
    (0x39C05C, b'Wait Time\xe3\x80\x80\xe3\x80\x80', 'Délai\u3000\u3000', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 3 sec
    (0x39C06C, b'3 sec', '3 s', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 2 sec
    (0x39C074, b'2 sec', '2 s', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 1 sec
    (0x39C07C, b'1 sec', '1 s', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 0 sec
    (0x39C084, b'0 sec', '0 s', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Base Wait Time
    (0x39C08C, b'Base Wait Time', 'Délai de base', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Master Volume
    (0x39C0D8, b'Master Volume', 'Volume global', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # System SE
    (0x39C0E8, b'System SE', 'Sons UI', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # Misc(Male)
    (0x39C1F4, b'Misc(Male)', 'Autres H', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # Misc(Female)
    (0x39C200, b'Misc(Female)', 'Autres F', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # Start/Cancel
    (0x39C354, b'Start/Cancel', 'Marche/Arrêt', 'utf-8', 'Menu système - Clavier', 'Steam 2932384'),
    # While pressed
    (0x39C364, b'While pressed', 'Touche tenue', 'utf-8', 'Menu système - Clavier', 'Steam 2932384'),
    # C (Skip)
    (0x39C374, b'C (Skip)', 'C (Saut)', 'utf-8', 'Menu système - Clavier', 'Steam 2932384'),
    # Z (Rewind)
    (0x39C380, b'Z (Rewind)', 'Z (Retour)', 'utf-8', 'Menu système - Clavier', 'Steam 2932384'),
    # Disable
    (0x39C38C, b'Disable', 'Aucun', 'utf-8', 'Menu système - Commandes', 'Steam 2932384'),
    # Forward Once
    (0x39C394, b'Forward Once', 'Avancer (1)', 'utf-8', 'Menu système - Commandes', 'Steam 2932384'),
    # Right Arrow
    (0x39C3A4, b'Right Arrow', 'Flèche →', 'utf-8', 'Menu système - Clavier', 'Steam 2932384'),
    # Rewind Once
    (0x39C3B0, b'Rewind Once', 'Reculer (1)', 'utf-8', 'Menu système - Commandes', 'Steam 2932384'),
    # Left Arrow
    (0x39C3BC, b'Left Arrow', 'Flèche ←', 'utf-8', 'Menu système - Clavier', 'Steam 2932384'),
    # Backlog
    (0x39C3C8, b'Backlog', 'Histor.', 'utf-8', 'Menu système - Commandes', 'Steam 2932384'),
    # Up Arrow
    (0x39C3D0, b'Up Arrow', 'Flèche ↑', 'utf-8', 'Menu système - Clavier', 'Steam 2932384'),
    # Hide Window
    (0x39C3DC, b'Hide Window', 'Masquer', 'utf-8', 'Menu système - Commandes', 'Steam 2932384'),
    # Page Up
    (0x39C3E8, b'Page Up', 'Pg haut', 'utf-8', 'Menu système - Clavier', 'Steam 2932384'),
    # Quick Save
    (0x39C3F0, b'Quick Save', 'Sauv. flash', 'utf-8', 'Menu système - Clavier', 'Steam 2932384'),
    # Wheel up
    (0x39C4E0, b'Wheel up', 'Molette ↑', 'utf-8', 'Menu système - Souris', 'Steam 2932384'),
    # Wheel down
    (0x39C4EC, b'Wheel down', 'Molette ↓', 'utf-8', 'Menu système - Souris', 'Steam 2932384'),
    #      Off     
    (0x39C4F8, b'     Off     ', '     Non     ', 'utf-8', 'Menu système - Souris', 'Steam 2932384'),
    # Dialog and Choices
    (0x39C508, b'Dialog and Choices', 'Dialogue et choix', 'utf-8', 'Menu système - Souris', 'Steam 2932384'),
    # All cursors
    (0x39C51C, b'All cursors', 'Ts boutons', 'utf-8', 'Menu système - Souris', 'Steam 2932384'),
    # Snap pointer
    (0x39C528, b'Snap pointer', 'Align. souris', 'utf-8', 'Menu système - Souris', 'Steam 2932384'),
    # Gesture
    (0x39C538, b'Gesture', 'Gestes', 'utf-8', 'Menu système - Souris', 'Steam 2932384'),
    # 【Gesture】If you set it to ❝On❞, you can use the same gesture as the touch operation such as flick with the mouse.
    (0x39C5E8, b'\xe3\x80\x90Gesture\xe3\x80\x91If you set it to \xe2\x9d\x9dOn\xe2\x9d\x9e, you can use the same gesture as the touch operation such as flick with the mouse.', '【Gestes】Avec ❝Oui❞, la souris reproduit les gestes tactiles, comme le balayage.', 'utf-8', 'Menu système - Souris', 'Steam 2932384'),
    # Rewind
    (0x39C6DC, b'Rewind', 'Retour', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Jump Forward
    (0x39C6E4, b'Jump Forward', 'Saut avant', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Jump Back
    (0x39C6F4, b'Jump Back', 'Saut retour', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Select Language
    (0x39C700, b'Select Language', 'Choisir langue', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Two finger tap
    (0x39C710, b'Two finger tap', 'Appui 2 doigts', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Drag in the message window to skip.\nAuto skip by swiping (unlock by tapping).
    (0x39C920, b'Drag in the message window to skip.\nAuto skip by swiping (unlock by tapping).', 'Glisse dans le texte pour sauter.\nBalaye pour défiler, touche pour arrêter.', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Drag in the message window to rewind.\nFlick and auto swiping (unlock by tapping).
    (0x39C970, b'Drag in the message window to rewind.\nFlick and auto swiping (unlock by tapping).', 'Glisse dans le texte pour reculer.\nBalaye pour défiler, puis touche pour arrêter.', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Swipe outside the message window jumps to next choice, or the end of previously read text.
    (0x39C9C8, b'Swipe outside the message window jumps to next choice, or the end of previously read text.', 'Balaye hors du texte pour atteindre le prochain choix ou la fin du texte lu.', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Swipe outside the message window to jump to previous choice.
    (0x39CA24, b'Swipe outside the message window to jump to previous choice.', 'Balaye hors du texte pour revenir au choix précédent.', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Full Screen
    (0x39CB84, b'Full Screen', 'Plein ecran', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # Window
    (0x39CB90, b'Window', 'Fenetre', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # Screen Mode
    (0x39CB98, b'Screen Mode', 'Mode écran', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # Window Size
    (0x39CBB4, b'Window Size', 'Dim. écran', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # Low resolution
    (0x39CBC0, b'Low resolution', 'Basse résol.', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # Movie Quality
    (0x39CBDC, b'Movie Quality', 'Qualité vidéo', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # High
    (0x39CBEC, b'High', 'Haute', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # Above Normal
    (0x39CBF4, b'Above Normal', 'Supérieure', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # Normal
    (0x39CC04, b'Normal', 'Normale', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # Process Priority
    (0x39CC0C, b'Process Priority', 'Priorité du jeu', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # Sound API
    (0x39CC20, b'Sound API', 'API audio', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # Changes to the sound API settings will not take effect until the game is restarted.
    (0x39CC80, b'Changes to the sound API settings will not take effect until the game is restarted.', 'Relance le jeu pour appliquer le changement d’API audio.', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # There are no keywords.
    (0x39CF10, b'There are no keywords.', 'Aucun mot-clé.', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Next
    (0x39CF50, b'Next', 'Suivant', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Do you want to turn on the Battle Sequence?\n(Turning it off will not hinder the story progression.)
    (0x39F628, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00t\x00u\x00r\x00n\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00B\x00a\x00t\x00t\x00l\x00e\x00 \x00S\x00e\x00q\x00u\x00e\x00n\x00c\x00e\x00?\x00\n\x00(\x00T\x00u\x00r\x00n\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00o\x00f\x00f\x00 \x00w\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00h\x00i\x00n\x00d\x00e\x00r\x00 \x00t\x00h\x00e\x00 \x00s\x00t\x00o\x00r\x00y\x00 \x00p\x00r\x00o\x00g\x00r\x00e\x00s\x00s\x00i\x00o\x00n\x00.\x00)\x00', 'Activer les combats ?\n(Les désactiver ne bloque pas l’histoire.)', 'utf-16-le', 'Options des mini-jeux', 'Steam 2932384'),
    # Do you want to turn on the Batting Practice?\n(Turning it off will not hinder the story progression.)
    (0x39F748, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00t\x00u\x00r\x00n\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00B\x00a\x00t\x00t\x00i\x00n\x00g\x00 \x00P\x00r\x00a\x00c\x00t\x00i\x00c\x00e\x00?\x00\n\x00(\x00T\x00u\x00r\x00n\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00o\x00f\x00f\x00 \x00w\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00h\x00i\x00n\x00d\x00e\x00r\x00 \x00t\x00h\x00e\x00 \x00s\x00t\x00o\x00r\x00y\x00 \x00p\x00r\x00o\x00g\x00r\x00e\x00s\x00s\x00i\x00o\x00n\x00.\x00)\x00', 'Activer l’entraînement de baseball ?\n(Le désactiver ne bloque pas l’histoire.)', 'utf-16-le', 'Options des mini-jeux', 'Steam 2932384'),
    # Do you want to turn on the Battle Rankings?\n(Turning it off will not hinder the story progression.)
    (0x39F870, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00t\x00u\x00r\x00n\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00B\x00a\x00t\x00t\x00l\x00e\x00 \x00R\x00a\x00n\x00k\x00i\x00n\x00g\x00s\x00?\x00\n\x00(\x00T\x00u\x00r\x00n\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00o\x00f\x00f\x00 \x00w\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00h\x00i\x00n\x00d\x00e\x00r\x00 \x00t\x00h\x00e\x00 \x00s\x00t\x00o\x00r\x00y\x00 \x00p\x00r\x00o\x00g\x00r\x00e\x00s\x00s\x00i\x00o\x00n\x00.\x00)\x00', 'Activer le classement des combats ?\n(Ce choix ne change pas l’histoire.)', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # Do you want to turn on the shooting game?\nIf turned on, you can choose normal mode or easy mode.\n(Turning it on or changing to easy will not affect the story.)
    (0x39F9E0, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00t\x00u\x00r\x00n\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00s\x00h\x00o\x00o\x00t\x00i\x00n\x00g\x00 \x00g\x00a\x00m\x00e\x00?\x00\n\x00I\x00f\x00 \x00t\x00u\x00r\x00n\x00e\x00d\x00 \x00o\x00n\x00,\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00c\x00h\x00o\x00o\x00s\x00e\x00 \x00n\x00o\x00r\x00m\x00a\x00l\x00 \x00m\x00o\x00d\x00e\x00 \x00o\x00r\x00 \x00e\x00a\x00s\x00y\x00 \x00m\x00o\x00d\x00e\x00.\x00\n\x00(\x00T\x00u\x00r\x00n\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00o\x00n\x00 \x00o\x00r\x00 \x00c\x00h\x00a\x00n\x00g\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00e\x00a\x00s\x00y\x00 \x00w\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00a\x00f\x00f\x00e\x00c\x00t\x00 \x00t\x00h\x00e\x00 \x00s\x00t\x00o\x00r\x00y\x00.\x00)\x00', 'Activer le jeu de tir ?\nTu pourras choisir le mode normal ou facile.\n(Ce choix ne change pas l’histoire.)', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # Do you want to reset Saya's root?\n(If yes, you will get to start over her route.)
    (0x39FB88, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00r\x00e\x00s\x00e\x00t\x00 \x00S\x00a\x00y\x00a\x00'\x00s\x00 \x00r\x00o\x00o\x00t\x00?\x00\n\x00(\x00I\x00f\x00 \x00y\x00e\x00s\x00,\x00 \x00y\x00o\x00u\x00 \x00w\x00i\x00l\x00l\x00 \x00g\x00e\x00t\x00 \x00t\x00o\x00 \x00s\x00t\x00a\x00r\x00t\x00 \x00o\x00v\x00e\x00r\x00 \x00h\x00e\x00r\x00 \x00r\x00o\x00u\x00t\x00e\x00.\x00)\x00", 'Recommencer la route de Saya ?\n(Oui permet de la reprendre du début.)', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # %s received the title ❝%s❞！
    (0x3A0A4C, b"%\x00s\x00 \x00r\x00e\x00c\x00e\x00i\x00v\x00e\x00d\x00 \x00t\x00h\x00e\x00 \x00t\x00i\x00t\x00l\x00e\x00 \x00]'%\x00s\x00^'\x01\xff", '%s reçoit le titre ❝%s❞ !', 'utf-16-le', 'Combat - classement', 'Steam 2932384'),
    # %s returned the title ❝%s❞ and became the ❝Provisional Ruler of the Battle Rankings❞
    (0x3A0AE8, b"%\x00s\x00 \x00r\x00e\x00t\x00u\x00r\x00n\x00e\x00d\x00 \x00t\x00h\x00e\x00 \x00t\x00i\x00t\x00l\x00e\x00 \x00]'%\x00s\x00^' \x00a\x00n\x00d\x00 \x00b\x00e\x00c\x00a\x00m\x00e\x00 \x00t\x00h\x00e\x00 \x00]'P\x00r\x00o\x00v\x00i\x00s\x00i\x00o\x00n\x00a\x00l\x00 \x00R\x00u\x00l\x00e\x00r\x00 \x00o\x00f\x00 \x00t\x00h\x00e\x00 \x00B\x00a\x00t\x00t\x00l\x00e\x00 \x00R\x00a\x00n\x00k\x00i\x00n\x00g\x00s\x00^'", '%s rend le titre ❝%s❞ et devient ❝Champion provisoire du classement❞', 'utf-16-le', 'Combat - classement', 'Steam 2932384'),
    # %s received the title❝Provisional Ruler of the Battle Rankings❞！
    (0x3A0BC8, b"%\x00s\x00 \x00r\x00e\x00c\x00e\x00i\x00v\x00e\x00d\x00 \x00t\x00h\x00e\x00 \x00t\x00i\x00t\x00l\x00e\x00]'P\x00r\x00o\x00v\x00i\x00s\x00i\x00o\x00n\x00a\x00l\x00 \x00R\x00u\x00l\x00e\x00r\x00 \x00o\x00f\x00 \x00t\x00h\x00e\x00 \x00B\x00a\x00t\x00t\x00l\x00e\x00 \x00R\x00a\x00n\x00k\x00i\x00n\x00g\x00s\x00^'\x01\xff", '%s reçoit le titre ❝Champion provisoire du classement❞ !', 'utf-16-le', 'Combat - classement', 'Steam 2932384'),
    # Do you Give Up?
    (0x3A1AEC, b'Do you Give Up?', 'Abandonner ?', 'utf-8', 'Menu système - Combat', 'Steam 2932384'),
    # Club Member
    (0x3A1FC0, b'C\x00l\x00u\x00b\x00 \x00M\x00e\x00m\x00b\x00e\x00r\x00', 'Équipière', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # Girls can roll it up and use it as a sword. (By Kyousuke)
    (0x3A3548, b'G\x00i\x00r\x00l\x00s\x00 \x00c\x00a\x00n\x00 \x00r\x00o\x00l\x00l\x00 \x00i\x00t\x00 \x00u\x00p\x00 \x00a\x00n\x00d\x00 \x00u\x00s\x00e\x00 \x00i\x00t\x00 \x00a\x00s\x00 \x00a\x00 \x00s\x00w\x00o\x00r\x00d\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Les filles peuvent le rouler en guise d’épée. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Since some people throw pieces of eraser during classes, I give the green light. (By Kyousuke)
    (0x3A3608, b'S\x00i\x00n\x00c\x00e\x00 \x00s\x00o\x00m\x00e\x00 \x00p\x00e\x00o\x00p\x00l\x00e\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00p\x00i\x00e\x00c\x00e\x00s\x00 \x00o\x00f\x00 \x00e\x00r\x00a\x00s\x00e\x00r\x00 \x00d\x00u\x00r\x00i\x00n\x00g\x00 \x00c\x00l\x00a\x00s\x00s\x00e\x00s\x00,\x00 \x00I\x00 \x00g\x00i\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00g\x00r\x00e\x00e\x00n\x00 \x00l\x00i\x00g\x00h\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Certains lancent déjà des bouts de gomme en classe, alors j’autorise. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Well, it's okay to throw it. Some teachers do that. (By Kyousuke)
    (0x3A3710, b"W\x00e\x00l\x00l\x00,\x00 \x00i\x00t\x00'\x00s\x00 \x00o\x00k\x00a\x00y\x00 \x00t\x00o\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00i\x00t\x00.\x00 \x00S\x00o\x00m\x00e\x00 \x00t\x00e\x00a\x00c\x00h\x00e\x00r\x00s\x00 \x00d\x00o\x00 \x00t\x00h\x00a\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'On peut le lancer. Même certains profs le font. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # It's okay to throw pillows like you would in a pillow fight. (By Kyousuke)
    (0x3A37C0, b"I\x00t\x00'\x00s\x00 \x00o\x00k\x00a\x00y\x00 \x00t\x00o\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00p\x00i\x00l\x00l\x00o\x00w\x00s\x00 \x00l\x00i\x00k\x00e\x00 \x00y\x00o\x00u\x00 \x00w\x00o\x00u\x00l\x00d\x00 \x00i\x00n\x00 \x00a\x00 \x00p\x00i\x00l\x00l\x00o\x00w\x00 \x00f\x00i\x00g\x00h\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Lancez les oreillers comme en pleine bataille de polochons. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # It's okay to throw the soil from Koshien like you would be praying. (By Kyousuke)
    (0x3A3880, b"I\x00t\x00'\x00s\x00 \x00o\x00k\x00a\x00y\x00 \x00t\x00o\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00t\x00h\x00e\x00 \x00s\x00o\x00i\x00l\x00 \x00f\x00r\x00o\x00m\x00 \x00K\x00o\x00s\x00h\x00i\x00e\x00n\x00 \x00l\x00i\x00k\x00e\x00 \x00y\x00o\x00u\x00 \x00w\x00o\x00u\x00l\x00d\x00 \x00b\x00e\x00 \x00p\x00r\x00a\x00y\x00i\x00n\x00g\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Vous pouvez jeter la terre du Koshien comme pour une prière. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # His shape is just asking to be thrown anyway, I give the green light. (By Kyousuke)
    (0x3A3980, b'H\x00i\x00s\x00 \x00s\x00h\x00a\x00p\x00e\x00 \x00i\x00s\x00 \x00j\x00u\x00s\x00t\x00 \x00a\x00s\x00k\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00t\x00h\x00r\x00o\x00w\x00n\x00 \x00a\x00n\x00y\x00w\x00a\x00y\x00,\x00 \x00I\x00 \x00g\x00i\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00g\x00r\x00e\x00e\x00n\x00 \x00l\x00i\x00g\x00h\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Sa forme donne envie de le lancer, alors j’autorise. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Guys can only use the soft rubber part. (By Kyousuke)
    (0x3A3A68, b'G\x00u\x00y\x00s\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00u\x00s\x00e\x00 \x00t\x00h\x00e\x00 \x00s\x00o\x00f\x00t\x00 \x00r\x00u\x00b\x00b\x00e\x00r\x00 \x00p\x00a\x00r\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Garçons : utilisez le caoutchouc mou seul. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Guys can only use the netting. (By Kyousuke)
    (0x3A3B10, b'G\x00u\x00y\x00s\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00u\x00s\x00e\x00 \x00t\x00h\x00e\x00 \x00n\x00e\x00t\x00t\x00i\x00n\x00g\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Garçons : n’utilisez que le filet. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # I saw people striking each other with burdock on TV, so it's ok to just hit with it. (By Kyousuke)
    (0x3A3BC0, b"I\x00 \x00s\x00a\x00w\x00 \x00p\x00e\x00o\x00p\x00l\x00e\x00 \x00s\x00t\x00r\x00i\x00k\x00i\x00n\x00g\x00 \x00e\x00a\x00c\x00h\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00w\x00i\x00t\x00h\x00 \x00b\x00u\x00r\x00d\x00o\x00c\x00k\x00 \x00o\x00n\x00 \x00T\x00V\x00,\x00 \x00s\x00o\x00 \x00i\x00t\x00'\x00s\x00 \x00o\x00k\x00 \x00t\x00o\x00 \x00j\x00u\x00s\x00t\x00 \x00h\x00i\x00t\x00 \x00w\x00i\x00t\x00h\x00 \x00i\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'J’ai vu des gens se frapper avec de la bardane à la télé, alors j’autorise. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Masato has already used it in a battle, so I give the green light. (By Kyousuke)
    (0x3A3CD8, b'M\x00a\x00s\x00a\x00t\x00o\x00 \x00h\x00a\x00s\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00 \x00u\x00s\x00e\x00d\x00 \x00i\x00t\x00 \x00i\x00n\x00 \x00a\x00 \x00b\x00a\x00t\x00t\x00l\x00e\x00,\x00 \x00s\x00o\x00 \x00I\x00 \x00g\x00i\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00g\x00r\x00e\x00e\x00n\x00 \x00l\x00i\x00g\x00h\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Masato s’en est déjà servi en combat, alors j’autorise. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # You can only fight by manipulating the hero. (By Kyousuke)
    (0x3A3DB8, b'Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00f\x00i\x00g\x00h\x00t\x00 \x00b\x00y\x00 \x00m\x00a\x00n\x00i\x00p\x00u\x00l\x00a\x00t\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00h\x00e\x00r\x00o\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Pour combattre, manipulez seulement le héros. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # You can only fight by manipulating the phantom. (By Kyousuke)
    (0x3A3E68, b'Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00f\x00i\x00g\x00h\x00t\x00 \x00b\x00y\x00 \x00m\x00a\x00n\x00i\x00p\x00u\x00l\x00a\x00t\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00p\x00h\x00a\x00n\x00t\x00o\x00m\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Pour combattre, manipulez seulement le fantôme. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # You can only fight by manipulating the robot.(By Kyousuke)
    (0x3A3F20, b'Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00f\x00i\x00g\x00h\x00t\x00 \x00b\x00y\x00 \x00m\x00a\x00n\x00i\x00p\x00u\x00l\x00a\x00t\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00r\x00o\x00b\x00o\x00t\x00.\x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Pour combattre, manipulez seulement le robot. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # You may attack by dancing to the rhythm, but you have to close your eyes for immersion. (By Kyousuke)
    (0x3A3FF8, b'Y\x00o\x00u\x00 \x00m\x00a\x00y\x00 \x00a\x00t\x00t\x00a\x00c\x00k\x00 \x00b\x00y\x00 \x00d\x00a\x00n\x00c\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00t\x00h\x00e\x00 \x00r\x00h\x00y\x00t\x00h\x00m\x00,\x00 \x00b\x00u\x00t\x00 \x00y\x00o\x00u\x00 \x00h\x00a\x00v\x00e\x00 \x00t\x00o\x00 \x00c\x00l\x00o\x00s\x00e\x00 \x00y\x00o\x00u\x00r\x00 \x00e\x00y\x00e\x00s\x00 \x00f\x00o\x00r\x00 \x00i\x00m\x00m\x00e\x00r\x00s\x00i\x00o\x00n\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Vous pouvez attaquer en dansant, mais fermez les yeux pour vous mettre dans l’ambiance. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Guys can use it the way they would smack flies. (By Kyousuke)
    (0x3A4108, b'G\x00u\x00y\x00s\x00 \x00c\x00a\x00n\x00 \x00u\x00s\x00e\x00 \x00i\x00t\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00t\x00h\x00e\x00y\x00 \x00w\x00o\x00u\x00l\x00d\x00 \x00s\x00m\x00a\x00c\x00k\x00 \x00f\x00l\x00i\x00e\x00s\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Garçons : utilisez-le comme tapette à mouches. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # It's okay to shoot the rubber band from your finger. Kids play like that all the time. (By Kyousuke)
    (0x3A41D8, b"I\x00t\x00'\x00s\x00 \x00o\x00k\x00a\x00y\x00 \x00t\x00o\x00 \x00s\x00h\x00o\x00o\x00t\x00 \x00t\x00h\x00e\x00 \x00r\x00u\x00b\x00b\x00e\x00r\x00 \x00b\x00a\x00n\x00d\x00 \x00f\x00r\x00o\x00m\x00 \x00y\x00o\x00u\x00r\x00 \x00f\x00i\x00n\x00g\x00e\x00r\x00.\x00 \x00K\x00i\x00d\x00s\x00 \x00p\x00l\x00a\x00y\x00 \x00l\x00i\x00k\x00e\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00l\x00l\x00 \x00t\x00h\x00e\x00 \x00t\x00i\x00m\x00e\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Vous pouvez lancer l’élastique avec le doigt. Les gamins font ça tout le temps. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # It's actually dangerous to point fireworks at someone, don't try this at home. (By Kyousuke)
    (0x3A42E0, b"I\x00t\x00'\x00s\x00 \x00a\x00c\x00t\x00u\x00a\x00l\x00l\x00y\x00 \x00d\x00a\x00n\x00g\x00e\x00r\x00o\x00u\x00s\x00 \x00t\x00o\x00 \x00p\x00o\x00i\x00n\x00t\x00 \x00f\x00i\x00r\x00e\x00w\x00o\x00r\x00k\x00s\x00 \x00a\x00t\x00 \x00s\x00o\x00m\x00e\x00o\x00n\x00e\x00,\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00t\x00r\x00y\x00 \x00t\x00h\x00i\x00s\x00 \x00a\x00t\x00 \x00h\x00o\x00m\x00e\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Pointer des feux d’artifice sur quelqu’un est dangereux. Ne faites pas ça chez vous. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Just go ahead and throw it after you're done folding it. It's just paper anyway. (By Kyousuke)
    (0x3A43E8, b"J\x00u\x00s\x00t\x00 \x00g\x00o\x00 \x00a\x00h\x00e\x00a\x00d\x00 \x00a\x00n\x00d\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00i\x00t\x00 \x00a\x00f\x00t\x00e\x00r\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00d\x00o\x00n\x00e\x00 \x00f\x00o\x00l\x00d\x00i\x00n\x00g\x00 \x00i\x00t\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00j\x00u\x00s\x00t\x00 \x00p\x00a\x00p\x00e\x00r\x00 \x00a\x00n\x00y\x00w\x00a\x00y\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Lancez-le une fois le pliage fini. Après tout, ce n’est que du papier. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # It's a weapon of great potential against girls who hate bugs. (By Kyousuke)
    (0x3A44E0, b"I\x00t\x00'\x00s\x00 \x00a\x00 \x00w\x00e\x00a\x00p\x00o\x00n\x00 \x00o\x00f\x00 \x00g\x00r\x00e\x00a\x00t\x00 \x00p\x00o\x00t\x00e\x00n\x00t\x00i\x00a\x00l\x00 \x00a\x00g\x00a\x00i\x00n\x00s\x00t\x00 \x00g\x00i\x00r\x00l\x00s\x00 \x00w\x00h\x00o\x00 \x00h\x00a\x00t\x00e\x00 \x00b\x00u\x00g\x00s\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Arme redoutable contre les filles qui détestent les insectes. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Well, if worse comes to worst, you may throw it too. I give the green light. (By Kyousuke)
    (0x3A45C0, b'W\x00e\x00l\x00l\x00,\x00 \x00i\x00f\x00 \x00w\x00o\x00r\x00s\x00e\x00 \x00c\x00o\x00m\x00e\x00s\x00 \x00t\x00o\x00 \x00w\x00o\x00r\x00s\x00t\x00,\x00 \x00y\x00o\x00u\x00 \x00m\x00a\x00y\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00i\x00t\x00 \x00t\x00o\x00o\x00.\x00 \x00I\x00 \x00g\x00i\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00g\x00r\x00e\x00e\x00n\x00 \x00l\x00i\x00g\x00h\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Vous pouvez aussi le lancer en dernier recours. J’autorise. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # If you can count up to 9999, it's your victory. (By Kyousuke)
    (0x3A46C8, b"I\x00f\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00c\x00o\x00u\x00n\x00t\x00 \x00u\x00p\x00 \x00t\x00o\x00 \x009\x009\x009\x009\x00,\x00 \x00i\x00t\x00'\x00s\x00 \x00y\x00o\x00u\x00r\x00 \x00v\x00i\x00c\x00t\x00o\x00r\x00y\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Si vous comptez jusqu’à 9999, vous gagnez. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Rolling the same numbers equals your opponent's death. (By Kyousuke)
    (0x3A4778, b"R\x00o\x00l\x00l\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00s\x00a\x00m\x00e\x00 \x00n\x00u\x00m\x00b\x00e\x00r\x00s\x00 \x00e\x00q\x00u\x00a\x00l\x00s\x00 \x00y\x00o\x00u\x00r\x00 \x00o\x00p\x00p\x00o\x00n\x00e\x00n\x00t\x00'\x00s\x00 \x00d\x00e\x00a\x00t\x00h\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Si les dés font un double, votre adversaire meurt. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # I give permission to hit with the parasol. But you can only hit guys seriously. (By Kyousuke)
    (0x3A4858, b'I\x00 \x00g\x00i\x00v\x00e\x00 \x00p\x00e\x00r\x00m\x00i\x00s\x00s\x00i\x00o\x00n\x00 \x00t\x00o\x00 \x00h\x00i\x00t\x00 \x00w\x00i\x00t\x00h\x00 \x00t\x00h\x00e\x00 \x00p\x00a\x00r\x00a\x00s\x00o\x00l\x00.\x00 \x00B\x00u\x00t\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00h\x00i\x00t\x00 \x00g\x00u\x00y\x00s\x00 \x00s\x00e\x00r\x00i\x00o\x00u\x00s\x00l\x00y\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Je permets les coups de parasol. On peut frapper fort sur les garçons seulement. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Before you attack, you must say ❝I will not forgive the lot of you!❞. (By Kyousuke)
    (0x3A4960, b"B\x00e\x00f\x00o\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00a\x00t\x00t\x00a\x00c\x00k\x00,\x00 \x00y\x00o\x00u\x00 \x00m\x00u\x00s\x00t\x00 \x00s\x00a\x00y\x00 \x00]'I\x00 \x00w\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00f\x00o\x00r\x00g\x00i\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00l\x00o\x00t\x00 \x00o\x00f\x00 \x00y\x00o\x00u\x00!\x00^'.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Avant d’attaquer, dites ❝Je ne pardonnerai à aucun de vous !❞. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Exit
    (0x3A516C, b'Exit', 'Quitter', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Now then, what should I do...
    (0x3A5194, b'N\x00o\x00w\x00 \x00t\x00h\x00e\x00n\x00,\x00 \x00w\x00h\x00a\x00t\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00I\x00 \x00d\x00o\x00.\x00.\x00.\x00', 'Alors, que faire…', 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # Now then, what should I do... We don't have anyone to play center field so it's rather tricky...
    (0x3A5218, b"N\x00o\x00w\x00 \x00t\x00h\x00e\x00n\x00,\x00 \x00w\x00h\x00a\x00t\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00I\x00 \x00d\x00o\x00.\x00.\x00.\x00 \x00W\x00e\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00h\x00a\x00v\x00e\x00 \x00a\x00n\x00y\x00o\x00n\x00e\x00 \x00t\x00o\x00 \x00p\x00l\x00a\x00y\x00 \x00c\x00e\x00n\x00t\x00e\x00r\x00 \x00f\x00i\x00e\x00l\x00d\x00 \x00s\x00o\x00 \x00i\x00t\x00'\x00s\x00 \x00r\x00a\x00t\x00h\x00e\x00r\x00 \x00t\x00r\x00i\x00c\x00k\x00y\x00.\x00.\x00.\x00", 'Que faire… On n’a personne au champ centre, ça se complique…', 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # This is my last chance to make changes. I should decide this carefully.
    (0x3A5318, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00m\x00y\x00 \x00l\x00a\x00s\x00t\x00 \x00c\x00h\x00a\x00n\x00c\x00e\x00 \x00t\x00o\x00 \x00m\x00a\x00k\x00e\x00 \x00c\x00h\x00a\x00n\x00g\x00e\x00s\x00.\x00 \x00I\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00d\x00e\x00c\x00i\x00d\x00e\x00 \x00t\x00h\x00i\x00s\x00 \x00c\x00a\x00r\x00e\x00f\x00u\x00l\x00l\x00y\x00.\x00', 'C’est ma dernière chance de changer l’équipe. Je dois bien réfléchir.', 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # That's Kyousuke for you. He decided everything in an instant, and he certainly thought it through...
    (0x3A53F0, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00 \x00f\x00o\x00r\x00 \x00y\x00o\x00u\x00.\x00 \x00H\x00e\x00 \x00d\x00e\x00c\x00i\x00d\x00e\x00d\x00 \x00e\x00v\x00e\x00r\x00y\x00t\x00h\x00i\x00n\x00g\x00 \x00i\x00n\x00 \x00a\x00n\x00 \x00i\x00n\x00s\x00t\x00a\x00n\x00t\x00,\x00 \x00a\x00n\x00d\x00 \x00h\x00e\x00 \x00c\x00e\x00r\x00t\x00a\x00i\x00n\x00l\x00y\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00t\x00 \x00i\x00t\x00 \x00t\x00h\x00r\x00o\x00u\x00g\x00h\x00.\x00.\x00.\x00", 'C’est bien Kyousuke. Il a tout décidé en un instant, et il a pensé à tout…', 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # An impenetrable formation... Wait, she just wants everyone around herself!
    (0x3A5508, b'A\x00n\x00 \x00i\x00m\x00p\x00e\x00n\x00e\x00t\x00r\x00a\x00b\x00l\x00e\x00 \x00f\x00o\x00r\x00m\x00a\x00t\x00i\x00o\x00n\x00.\x00.\x00.\x00 \x00W\x00a\x00i\x00t\x00,\x00 \x00s\x00h\x00e\x00 \x00j\x00u\x00s\x00t\x00 \x00w\x00a\x00n\x00t\x00s\x00 \x00e\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00 \x00a\x00r\x00o\x00u\x00n\x00d\x00 \x00h\x00e\x00r\x00s\x00e\x00l\x00f\x00!\x00', 'Une formation impénétrable… Attends, elle veut juste être au milieu !', 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # Wow, that's actually not bad at all... Wait, there are two Masatos!
    (0x3A55D8, b"W\x00o\x00w\x00,\x00 \x00t\x00h\x00a\x00t\x00'\x00s\x00 \x00a\x00c\x00t\x00u\x00a\x00l\x00l\x00y\x00 \x00n\x00o\x00t\x00 \x00b\x00a\x00d\x00 \x00a\x00t\x00 \x00a\x00l\x00l\x00.\x00.\x00.\x00 \x00W\x00a\x00i\x00t\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00a\x00r\x00e\x00 \x00t\x00w\x00o\x00 \x00M\x00a\x00s\x00a\x00t\x00o\x00s\x00!\x00", 'C’est pas mal du tout… Attends, il y a deux Masato !', 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # What sort of parallel world is that...
    (0x3A5670, b'W\x00h\x00a\x00t\x00 \x00s\x00o\x00r\x00t\x00 \x00o\x00f\x00 \x00p\x00a\x00r\x00a\x00l\x00l\x00e\x00l\x00 \x00w\x00o\x00r\x00l\x00d\x00 \x00i\x00s\x00 \x00t\x00h\x00a\x00t\x00.\x00.\x00.\x00', 'C’est quoi, ce monde parallèle…', 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # Rejected on the grounds of plain impossibility...
    (0x3A5700, b'R\x00e\x00j\x00e\x00c\x00t\x00e\x00d\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00g\x00r\x00o\x00u\x00n\x00d\x00s\x00 \x00o\x00f\x00 \x00p\x00l\x00a\x00i\x00n\x00 \x00i\x00m\x00p\x00o\x00s\x00s\x00i\x00b\x00i\x00l\x00i\x00t\x00y\x00.\x00.\x00.\x00', 'Refusé. C’est tout simplement impossible…', 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # Who are they asking, and what about...?
    (0x3A5790, b'W\x00h\x00o\x00 \x00a\x00r\x00e\x00 \x00t\x00h\x00e\x00y\x00 \x00a\x00s\x00k\x00i\x00n\x00g\x00,\x00 \x00a\x00n\x00d\x00 \x00w\x00h\x00a\x00t\x00 \x00a\x00b\x00o\x00u\x00t\x00.\x00.\x00.\x00?\x00', 'Ils demandent quoi, et à qui… ?', 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # Do you want to exit?
    (0x3A57E0, b'Do you want to exit?', 'Veux-tu quitter ?', 'utf-8', 'Cafétéria - sortie', 'Steam 2932384'),
    # `Male Student@❝There's nothing on the tray!❞
    (0x3A5940, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00t\x00r\x00a\x00y\x00!\x00^'", '`Élève@❝Le plateau est vide !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # Male Student@❝Hey, there's nothing on the tray!❞
    (0x3A59D0, b"M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00t\x00r\x00a\x00y\x00!\x00^'", 'Élève@❝Hé ! Le plateau est vide !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝There's no rice!❞
    (0x3A5A60, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00r\x00i\x00c\x00e\x00!\x00^'", '`Élève@❝Il manque le riz !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, there's no rice!❞
    (0x3A5AD0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00r\x00i\x00c\x00e\x00!\x00^'", '`Élève@❝Hé, il manque le riz !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝There's no miso soup!❞
    (0x3A5B48, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00m\x00i\x00s\x00o\x00 \x00s\x00o\x00u\x00p\x00!\x00^'", '`Élève@❝Il manque la soupe miso !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, there's no miso soup!❞
    (0x3A5BC0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00m\x00i\x00s\x00o\x00 \x00s\x00o\x00u\x00p\x00!\x00^'", '`Élève@❝Hé, il manque la soupe miso !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝You only gave me the plate!❞
    (0x3A5C40, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'Y\x00o\x00u\x00 \x00o\x00n\x00l\x00y\x00 \x00g\x00a\x00v\x00e\x00 \x00m\x00e\x00 \x00t\x00h\x00e\x00 \x00p\x00l\x00a\x00t\x00e\x00!\x00^'", '`Élève@❝J’ai juste une assiette !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, you only gave me the plate!❞
    (0x3A5CC0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00y\x00o\x00u\x00 \x00o\x00n\x00l\x00y\x00 \x00g\x00a\x00v\x00e\x00 \x00m\x00e\x00 \x00t\x00h\x00e\x00 \x00p\x00l\x00a\x00t\x00e\x00!\x00^'", '`Élève@❝Hé, j’ai juste une assiette !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Is that a cabbage special!?❞
    (0x3A5D48, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00 \x00c\x00a\x00b\x00b\x00a\x00g\x00e\x00 \x00s\x00p\x00e\x00c\x00i\x00a\x00l\x00!\x00?\x00^'", '`Élève@❝C’est le menu spécial chou ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝There aren't enough side dishes!❞
    (0x3A5DD0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00 \x00a\x00r\x00e\x00n\x00'\x00t\x00 \x00e\x00n\x00o\x00u\x00g\x00h\x00 \x00s\x00i\x00d\x00e\x00 \x00d\x00i\x00s\x00h\x00e\x00s\x00!\x00^'", '`Élève@❝Il manque des accompagnements !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, there aren't enough side dishes!❞
    (0x3A5E68, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00a\x00r\x00e\x00n\x00'\x00t\x00 \x00e\x00n\x00o\x00u\x00g\x00h\x00 \x00s\x00i\x00d\x00e\x00 \x00d\x00i\x00s\x00h\x00e\x00s\x00!\x00^'", '`Élève@❝Hé, il manque des accompagnements !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Why did you put rice on it!?❞
    (0x3A5F08, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00y\x00 \x00d\x00i\x00d\x00 \x00y\x00o\x00u\x00 \x00p\x00u\x00t\x00 \x00r\x00i\x00c\x00e\x00 \x00o\x00n\x00 \x00i\x00t\x00!\x00?\x00^'", '`Élève@❝Pourquoi mettre du riz ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, I can't drink miso soup like this!❞
    (0x3A5FF0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00I\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00d\x00r\x00i\x00n\x00k\x00 \x00m\x00i\x00s\x00o\x00 \x00s\x00o\x00u\x00p\x00 \x00l\x00i\x00k\x00e\x00 \x00t\x00h\x00i\x00s\x00!\x00^'", '`Élève@❝Hé, comment je bois ma soupe miso ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Why did you put rice and onigiri on it!?❞
    (0x3A6098, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00y\x00 \x00d\x00i\x00d\x00 \x00y\x00o\x00u\x00 \x00p\x00u\x00t\x00 \x00r\x00i\x00c\x00e\x00 \x00a\x00n\x00d\x00 \x00o\x00n\x00i\x00g\x00i\x00r\x00i\x00 \x00o\x00n\x00 \x00i\x00t\x00!\x00?\x00^'", '`Élève@❝Pourquoi du riz et des onigiris ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Thank you!❞
    (0x3A6164, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00a\x00n\x00k\x00 \x00y\x00o\x00u\x00!\x00^'", '`Élève@❝Merci !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Thanks!❞
    (0x3A61BC, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00a\x00n\x00k\x00s\x00!\x00^'", '`Élève@❝Merci !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Sankyuu!❞
    (0x3A620C, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'S\x00a\x00n\x00k\x00y\x00u\x00u\x00!\x00^'", '`Élève@❝Merci bien !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝There's only jelly on it!❞
    (0x3A6268, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00o\x00n\x00 \x00i\x00t\x00!\x00^'", '`Élève@❝Il n’y a que de la gelée !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, there's only jelly on it!❞
    (0x3A62E8, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00o\x00n\x00 \x00i\x00t\x00!\x00^'", '`Élève@❝Hé, il n’y a que de la gelée !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Do you expect me to eat all this jelly!?❞
    (0x3A6380, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'D\x00o\x00 \x00y\x00o\x00u\x00 \x00e\x00x\x00p\x00e\x00c\x00t\x00 \x00m\x00e\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00a\x00l\x00l\x00 \x00t\x00h\x00i\x00s\x00 \x00j\x00e\x00l\x00l\x00y\x00!\x00?\x00^'", '`Élève@❝Tu veux que je mange toute cette gelée ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝There's nothing but jelly on it!❞
    (0x3A6420, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00t\x00h\x00i\x00n\x00g\x00 \x00b\x00u\x00t\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00o\x00n\x00 \x00i\x00t\x00!\x00^'", '`Élève@❝Rien que de la gelée !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, there's nothing but jelly on it!❞
    (0x3A64B0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00t\x00h\x00i\x00n\x00g\x00 \x00b\x00u\x00t\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00o\x00n\x00 \x00i\x00t\x00!\x00^'", '`Élève@❝Hé, rien que de la gelée !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Why is it all covered with jelly!?❞
    (0x3A6558, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00y\x00 \x00i\x00s\x00 \x00i\x00t\x00 \x00a\x00l\x00l\x00 \x00c\x00o\x00v\x00e\x00r\x00e\x00d\x00 \x00w\x00i\x00t\x00h\x00 \x00j\x00e\x00l\x00l\x00y\x00!\x00?\x00^'", '`Élève@❝Pourquoi tout est couvert de gelée ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, why is there so much jelly!?❞
    (0x3A65F8, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00w\x00h\x00y\x00 \x00i\x00s\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00m\x00u\x00c\x00h\x00 \x00j\x00e\x00l\x00l\x00y\x00!\x00?\x00^'", '`Élève@❝Hé, pourquoi autant de gelée ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝How about giving me something to eat!?❞
    (0x3A6690, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00o\x00w\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00g\x00i\x00v\x00i\x00n\x00g\x00 \x00m\x00e\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00!\x00?\x00^'", '`Élève@❝Tu comptes me donner à manger ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝My belly will blow up if I eat all of this!❞
    (0x3A6738, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'M\x00y\x00 \x00b\x00e\x00l\x00l\x00y\x00 \x00w\x00i\x00l\x00l\x00 \x00b\x00l\x00o\x00w\x00 \x00u\x00p\x00 \x00i\x00f\x00 \x00I\x00 \x00e\x00a\x00t\x00 \x00a\x00l\x00l\x00 \x00o\x00f\x00 \x00t\x00h\x00i\x00s\x00!\x00^'", '`Élève@❝Je vais éclater si je mange tout !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝I can't eat all this...❞
    (0x3A67E0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00e\x00a\x00t\x00 \x00a\x00l\x00l\x00 \x00t\x00h\x00i\x00s\x00.\x00.\x00.\x00^'", '`Élève@❝Je peux pas manger tout ça…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Do you expect me to eat all of this...?❞
    (0x3A6860, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'D\x00o\x00 \x00y\x00o\x00u\x00 \x00e\x00x\x00p\x00e\x00c\x00t\x00 \x00m\x00e\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00a\x00l\x00l\x00 \x00o\x00f\x00 \x00t\x00h\x00i\x00s\x00.\x00.\x00.\x00?\x00^'", '`Élève@❝Je suis censé manger tout ça… ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Is this really correct...?❞
    (0x3A68F8, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00s\x00 \x00t\x00h\x00i\x00s\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00c\x00o\x00r\x00r\x00e\x00c\x00t\x00.\x00.\x00.\x00?\x00^'", '`Élève@❝C’est bien ça… ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Isn't there something wrong with this?❞
    (0x3A6980, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00w\x00r\x00o\x00n\x00g\x00 \x00w\x00i\x00t\x00h\x00 \x00t\x00h\x00i\x00s\x00?\x00^'", '`Élève@❝Il y a pas une erreur ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, isn't there something wrong with this?❞
    (0x3A6A20, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00i\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00w\x00r\x00o\x00n\x00g\x00 \x00w\x00i\x00t\x00h\x00 \x00t\x00h\x00i\x00s\x00?\x00^'", '`Élève@❝Hé, il y a pas une erreur ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey! It's totally not right!❞
    (0x3A6AD0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00!\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00n\x00o\x00t\x00 \x00r\x00i\x00g\x00h\x00t\x00!\x00^'", '`Élève@❝Hé ! C’est pas du tout ça !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, what the hell is this!?❞
    (0x3A6B90, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00w\x00h\x00a\x00t\x00 \x00t\x00h\x00e\x00 \x00h\x00e\x00l\x00l\x00 \x00i\x00s\x00 \x00t\x00h\x00i\x00s\x00!\x00?\x00^'", '`Élève@❝Hé, c’est quoi ça ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, what kind of joke is that!?❞
    (0x3A6BF0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00w\x00h\x00a\x00t\x00 \x00k\x00i\x00n\x00d\x00 \x00o\x00f\x00 \x00j\x00o\x00k\x00e\x00 \x00i\x00s\x00 \x00t\x00h\x00a\x00t\x00!\x00?\x00^'", '`Élève@❝Hé, c’est une blague ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝You didn't put anything on it...❞
    (0x3A6C80, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'Y\x00o\x00u\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00p\x00u\x00t\x00 \x00a\x00n\x00y\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00n\x00 \x00i\x00t\x00.\x00.\x00.\x00^'", '`Élève@❝Le plateau est vide…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝You didn't put anything on it...?❞
    (0x3A6D18, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'Y\x00o\x00u\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00p\x00u\x00t\x00 \x00a\x00n\x00y\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00n\x00 \x00i\x00t\x00.\x00.\x00.\x00?\x00^'", '`Élève@❝Le plateau est vide… ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝There's no onigiri...❞
    (0x3A6DB0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00o\x00n\x00i\x00g\x00i\x00r\x00i\x00.\x00.\x00.\x00^'", '`Élève@❝Il manque l’onigiri…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Where's my miso soup?❞
    (0x3A6E30, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00m\x00y\x00 \x00m\x00i\x00s\x00o\x00 \x00s\x00o\x00u\x00p\x00?\x00^'", '`Élève@❝Où est ma soupe miso ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝There's no miso soup...❞
    (0x3A6EB0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00m\x00i\x00s\x00o\x00 \x00s\x00o\x00u\x00p\x00.\x00.\x00.\x00^'", '`Élève@❝Il manque la soupe miso…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝There's no jelly...❞
    (0x3A6F30, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00j\x00e\x00l\x00l\x00y\x00.\x00.\x00.\x00^'", '`Élève@❝Il manque la gelée…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Where's my jelly?❞
    (0x3A6FA8, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00m\x00y\x00 \x00j\x00e\x00l\x00l\x00y\x00?\x00^'", '`Élève@❝Où est ma gelée ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝There's no jelly... I didn't really want it, though.❞
    (0x3A7038, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00j\x00e\x00l\x00l\x00y\x00.\x00.\x00.\x00 \x00I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00w\x00a\x00n\x00t\x00 \x00i\x00t\x00,\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00.\x00^'", '`Élève@❝Pas de gelée… Ça tombe bien, j’en voulais pas.❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝I can't eat all this miso soup...❞
    (0x3A7100, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00e\x00a\x00t\x00 \x00a\x00l\x00l\x00 \x00t\x00h\x00i\x00s\x00 \x00m\x00i\x00s\x00o\x00 \x00s\x00o\x00u\x00p\x00.\x00.\x00.\x00^'", '`Élève@❝Je peux pas boire toute cette soupe miso…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Is this croquette a bonus!?❞
    (0x3A7198, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00s\x00 \x00t\x00h\x00i\x00s\x00 \x00c\x00r\x00o\x00q\x00u\x00e\x00t\x00t\x00e\x00 \x00a\x00 \x00b\x00o\x00n\x00u\x00s\x00!\x00?\x00^'", '`Élève@❝La croquette est en plus ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝I didn't order a cutlet...❞
    (0x3A7228, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00o\x00r\x00d\x00e\x00r\x00 \x00a\x00 \x00c\x00u\x00t\x00l\x00e\x00t\x00.\x00.\x00.\x00^'", '`Élève@❝J’ai pas commandé d’escalope…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝What's that cutlet for!?❞
    (0x3A72B0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00a\x00t\x00'\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00c\x00u\x00t\x00l\x00e\x00t\x00 \x00f\x00o\x00r\x00!\x00?\x00^'", '`Élève@❝Pourquoi cette escalope ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Why did you give me a cutlet...?❞
    (0x3A7338, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00y\x00 \x00d\x00i\x00d\x00 \x00y\x00o\x00u\x00 \x00g\x00i\x00v\x00e\x00 \x00m\x00e\x00 \x00a\x00 \x00c\x00u\x00t\x00l\x00e\x00t\x00.\x00.\x00.\x00?\x00^'", '`Élève@❝Pourquoi me donner une escalope… ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝When did I ask for fried prawns?❞
    (0x3A73D0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00e\x00n\x00 \x00d\x00i\x00d\x00 \x00I\x00 \x00a\x00s\x00k\x00 \x00f\x00o\x00r\x00 \x00f\x00r\x00i\x00e\x00d\x00 \x00p\x00r\x00a\x00w\x00n\x00s\x00?\x00^'", '`Élève@❝J’ai commandé des crevettes panées, moi ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝I didn't order fries?❞
    (0x3A7468, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00o\x00r\x00d\x00e\x00r\x00 \x00f\x00r\x00i\x00e\x00s\x00?\x00^'", '`Élève@❝J’ai pas demandé de frites.❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Onigiri with cabbage?❞
    (0x3A74E0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'O\x00n\x00i\x00g\x00i\x00r\x00i\x00 \x00w\x00i\x00t\x00h\x00 \x00c\x00a\x00b\x00b\x00a\x00g\x00e\x00?\x00^'", '`Élève@❝Un onigiri au chou ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Thank you.❞
    (0x3A754C, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00a\x00n\x00k\x00 \x00y\x00o\x00u\x00.\x00^'", '`Élève@❝Merci.❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝There's only jelly...❞
    (0x3A75B8, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00j\x00e\x00l\x00l\x00y\x00.\x00.\x00.\x00^'", '`Élève@❝Il n’y a que de la gelée…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Why is there nothing but jelly?❞
    (0x3A7638, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00y\x00 \x00i\x00s\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00n\x00o\x00t\x00h\x00i\x00n\x00g\x00 \x00b\x00u\x00t\x00 \x00j\x00e\x00l\x00l\x00y\x00?\x00^'", '`Élève@❝Pourquoi que de la gelée ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Should the jelly really be there?❞
    (0x3A76C8, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'S\x00h\x00o\x00u\x00l\x00d\x00 \x00t\x00h\x00e\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00b\x00e\x00 \x00t\x00h\x00e\x00r\x00e\x00?\x00^'", '`Élève@❝La gelée est censée être là ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Is that a jelly special...?❞
    (0x3A7758, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00s\x00p\x00e\x00c\x00i\x00a\x00l\x00.\x00.\x00.\x00?\x00^'", '`Élève@❝C’est le menu spécial gelée… ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝I'd never order something so high on calories!?❞
    (0x3A77F0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00'\x00d\x00 \x00n\x00e\x00v\x00e\x00r\x00 \x00o\x00r\x00d\x00e\x00r\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00s\x00o\x00 \x00h\x00i\x00g\x00h\x00 \x00o\x00n\x00 \x00c\x00a\x00l\x00o\x00r\x00i\x00e\x00s\x00!\x00?\x00^'", '`Élève@❝Je commanderais jamais un truc aussi calorique !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝That's not even a lunch set!❞
    (0x3A78A0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00a\x00t\x00'\x00s\x00 \x00n\x00o\x00t\x00 \x00e\x00v\x00e\x00n\x00 \x00a\x00 \x00l\x00u\x00n\x00c\x00h\x00 \x00s\x00e\x00t\x00!\x00^'", '`Élève@❝C’est même pas un menu !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝This isn't even a lunch set!❞
    (0x3A7900, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00i\x00s\x00 \x00i\x00s\x00n\x00'\x00t\x00 \x00e\x00v\x00e\x00n\x00 \x00a\x00 \x00l\x00u\x00n\x00c\x00h\x00 \x00s\x00e\x00t\x00!\x00^'", '`Élève@❝C’est même pas un menu !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝What's with this weird combination!?❞
    (0x3A7990, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00a\x00t\x00'\x00s\x00 \x00w\x00i\x00t\x00h\x00 \x00t\x00h\x00i\x00s\x00 \x00w\x00e\x00i\x00r\x00d\x00 \x00c\x00o\x00m\x00b\x00i\x00n\x00a\x00t\x00i\x00o\x00n\x00!\x00?\x00^'", '`Élève@❝C’est quoi ce mélange bizarre ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝How can you even serve this with a straight face...❞
    (0x3A7A38, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00o\x00w\x00 \x00c\x00a\x00n\x00 \x00y\x00o\x00u\x00 \x00e\x00v\x00e\x00n\x00 \x00s\x00e\x00r\x00v\x00e\x00 \x00t\x00h\x00i\x00s\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00 \x00s\x00t\x00r\x00a\x00i\x00g\x00h\x00t\x00 \x00f\x00a\x00c\x00e\x00.\x00.\x00.\x00^'", '`Élève@❝Comment tu peux servir ça sans rire… ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝This is a mess!❞
    (0x3A7AF0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00a\x00 \x00m\x00e\x00s\x00s\x00!\x00^'", '`Élève@❝Quel bazar !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Hey... I really hope it's a joke...❞
    (0x3A7B70, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00.\x00.\x00.\x00 \x00I\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00h\x00o\x00p\x00e\x00 \x00i\x00t\x00'\x00s\x00 \x00a\x00 \x00j\x00o\x00k\x00e\x00.\x00.\x00.\x00^'", '`Élève@❝Dis… J’espère que c’est une blague.❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝There's only rice!❞
    (0x3A7CC0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00r\x00i\x00c\x00e\x00!\x00^'", '`Élève@❝Il n’y a que du riz !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, there's only rice!❞
    (0x3A7D30, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00r\x00i\x00c\x00e\x00!\x00^'", '`Élève@❝Hé, il n’y a que du riz !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝What am I supposed to do with jelly and rice!?❞
    (0x3A7DB8, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00a\x00t\x00 \x00a\x00m\x00 \x00I\x00 \x00s\x00u\x00p\x00p\x00o\x00s\x00e\x00d\x00 \x00t\x00o\x00 \x00d\x00o\x00 \x00w\x00i\x00t\x00h\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00a\x00n\x00d\x00 \x00r\x00i\x00c\x00e\x00!\x00?\x00^'", '`Élève@❝Qu’est-ce que je fais avec du riz et de la gelée ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Croquette curry, how lucky!❞
    (0x3A7EA0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'C\x00r\x00o\x00q\x00u\x00e\x00t\x00t\x00e\x00 \x00c\x00u\x00r\x00r\x00y\x00,\x00 \x00h\x00o\x00w\x00 \x00l\x00u\x00c\x00k\x00y\x00!\x00^'", '`Élève@❝Curry aux croquettes, super !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Cutlet curry, how lucky!❞
    (0x3A7F28, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'C\x00u\x00t\x00l\x00e\x00t\x00 \x00c\x00u\x00r\x00r\x00y\x00,\x00 \x00h\x00o\x00w\x00 \x00l\x00u\x00c\x00k\x00y\x00!\x00^'", '`Élève@❝Curry à l’escalope, super !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Fried prawn curry, how lucky!❞
    (0x3A7FB0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'F\x00r\x00i\x00e\x00d\x00 \x00p\x00r\x00a\x00w\x00n\x00 \x00c\x00u\x00r\x00r\x00y\x00,\x00 \x00h\x00o\x00w\x00 \x00l\x00u\x00c\x00k\x00y\x00!\x00^'", '`Élève@❝Curry aux crevettes, chouette !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Assorted curry, how lucky!❞
    (0x3A8040, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'A\x00s\x00s\x00o\x00r\x00t\x00e\x00d\x00 \x00c\x00u\x00r\x00r\x00y\x00,\x00 \x00h\x00o\x00w\x00 \x00l\x00u\x00c\x00k\x00y\x00!\x00^'", '`Élève@❝Curry aux fritures, super !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Cabbage doesn't go well with curry!❞
    (0x3A80D0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'C\x00a\x00b\x00b\x00a\x00g\x00e\x00 \x00d\x00o\x00e\x00s\x00n\x00'\x00t\x00 \x00g\x00o\x00 \x00w\x00e\x00l\x00l\x00 \x00w\x00i\x00t\x00h\x00 \x00c\x00u\x00r\x00r\x00y\x00!\x00^'", '`Élève@❝Le chou ne va pas avec le curry !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # Are you sure you want to end practice?
    (0x3A8430, b'Are you sure you want to end practice?', 'Terminer l’entraînement ?', 'utf-8', 'Baseball - sortie', 'Steam 2932384'),
    # `Kyousuke@❝Here we go!❞
    (0x3A8498, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'H\x00e\x00r\x00e\x00 \x00w\x00e\x00 \x00g\x00o\x00!\x00^'", '`Kyousuke@❝En avant !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Then, let's start!❞
    (0x3A84E8, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'T\x00h\x00e\x00n\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00s\x00t\x00a\x00r\x00t\x00!\x00^'", '`Kyousuke@❝On commence !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Batting exercise, start!❞
    (0x3A8548, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'B\x00a\x00t\x00t\x00i\x00n\x00g\x00 \x00e\x00x\x00e\x00r\x00c\x00i\x00s\x00e\x00,\x00 \x00s\x00t\x00a\x00r\x00t\x00!\x00^'", '`Kyousuke@❝À vos battes !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Batting and defense practice, start!❞
    (0x3A85B0, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'B\x00a\x00t\x00t\x00i\x00n\x00g\x00 \x00a\x00n\x00d\x00 \x00d\x00e\x00f\x00e\x00n\x00s\x00e\x00 \x00p\x00r\x00a\x00c\x00t\x00i\x00c\x00e\x00,\x00 \x00s\x00t\x00a\x00r\x00t\x00!\x00^'", '`Kyousuke@❝Batte et défense, c’est parti !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝There's still some time until the game, but don't get careless!❞
    (0x3A8648, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00s\x00t\x00i\x00l\x00l\x00 \x00s\x00o\x00m\x00e\x00 \x00t\x00i\x00m\x00e\x00 \x00u\x00n\x00t\x00i\x00l\x00 \x00t\x00h\x00e\x00 \x00g\x00a\x00m\x00e\x00,\x00 \x00b\x00u\x00t\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00g\x00e\x00t\x00 \x00c\x00a\x00r\x00e\x00l\x00e\x00s\x00s\x00!\x00^'", '`Kyousuke@❝Le match n’est pas pour tout de suite. Restez concentrés !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝It's almost time for the game, put your spirit into it!❞
    (0x3A8710, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'I\x00t\x00'\x00s\x00 \x00a\x00l\x00m\x00o\x00s\x00t\x00 \x00t\x00i\x00m\x00e\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00e\x00 \x00g\x00a\x00m\x00e\x00,\x00 \x00p\x00u\x00t\x00 \x00y\x00o\x00u\x00r\x00 \x00s\x00p\x00i\x00r\x00i\x00t\x00 \x00i\x00n\x00t\x00o\x00 \x00i\x00t\x00!\x00^'", '`Kyousuke@❝Le match approche. Donnez tout à l’entraînement !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝The game is tomorrow, Riki, let loose the dogs of war!❞
    (0x3A87C8, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'T\x00h\x00e\x00 \x00g\x00a\x00m\x00e\x00 \x00i\x00s\x00 \x00t\x00o\x00m\x00o\x00r\x00r\x00o\x00w\x00,\x00 \x00R\x00i\x00k\x00i\x00,\x00 \x00l\x00e\x00t\x00 \x00l\x00o\x00o\x00s\x00e\x00 \x00t\x00h\x00e\x00 \x00d\x00o\x00g\x00s\x00 \x00o\x00f\x00 \x00w\x00a\x00r\x00!\x00^'", '`Kyousuke@❝Le match est demain, Riki. Donne tout ce que t’as !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Resuming practice!❞
    (0x3A8890, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'R\x00e\x00s\x00u\x00m\x00i\x00n\x00g\x00 \x00p\x00r\x00a\x00c\x00t\x00i\x00c\x00e\x00!\x00^'", '`Kyousuke@❝On reprend !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, let's take a break.❞
    (0x3A88F0, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00t\x00a\x00k\x00e\x00 \x00a\x00 \x00b\x00r\x00e\x00a\x00k\x00.\x00^'", '`Kyousuke@❝Bon, on fait une pause.❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, let's take a break here.❞
    (0x3A8968, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00t\x00a\x00k\x00e\x00 \x00a\x00 \x00b\x00r\x00e\x00a\x00k\x00 \x00h\x00e\x00r\x00e\x00.\x00^'", '`Kyousuke@❝Bon, faisons une pause ici.❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, let's call it a day here.❞
    (0x3A89E8, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00c\x00a\x00l\x00l\x00 \x00i\x00t\x00 \x00a\x00 \x00d\x00a\x00y\x00 \x00h\x00e\x00r\x00e\x00.\x00^'", '`Kyousuke@❝On arrête là pour aujourd’hui.❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, that was a good sweat, let's end it here.❞
    (0x3A8A78, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00t\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00a\x00 \x00g\x00o\x00o\x00d\x00 \x00s\x00w\x00e\x00a\x00t\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00e\x00n\x00d\x00 \x00i\x00t\x00 \x00h\x00e\x00r\x00e\x00.\x00^'", '`Kyousuke@❝On a bien transpiré. On va s’arrêter là.❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, that's enough for today❞
    (0x3A8B20, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00t\x00h\x00a\x00t\x00'\x00s\x00 \x00e\x00n\x00o\x00u\x00g\x00h\x00 \x00f\x00o\x00r\x00 \x00t\x00o\x00d\x00a\x00y\x00^'", '`Kyousuke@❝Ça suffit pour aujourd’hui.❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, let's end it here. We really have been getting better by the day.❞
    (0x3A8BA0, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00e\x00n\x00d\x00 \x00i\x00t\x00 \x00h\x00e\x00r\x00e\x00.\x00 \x00W\x00e\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00h\x00a\x00v\x00e\x00 \x00b\x00e\x00e\x00n\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00b\x00e\x00t\x00t\x00e\x00r\x00 \x00b\x00y\x00 \x00t\x00h\x00e\x00 \x00d\x00a\x00y\x00.\x00^'", '`Kyousuke@❝Bon, on s’arrête là. On progresse de jour en jour, ça se voit.❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, over here next!❞
    (0x3A8CA0, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00o\x00v\x00e\x00r\x00 \x00h\x00e\x00r\x00e\x00 \x00n\x00e\x00x\x00t\x00!\x00^'", '`Kyousuke@❝Bon, par ici ensuite !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Riki, this way now!❞
    (0x3A8D10, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'R\x00i\x00k\x00i\x00,\x00 \x00t\x00h\x00i\x00s\x00 \x00w\x00a\x00y\x00 \x00n\x00o\x00w\x00!\x00^'", '`Kyousuke@❝Par ici, Riki !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `Kyousuke@❝Here next, Riki!❞
    (0x3A8D74, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'H\x00e\x00r\x00e\x00 \x00n\x00e\x00x\x00t\x00,\x00 \x00R\x00i\x00k\x00i\x00!\x00^'", '`Kyousuke@❝Ici, Riki !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # Is, isn't Rin looking different from usual!?
    (0x3A8DD0, b"I\x00s\x00,\x00 \x00i\x00s\x00n\x00'\x00t\x00 \x00R\x00i\x00n\x00 \x00l\x00o\x00o\x00k\x00i\x00n\x00g\x00 \x00d\x00i\x00f\x00f\x00e\x00r\x00e\x00n\x00t\x00 \x00f\x00r\x00o\x00m\x00 \x00u\x00s\x00u\x00a\x00l\x00!\x00?\x00", 'Rin n’a pas l’air comme d’habitude !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # S, she...
    (0x3A8E60, b'S\x00,\x00 \x00s\x00h\x00e\x00.\x00.\x00.\x00', 'E-elle…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # `Riki@❝Whoa, are you okay!?❞
    (0x3A8E88, b"`\x00R\x00i\x00k\x00i\x00@\x00]'W\x00h\x00o\x00a\x00,\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00o\x00k\x00a\x00y\x00!\x00?\x00^'", '`Riki@❝Hé, ça va !?❞', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # `Komari@❝It hurts, but I'm okay～.❞
    (0x3A8EF0, b"`\x00K\x00o\x00m\x00a\x00r\x00i\x00@\x00]'I\x00t\x00 \x00h\x00u\x00r\x00t\x00s\x00,\x00 \x00b\x00u\x00t\x00 \x00I\x00'\x00m\x00 \x00o\x00k\x00a\x00y\x00^\xff.\x00^'", '`Komari@❝J’ai mal, mais ça va…❞', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fortunately she didn't seem to be hurt.
    (0x3A8F60, b"F\x00o\x00r\x00t\x00u\x00n\x00a\x00t\x00e\x00l\x00y\x00 \x00s\x00h\x00e\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00s\x00e\x00e\x00m\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00h\x00u\x00r\x00t\x00.\x00", 'Heureusement, elle semble indemne.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # `Riki@❝Kud, are you okay!?❞
    (0x3A8FD0, b"`\x00R\x00i\x00k\x00i\x00@\x00]'K\x00u\x00d\x00,\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00o\x00k\x00a\x00y\x00!\x00?\x00^'", '`Riki@❝Kud, ça va !?❞', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # `Kud@❝wa, wafu～ ... toraburu teriburu akushindento desu ...❞
    (0x3A9030, b"`\x00K\x00u\x00d\x00@\x00]'w\x00a\x00,\x00 \x00w\x00a\x00f\x00u\x00^\xff \x00.\x00.\x00.\x00 \x00t\x00o\x00r\x00a\x00b\x00u\x00r\x00u\x00 \x00t\x00e\x00r\x00i\x00b\x00u\x00r\x00u\x00 \x00a\x00k\x00u\x00s\x00h\x00i\x00n\x00d\x00e\x00n\x00t\x00o\x00 \x00d\x00e\x00s\x00u\x00 \x00.\x00.\x00.\x00^'", '`Kud@❝Wafou… toraburu… terrible accident…❞', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Everyone else worriedly rushed to her, but it didn't seem like a big deal.
    (0x3A90E8, b"E\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00 \x00e\x00l\x00s\x00e\x00 \x00w\x00o\x00r\x00r\x00i\x00e\x00d\x00l\x00y\x00 \x00r\x00u\x00s\x00h\x00e\x00d\x00 \x00t\x00o\x00 \x00h\x00e\x00r\x00,\x00 \x00b\x00u\x00t\x00 \x00i\x00t\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00s\x00e\x00e\x00m\x00 \x00l\x00i\x00k\x00e\x00 \x00a\x00 \x00b\x00i\x00g\x00 \x00d\x00e\x00a\x00l\x00.\x00", 'Tout le monde accourt, inquiet. Ça n’a pas l’air grave.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # No sense.
    (0x3AA124, b'N\x00o\x00 \x00s\x00e\x00n\x00s\x00e\x00.\x00', 'Sans tact', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # No principles.
    (0x3AA148, b'N\x00o\x00 \x00p\x00r\x00i\x00n\x00c\x00i\x00p\x00l\x00e\x00s\x00.\x00', 'Sans principes.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haruchin Dynamic Throwing!!
    (0x3AA178, b'H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00D\x00y\x00n\x00a\x00m\x00i\x00c\x00 \x00T\x00h\x00r\x00o\x00w\x00i\x00n\x00g\x00!\x00!\x00', 'Lancer tonique de Haruchin!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haruchin's stories are long!!
    (0x3AA1D4, b"H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00'\x00s\x00 \x00s\x00t\x00o\x00r\x00i\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00l\x00o\x00n\x00g\x00!\x00!\x00", 'Haruchin parle trop longtemps', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haruchin's nape looks so wistful!!
    (0x3AA230, b"H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00'\x00s\x00 \x00n\x00a\x00p\x00e\x00 \x00l\x00o\x00o\x00k\x00s\x00 \x00s\x00o\x00 \x00w\x00i\x00s\x00t\x00f\x00u\x00l\x00!\x00!\x00", 'Quelle nuque triste, Haruchin!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Let me finish what I have to say～.
    (0x3AA2A0, b'L\x00e\x00t\x00 \x00m\x00e\x00 \x00f\x00i\x00n\x00i\x00s\x00h\x00 \x00w\x00h\x00a\x00t\x00 \x00I\x00 \x00h\x00a\x00v\x00e\x00 \x00t\x00o\x00 \x00s\x00a\x00y\x00^\xff.\x00', 'Laisse-moi finir, voyons !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Are you craving for a hamburger that bad? It's clear from the way you bat.
    (0x3AA300, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00c\x00r\x00a\x00v\x00i\x00n\x00g\x00 \x00f\x00o\x00r\x00 \x00a\x00 \x00h\x00a\x00m\x00b\x00u\x00r\x00g\x00e\x00r\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'T’as tant envie d’un hamburger ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about hamburger again? It's clear from the way you bat.
    (0x3AA3D8, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00h\x00a\x00m\x00b\x00u\x00r\x00g\x00e\x00r\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore les hamburgers ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into hamburgers, Riki. It's totally clear from the way you bat.
    (0x3AA488, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00h\x00a\x00m\x00b\x00u\x00r\x00g\x00e\x00r\x00s\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas aussi fan de burgers, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think of something other than hamburgers for once.
    (0x3AA578, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00h\x00a\x00m\x00b\x00u\x00r\x00g\x00e\x00r\x00s\x00 \x00f\x00o\x00r\x00 \x00o\x00n\x00c\x00e\x00.\x00', 'Ça suffit, pense à autre chose qu’aux burgers pour une fois.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want to eat a Tongari Corn that bad? It's clear from the way you bat.
    (0x3AA658, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00a\x00 \x00T\x00o\x00n\x00g\x00a\x00r\x00i\x00 \x00C\x00o\x00r\x00n\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'T’as tant envie de Tongari Corn ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about Tongari Corn again? It's clear from the way you bat.
    (0x3AA738, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00T\x00o\x00n\x00g\x00a\x00r\x00i\x00 \x00C\x00o\x00r\x00n\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore les Tongari Corn ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into Tongari Corn, Riki. It's totally clear from the way you bat.
    (0x3AA7F0, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00T\x00o\x00n\x00g\x00a\x00r\x00i\x00 \x00C\x00o\x00r\x00n\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas aussi fan de Tongari Corn, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think of something other than Tongari Corn too.
    (0x3AA8E8, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00T\x00o\x00n\x00g\x00a\x00r\x00i\x00 \x00C\x00o\x00r\x00n\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense un peu à autre chose qu’aux Tongari Corn.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want to eat Gari in a conveyor belt sushi bar that bad? It's clear from the way you bat.
    (0x3AA9C8, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00G\x00a\x00r\x00i\x00 \x00i\x00n\x00 \x00a\x00 \x00c\x00o\x00n\x00v\x00e\x00y\x00o\x00r\x00 \x00b\x00e\x00l\x00t\x00 \x00s\x00u\x00s\x00h\x00i\x00 \x00b\x00a\x00r\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu rêves de gingembre mariné au bar à sushis ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about Gari again? It's clear from the way you bat.
    (0x3AAAD0, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00G\x00a\x00r\x00i\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore le gingembre ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into Gari, Riki. It's totally clear from the way you bat.
    (0x3AAB78, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00G\x00a\x00r\x00i\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de gingembre mariné, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think of something other than conveyor belt sushi bars and Gari.
    (0x3AAC60, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00c\x00o\x00n\x00v\x00e\x00y\x00o\x00r\x00 \x00b\x00e\x00l\x00t\x00 \x00s\x00u\x00s\x00h\x00i\x00 \x00b\x00a\x00r\x00s\x00 \x00a\x00n\x00d\x00 \x00G\x00a\x00r\x00i\x00.\x00', 'Ça suffit, pense à autre chose qu’aux bars à sushis et à leur gingembre.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You want raw yatsuhashi with no red bean paste that bad? It's clear from the way you bat.
    (0x3AAD68, b"Y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00r\x00a\x00w\x00 \x00y\x00a\x00t\x00s\x00u\x00h\x00a\x00s\x00h\x00i\x00 \x00w\x00i\x00t\x00h\x00 \x00n\x00o\x00 \x00r\x00e\x00d\x00 \x00b\x00e\x00a\x00n\x00 \x00p\x00a\x00s\x00t\x00e\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu rêves de yatsuhashi crus sans pâte de haricots rouges ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yatsuhashi again? It's clear from the way you bat. You really want no red bean paste?
    (0x3AAE70, b"Y\x00a\x00t\x00s\x00u\x00h\x00a\x00s\x00h\x00i\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00 \x00Y\x00o\x00u\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00w\x00a\x00n\x00t\x00 \x00n\x00o\x00 \x00r\x00e\x00d\x00 \x00b\x00e\x00a\x00n\x00 \x00p\x00a\x00s\x00t\x00e\x00?\x00", 'Encore les yatsuhashi ? Ça se voit. Vraiment sans pâte de haricots rouges ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so against red bean paste in yatsuhashi. It's totally clear from how you bat.
    (0x3AAF80, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00a\x00g\x00a\x00i\x00n\x00s\x00t\x00 \x00r\x00e\x00d\x00 \x00b\x00e\x00a\x00n\x00 \x00p\x00a\x00s\x00t\x00e\x00 \x00i\x00n\x00 \x00y\x00a\x00t\x00s\x00u\x00h\x00a\x00s\x00h\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00h\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te savais pas si opposé aux haricots rouges dans les yatsuhashi. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think of something other than raw yatsuhashi with no red bean jam.
    (0x3AB098, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00r\x00a\x00w\x00 \x00y\x00a\x00t\x00s\x00u\x00h\x00a\x00s\x00h\x00i\x00 \x00w\x00i\x00t\x00h\x00 \x00n\x00o\x00 \x00r\x00e\x00d\x00 \x00b\x00e\x00a\x00n\x00 \x00j\x00a\x00m\x00.\x00', 'Ça suffit, pense à autre chose qu’aux yatsuhashi crus sans pâte de haricots.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want to eat poisonous mushrooms that bad? It's clear from the way you bat.
    (0x3AB1B8, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00p\x00o\x00i\x00s\x00o\x00n\x00o\x00u\x00s\x00 \x00m\x00u\x00s\x00h\x00r\x00o\x00o\x00m\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu tiens tant à manger des champignons vénéneux ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about obviously poisonous mushrooms again? It's clear from the way you bat.
    (0x3AB2A8, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00o\x00b\x00v\x00i\x00o\x00u\x00s\x00l\x00y\x00 \x00p\x00o\x00i\x00s\x00o\x00n\x00o\x00u\x00s\x00 \x00m\x00u\x00s\x00h\x00r\x00o\x00o\x00m\x00s\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore ces champignons clairement vénéneux ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into poisonous mushrooms, Riki. It's totally clear from the way you bat.
    (0x3AB388, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00p\x00o\x00i\x00s\x00o\x00n\x00o\x00u\x00s\x00 \x00m\x00u\x00s\x00h\x00r\x00o\x00o\x00m\x00s\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de champignons vénéneux, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, at least think about edible mushrooms sometimes too.
    (0x3AB498, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00a\x00t\x00 \x00l\x00e\x00a\x00s\x00t\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00e\x00d\x00i\x00b\x00l\x00e\x00 \x00m\x00u\x00s\x00h\x00r\x00o\x00o\x00m\x00s\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense à des champignons comestibles de temps en temps.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want to eat bruised bananas that bad? It's clear from the way you bat.
    (0x3AB588, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00b\x00r\x00u\x00i\x00s\x00e\x00d\x00 \x00b\x00a\x00n\x00a\x00n\x00a\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu tiens tant à manger des bananes abîmées ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about bruised bananas again? It's clear from the way you bat.
    (0x3AB670, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00b\x00r\x00u\x00i\x00s\x00e\x00d\x00 \x00b\x00a\x00n\x00a\x00n\x00a\x00s\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore les bananes abîmées ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into gambling with raw oysters, Riki. It's totally clear from the way you bat.
    (0x3AB738, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00g\x00a\x00m\x00b\x00l\x00i\x00n\x00g\x00 \x00w\x00i\x00t\x00h\x00 \x00r\x00a\x00w\x00 \x00o\x00y\x00s\x00t\x00e\x00r\x00s\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je savais pas que tu jouais ta vie aux huîtres crues, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think about ripe yellow bananas sometimes too.
    (0x3AB858, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00r\x00i\x00p\x00e\x00 \x00y\x00e\x00l\x00l\x00o\x00w\x00 \x00b\x00a\x00n\x00a\x00n\x00a\x00s\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense à des bananes bien mûres et jaunes, parfois.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want to eat an omelette with a ketchup heart that bad? It's clear from the way you bat.
    (0x3AB938, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00a\x00n\x00 \x00o\x00m\x00e\x00l\x00e\x00t\x00t\x00e\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00 \x00k\x00e\x00t\x00c\x00h\x00u\x00p\x00 \x00h\x00e\x00a\x00r\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu rêves d’une omelette avec un cœur en ketchup ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about a heart-marked omelette again? It's clear from the way you bat.
    (0x3ABA58, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00a\x00 \x00h\x00e\x00a\x00r\x00t\x00-\x00m\x00a\x00r\x00k\x00e\x00d\x00 \x00o\x00m\x00e\x00l\x00e\x00t\x00t\x00e\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore cette omelette au cœur en ketchup ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into heart-marked omelette, Riki. It's totally clear from the way you bat.
    (0x3ABB48, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00h\x00e\x00a\x00r\x00t\x00-\x00m\x00a\x00r\x00k\x00e\x00d\x00 \x00o\x00m\x00e\x00l\x00e\x00t\x00t\x00e\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te savais pas si fan des omelettes au cœur en ketchup, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think about ordinary omelettes sometimes too.
    (0x3ABC78, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00o\x00r\x00d\x00i\x00n\x00a\x00r\x00y\x00 \x00o\x00m\x00e\x00l\x00e\x00t\x00t\x00e\x00s\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense à une omelette toute simple de temps en temps.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want to gamble your life eating a raw oyster that bad? It's clear from the way you bat.
    (0x3ABD70, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00g\x00a\x00m\x00b\x00l\x00e\x00 \x00y\x00o\x00u\x00r\x00 \x00l\x00i\x00f\x00e\x00 \x00e\x00a\x00t\x00i\x00n\x00g\x00 \x00a\x00 \x00r\x00a\x00w\x00 \x00o\x00y\x00s\x00t\x00e\x00r\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu veux tant risquer ta vie sur une huître crue ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about gambling your life on a raw oyster again? It's clear from the way you bat.
    (0x3ABE70, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00g\x00a\x00m\x00b\x00l\x00i\x00n\x00g\x00 \x00y\x00o\x00u\x00r\x00 \x00l\x00i\x00f\x00e\x00 \x00o\x00n\x00 \x00a\x00 \x00r\x00a\x00w\x00 \x00o\x00y\x00s\x00t\x00e\x00r\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu penses encore à jouer ta vie sur une huître crue ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already. You should think of how painful it'd be to get food poisoning from it sometimes.
    (0x3ABF98, b"G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00.\x00 \x00Y\x00o\x00u\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00h\x00o\x00w\x00 \x00p\x00a\x00i\x00n\x00f\x00u\x00l\x00 \x00i\x00t\x00'\x00d\x00 \x00b\x00e\x00 \x00t\x00o\x00 \x00g\x00e\x00t\x00 \x00f\x00o\x00o\x00d\x00 \x00p\x00o\x00i\x00s\x00o\x00n\x00i\x00n\x00g\x00 \x00f\x00r\x00o\x00m\x00 \x00i\x00t\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00.\x00", 'Ça suffit. Rappelle-toi à quel point une intoxication alimentaire fait mal.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want to eat an unknown lifeform with 15 feet that bad? It's clear from the way you bat.
    (0x3AC0B8, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00a\x00n\x00 \x00u\x00n\x00k\x00n\x00o\x00w\x00n\x00 \x00l\x00i\x00f\x00e\x00f\x00o\x00r\x00m\x00 \x00w\x00i\x00t\x00h\x00 \x001\x005\x00 \x00f\x00e\x00e\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'T’as tant envie de manger une créature à quinze pattes ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into 15-foot unknown lifeforms, Riki. It's totally clear from the way you bat.
    (0x3AC1C8, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x001\x005\x00-\x00f\x00o\x00o\x00t\x00 \x00u\x00n\x00k\x00n\x00o\x00w\x00n\x00 \x00l\x00i\x00f\x00e\x00f\x00o\x00r\x00m\x00s\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te savais pas si fan des créatures à quinze pattes, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think about those lifeforms with 8 or 10 feet sometimes too.
    (0x3AC328, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00t\x00h\x00o\x00s\x00e\x00 \x00l\x00i\x00f\x00e\x00f\x00o\x00r\x00m\x00s\x00 \x00w\x00i\x00t\x00h\x00 \x008\x00 \x00o\x00r\x00 \x001\x000\x00 \x00f\x00e\x00e\x00t\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense aussi aux créatures à huit ou dix pattes de temps en temps.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want yogurt that bad? It's clear from the way you bat.
    (0x3AC438, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00y\x00o\x00g\x00u\x00r\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'T’as tant envie de yaourt ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about yogurt again? It's clear from the way you bat.
    (0x3AC4F0, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00y\x00o\x00g\x00u\x00r\x00t\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore du yaourt ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into yogurt, Riki. It's totally clear from the way you bat.
    (0x3AC598, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00y\x00o\x00g\x00u\x00r\x00t\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas aussi fan de yaourt, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think of something other than yogurt too.
    (0x3AC680, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00y\x00o\x00g\x00u\x00r\x00t\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense un peu à autre chose qu’au yaourt.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want fresh milk that bad? It's clear from the way you bat.
    (0x3AC748, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00f\x00r\x00e\x00s\x00h\x00 \x00m\x00i\x00l\x00k\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'T’as tant envie de lait frais ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about fresh milk again? It's clear from the way you bat.
    (0x3AC810, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00f\x00r\x00e\x00s\x00h\x00 \x00m\x00i\x00l\x00k\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore le lait frais ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into fresh milk, Riki. It's totally clear from the way you bat.
    (0x3AC8C8, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00f\x00r\x00e\x00s\x00h\x00 \x00m\x00i\x00l\x00k\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de lait frais, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think of something other than fresh milk too.
    (0x3AC9C0, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00f\x00r\x00e\x00s\x00h\x00 \x00m\x00i\x00l\x00k\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense un peu à autre chose qu’au lait frais.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want tropical coconut milk that bad? It's clear from the way you bat.
    (0x3ACAA0, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00r\x00o\x00p\x00i\x00c\x00a\x00l\x00 \x00c\x00o\x00c\x00o\x00n\x00u\x00t\x00 \x00m\x00i\x00l\x00k\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'T’as tant envie de lait de coco tropical ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about tropical coconut milk again? It's clear from the way you bat.
    (0x3ACB98, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00t\x00r\x00o\x00p\x00i\x00c\x00a\x00l\x00 \x00c\x00o\x00c\x00o\x00n\x00u\x00t\x00 \x00m\x00i\x00l\x00k\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore le lait de coco tropical ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into coconut milk, Riki. It's totally clear from the way you bat.
    (0x3ACC70, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00c\x00o\x00c\x00o\x00n\x00u\x00t\x00 \x00m\x00i\x00l\x00k\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de lait de coco, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think of something other than tropical coconut milk too.
    (0x3ACD78, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00t\x00r\x00o\x00p\x00i\x00c\x00a\x00l\x00 \x00c\x00o\x00c\x00o\x00n\x00u\x00t\x00 \x00m\x00i\x00l\x00k\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense un peu à autre chose qu’au lait de coco tropical.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want erotic juice that bad? It's clear from the way you bat.
    (0x3ACE80, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00e\x00r\x00o\x00t\x00i\x00c\x00 \x00j\x00u\x00i\x00c\x00e\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'T’as tant envie de jus érotique ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about erotic juice again? It's clear from the way you bat.
    (0x3ACF50, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00e\x00r\x00o\x00t\x00i\x00c\x00 \x00j\x00u\x00i\x00c\x00e\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore le jus érotique ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into erotic juice, Riki. It's totally clear from the way you bat.
    (0x3AD010, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00e\x00r\x00o\x00t\x00i\x00c\x00 \x00j\x00u\x00i\x00c\x00e\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de jus érotique, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think of something other than erotic juice too.
    (0x3AD110, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00e\x00r\x00o\x00t\x00i\x00c\x00 \x00j\x00u\x00i\x00c\x00e\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense un peu à autre chose qu’au jus érotique.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want to drink mayonnaise that bad? It's clear from the way you bat.
    (0x3AD200, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00d\x00r\x00i\x00n\x00k\x00 \x00m\x00a\x00y\x00o\x00n\x00n\x00a\x00i\x00s\x00e\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu veux tant boire de la mayonnaise ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about mayonnaise again? It's clear from the way you bat.
    (0x3AD2D8, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00m\x00a\x00y\x00o\x00n\x00n\x00a\x00i\x00s\x00e\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore la mayonnaise ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into mayonnaise, Riki. It's totally clear from the way you bat.
    (0x3AD388, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00m\x00a\x00y\x00o\x00n\x00n\x00a\x00i\x00s\x00e\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de mayonnaise, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already, think of something other than mayonnaise sometimes too.
    (0x3AD478, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00m\x00a\x00y\x00o\x00n\x00n\x00a\x00i\x00s\x00e\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense à autre chose que la mayonnaise de temps en temps.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want to drink hot coffee with a straw that bad? It's clear from the way you bat.
    (0x3AD560, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00d\x00r\x00i\x00n\x00k\x00 \x00h\x00o\x00t\x00 \x00c\x00o\x00f\x00f\x00e\x00e\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00 \x00s\x00t\x00r\x00a\x00w\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu tiens tant à boire du café brûlant à la paille ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about drinking hot coffee with a straw again? It's clear from the way you bat.
    (0x3AD658, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00d\x00r\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00h\x00o\x00t\x00 \x00c\x00o\x00f\x00f\x00e\x00e\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00 \x00s\x00t\x00r\x00a\x00w\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu penses encore au café brûlant à la paille ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into hot coffee, Riki. It's totally clear from the way you bat.
    (0x3AD740, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00h\x00o\x00t\x00 \x00c\x00o\x00f\x00f\x00e\x00e\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de café brûlant, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Give it a rest already. You should learn you can't avoid getting burned forever.
    (0x3AD848, b"G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00.\x00 \x00Y\x00o\x00u\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00l\x00e\x00a\x00r\x00n\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00a\x00v\x00o\x00i\x00d\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00b\x00u\x00r\x00n\x00e\x00d\x00 \x00f\x00o\x00r\x00e\x00v\x00e\x00r\x00.\x00", 'Ça suffit, tu pourras pas éviter de te brûler éternellement.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want to drink undiluted Calpis that bad? It's clear from the way you bat.
    (0x3AD940, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00d\x00r\x00i\x00n\x00k\x00 \x00u\x00n\x00d\x00i\x00l\x00u\x00t\x00e\x00d\x00 \x00C\x00a\x00l\x00p\x00i\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu veux tant boire du Calpis pur ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thinking about undiluted Calpis again? It's clear from the way you bat.
    (0x3ADA30, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00u\x00n\x00d\x00i\x00l\x00u\x00t\x00e\x00d\x00 \x00C\x00a\x00l\x00p\x00i\x00s\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu penses encore au Calpis pur ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't know you were so into undiluted Calpis, Riki. It's totally clear from the way you bat.
    (0x3ADAF0, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00u\x00n\x00d\x00i\x00l\x00u\x00t\x00e\x00d\x00 \x00C\x00a\x00l\x00p\x00i\x00s\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de Calpis pur, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # "Give it a rest already. You should mix it with some water."
    (0x3ADBF0, b'"\x00G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00.\x00 \x00Y\x00o\x00u\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00m\x00i\x00x\x00 \x00i\x00t\x00 \x00w\x00i\x00t\x00h\x00 \x00s\x00o\x00m\x00e\x00 \x00w\x00a\x00t\x00e\x00r\x00.\x00"\x00', '"Ça suffit. Tu devrais le couper avec un peu d’eau."', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Awesome!
    (0x3ADCA4, b'A\x00w\x00e\x00s\x00o\x00m\x00e\x00!\x00', 'Génial !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That's the spirit!
    (0x3ADCC8, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00t\x00h\x00e\x00 \x00s\x00p\x00i\x00r\x00i\x00t\x00!\x00", 'C’est ça, l’esprit!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Leave it to me!
    (0x3ADD08, b'L\x00e\x00a\x00v\x00e\x00 \x00i\x00t\x00 \x00t\x00o\x00 \x00m\x00e\x00!\x00', 'Je m’en charge!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Nice!
    (0x3ADD3C, b'N\x00i\x00c\x00e\x00!\x00', 'Bien!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Nice, turkey!
    (0x3ADD58, b'N\x00i\x00c\x00e\x00,\x00 \x00t\x00u\x00r\x00k\x00e\x00y\x00!\x00', 'Beau dindon!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Isn't this great!
    (0x3ADD8C, b"I\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00i\x00s\x00 \x00g\x00r\x00e\x00a\x00t\x00!\x00", 'Génial, hein?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That's three in a row!
    (0x3ADDC8, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00t\x00h\x00r\x00e\x00e\x00 \x00i\x00n\x00 \x00a\x00 \x00r\x00o\x00w\x00!\x00", 'Trois à la suite !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This guy's full of surprises!
    (0x3ADE0C, b"T\x00h\x00i\x00s\x00 \x00g\x00u\x00y\x00'\x00s\x00 \x00f\x00u\x00l\x00l\x00 \x00o\x00f\x00 \x00s\x00u\x00r\x00p\x00r\x00i\x00s\x00e\x00s\x00!\x00", 'Il cache bien son jeu !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Four!
    (0x3ADE64, b'F\x00o\x00u\x00r\x00!\x00', '4!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fuyuu～.
    (0x3ADE7C, b'F\x00u\x00y\x00u\x00u\x00^\xff.\x00', 'Fiou…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Five!
    (0x3ADE98, b'F\x00i\x00v\x00e\x00!\x00', 'Cinq!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Don't tell me that's everything!
    (0x3ADEB0, b"D\x00o\x00n\x00'\x00t\x00 \x00t\x00e\x00l\x00l\x00 \x00m\x00e\x00 \x00t\x00h\x00a\x00t\x00'\x00s\x00 \x00e\x00v\x00e\x00r\x00y\x00t\x00h\x00i\x00n\x00g\x00!\x00", 'T’as déjà tout donné, dis-moi pas', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Six. Holy crap!
    (0x3ADF10, b'S\x00i\x00x\x00.\x00 \x00H\x00o\x00l\x00y\x00 \x00c\x00r\x00a\x00p\x00!\x00', 'Six. La vache !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Incredible... Never expected to find such a raw diamond here.
    (0x3ADF50, b'I\x00n\x00c\x00r\x00e\x00d\x00i\x00b\x00l\x00e\x00.\x00.\x00.\x00 \x00N\x00e\x00v\x00e\x00r\x00 \x00e\x00x\x00p\x00e\x00c\x00t\x00e\x00d\x00 \x00t\x00o\x00 \x00f\x00i\x00n\x00d\x00 \x00s\x00u\x00c\x00h\x00 \x00a\x00 \x00r\x00a\x00w\x00 \x00d\x00i\x00a\x00m\x00o\x00n\x00d\x00 \x00h\x00e\x00r\x00e\x00.\x00', 'Incroyable… Je m’attendais pas à trouver un diamant brut ici.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This makes it seven!
    (0x3ADFF8, b'T\x00h\x00i\x00s\x00 \x00m\x00a\x00k\x00e\x00s\x00 \x00i\x00t\x00 \x00s\x00e\x00v\x00e\x00n\x00!\x00', 'Et de sept !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # If you keep playing baseball, you can even aim for the pros...
    (0x3AE040, b'I\x00f\x00 \x00y\x00o\x00u\x00 \x00k\x00e\x00e\x00p\x00 \x00p\x00l\x00a\x00y\x00i\x00n\x00g\x00 \x00b\x00a\x00s\x00e\x00b\x00a\x00l\x00l\x00,\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00e\x00v\x00e\x00n\x00 \x00a\x00i\x00m\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00e\x00 \x00p\x00r\x00o\x00s\x00.\x00.\x00.\x00', 'Si tu continues le baseball, tu pourrais même passer pro…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Eight! Am I witnessing a miracle!?
    (0x3AE0F8, b'E\x00i\x00g\x00h\x00t\x00!\x00 \x00A\x00m\x00 \x00I\x00 \x00w\x00i\x00t\x00n\x00e\x00s\x00s\x00i\x00n\x00g\x00 \x00a\x00 \x00m\x00i\x00r\x00a\x00c\x00l\x00e\x00!\x00?\x00', 'Huit! Je rêve ou c’est un miracle!?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Weren't you born to play baseball!?
    (0x3AE158, b"W\x00e\x00r\x00e\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00b\x00o\x00r\x00n\x00 \x00t\x00o\x00 \x00p\x00l\x00a\x00y\x00 \x00b\x00a\x00s\x00e\x00b\x00a\x00l\x00l\x00!\x00?\x00", 'Tu serais pas né pour le baseball!?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Nine! Impossible!
    (0x3AE1DC, b'N\x00i\x00n\x00e\x00!\x00 \x00I\x00m\x00p\x00o\x00s\x00s\x00i\x00b\x00l\x00e\x00!\x00', 'Neuf! Incroyable!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Why are you wasting your time here, you have some serious talent!
    (0x3AE220, b'W\x00h\x00y\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00s\x00t\x00i\x00n\x00g\x00 \x00y\x00o\x00u\x00r\x00 \x00t\x00i\x00m\x00e\x00 \x00h\x00e\x00r\x00e\x00,\x00 \x00y\x00o\x00u\x00 \x00h\x00a\x00v\x00e\x00 \x00s\x00o\x00m\x00e\x00 \x00s\x00e\x00r\x00i\x00o\x00u\x00s\x00 \x00t\x00a\x00l\x00e\x00n\x00t\x00!\x00', 'Pourquoi tu perds ton temps ici ? T’as un talent fou !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ten... What the hell are you!?
    (0x3AE2F4, b'T\x00e\x00n\x00.\x00.\x00.\x00 \x00W\x00h\x00a\x00t\x00 \x00t\x00h\x00e\x00 \x00h\x00e\x00l\x00l\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00!\x00?\x00', 'Dix… Mais t’es quoi au juste !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You can even beat the pros as you are now!
    (0x3AE360, b'Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00e\x00v\x00e\x00n\x00 \x00b\x00e\x00a\x00t\x00 \x00t\x00h\x00e\x00 \x00p\x00r\x00o\x00s\x00 \x00a\x00s\x00 \x00y\x00o\x00u\x00 \x00a\x00r\x00e\x00 \x00n\x00o\x00w\x00!\x00', 'Même les pros, tu les bats déjà !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Eleven, o-hoo!
    (0x3AE3D4, b'E\x00l\x00e\x00v\x00e\x00n\x00,\x00 \x00o\x00-\x00h\x00o\x00o\x00!\x00', 'Onze, oh là !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That's enough, I already understand well how great you are.
    (0x3AE410, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00e\x00n\x00o\x00u\x00g\x00h\x00,\x00 \x00I\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00 \x00u\x00n\x00d\x00e\x00r\x00s\x00t\x00a\x00n\x00d\x00 \x00w\x00e\x00l\x00l\x00 \x00h\x00o\x00w\x00 \x00g\x00r\x00e\x00a\x00t\x00 \x00y\x00o\x00u\x00 \x00a\x00r\x00e\x00.\x00", 'Ça suffit, j’ai bien compris à quel point t’es doué.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Twelve, you're a God of Batting!
    (0x3AE4B0, b"T\x00w\x00e\x00l\x00v\x00e\x00,\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00a\x00 \x00G\x00o\x00d\x00 \x00o\x00f\x00 \x00B\x00a\x00t\x00t\x00i\x00n\x00g\x00!\x00", 'Douze, t’es le dieu de la batte !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Let's wrap it up.
    (0x3AE524, b"L\x00e\x00t\x00'\x00s\x00 \x00w\x00r\x00a\x00p\x00 \x00i\x00t\x00 \x00u\x00p\x00.\x00", 'On remballe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm already tired.
    (0x3AE564, b"I\x00'\x00m\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00 \x00t\x00i\x00r\x00e\x00d\x00.\x00", 'Je suis déjà crevé.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That's enough, you are doing great.
    (0x3AE5A8, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00e\x00n\x00o\x00u\x00g\x00h\x00,\x00 \x00y\x00o\x00u\x00 \x00a\x00r\x00e\x00 \x00d\x00o\x00i\x00n\x00g\x00 \x00g\x00r\x00e\x00a\x00t\x00.\x00", 'Ça suffit, tu te débrouilles bien.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It was just a small compliment, don't get carried away!
    (0x3AE610, b"I\x00t\x00 \x00w\x00a\x00s\x00 \x00j\x00u\x00s\x00t\x00 \x00a\x00 \x00s\x00m\x00a\x00l\x00l\x00 \x00c\x00o\x00m\x00p\x00l\x00i\x00m\x00e\x00n\x00t\x00,\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00g\x00e\x00t\x00 \x00c\x00a\x00r\x00r\x00i\x00e\x00d\x00 \x00a\x00w\x00a\x00y\x00!\x00", 'C’était un petit compliment, prends pas la grosse tête!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Or rather, you're scaring me.
    (0x3AE6B4, b"O\x00r\x00 \x00r\x00a\x00t\x00h\x00e\x00r\x00,\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00s\x00c\x00a\x00r\x00i\x00n\x00g\x00 \x00m\x00e\x00.\x00", 'Tu me fais peur, en fait.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Just how good are you at sports?
    (0x3AE708, b'J\x00u\x00s\x00t\x00 \x00h\x00o\x00w\x00 \x00g\x00o\x00o\x00d\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00a\x00t\x00 \x00s\x00p\x00o\x00r\x00t\x00s\x00?\x00', 'T’es doué à ce point en sport ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Eii!
    (0x3AE774, b'E\x00i\x00i\x00!\x00', 'Hé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # How's this!
    (0x3AE78C, b"H\x00o\x00w\x00'\x00s\x00 \x00t\x00h\x00i\x00s\x00!\x00", 'Et ça !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # There's more.
    (0x3AE7B4, b"T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00m\x00o\x00r\x00e\x00.\x00", 'Pas fini.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Go on!
    (0x3AE7E0, b'G\x00o\x00 \x00o\x00n\x00!\x00', 'Vas-y !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You can do it!
    (0x3AE7FC, b'Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00d\x00o\x00 \x00i\x00t\x00!\x00', 'Tu y arriveras!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # A miracle...
    (0x3AE82C, b'A\x00 \x00m\x00i\x00r\x00a\x00c\x00l\x00e\x00.\x00.\x00.\x00', 'Un miracle…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yahhooo!
    (0x3AE868, b'Y\x00a\x00h\x00h\x00o\x00o\x00o\x00!\x00', 'Youhou !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haha, can't help it.
    (0x3AE890, b"H\x00a\x00h\x00a\x00,\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00h\x00e\x00l\x00p\x00 \x00i\x00t\x00.\x00", 'Ha ha, j’y peux rien.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hahaha, I can only laugh.
    (0x3AE8D4, b'H\x00a\x00h\x00a\x00h\x00a\x00,\x00 \x00I\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00l\x00a\x00u\x00g\x00h\x00.\x00', 'Ha ha ha, j’en peux plus!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Wonderful teamwork!
    (0x3AE924, b'W\x00o\x00n\x00d\x00e\x00r\x00f\x00u\x00l\x00 \x00t\x00e\x00a\x00m\x00w\x00o\x00r\x00k\x00!\x00', 'Quel jeu d’équipe !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thank you, everyone!
    (0x3AE96C, b'T\x00h\x00a\x00n\x00k\x00 \x00y\x00o\x00u\x00,\x00 \x00e\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00!\x00', 'Merci à tous !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'll never forget this!
    (0x3AE9B4, b"I\x00'\x00l\x00l\x00 \x00n\x00e\x00v\x00e\x00r\x00 \x00f\x00o\x00r\x00g\x00e\x00t\x00 \x00t\x00h\x00i\x00s\x00!\x00", 'J’oublierai jamais ça !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ha!
    (0x3AEA00, b'H\x00a\x00!\x00', 'Ha!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't mean to aim at you, but I hope you now understand how the cats felt.
    (0x3AEA18, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00m\x00e\x00a\x00n\x00 \x00t\x00o\x00 \x00a\x00i\x00m\x00 \x00a\x00t\x00 \x00y\x00o\x00u\x00,\x00 \x00b\x00u\x00t\x00 \x00I\x00 \x00h\x00o\x00p\x00e\x00 \x00y\x00o\x00u\x00 \x00n\x00o\x00w\x00 \x00u\x00n\x00d\x00e\x00r\x00s\x00t\x00a\x00n\x00d\x00 \x00h\x00o\x00w\x00 \x00t\x00h\x00e\x00 \x00c\x00a\x00t\x00s\x00 \x00f\x00e\x00l\x00t\x00.\x00", 'Je visais pas sur toi. Tu comprends mieux ce qu’ont ressenti les chats ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That ball was from the cats.
    (0x3AEAE8, b'T\x00h\x00a\x00t\x00 \x00b\x00a\x00l\x00l\x00 \x00w\x00a\x00s\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00c\x00a\x00t\x00s\x00.\x00', 'C’était de la part des chats.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # S, sorry!
    (0x3AEB44, b'S\x00,\x00 \x00s\x00o\x00r\x00r\x00y\x00!\x00', 'D-désolé!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Uwa...
    (0x3AEB6C, b'U\x00w\x00a\x00.\x00.\x00.\x00', 'Ouaa…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Now I've done it...
    (0x3AEB88, b"N\x00o\x00w\x00 \x00I\x00'\x00v\x00e\x00 \x00d\x00o\x00n\x00e\x00 \x00i\x00t\x00.\x00.\x00.\x00", 'J’ai fait fort…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That looked like it hurt...
    (0x3AEBCC, b'T\x00h\x00a\x00t\x00 \x00l\x00o\x00o\x00k\x00e\x00d\x00 \x00l\x00i\x00k\x00e\x00 \x00i\x00t\x00 \x00h\x00u\x00r\x00t\x00.\x00.\x00.\x00', 'Ça a dû faire mal…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # ...Sorry.
    (0x3AEC18, b'.\x00.\x00.\x00S\x00o\x00r\x00r\x00y\x00.\x00', '… Pardon.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # My hand slipped...
    (0x3AEC3C, b'M\x00y\x00 \x00h\x00a\x00n\x00d\x00 \x00s\x00l\x00i\x00p\x00p\x00e\x00d\x00.\x00.\x00.\x00', 'Ça m’a échappé…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It's not like I'm aiming at you!
    (0x3AEC80, b"I\x00t\x00'\x00s\x00 \x00n\x00o\x00t\x00 \x00l\x00i\x00k\x00e\x00 \x00I\x00'\x00m\x00 \x00a\x00i\x00m\x00i\x00n\x00g\x00 \x00a\x00t\x00 \x00y\x00o\x00u\x00!\x00", 'C’est pas comme si je te visais !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Nh!
    (0x3AECE8, b'N\x00h\x00!\x00', 'Nh!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ho!
    (0x3AECFC, b'H\x00o\x00!\x00', 'Ho!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yo!
    (0x3AED10, b'Y\x00o\x00!\x00', 'Yo!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Tei!
    (0x3AED24, b'T\x00e\x00i\x00!\x00', 'Tei !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Oh!
    (0x3AED3C, b'O\x00h\x00!\x00', 'Oh!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Careful!
    (0x3AED50, b'C\x00a\x00r\x00e\x00f\x00u\x00l\x00!\x00', 'Gare !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Was it me!? Was it my fault!?
    (0x3AED74, b'W\x00a\x00s\x00 \x00i\x00t\x00 \x00m\x00e\x00!\x00?\x00 \x00W\x00a\x00s\x00 \x00i\x00t\x00 \x00m\x00y\x00 \x00f\x00a\x00u\x00l\x00t\x00!\x00?\x00', 'Moi!? C’est ma faute!?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Uaaa, you all right!?
    (0x3AEDDC, b'U\x00a\x00a\x00a\x00,\x00 \x00y\x00o\x00u\x00 \x00a\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00!\x00?\x00', 'Ouah ! Ça va !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Oh no!
    (0x3AEE24, b'O\x00h\x00 \x00n\x00o\x00!\x00', 'Oh non!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haah!?
    (0x3AEE4C, b'H\x00a\x00a\x00h\x00!\x00?\x00', 'Hein !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I didn't mean to do that!!
    (0x3AEE6C, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00m\x00e\x00a\x00n\x00 \x00t\x00o\x00 \x00d\x00o\x00 \x00t\x00h\x00a\x00t\x00!\x00!\x00", 'J’ai pas fait exprès !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Heyy!
    (0x3AEEBC, b'H\x00e\x00y\x00y\x00!\x00', 'Héé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hey!
    (0x3AEED8, b'H\x00e\x00y\x00!\x00', 'Hé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # What was that!
    (0x3AEEF0, b'W\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00t\x00h\x00a\x00t\x00!\x00', 'C’était quoi !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That's so pitiful!
    (0x3AEF24, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00s\x00o\x00 \x00p\x00i\x00t\x00i\x00f\x00u\x00l\x00!\x00", 'Pauvre bête !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Whaaa-!?
    (0x3AEF64, b'W\x00h\x00a\x00a\x00a\x00-\x00!\x00?\x00', 'Quoi !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You hurt it!
    (0x3AEF8C, b'Y\x00o\x00u\x00 \x00h\x00u\x00r\x00t\x00 \x00i\x00t\x00!\x00', 'Il est blessé', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You made it cry!
    (0x3AEFC0, b'Y\x00o\x00u\x00 \x00m\x00a\x00d\x00e\x00 \x00i\x00t\x00 \x00c\x00r\x00y\x00!\x00', 'Il en pleure!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # They'll start avoiding me because of you!
    (0x3AF008, b"T\x00h\x00e\x00y\x00'\x00l\x00l\x00 \x00s\x00t\x00a\x00r\x00t\x00 \x00a\x00v\x00o\x00i\x00d\x00i\x00n\x00g\x00 \x00m\x00e\x00 \x00b\x00e\x00c\x00a\x00u\x00s\x00e\x00 \x00o\x00f\x00 \x00y\x00o\x00u\x00!\x00", 'Ils vont m’éviter à cause de toi !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Still not done!?
    (0x3AF084, b'S\x00t\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00d\x00o\x00n\x00e\x00!\x00?\x00', 'T’as pas fini !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # How many times does this make!?
    (0x3AF0B8, b'H\x00o\x00w\x00 \x00m\x00a\x00n\x00y\x00 \x00t\x00i\x00m\x00e\x00s\x00 \x00d\x00o\x00e\x00s\x00 \x00t\x00h\x00i\x00s\x00 \x00m\x00a\x00k\x00e\x00!\x00?\x00', 'Combien de fois, là !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Are you aiming at them!?
    (0x3AF110, b'A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00a\x00i\x00m\x00i\x00n\x00g\x00 \x00a\x00t\x00 \x00t\x00h\x00e\x00m\x00!\x00?\x00', 'Tu les vises ou quoi !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # How many times does that make!
    (0x3AF158, b'H\x00o\x00w\x00 \x00m\x00a\x00n\x00y\x00 \x00t\x00i\x00m\x00e\x00s\x00 \x00d\x00o\x00e\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00a\x00k\x00e\x00!\x00', 'Ça fait combien de fois !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you hate cats!?
    (0x3AF1B0, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00h\x00a\x00t\x00e\x00 \x00c\x00a\x00t\x00s\x00!\x00?\x00', 'Tu hais les chats!?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm gonna hit you!
    (0x3AF1F4, b"I\x00'\x00m\x00 \x00g\x00o\x00n\x00n\x00a\x00 \x00h\x00i\x00t\x00 \x00y\x00o\x00u\x00!\x00", 'Je vais te frapper!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you have unpleasant memories with cats, or what!?
    (0x3AF240, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00h\x00a\x00v\x00e\x00 \x00u\x00n\x00p\x00l\x00e\x00a\x00s\x00a\x00n\x00t\x00 \x00m\x00e\x00m\x00o\x00r\x00i\x00e\x00s\x00 \x00w\x00i\x00t\x00h\x00 \x00c\x00a\x00t\x00s\x00,\x00 \x00o\x00r\x00 \x00w\x00h\x00a\x00t\x00!\x00?\x00', 'Tu as de mauvais souvenirs avec les chats ou quoi !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Stop venting your anger on cats!
    (0x3AF2D8, b'S\x00t\x00o\x00p\x00 \x00v\x00e\x00n\x00t\x00i\x00n\x00g\x00 \x00y\x00o\x00u\x00r\x00 \x00a\x00n\x00g\x00e\x00r\x00 \x00o\x00n\x00 \x00c\x00a\x00t\x00s\x00!\x00', 'Arrête de te défouler sur eux !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Is that your idea of fun!?
    (0x3AF334, b'I\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00y\x00o\x00u\x00r\x00 \x00i\x00d\x00e\x00a\x00 \x00o\x00f\x00 \x00f\x00u\x00n\x00!\x00?\x00', 'Tu trouves ça drôle !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I hate you, Riki!
    (0x3AF390, b'I\x00 \x00h\x00a\x00t\x00e\x00 \x00y\x00o\x00u\x00,\x00 \x00R\x00i\x00k\x00i\x00!\x00', 'Je te hais, Riki!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you have unpleasant memories with cats, or what!
    (0x3AF3D0, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00h\x00a\x00v\x00e\x00 \x00u\x00n\x00p\x00l\x00e\x00a\x00s\x00a\x00n\x00t\x00 \x00m\x00e\x00m\x00o\x00r\x00i\x00e\x00s\x00 \x00w\x00i\x00t\x00h\x00 \x00c\x00a\x00t\x00s\x00,\x00 \x00o\x00r\x00 \x00w\x00h\x00a\x00t\x00!\x00', 'T’as un mauvais souvenir avec les chats ou quoi !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fuka――!
    (0x3AF438, b'F\x00u\x00k\x00a\x00\x15 \x15 !\x00', 'Frrr !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You're gonna die!
    (0x3AF458, b"Y\x00o\x00u\x00'\x00r\x00e\x00 \x00g\x00o\x00n\x00n\x00a\x00 \x00d\x00i\x00e\x00!\x00", 'Tu vas mourir !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Riki, bad!
    (0x3AF490, b'R\x00i\x00k\x00i\x00,\x00 \x00b\x00a\x00d\x00!\x00', 'Vilain Riki', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You must not do that!
    (0x3AF4BC, b'Y\x00o\x00u\x00 \x00m\x00u\x00s\x00t\x00 \x00n\x00o\x00t\x00 \x00d\x00o\x00 \x00t\x00h\x00a\x00t\x00!\x00', 'Il faut pas faire ça!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Howaa-!?
    (0x3AF50C, b'H\x00o\x00w\x00a\x00a\x00-\x00!\x00?\x00', 'Qu-quoi!?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # U, uee-n!
    (0x3AF534, b'U\x00,\x00 \x00u\x00e\x00e\x00-\x00n\x00!\x00', 'O-ouin !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ha ra ho ro hi ree...
    (0x3AF560, b'H\x00a\x00 \x00r\x00a\x00 \x00h\x00o\x00 \x00r\x00o\x00 \x00h\x00i\x00 \x00r\x00e\x00e\x00.\x00.\x00.\x00', 'Ha ra ho ro hi rii…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hauu～... it came.
    (0x3AF5A0, b'H\x00a\x00u\x00u\x00^\xff.\x00.\x00.\x00 \x00i\x00t\x00 \x00c\x00a\x00m\x00e\x00.\x00', 'Aaah… La voilà.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Aau～!
    (0x3AF5DC, b'A\x00a\x00u\x00^\xff!\x00', 'Aah !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fuee!
    (0x3AF5F8, b'F\x00u\x00e\x00e\x00!\x00', 'Foui!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Careful～!
    (0x3AF614, b'C\x00a\x00r\x00e\x00f\x00u\x00l\x00^\xff!\x00', 'Gare !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It came here～!
    (0x3AF63C, b'I\x00t\x00 \x00c\x00a\x00m\x00e\x00 \x00h\x00e\x00r\x00e\x00^\xff!\x00', 'Elle arrive !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I got it～.
    (0x3AF670, b'I\x00 \x00g\x00o\x00t\x00 \x00i\x00t\x00^\xff.\x00', 'Je l’ai !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # We got a point～.
    (0x3AF698, b'W\x00e\x00 \x00g\x00o\x00t\x00 \x00a\x00 \x00p\x00o\x00i\x00n\x00t\x00^\xff.\x00', 'Un point à nous!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yeah.
    (0x3AF6D0, b'Y\x00e\x00a\x00h\x00.\x00', 'Oui.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It's OK～.
    (0x3AF6E8, b"I\x00t\x00'\x00s\x00 \x00O\x00K\x00^\xff.\x00", 'Ça va…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I made it.
    (0x3AF714, b'I\x00 \x00m\x00a\x00d\x00e\x00 \x00i\x00t\x00.\x00', 'Réussi !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'll throw it back now～.
    (0x3AF744, b"I\x00'\x00l\x00l\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00i\x00t\x00 \x00b\x00a\x00c\x00k\x00 \x00n\x00o\x00w\x00^\xff.\x00", 'Je la relance, là !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Back home!
    (0x3AF78C, b'B\x00a\x00c\x00k\x00 \x00h\x00o\x00m\x00e\x00!\x00', 'Au marbre !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Catch!
    (0x3AF7B8, b'C\x00a\x00t\x00c\x00h\x00!\x00', 'Tiens !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Wait a little.
    (0x3AF7D8, b'W\x00a\x00i\x00t\x00 \x00a\x00 \x00l\x00i\x00t\x00t\x00l\x00e\x00.\x00', 'Attends un peu.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm sending it back～.
    (0x3AF810, b"I\x00'\x00m\x00 \x00s\x00e\x00n\x00d\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00b\x00a\x00c\x00k\x00^\xff.\x00", 'Je te la renvoie !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ta-daah～.
    (0x3AF84C, b'T\x00a\x00-\x00d\x00a\x00a\x00h\x00^\xff.\x00', 'Tadam !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Today just became my catching anniversary day.
    (0x3AF870, b'T\x00o\x00d\x00a\x00y\x00 \x00j\x00u\x00s\x00t\x00 \x00b\x00e\x00c\x00a\x00m\x00e\x00 \x00m\x00y\x00 \x00c\x00a\x00t\x00c\x00h\x00i\x00n\x00g\x00 \x00a\x00n\x00n\x00i\x00v\x00e\x00r\x00s\x00a\x00r\x00y\x00 \x00d\x00a\x00y\x00.\x00', 'Aujourd’hui, c’est l’anniversaire de ma prise !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Okay!
    (0x3AF8F0, b'O\x00k\x00a\x00y\x00!\x00', 'OK!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Bull's eye.
    (0x3AF90C, b"B\x00u\x00l\x00l\x00'\x00s\x00 \x00e\x00y\x00e\x00.\x00", 'En plein !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fine play～.
    (0x3AF934, b'F\x00i\x00n\x00e\x00 \x00p\x00l\x00a\x00y\x00^\xff.\x00', 'Joli!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It's okay～.
    (0x3AF960, b"I\x00t\x00'\x00s\x00 \x00o\x00k\x00a\x00y\x00^\xff.\x00", 'Ça va…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It disappeared～.
    (0x3AF98C, b'I\x00t\x00 \x00d\x00i\x00s\x00a\x00p\x00p\x00e\x00a\x00r\x00e\x00d\x00^\xff.\x00', 'Elle a disparu !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Watch out-!
    (0x3AF9C0, b'W\x00a\x00t\x00c\x00h\x00 \x00o\x00u\x00t\x00-\x00!\x00', 'Attention !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ran ran ra～.
    (0x3AF9F0, b'R\x00a\x00n\x00 \x00r\x00a\x00n\x00 \x00r\x00a\x00^\xff.\x00', 'La la la…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hun hun hu-n.
    (0x3AFA20, b'H\x00u\x00n\x00 \x00h\x00u\x00n\x00 \x00h\x00u\x00-\x00n\x00.\x00', 'Hum hum hum…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fue～?
    (0x3AFA50, b'F\x00u\x00e\x00^\xff?\x00', 'Hein?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This is fun～.
    (0x3AFA68, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00f\x00u\x00n\x00^\xff.\x00', 'C’est super!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # My dolly has the flu.
    (0x3AFA98, b'M\x00y\x00 \x00d\x00o\x00l\x00l\x00y\x00 \x00h\x00a\x00s\x00 \x00t\x00h\x00e\x00 \x00f\x00l\x00u\x00.\x00', 'Ma poupée a la grippe', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ichiro-san threw a laser beam in the pasture.
    (0x3AFAE0, b'I\x00c\x00h\x00i\x00r\x00o\x00-\x00s\x00a\x00n\x00 \x00t\x00h\x00r\x00e\x00w\x00 \x00a\x00 \x00l\x00a\x00s\x00e\x00r\x00 \x00b\x00e\x00a\x00m\x00 \x00i\x00n\x00 \x00t\x00h\x00e\x00 \x00p\x00a\x00s\x00t\x00u\x00r\x00e\x00.\x00', 'Ichiro a lancé un rayon laser au pré.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # The throwing method directly taught by Kyousuke-san!
    (0x3AFB68, b'T\x00h\x00e\x00 \x00t\x00h\x00r\x00o\x00w\x00i\x00n\x00g\x00 \x00m\x00e\x00t\x00h\x00o\x00d\x00 \x00d\x00i\x00r\x00e\x00c\x00t\x00l\x00y\x00 \x00t\x00a\x00u\x00g\x00h\x00t\x00 \x00b\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00-\x00s\x00a\x00n\x00!\x00', 'La technique de lancer enseignée par Kyousuke !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Easy.
    (0x3AFBF0, b'E\x00a\x00s\x00y\x00.\x00', 'Aisé.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Umu.
    (0x3AFC08, b'U\x00m\x00u\x00.\x00', 'Hum.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Is that all?
    (0x3AFC20, b'I\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00l\x00l\x00?\x00', 'C’est tout ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hit the ball properly.
    (0x3AFC4C, b'H\x00i\x00t\x00 \x00t\x00h\x00e\x00 \x00b\x00a\x00l\x00l\x00 \x00p\x00r\x00o\x00p\x00e\x00r\x00l\x00y\x00.\x00', 'Frappe correctement.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Still a ways to go.
    (0x3AFC90, b'S\x00t\x00i\x00l\x00l\x00 \x00a\x00 \x00w\x00a\x00y\x00s\x00 \x00t\x00o\x00 \x00g\x00o\x00.\x00', 'Il y a du chemin.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Remove the cats!
    (0x3AFCCC, b'R\x00e\x00m\x00o\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00c\x00a\x00t\x00s\x00!\x00', 'Écartez les chats', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Well, work hard.
    (0x3AFD00, b'W\x00e\x00l\x00l\x00,\x00 \x00w\x00o\x00r\x00k\x00 \x00h\x00a\x00r\x00d\x00.\x00', 'Allez, au boulot.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Watch closely.
    (0x3AFD38, b'W\x00a\x00t\x00c\x00h\x00 \x00c\x00l\x00o\x00s\x00e\x00l\x00y\x00.\x00', 'Regarde bien.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hu.
    (0x3AFD68, b'H\x00u\x00.\x00', 'Hm.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Naive.
    (0x3AFD7C, b'N\x00a\x00i\x00v\x00e\x00.\x00', 'Naïf.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I won't let it go.
    (0x3AFD98, b"I\x00 \x00w\x00o\x00n\x00'\x00t\x00 \x00l\x00e\x00t\x00 \x00i\x00t\x00 \x00g\x00o\x00.\x00", 'Je la lâche pas.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It's an illusion.
    (0x3AFDD0, b"I\x00t\x00'\x00s\x00 \x00a\x00n\x00 \x00i\x00l\x00l\x00u\x00s\x00i\x00o\x00n\x00.\x00", 'C’est un mirage.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It's an afterimage.
    (0x3AFE0C, b"I\x00t\x00'\x00s\x00 \x00a\x00n\x00 \x00a\x00f\x00t\x00e\x00r\x00i\x00m\x00a\x00g\x00e\x00.\x00", 'Image résiduelle', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Out!
    (0x3AFE40, b'O\x00u\x00t\x00!\x00', 'Out !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Bring on a challenge.
    (0x3AFE5C, b'B\x00r\x00i\x00n\x00g\x00 \x00o\x00n\x00 \x00a\x00 \x00c\x00h\x00a\x00l\x00l\x00e\x00n\x00g\x00e\x00.\x00', 'J’attends le défi.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fufufu...
    (0x3AFEA0, b'F\x00u\x00f\x00u\x00f\x00u\x00.\x00.\x00.\x00', 'Hé hé hé…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fuhahahahahahaha!
    (0x3AFEC4, b'F\x00u\x00h\x00a\x00h\x00a\x00h\x00a\x00h\x00a\x00h\x00a\x00h\x00a\x00h\x00a\x00!\x00', 'Mouahahahahaha !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # No trouble.
    (0x3AFF00, b'N\x00o\x00 \x00t\x00r\x00o\x00u\x00b\x00l\x00e\x00.\x00', 'Sans souci.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Find the balls.
    (0x3AFF28, b'F\x00i\x00n\x00d\x00 \x00t\x00h\x00e\x00 \x00b\x00a\x00l\x00l\x00s\x00.\x00', 'Vite les balles', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Look out for them all.
    (0x3AFF58, b'L\x00o\x00o\x00k\x00 \x00o\x00u\x00t\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00e\x00m\x00 \x00a\x00l\x00l\x00.\x00', 'Surveillez-les toutes.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Incidentally, I'm getting tired.
    (0x3AFF98, b"I\x00n\x00c\x00i\x00d\x00e\x00n\x00t\x00a\x00l\x00l\x00y\x00,\x00 \x00I\x00'\x00m\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00t\x00i\x00r\x00e\x00d\x00.\x00", 'Au fait, je commence à fatiguer.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you know why baseballs are white?
    (0x3AFFF8, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00k\x00n\x00o\x00w\x00 \x00w\x00h\x00y\x00 \x00b\x00a\x00s\x00e\x00b\x00a\x00l\x00l\x00s\x00 \x00a\x00r\x00e\x00 \x00w\x00h\x00i\x00t\x00e\x00?\x00', 'Tu sais pourquoi elles sont blanches?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Maybe you should consider switching to some other sport.
    (0x3B0068, b'M\x00a\x00y\x00b\x00e\x00 \x00y\x00o\x00u\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00c\x00o\x00n\x00s\x00i\x00d\x00e\x00r\x00 \x00s\x00w\x00i\x00t\x00c\x00h\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00s\x00o\x00m\x00e\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00s\x00p\x00o\x00r\x00t\x00.\x00', 'Tu devrais peut-être te mettre à un autre sport.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Won't you hit a ❛Terrifying: the Vanishing Ball❜ or something, sometimes?
    (0x3B0110, b"W\x00o\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00h\x00i\x00t\x00 \x00a\x00 \x00['T\x00e\x00r\x00r\x00i\x00f\x00y\x00i\x00n\x00g\x00:\x00 \x00t\x00h\x00e\x00 \x00V\x00a\x00n\x00i\x00s\x00h\x00i\x00n\x00g\x00 \x00B\x00a\x00l\x00l\x00\\' \x00o\x00r\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00,\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00?\x00", 'Tu nous fais pas ta ❛Terrifiante balle fantôme❜ pour une fois ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # At least try to get it past the infield.
    (0x3B01D8, b'A\x00t\x00 \x00l\x00e\x00a\x00s\x00t\x00 \x00t\x00r\x00y\x00 \x00t\x00o\x00 \x00g\x00e\x00t\x00 \x00i\x00t\x00 \x00p\x00a\x00s\x00t\x00 \x00t\x00h\x00e\x00 \x00i\x00n\x00f\x00i\x00e\x00l\x00d\x00.\x00', 'Essaie de dépasser le champ intérieur.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Here.
    (0x3B0244, b'H\x00e\x00r\x00e\x00.\x00', 'Hop.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hmm.
    (0x3B025C, b'H\x00m\x00m\x00.\x00', 'Hum.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Taking your time, huh?
    (0x3B0274, b'T\x00a\x00k\x00i\x00n\x00g\x00 \x00y\x00o\x00u\x00r\x00 \x00t\x00i\x00m\x00e\x00,\x00 \x00h\x00u\x00h\x00?\x00', 'Tu prends ton temps ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ha ha ha.
    (0x3B02B4, b'H\x00a\x00 \x00h\x00a\x00 \x00h\x00a\x00.\x00', 'Ha ha ha.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Humu.
    (0x3B02D8, b'H\x00u\x00m\x00u\x00.\x00', 'Hum.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Have it back.
    (0x3B02F0, b'H\x00a\x00v\x00e\x00 \x00i\x00t\x00 \x00b\x00a\x00c\x00k\x00.\x00', 'Je la rends.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # U menya bolit (It hurts)!
    (0x3B0318, b'U\x00 \x00m\x00e\x00n\x00y\x00a\x00 \x00b\x00o\x00l\x00i\x00t\x00 \x00(\x00I\x00t\x00 \x00h\x00u\x00r\x00t\x00s\x00)\x00!\x00', 'U menya bolit (J’ai mal)!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Bolit golova (My head hurts)!
    (0x3B0378, b'B\x00o\x00l\x00i\x00t\x00 \x00g\x00o\x00l\x00o\x00v\x00a\x00 \x00(\x00M\x00y\x00 \x00h\x00e\x00a\x00d\x00 \x00h\x00u\x00r\x00t\x00s\x00)\x00!\x00', 'Bolit golova (Mal à la tête)!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Bolit zhivot (My stomach hurts)!
    (0x3B03E0, b'B\x00o\x00l\x00i\x00t\x00 \x00z\x00h\x00i\x00v\x00o\x00t\x00 \x00(\x00M\x00y\x00 \x00s\x00t\x00o\x00m\x00a\x00c\x00h\x00 \x00h\x00u\x00r\x00t\x00s\x00)\x00!\x00', 'Bolit zhivot (Mal au ventre) !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Wafu!!
    (0x3B0454, b'W\x00a\x00f\x00u\x00!\x00!\x00', 'Wafou !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Bolit (Hurts)!
    (0x3B0474, b'B\x00o\x00l\x00i\x00t\x00 \x00(\x00H\x00u\x00r\x00t\x00s\x00)\x00!\x00', 'Bolit (Mal) !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # There is danger!
    (0x3B04B4, b'T\x00h\x00e\x00r\x00e\x00 \x00i\x00s\x00 \x00d\x00a\x00n\x00g\x00e\x00r\x00!\x00', 'Il y a un danger!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ouch!
    (0x3B04F0, b'O\x00u\x00c\x00h\x00!\x00', 'Aïe !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Uyaa!
    (0x3B050C, b'U\x00y\x00a\x00a\x00!\x00', 'Ouaa!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fuyaa!
    (0x3B0528, b'F\x00u\x00y\x00a\x00a\x00!\x00', 'Fouaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Here!
    (0x3B0548, b'H\x00e\x00r\x00e\x00!\x00', 'Hop!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Odin!
    (0x3B0560, b'O\x00d\x00i\x00n\x00!\x00', 'Odin!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Dva!
    (0x3B057C, b'D\x00v\x00a\x00!\x00', 'Dva !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Tri!
    (0x3B0598, b'T\x00r\x00i\x00!\x00', 'Tri !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Chetire!
    (0x3B05B4, b'C\x00h\x00e\x00t\x00i\x00r\x00e\x00!\x00', 'Tchetyré!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Pyat!
    (0x3B05D8, b'P\x00y\x00a\x00t\x00!\x00', 'Piat!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Shest!
    (0x3B05F4, b'S\x00h\x00e\x00s\x00t\x00!\x00', 'Chest !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Okay, wan tsu-!
    (0x3B0618, b'O\x00k\x00a\x00y\x00,\x00 \x00w\x00a\x00n\x00 \x00t\x00s\x00u\x00-\x00!\x00', 'Bon, ouane tou!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That was a breeze!
    (0x3B0650, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00a\x00 \x00b\x00r\x00e\x00e\x00z\x00e\x00!\x00', 'Un jeu d’enfant !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Piece of cake!
    (0x3B0694, b'P\x00i\x00e\x00c\x00e\x00 \x00o\x00f\x00 \x00c\x00a\x00k\x00e\x00!\x00', 'Trop facile !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yes, my lord!
    (0x3B06C8, b'Y\x00e\x00s\x00,\x00 \x00m\x00y\x00 \x00l\x00o\x00r\x00d\x00!\x00', 'Oui, maître !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yessir!
    (0x3B0700, b'Y\x00e\x00s\x00s\x00i\x00r\x00!\x00', 'Chef!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Okno means window!
    (0x3B0724, b'O\x00k\x00n\x00o\x00 \x00m\x00e\x00a\x00n\x00s\x00 \x00w\x00i\x00n\x00d\x00o\x00w\x00!\x00', 'Okno: fenêtre!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Kyacchingu! Aimu kyacchinga-!
    (0x3B0764, b'K\x00y\x00a\x00c\x00c\x00h\x00i\x00n\x00g\x00u\x00!\x00 \x00A\x00i\x00m\x00u\x00 \x00k\x00y\x00a\x00c\x00c\x00h\x00i\x00n\x00g\x00a\x00-\x00!\x00', 'Kyacchingu! Aimu kyacchinga!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ei!
    (0x3B07D4, b'E\x00i\x00!\x00', 'Hé!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Sem!
    (0x3B07DC, b'S\x00e\x00m\x00!\x00', 'Sem !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Vosem!
    (0x3B07F8, b'V\x00o\x00s\x00e\x00m\x00!\x00', 'Vosem !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Devyat!
    (0x3B0820, b'D\x00e\x00v\x00y\x00a\x00t\x00!\x00', 'Deviat!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Odinnadtsat!
    (0x3B0858, b'O\x00d\x00i\x00n\x00n\x00a\x00d\x00t\x00s\x00a\x00t\x00!\x00', 'Odinnadtsat !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Nichego!
    (0x3B088C, b'N\x00i\x00c\x00h\x00e\x00g\x00o\x00!\x00', 'Nitchego!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Horosho～.
    (0x3B08B4, b'H\x00o\x00r\x00o\x00s\x00h\x00o\x00^\xff.\x00', 'Khorosho…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Da, da!
    (0x3B08D8, b'D\x00a\x00,\x00 \x00d\x00a\x00!\x00', 'Da, da!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Seibingu! Aimu seibinga-!
    (0x3B08F8, b'S\x00e\x00i\x00b\x00i\x00n\x00g\x00u\x00!\x00 \x00A\x00i\x00m\x00u\x00 \x00s\x00e\x00i\x00b\x00i\x00n\x00g\x00a\x00-\x00!\x00', 'Seibingu! Aimu seibinga!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Suro-ingu! Aimu suro-inga-... That's so hard to pronounce...
    (0x3B0960, b"S\x00u\x00r\x00o\x00-\x00i\x00n\x00g\x00u\x00!\x00 \x00A\x00i\x00m\x00u\x00 \x00s\x00u\x00r\x00o\x00-\x00i\x00n\x00g\x00a\x00-\x00.\x00.\x00.\x00 \x00T\x00h\x00a\x00t\x00'\x00s\x00 \x00s\x00o\x00 \x00h\x00a\x00r\x00d\x00 \x00t\x00o\x00 \x00p\x00r\x00o\x00n\x00o\x00u\x00n\x00c\x00e\x00.\x00.\x00.\x00", 'Suro-ingu ! Aimu suro-inga… C’est dur à prononcer…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Horyasa!
    (0x3B0A14, b'H\x00o\x00r\x00y\x00a\x00s\x00a\x00!\x00', 'Horyasa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # OK, OK.
    (0x3B0A38, b'O\x00K\x00,\x00 \x00O\x00K\x00.\x00', 'OK, OK.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It's a catch!
    (0x3B0A58, b"I\x00t\x00'\x00s\x00 \x00a\x00 \x00c\x00a\x00t\x00c\x00h\x00!\x00", 'Attrapée !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That was perfect.
    (0x3B0A88, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00p\x00e\x00r\x00f\x00e\x00c\x00t\x00.\x00', 'C’était parfait.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Caught!
    (0x3B0AC0, b'C\x00a\x00u\x00g\x00h\x00t\x00!\x00', 'Prise !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Got it!
    (0x3B0AE0, b'G\x00o\x00t\x00 \x00i\x00t\x00!\x00', 'Je l’ai', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Genius!
    (0x3B0B00, b'G\x00e\x00n\x00i\x00u\x00s\x00!\x00', 'Génie !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Splendid, wasn't it?
    (0x3B0B20, b"S\x00p\x00l\x00e\x00n\x00d\x00i\x00d\x00,\x00 \x00w\x00a\x00s\x00n\x00'\x00t\x00 \x00i\x00t\x00?\x00", 'Superbe, non ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Watch and be surprised～.
    (0x3B0B5C, b'W\x00a\x00t\x00c\x00h\x00 \x00a\x00n\x00d\x00 \x00b\x00e\x00 \x00s\x00u\x00r\x00p\x00r\x00i\x00s\x00e\x00d\x00^\xff.\x00', 'Regarde et admire !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Even Ryan's surprised!
    (0x3B0BA0, b"E\x00v\x00e\x00n\x00 \x00R\x00y\x00a\x00n\x00'\x00s\x00 \x00s\x00u\x00r\x00p\x00r\x00i\x00s\x00e\x00d\x00!\x00", 'Même Ryan est bluffé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # My ball!
    (0x3B0C00, b'M\x00y\x00 \x00b\x00a\x00l\x00l\x00!\x00', 'À moi !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Getting cold feet, huh?
    (0x3B0C28, b'G\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00c\x00o\x00l\x00d\x00 \x00f\x00e\x00e\x00t\x00,\x00 \x00h\x00u\x00h\x00?\x00', 'Tu perds ton courage ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # The cat's in the way!
    (0x3B0C70, b"T\x00h\x00e\x00 \x00c\x00a\x00t\x00'\x00s\x00 \x00i\x00n\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00!\x00", 'Le chat est au milieu', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haruchin good!
    (0x3B0CB0, b'H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00g\x00o\x00o\x00d\x00!\x00', 'Bravo Haruchin!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Not yet～.
    (0x3B0CE8, b'N\x00o\x00t\x00 \x00y\x00e\x00t\x00^\xff.\x00', 'Toujours…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Moshi moshi ball!
    (0x3B0D0C, b'M\x00o\x00s\x00h\x00i\x00 \x00m\x00o\x00s\x00h\x00i\x00 \x00b\x00a\x00l\x00l\x00!\x00', 'Balle allô-allô !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fumble!
    (0x3B0D48, b'F\x00u\x00m\x00b\x00l\x00e\x00!\x00', 'Raté !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That was low!
    (0x3B0D6C, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00l\x00o\x00w\x00!\x00', 'C’était bas !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Humph!
    (0x3B0D98, b'H\x00u\x00m\x00p\x00h\x00!\x00', 'Peuh !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # And I'm not useless anymore!
    (0x3B0DB8, b"A\x00n\x00d\x00 \x00I\x00'\x00m\x00 \x00n\x00o\x00t\x00 \x00u\x00s\x00e\x00l\x00e\x00s\x00s\x00 \x00a\x00n\x00y\x00m\x00o\x00r\x00e\x00!\x00", 'Et je suis plus inutile !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Don't say I'm useless!
    (0x3B0E08, b"D\x00o\x00n\x00'\x00t\x00 \x00s\x00a\x00y\x00 \x00I\x00'\x00m\x00 \x00u\x00s\x00e\x00l\x00e\x00s\x00s\x00!\x00", 'Me traite pas de nul!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haruchin Ultra Throwing!!
    (0x3B0E58, b'H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00U\x00l\x00t\x00r\x00a\x00 \x00T\x00h\x00r\x00o\x00w\x00i\x00n\x00g\x00!\x00!\x00', 'Ultra-lancer de Haruchin!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haruchin Unlimited Ultra Super Dynamic Miracle Hyper Ultimate Global Excellent Delicious Bombard Power Throwing!!
    (0x3B0EB0, b'H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00U\x00n\x00l\x00i\x00m\x00i\x00t\x00e\x00d\x00 \x00U\x00l\x00t\x00r\x00a\x00 \x00S\x00u\x00p\x00e\x00r\x00 \x00D\x00y\x00n\x00a\x00m\x00i\x00c\x00 \x00M\x00i\x00r\x00a\x00c\x00l\x00e\x00 \x00H\x00y\x00p\x00e\x00r\x00 \x00U\x00l\x00t\x00i\x00m\x00a\x00t\x00e\x00 \x00G\x00l\x00o\x00b\x00a\x00l\x00 \x00E\x00x\x00c\x00e\x00l\x00l\x00e\x00n\x00t\x00 \x00D\x00e\x00l\x00i\x00c\x00i\x00o\x00u\x00s\x00 \x00B\x00o\x00m\x00b\x00a\x00r\x00d\x00 \x00P\x00o\x00w\x00e\x00r\x00 \x00T\x00h\x00r\x00o\x00w\x00i\x00n\x00g\x00!\x00!\x00', 'Hyper-ultra-super lancer miracle dynamique ultime mondial délicieux et surpuissant de Haruchin !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Look here!
    (0x3B1030, b'L\x00o\x00o\x00k\x00 \x00h\x00e\x00r\x00e\x00!\x00', 'Par ici !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This way, huh!?
    (0x3B1058, b'T\x00h\x00i\x00s\x00 \x00w\x00a\x00y\x00,\x00 \x00h\x00u\x00h\x00!\x00?\x00', 'Par ici, hein!?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yeah, yeah!
    (0x3B1088, b'Y\x00e\x00a\x00h\x00,\x00 \x00y\x00e\x00a\x00h\x00!\x00', 'Oui, oui!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm trying my best.
    (0x3B10B4, b"I\x00'\x00m\x00 \x00t\x00r\x00y\x00i\x00n\x00g\x00 \x00m\x00y\x00 \x00b\x00e\x00s\x00t\x00.\x00", 'Je fais au mieux.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'll get it, I'll get it～.
    (0x3B10F4, b"I\x00'\x00l\x00l\x00 \x00g\x00e\x00t\x00 \x00i\x00t\x00,\x00 \x00I\x00'\x00l\x00l\x00 \x00g\x00e\x00t\x00 \x00i\x00t\x00^\xff.\x00", 'Je l’ai, je l’ai !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That was weak～.
    (0x3B1140, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00w\x00e\x00a\x00k\x00^\xff.\x00', 'C’était mou…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You are out!
    (0x3B1170, b'Y\x00o\x00u\x00 \x00a\x00r\x00e\x00 \x00o\x00u\x00t\x00!\x00', 'Éliminé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Double play!
    (0x3B11A0, b'D\x00o\x00u\x00b\x00l\x00e\x00 \x00p\x00l\x00a\x00y\x00!\x00', 'Double jeu !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fine play!
    (0x3B11D0, b'F\x00i\x00n\x00e\x00 \x00p\x00l\x00a\x00y\x00!\x00', 'Beau jeu !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This isn't the majors, you know.
    (0x3B1200, b"T\x00h\x00i\x00s\x00 \x00i\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00e\x00 \x00m\x00a\x00j\x00o\x00r\x00s\x00,\x00 \x00y\x00o\x00u\x00 \x00k\x00n\x00o\x00w\x00.\x00", 'On n’est pas en ligue majeure.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yahoo!
    (0x3B1264, b'Y\x00a\x00h\x00o\x00o\x00!\x00', 'Youhou!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Exciting!!
    (0x3B1284, b'E\x00x\x00c\x00i\x00t\x00i\x00n\x00g\x00!\x00!\x00', 'Trop bien !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Natural high!
    (0x3B12B0, b'N\x00a\x00t\x00u\x00r\x00a\x00l\x00 \x00h\x00i\x00g\x00h\x00!\x00', 'Ça plane !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Alright!
    (0x3B12E4, b'A\x00l\x00r\x00i\x00g\x00h\x00t\x00!\x00', 'Super !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Sweet!
    (0x3B1308, b'S\x00w\x00e\x00e\x00t\x00!\x00', 'Super!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Oshambe!
    (0x3B1328, b'O\x00s\x00h\x00a\x00m\x00b\x00e\x00!\x00', 'Ochambe !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Tan yao!
    (0x3B1350, b'T\x00a\x00n\x00 \x00y\x00a\x00o\x00!\x00', 'Tan yao !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Full house!
    (0x3B1374, b'F\x00u\x00l\x00l\x00 \x00h\x00o\x00u\x00s\x00e\x00!\x00', 'Un full !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yamada Satou Saitou Uno!
    (0x3B13A0, b'Y\x00a\x00m\x00a\x00d\x00a\x00 \x00S\x00a\x00t\x00o\x00u\x00 \x00S\x00a\x00i\x00t\x00o\x00u\x00 \x00U\x00n\x00o\x00!\x00', 'Yamada, Satou, Saitou,Uno', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That was the best!
    (0x3B13EC, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00t\x00h\x00e\x00 \x00b\x00e\x00s\x00t\x00!\x00', 'C’était génial !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ho-!!
    (0x3B14BC, b'H\x00o\x00-\x00!\x00!\x00', 'Ho !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Jump!
    (0x3B14D8, b'J\x00u\x00m\x00p\x00!\x00', 'Saute', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Dive!
    (0x3B14F8, b'D\x00i\x00v\x00e\x00!\x00', 'Bas!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haruchin's awesome!!!
    (0x3B1514, b"H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00'\x00s\x00 \x00a\x00w\x00e\x00s\x00o\x00m\x00e\x00!\x00!\x00!\x00", 'Haruchin est géniale!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Splendid catch!
    (0x3B1560, b'S\x00p\x00l\x00e\x00n\x00d\x00i\x00d\x00 \x00c\x00a\x00t\x00c\x00h\x00!\x00', 'Superbe prise!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Juump!
    (0x3B1598, b'J\x00u\x00u\x00m\x00p\x00!\x00', 'Saute !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # My clothes are getting dirty.
    (0x3B15BC, b'M\x00y\x00 \x00c\x00l\x00o\x00t\x00h\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00d\x00i\x00r\x00t\x00y\x00.\x00', 'Je salis tous mes vêtements.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haruchin Max Power!
    (0x3B160C, b'H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00M\x00a\x00x\x00 \x00P\x00o\x00w\x00e\x00r\x00!\x00', 'Haruchin à fond !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # There!!
    (0x3B1650, b'T\x00h\x00e\x00r\x00e\x00!\x00!\x00', 'Là !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You're not getting away!
    (0x3B1670, b"Y\x00o\x00u\x00'\x00r\x00e\x00 \x00n\x00o\x00t\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00a\x00w\x00a\x00y\x00!\x00", 'Tu vas pas t’en tirer !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That was easy!
    (0x3B16B8, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00e\x00a\x00s\x00y\x00!\x00', 'Trop facile !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fly, fly!
    (0x3B16F0, b'F\x00l\x00y\x00,\x00 \x00f\x00l\x00y\x00!\x00', 'Vole !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ehehe!
    (0x3B171C, b'E\x00h\x00e\x00h\x00e\x00!\x00', 'Hé hé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Eh, uh, oh?
    (0x3B173C, b'E\x00h\x00,\x00 \x00u\x00h\x00,\x00 \x00o\x00h\x00?\x00', 'Hein? Euh?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Think I messed up...
    (0x3B1768, b'T\x00h\x00i\x00n\x00k\x00 \x00I\x00 \x00m\x00e\x00s\x00s\x00e\x00d\x00 \x00u\x00p\x00.\x00.\x00.\x00', 'J’ai dû rater…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Don't mind!
    (0x3B17AC, b"D\x00o\x00n\x00'\x00t\x00 \x00m\x00i\x00n\x00d\x00!\x00", 'Pas grave !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Well, there are days like this too.
    (0x3B17D8, b'W\x00e\x00l\x00l\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00a\x00r\x00e\x00 \x00d\x00a\x00y\x00s\x00 \x00l\x00i\x00k\x00e\x00 \x00t\x00h\x00i\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Bon, y a des jours comme ça.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Even Haruchin makes mistakes!
    (0x3B1844, b'E\x00v\x00e\x00n\x00 \x00H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00m\x00a\x00k\x00e\x00s\x00 \x00m\x00i\x00s\x00t\x00a\x00k\x00e\x00s\x00!\x00', 'Même Haruchin se trompe !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Quiet, you!
    (0x3B189C, b'Q\x00u\x00i\x00e\x00t\x00,\x00 \x00y\x00o\x00u\x00!\x00', 'Tais-toi !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Don't get in the way.
    (0x3B18C4, b"D\x00o\x00n\x00'\x00t\x00 \x00g\x00e\x00t\x00 \x00i\x00n\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00.\x00", 'Gêne pas le jeu.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Wasn't that dangerous?
    (0x3B1908, b"W\x00a\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00d\x00a\x00n\x00g\x00e\x00r\x00o\x00u\x00s\x00?\x00", 'C’était dangereux, non?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Why don't you aim?
    (0x3B194C, b"W\x00h\x00y\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00a\x00i\x00m\x00?\x00", 'Et si tu visais ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # ...Defense not working.
    (0x3B1988, b'.\x00.\x00.\x00D\x00e\x00f\x00e\x00n\x00s\x00e\x00 \x00n\x00o\x00t\x00 \x00w\x00o\x00r\x00k\x00i\x00n\x00g\x00.\x00', '… Défense inefficace.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # The other way?
    (0x3B19D4, b'T\x00h\x00e\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00w\x00a\x00y\x00?\x00', 'De l’autre côté', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That sucked...
    (0x3B1A04, b'T\x00h\x00a\x00t\x00 \x00s\x00u\x00c\x00k\x00e\x00d\x00.\x00.\x00.\x00', 'C’était nul…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Every dog has its day, as the saying goes...
    (0x3B1A38, b'E\x00v\x00e\x00r\x00y\x00 \x00d\x00o\x00g\x00 \x00h\x00a\x00s\x00 \x00i\x00t\x00s\x00 \x00d\x00a\x00y\x00,\x00 \x00a\x00s\x00 \x00t\x00h\x00e\x00 \x00s\x00a\x00y\x00i\x00n\x00g\x00 \x00g\x00o\x00e\x00s\x00.\x00.\x00.\x00', 'Même un chien a son heure de gloire…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Please be careful.
    (0x3B1AC0, b'P\x00l\x00e\x00a\x00s\x00e\x00 \x00b\x00e\x00 \x00c\x00a\x00r\x00e\x00f\x00u\x00l\x00.\x00', 'Fais attention.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # And you hit me again.
    (0x3B1B00, b'A\x00n\x00d\x00 \x00y\x00o\x00u\x00 \x00h\x00i\x00t\x00 \x00m\x00e\x00 \x00a\x00g\x00a\x00i\x00n\x00.\x00', 'Tu m’as encore eue.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you hold a grudge against me or something...
    (0x3B1B48, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00h\x00o\x00l\x00d\x00 \x00a\x00 \x00g\x00r\x00u\x00d\x00g\x00e\x00 \x00a\x00g\x00a\x00i\x00n\x00s\x00t\x00 \x00m\x00e\x00 \x00o\x00r\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00.\x00.\x00.\x00', 'Tu m’en veux ou quoi…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Shot!
    (0x3B1BC4, b'S\x00h\x00o\x00t\x00!\x00', 'Tir !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Whoo, cool!
    (0x3B1BE0, b'W\x00h\x00o\x00o\x00,\x00 \x00c\x00o\x00o\x00l\x00!\x00', 'Oh, classe!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Clear!
    (0x3B1C0C, b'C\x00l\x00e\x00a\x00r\x00!\x00', 'Dégagé!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Guu!
    (0x3B1C2C, b'G\x00u\x00u\x00!\x00', 'Grr !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Exciting!
    (0x3B1C48, b'E\x00x\x00c\x00i\x00t\x00i\x00n\x00g\x00!\x00', 'Trop bien', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It's a miracle!
    (0x3B1C74, b"I\x00t\x00'\x00s\x00 \x00a\x00 \x00m\x00i\x00r\x00a\x00c\x00l\x00e\x00!\x00", 'Un miracle !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # So good!
    (0x3B1CAC, b'S\x00o\x00 \x00g\x00o\x00o\x00d\x00!\x00', 'Bravo !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hu!
    (0x3B1CE0, b'H\x00u\x00!\x00', 'Hu!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ya!
    (0x3B1CE8, b'Y\x00a\x00!\x00', 'Ya!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ta!
    (0x3B1D08, b'T\x00a\x00!\x00', 'Ta!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Heere!
    (0x3B1D1C, b'H\x00e\x00e\x00r\x00e\x00!\x00', 'Ici !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # There.
    (0x3B1D3C, b'T\x00h\x00e\x00r\x00e\x00.\x00', 'Voilà.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yaa!
    (0x3B1D4C, b'Y\x00a\x00a\x00!\x00', 'Yaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Dou!
    (0x3B1D64, b'D\x00o\x00u\x00!\x00', 'Dou !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fuah!
    (0x3B1D7C, b'F\x00u\x00a\x00h\x00!\x00', 'Wouh!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hyah!
    (0x3B1D94, b'H\x00y\x00a\x00h\x00!\x00', 'Hyah!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Taah!
    (0x3B1DAC, b'T\x00a\x00a\x00h\x00!\x00', 'Taah!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Gofu!
    (0x3B1DD4, b'G\x00o\x00f\x00u\x00!\x00', 'Gof !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Gufu!
    (0x3B1DEC, b'G\x00u\x00f\x00u\x00!\x00', 'Gouf!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ugh!
    (0x3B1E04, b'U\x00g\x00h\x00!\x00', 'Argh!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # ...Sorry!
    (0x3B1E1C, b'.\x00.\x00.\x00S\x00o\x00r\x00r\x00y\x00!\x00', '… Pardon!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Uwaa...
    (0x3B1E40, b'U\x00w\x00a\x00a\x00.\x00.\x00.\x00', 'Ouaa…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ouchie...
    (0x3B1E60, b'O\x00u\x00c\x00h\x00i\x00e\x00.\x00.\x00.\x00', 'Aïe aïe…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Now I did it...
    (0x3B1E84, b'N\x00o\x00w\x00 \x00I\x00 \x00d\x00i\x00d\x00 \x00i\x00t\x00.\x00.\x00.\x00', 'J’ai fait fort…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # No way...
    (0x3B1EB8, b'N\x00o\x00 \x00w\x00a\x00y\x00.\x00.\x00.\x00', 'Pas vrai…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Eep, again...
    (0x3B1EDC, b'E\x00e\x00p\x00,\x00 \x00a\x00g\x00a\x00i\x00n\x00.\x00.\x00.\x00', 'Ah, encore…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This time, wasn't it clearly its own fault!?
    (0x3B1F10, b"T\x00h\x00i\x00s\x00 \x00t\x00i\x00m\x00e\x00,\x00 \x00w\x00a\x00s\x00n\x00'\x00t\x00 \x00i\x00t\x00 \x00c\x00l\x00e\x00a\x00r\x00l\x00y\x00 \x00i\x00t\x00s\x00 \x00o\x00w\x00n\x00 \x00f\x00a\x00u\x00l\x00t\x00!\x00?\x00", 'Cette fois, c’était clairement sa faute !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You could've dodged that just now...
    (0x3B1F90, b"Y\x00o\x00u\x00 \x00c\x00o\x00u\x00l\x00d\x00'\x00v\x00e\x00 \x00d\x00o\x00d\x00g\x00e\x00d\x00 \x00t\x00h\x00a\x00t\x00 \x00j\x00u\x00s\x00t\x00 \x00n\x00o\x00w\x00.\x00.\x00.\x00", 'T’aurais pu esquiver, là…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ehh...
    (0x3B1FF4, b'E\x00h\x00h\x00.\x00.\x00.\x00', 'Hein…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Eeh!?
    (0x3B2014, b'E\x00e\x00h\x00!\x00?\x00', 'Hein?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ehh!
    (0x3B2030, b'E\x00h\x00h\x00!\x00', 'Hé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Eeeh!
    (0x3B2048, b'E\x00e\x00e\x00h\x00!\x00', 'Héé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Aight
    (0x3B2064, b'A\x00i\x00g\x00h\x00t\x00', 'Bon.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # All right, here I go!!
    (0x3B2084, b'A\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00,\x00 \x00h\x00e\x00r\x00e\x00 \x00I\x00 \x00g\x00o\x00!\x00!\x00', 'Bon, c’est parti !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I've been waiting for this!
    (0x3B20CC, b"I\x00'\x00v\x00e\x00 \x00b\x00e\x00e\x00n\x00 \x00w\x00a\x00i\x00t\x00i\x00n\x00g\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00i\x00s\x00!\x00", 'J’attendais que ça !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fiiniishiing!
    (0x3B2118, b'F\x00i\x00i\x00n\x00i\x00i\x00s\x00h\x00i\x00i\x00n\x00g\x00!\x00', 'Finition !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Oraoraaaa!
    (0x3B214C, b'O\x00r\x00a\x00o\x00r\x00a\x00a\x00a\x00a\x00!\x00', 'Oraoraaaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Uoriiaaaaaaaaa!!
    (0x3B2180, b'U\x00o\x00r\x00i\x00i\x00a\x00a\x00a\x00a\x00a\x00a\x00a\x00a\x00a\x00!\x00!\x00', 'Uoriiaaaaaaaaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Naive! How many years have you been batting!?
    (0x3B21C8, b'N\x00a\x00i\x00v\x00e\x00!\x00 \x00H\x00o\x00w\x00 \x00m\x00a\x00n\x00y\x00 \x00y\x00e\x00a\x00r\x00s\x00 \x00h\x00a\x00v\x00e\x00 \x00y\x00o\x00u\x00 \x00b\x00e\x00e\x00n\x00 \x00b\x00a\x00t\x00t\x00i\x00n\x00g\x00!\x00?\x00', 'Naïf! Ça fait combien d’années que tu bats!?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That can't be all you've got, can it!?
    (0x3B2250, b"T\x00h\x00a\x00t\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00b\x00e\x00 \x00a\x00l\x00l\x00 \x00y\x00o\x00u\x00'\x00v\x00e\x00 \x00g\x00o\x00t\x00,\x00 \x00c\x00a\x00n\x00 \x00i\x00t\x00!\x00?\x00", 'C’est pas tout ce que t’as !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Return to your former glory!
    (0x3B22D0, b'R\x00e\x00t\x00u\x00r\x00n\x00 \x00t\x00o\x00 \x00y\x00o\x00u\x00r\x00 \x00f\x00o\x00r\x00m\x00e\x00r\x00 \x00g\x00l\x00o\x00r\x00y\x00!\x00', 'Retrouve ta gloire passée !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I always thought you were a lot better than that!
    (0x3B2330, b'I\x00 \x00a\x00l\x00w\x00a\x00y\x00s\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00t\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00a\x00 \x00l\x00o\x00t\x00 \x00b\x00e\x00t\x00t\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00t\x00h\x00a\x00t\x00!\x00', 'Je t’ai toujours cru bien meilleur que ça !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This is no time to be sitting around!
    (0x3B23C0, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00n\x00o\x00 \x00t\x00i\x00m\x00e\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00s\x00i\x00t\x00t\x00i\x00n\x00g\x00 \x00a\x00r\x00o\x00u\x00n\x00d\x00!\x00', 'C’est pas le moment de glander !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Didn't we make a promise! Though I forgot what it was already!
    (0x3B2440, b"D\x00i\x00d\x00n\x00'\x00t\x00 \x00w\x00e\x00 \x00m\x00a\x00k\x00e\x00 \x00a\x00 \x00p\x00r\x00o\x00m\x00i\x00s\x00e\x00!\x00 \x00T\x00h\x00o\x00u\x00g\x00h\x00 \x00I\x00 \x00f\x00o\x00r\x00g\x00o\x00t\x00 \x00w\x00h\x00a\x00t\x00 \x00i\x00t\x00 \x00w\x00a\x00s\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00!\x00", 'On s’était pas fait une promesse ? J’ai déjà oublié laquelle !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It was supposed to be a promise between just the two of us, though I already told everyone!
    (0x3B24E8, b'I\x00t\x00 \x00w\x00a\x00s\x00 \x00s\x00u\x00p\x00p\x00o\x00s\x00e\x00d\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00a\x00 \x00p\x00r\x00o\x00m\x00i\x00s\x00e\x00 \x00b\x00e\x00t\x00w\x00e\x00e\x00n\x00 \x00j\x00u\x00s\x00t\x00 \x00t\x00h\x00e\x00 \x00t\x00w\x00o\x00 \x00o\x00f\x00 \x00u\x00s\x00,\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00 \x00I\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00 \x00t\x00o\x00l\x00d\x00 \x00e\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00!\x00', 'C’était censé rester entre nous deux, mais je l’ai déjà dit à tout le monde !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You were hungry back then. You were kinda fat though.
    (0x3B25E0, b'Y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00h\x00u\x00n\x00g\x00r\x00y\x00 \x00b\x00a\x00c\x00k\x00 \x00t\x00h\x00e\x00n\x00.\x00 \x00Y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00k\x00i\x00n\x00d\x00a\x00 \x00f\x00a\x00t\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00.\x00', 'T’avais faim à l’époque, même si t’étais un peu gros.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You should starve some more, starve s-o-m-e more...
    (0x3B2690, b'Y\x00o\x00u\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00s\x00t\x00a\x00r\x00v\x00e\x00 \x00s\x00o\x00m\x00e\x00 \x00m\x00o\x00r\x00e\x00,\x00 \x00s\x00t\x00a\x00r\x00v\x00e\x00 \x00s\x00-\x00o\x00-\x00m\x00-\x00e\x00 \x00m\x00o\x00r\x00e\x00.\x00.\x00.\x00', 'Il te faut plus faim, p-l-u-s faim…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You want to come back home as a hero, don't you?
    (0x3B2730, b"Y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00c\x00o\x00m\x00e\x00 \x00b\x00a\x00c\x00k\x00 \x00h\x00o\x00m\x00e\x00 \x00a\x00s\x00 \x00a\x00 \x00h\x00e\x00r\x00o\x00,\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00?\x00", 'Tu veux revenir chez toi en héros, pas vrai ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You can't stop here... You must move forward!
    (0x3B27C0, b"Y\x00o\x00u\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00s\x00t\x00o\x00p\x00 \x00h\x00e\x00r\x00e\x00.\x00.\x00.\x00 \x00Y\x00o\x00u\x00 \x00m\x00u\x00s\x00t\x00 \x00m\x00o\x00v\x00e\x00 \x00f\x00o\x00r\x00w\x00a\x00r\x00d\x00!\x00", 'Tu dois pas t’arrêter là… Va de l’avant !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hmph.
    (0x3B2858, b'H\x00m\x00p\x00h\x00.\x00', 'Hmpf.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Guhu...
    (0x3B2864, b'G\x00u\x00h\x00u\x00.\x00.\x00.\x00', 'Guhu…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Goho!
    (0x3B2884, b'G\x00o\x00h\x00o\x00!\x00', 'Goho!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Uoogh...
    (0x3B28AC, b'U\x00o\x00o\x00g\x00h\x00.\x00.\x00.\x00', 'Ouarg…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Uooooryaaa!
    (0x3B28D4, b'U\x00o\x00o\x00o\x00o\x00r\x00y\x00a\x00a\x00a\x00!\x00', 'Ouuoryaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Uraaaa!
    (0x3B28EC, b'U\x00r\x00a\x00a\x00a\x00a\x00!\x00', 'Uraaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ora ora ora!
    (0x3B2920, b'O\x00r\x00a\x00 \x00o\x00r\x00a\x00 \x00o\x00r\x00a\x00!\x00', 'Ora ora ora !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Soryaa!
    (0x3B293C, b'S\x00o\x00r\x00y\x00a\x00a\x00!\x00', 'Soryaa!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haa!
    (0x3B296C, b'H\x00a\x00a\x00!\x00', 'Haa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Sei!
    (0x3B2994, b'S\x00e\x00i\x00!\x00', 'Sei !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I can see it!
    (0x3B29B0, b'I\x00 \x00c\x00a\x00n\x00 \x00s\x00e\x00e\x00 \x00i\x00t\x00!\x00', 'Je la vois !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Meeen!
    (0x3B29DC, b'M\x00e\x00e\x00e\x00n\x00!\x00', 'Meeen !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Maaan!
    (0x3B29FC, b'M\x00a\x00a\x00a\x00n\x00!\x00', 'Maaan !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Piece of cake.
    (0x3B2A1C, b'P\x00i\x00e\x00c\x00e\x00 \x00o\x00f\x00 \x00c\x00a\x00k\x00e\x00.\x00', 'Trop facile.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hahaha, you're getting better too, aren't you?
    (0x3B2A50, b"H\x00a\x00h\x00a\x00h\x00a\x00,\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00b\x00e\x00t\x00t\x00e\x00r\x00 \x00t\x00o\x00o\x00,\x00 \x00a\x00r\x00e\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00?\x00", 'Ha ha ha, toi aussi, tu t’améliores, hein ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Uh-huh.
    (0x3B2AE0, b'U\x00h\x00-\x00h\x00u\x00h\x00.\x00', 'Mmh.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # All right.
    (0x3B2AF0, b'A\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00.\x00', 'D’accord.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # How about that?
    (0x3B2B14, b'H\x00o\x00w\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00t\x00h\x00a\x00t\x00?\x00', 'Alors, ça te va', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fine by me.
    (0x3B2B40, b'F\x00i\x00n\x00e\x00 \x00b\x00y\x00 \x00m\x00e\x00.\x00', 'Ça me va.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # All right, keep it up!
    (0x3B2B68, b'A\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00,\x00 \x00k\x00e\x00e\x00p\x00 \x00i\x00t\x00 \x00u\x00p\x00!\x00', 'Bien! Continue ainsi!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # All right, it's here!
    (0x3B2BAC, b"A\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00,\x00 \x00i\x00t\x00'\x00s\x00 \x00h\x00e\x00r\x00e\x00!\x00", 'Bien, elle arrive !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Not bad.
    (0x3B2BF8, b'N\x00o\x00t\x00 \x00b\x00a\x00d\x00.\x00', 'Pas mal.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Isn't it fine?
    (0x3B2C1C, b"I\x00s\x00n\x00'\x00t\x00 \x00i\x00t\x00 \x00f\x00i\x00n\x00e\x00?\x00", 'Ça va, non ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # There we go.
    (0x3B2C54, b'T\x00h\x00e\x00r\x00e\x00 \x00w\x00e\x00 \x00g\x00o\x00.\x00', 'Voilà !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That was simple.
    (0x3B2C80, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00s\x00i\x00m\x00p\x00l\x00e\x00.\x00', 'C’était facile.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Why don't you hit harder?
    (0x3B2CB8, b"W\x00h\x00y\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00h\x00i\x00t\x00 \x00h\x00a\x00r\x00d\x00e\x00r\x00?\x00", 'Frappe plus fort, allez!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That's no good, no one'll get fired up from that.
    (0x3B2D10, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00n\x00o\x00 \x00g\x00o\x00o\x00d\x00,\x00 \x00n\x00o\x00 \x00o\x00n\x00e\x00'\x00l\x00l\x00 \x00g\x00e\x00t\x00 \x00f\x00i\x00r\x00e\x00d\x00 \x00u\x00p\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00a\x00t\x00.\x00", 'Ça va pas, ça va motiver personne, ça.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You need to heat up more.
    (0x3B2D98, b'Y\x00o\x00u\x00 \x00n\x00e\x00e\x00d\x00 \x00t\x00o\x00 \x00h\x00e\x00a\x00t\x00 \x00u\x00p\x00 \x00m\x00o\x00r\x00e\x00.\x00', 'Faut te chauffer plus !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yahooo!
    (0x3B2DE4, b'Y\x00a\x00h\x00o\x00o\x00o\x00!\x00', 'Youhou!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'll have that for breakfast.
    (0x3B2E08, b"I\x00'\x00l\x00l\x00 \x00h\x00a\x00v\x00e\x00 \x00t\x00h\x00a\x00t\x00 \x00f\x00o\x00r\x00 \x00b\x00r\x00e\x00a\x00k\x00f\x00a\x00s\x00t\x00.\x00", 'Je prends ça au petit-déj’.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Weren't you allergic to pollen, Riki?
    (0x3B2E58, b"W\x00e\x00r\x00e\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00a\x00l\x00l\x00e\x00r\x00g\x00i\x00c\x00 \x00t\x00o\x00 \x00p\x00o\x00l\x00l\x00e\x00n\x00,\x00 \x00R\x00i\x00k\x00i\x00?\x00", 'T’es pas allergique au pollen, Riki ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # A weak ball comes from a weak heart.
    (0x3B2EC8, b'A\x00 \x00w\x00e\x00a\x00k\x00 \x00b\x00a\x00l\x00l\x00 \x00c\x00o\x00m\x00e\x00s\x00 \x00f\x00r\x00o\x00m\x00 \x00a\x00 \x00w\x00e\x00a\x00k\x00 \x00h\x00e\x00a\x00r\x00t\x00.\x00', 'Balle molle, cœur mou.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Are you getting used to it yet?
    (0x3B2F38, b'A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00u\x00s\x00e\x00d\x00 \x00t\x00o\x00 \x00i\x00t\x00 \x00y\x00e\x00t\x00?\x00', 'Tu commences à t’y faire ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hit a better one.
    (0x3B2F94, b'H\x00i\x00t\x00 \x00a\x00 \x00b\x00e\x00t\x00t\x00e\x00r\x00 \x00o\x00n\x00e\x00.\x00', 'Frappe mieux.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # What are you anxious about? It's clear from the way you bat.
    (0x3B2FD8, b"W\x00h\x00a\x00t\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00a\x00n\x00x\x00i\x00o\x00u\x00s\x00 \x00a\x00b\x00o\x00u\x00t\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Qu’est-ce qui te tracasse ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Good!
    (0x3B307C, b'G\x00o\x00o\x00d\x00!\x00', 'Bien!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I won't let this one go.
    (0x3B3098, b"I\x00 \x00w\x00o\x00n\x00'\x00t\x00 \x00l\x00e\x00t\x00 \x00t\x00h\x00i\x00s\x00 \x00o\x00n\x00e\x00 \x00g\x00o\x00.\x00", 'Celle-là, je la lâche pas', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Not so easy!
    (0x3B3100, b'N\x00o\x00t\x00 \x00s\x00o\x00 \x00e\x00a\x00s\x00y\x00!\x00', 'Pas si vite !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This is not bad at all.
    (0x3B314C, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00n\x00o\x00t\x00 \x00b\x00a\x00d\x00 \x00a\x00t\x00 \x00a\x00l\x00l\x00.\x00', 'C’est vraiment pas mal.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That was no sweat at all.
    (0x3B31A0, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00n\x00o\x00 \x00s\x00w\x00e\x00a\x00t\x00 \x00a\x00t\x00 \x00a\x00l\x00l\x00.\x00', 'J’ai même pas transpiré.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That was like the buzz of a mosquito.
    (0x3B31F0, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00l\x00i\x00k\x00e\x00 \x00t\x00h\x00e\x00 \x00b\x00u\x00z\x00z\x00 \x00o\x00f\x00 \x00a\x00 \x00m\x00o\x00s\x00q\x00u\x00i\x00t\x00o\x00.\x00', 'On aurait dit un moustique.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This catch is proof of our bonds!
    (0x3B3258, b'T\x00h\x00i\x00s\x00 \x00c\x00a\x00t\x00c\x00h\x00 \x00i\x00s\x00 \x00p\x00r\x00o\x00o\x00f\x00 \x00o\x00f\x00 \x00o\x00u\x00r\x00 \x00b\x00o\x00n\x00d\x00s\x00!\x00', 'Cette prise prouve notre union !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # What's wrong? Run out of steam already, huh?
    (0x3B32C0, b"W\x00h\x00a\x00t\x00'\x00s\x00 \x00w\x00r\x00o\x00n\x00g\x00?\x00 \x00R\x00u\x00n\x00 \x00o\x00u\x00t\x00 \x00o\x00f\x00 \x00s\x00t\x00e\x00a\x00m\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00h\x00u\x00h\x00?\x00", 'Quoi ? T’as déjà plus de jus ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Did you start worrying about hair loss? It's clear from the way you bat.
    (0x3B3350, b"D\x00i\x00d\x00 \x00y\x00o\x00u\x00 \x00s\x00t\x00a\x00r\x00t\x00 \x00w\x00o\x00r\x00r\x00y\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00h\x00a\x00i\x00r\x00 \x00l\x00o\x00s\x00s\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu commences à t’inquiéter de ta calvitie ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Are you worried about the millennium bug now, of all times? It's clear from the way you bat.
    (0x3B3418, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00w\x00o\x00r\x00r\x00i\x00e\x00d\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00t\x00h\x00e\x00 \x00m\x00i\x00l\x00l\x00e\x00n\x00n\x00i\x00u\x00m\x00 \x00b\x00u\x00g\x00 \x00n\x00o\x00w\x00,\x00 \x00o\x00f\x00 \x00a\x00l\x00l\x00 \x00t\x00i\x00m\x00e\x00s\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'C’est maintenant que tu t’inquiètes du bug de l’an 2000 ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Are you that hungry? It's clear from the way you bat.
    (0x3B3510, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00t\x00h\x00a\x00t\x00 \x00h\x00u\x00n\x00g\x00r\x00y\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'T’as si faim que ça ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Are you that thirsty? It's clear from the way you bat.
    (0x3B35A8, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00t\x00h\x00a\x00t\x00 \x00t\x00h\x00i\x00r\x00s\x00t\x00y\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'T’as si soif que ça ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Kengo!
    (0x3B3644, b'K\x00e\x00n\x00g\x00o\x00!\x00', 'Kengo !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # First base, Kengo!
    (0x3B3660, b'F\x00i\x00r\x00s\x00t\x00 \x00b\x00a\x00s\x00e\x00,\x00 \x00K\x00e\x00n\x00g\x00o\x00!\x00', 'En première, Kengo!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Go, Kengo!
    (0x3B36A0, b'G\x00o\x00,\x00 \x00K\x00e\x00n\x00g\x00o\x00!\x00', 'Allez Kengo', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # All right, Kengo!
    (0x3B36CC, b'A\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00,\x00 \x00K\x00e\x00n\x00g\x00o\x00!\x00', 'Bien, Kengo !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # An easy out.
    (0x3B3704, b'A\x00n\x00 \x00e\x00a\x00s\x00y\x00 \x00o\x00u\x00t\x00.\x00', 'Retrait aisé.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # There!
    (0x3B3738, b'T\x00h\x00e\x00r\x00e\x00!\x00', 'Là !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # One outs!
    (0x3B3758, b'O\x00n\x00e\x00 \x00o\x00u\x00t\x00s\x00!\x00', 'Retrait!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Not so fast!
    (0x3B378C, b'N\x00o\x00t\x00 \x00s\x00o\x00 \x00f\x00a\x00s\x00t\x00!\x00', 'Pas si vite !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm taking this.
    (0x3B37C0, b"I\x00'\x00m\x00 \x00t\x00a\x00k\x00i\x00n\x00g\x00 \x00t\x00h\x00i\x00s\x00.\x00", 'Je la prends.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I caught that all too easy.
    (0x3B37FC, b'I\x00 \x00c\x00a\x00u\x00g\x00h\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00l\x00l\x00 \x00t\x00o\x00o\x00 \x00e\x00a\x00s\x00y\x00.\x00', 'Je l’ai prise sans effort.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Come on, put some spirit into it...
    (0x3B3850, b'C\x00o\x00m\x00e\x00 \x00o\x00n\x00,\x00 \x00p\x00u\x00t\x00 \x00s\x00o\x00m\x00e\x00 \x00s\x00p\x00i\x00r\x00i\x00t\x00 \x00i\x00n\x00t\x00o\x00 \x00i\x00t\x00.\x00.\x00.\x00', 'Allez, mets-y du cœur…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haha, not bad at all. Keep at it.
    (0x3B38D0, b'H\x00a\x00h\x00a\x00,\x00 \x00n\x00o\x00t\x00 \x00b\x00a\x00d\x00 \x00a\x00t\x00 \x00a\x00l\x00l\x00.\x00 \x00K\x00e\x00e\x00p\x00 \x00a\x00t\x00 \x00i\x00t\x00.\x00', 'Ha ha, pas mal. Continue.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That's just too easy.
    (0x3B393C, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00j\x00u\x00s\x00t\x00 \x00t\x00o\x00o\x00 \x00e\x00a\x00s\x00y\x00.\x00", 'C’est trop facile.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Did coming here launch your rebellious period? It's clear from the way you bat.
    (0x3B3988, b"D\x00i\x00d\x00 \x00c\x00o\x00m\x00i\x00n\x00g\x00 \x00h\x00e\x00r\x00e\x00 \x00l\x00a\x00u\x00n\x00c\x00h\x00 \x00y\x00o\x00u\x00r\x00 \x00r\x00e\x00b\x00e\x00l\x00l\x00i\x00o\x00u\x00s\x00 \x00p\x00e\x00r\x00i\x00o\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Venir ici t’a mis en pleine crise d’ado ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Have you fallen in love? It's clear from the way you bat.
    (0x3B3A58, b"H\x00a\x00v\x00e\x00 \x00y\x00o\x00u\x00 \x00f\x00a\x00l\x00l\x00e\x00n\x00 \x00i\x00n\x00 \x00l\x00o\x00v\x00e\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'T’es tombé amoureux ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You sure are a handful.
    (0x3B3AFC, b'Y\x00o\x00u\x00 \x00s\x00u\x00r\x00e\x00 \x00a\x00r\x00e\x00 \x00a\x00 \x00h\x00a\x00n\x00d\x00f\x00u\x00l\x00.\x00', 'T’es pas facile à gérer', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You need to exercise diligence daily.
    (0x3B3B48, b'Y\x00o\x00u\x00 \x00n\x00e\x00e\x00d\x00 \x00t\x00o\x00 \x00e\x00x\x00e\x00r\x00c\x00i\x00s\x00e\x00 \x00d\x00i\x00l\x00i\x00g\x00e\x00n\x00c\x00e\x00 \x00d\x00a\x00i\x00l\x00y\x00.\x00', 'Il faut t’appliquer tous les jours.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Good, hit another one, hit another one with all your might!
    (0x3B3BB8, b'G\x00o\x00o\x00d\x00,\x00 \x00h\x00i\x00t\x00 \x00a\x00n\x00o\x00t\x00h\x00e\x00r\x00 \x00o\x00n\x00e\x00,\x00 \x00h\x00i\x00t\x00 \x00a\x00n\x00o\x00t\x00h\x00e\x00r\x00 \x00o\x00n\x00e\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00l\x00l\x00 \x00y\x00o\x00u\x00r\x00 \x00m\x00i\x00g\x00h\x00t\x00!\x00', 'Bien, frappe encore ! Une autre, de toutes tes forces !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Oops, did I catch that naivety of yours?
    (0x3B3C58, b'O\x00o\x00p\x00s\x00,\x00 \x00d\x00i\x00d\x00 \x00I\x00 \x00c\x00a\x00t\x00c\x00h\x00 \x00t\x00h\x00a\x00t\x00 \x00n\x00a\x00i\x00v\x00e\x00t\x00y\x00 \x00o\x00f\x00 \x00y\x00o\x00u\x00r\x00s\x00?\x00', 'Oups, j’aurais attrapé ta naïveté ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Are you at that age already? It's clear from the way you bat.
    (0x3B3CE8, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00a\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00g\x00e\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'T’en es déjà à cet âge-là ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Are you mad about something? It's clear from the way you bat.
    (0x3B3DB8, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00m\x00a\x00d\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Y a un truc qui t’énerve ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Oh, you sure are hard to handle.
    (0x3B3E68, b'O\x00h\x00,\x00 \x00y\x00o\x00u\x00 \x00s\x00u\x00r\x00e\x00 \x00a\x00r\x00e\x00 \x00h\x00a\x00r\x00d\x00 \x00t\x00o\x00 \x00h\x00a\x00n\x00d\x00l\x00e\x00.\x00', 'Oh, t’es vraiment pas simple.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It's exactly as you say. You stand correct.
    (0x3B3ED0, b"I\x00t\x00'\x00s\x00 \x00e\x00x\x00a\x00c\x00t\x00l\x00y\x00 \x00a\x00s\x00 \x00y\x00o\x00u\x00 \x00s\x00a\x00y\x00.\x00 \x00Y\x00o\x00u\x00 \x00s\x00t\x00a\x00n\x00d\x00 \x00c\x00o\x00r\x00r\x00e\x00c\x00t\x00.\x00", 'C’est exactement ça. Tu as raison.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I see. That's how it is. That's only natural.
    (0x3B3F58, b"I\x00 \x00s\x00e\x00e\x00.\x00 \x00T\x00h\x00a\x00t\x00'\x00s\x00 \x00h\x00o\x00w\x00 \x00i\x00t\x00 \x00i\x00s\x00.\x00 \x00T\x00h\x00a\x00t\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00n\x00a\x00t\x00u\x00r\x00a\x00l\x00.\x00", 'Je vois. C’est donc ça. C’est bien naturel.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Howaa!
    (0x3B3FDC, b'H\x00o\x00w\x00a\x00a\x00!\x00', 'Ouah !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fuuee!
    (0x3B3FFC, b'F\x00u\x00u\x00e\x00e\x00!\x00', 'Fuii !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hyaa!?
    (0x3B4020, b'H\x00y\x00a\x00a\x00!\x00?\x00', 'Hyaa !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Something came flying at me!?
    (0x3B4044, b'S\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00c\x00a\x00m\x00e\x00 \x00f\x00l\x00y\x00i\x00n\x00g\x00 \x00a\x00t\x00 \x00m\x00e\x00!\x00?\x00', 'Un truc m’a foncé dessus !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Isn't that dangerous?
    (0x3B40A0, b"I\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00d\x00a\x00n\x00g\x00e\x00r\x00o\x00u\x00s\x00?\x00", 'C’est dangereux, non?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm getting angry.
    (0x3B40CC, b"I\x00'\x00m\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00a\x00n\x00g\x00r\x00y\x00.\x00", 'Je vais m’énerver.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Bring it!
    (0x3B4104, b'B\x00r\x00i\x00n\x00g\x00 \x00i\x00t\x00!\x00', 'Allez !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Toh!
    (0x3B4130, b'T\x00o\x00h\x00!\x00', 'Toh !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Teei!
    (0x3B4148, b'T\x00e\x00e\x00i\x00!\x00', 'Tei !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hit this if you think you can...
    (0x3B4168, b'H\x00i\x00t\x00 \x00t\x00h\x00i\x00s\x00 \x00i\x00f\x00 \x00y\x00o\x00u\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00.\x00.\x00.\x00', 'Frappe ça si t’en es capable…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Unyaa!
    (0x3B41C4, b'U\x00n\x00y\x00a\x00a\x00!\x00', 'Nyaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Funyaa!
    (0x3B41E4, b'F\x00u\x00n\x00y\x00a\x00a\x00!\x00', 'Fnyaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Nnnyaa!
    (0x3B4204, b'N\x00n\x00n\x00y\x00a\x00a\x00!\x00', 'Nnnyaa!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Why you...
    (0x3B4224, b'W\x00h\x00y\x00 \x00y\x00o\x00u\x00.\x00.\x00.\x00', 'Espèce de…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Mon Petit for everyone, once this is over.
    (0x3B4250, b'M\x00o\x00n\x00 \x00P\x00e\x00t\x00i\x00t\x00 \x00f\x00o\x00r\x00 \x00e\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00,\x00 \x00o\x00n\x00c\x00e\x00 \x00t\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00o\x00v\x00e\x00r\x00.\x00', 'Du Mon Petit pour tous quand ce sera fini.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I wonder if there's any Mon Petit left...
    (0x3B42D0, b"I\x00 \x00w\x00o\x00n\x00d\x00e\x00r\x00 \x00i\x00f\x00 \x00t\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00a\x00n\x00y\x00 \x00M\x00o\x00n\x00 \x00P\x00e\x00t\x00i\x00t\x00 \x00l\x00e\x00f\x00t\x00.\x00.\x00.\x00", 'Il reste du Mon Petit, je me demande…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Cats are marching, nyan nyan.
    (0x3B4344, b'C\x00a\x00t\x00s\x00 \x00a\x00r\x00e\x00 \x00m\x00a\x00r\x00c\x00h\x00i\x00n\x00g\x00,\x00 \x00n\x00y\x00a\x00n\x00 \x00n\x00y\x00a\x00n\x00.\x00', 'Les chats défilent, miaou !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Nnyau.
    (0x3B43A0, b'N\x00n\x00y\x00a\x00u\x00.\x00', 'Miaou.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I can't wait for a new flavor Mon Petit to come out.
    (0x3B43C8, b"I\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00w\x00a\x00i\x00t\x00 \x00f\x00o\x00r\x00 \x00a\x00 \x00n\x00e\x00w\x00 \x00f\x00l\x00a\x00v\x00o\x00r\x00 \x00M\x00o\x00n\x00 \x00P\x00e\x00t\x00i\x00t\x00 \x00t\x00o\x00 \x00c\x00o\x00m\x00e\x00 \x00o\x00u\x00t\x00.\x00", 'Vivement un nouveau goût de Mon Petit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # How can you guys be so cute?
    (0x3B4458, b'H\x00o\x00w\x00 \x00c\x00a\x00n\x00 \x00y\x00o\x00u\x00 \x00g\x00u\x00y\x00s\x00 \x00b\x00e\x00 \x00s\x00o\x00 \x00c\x00u\x00t\x00e\x00?\x00', 'Comment vous êtes si mignons?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Cats are great, nyaa～nyaa～.
    (0x3B44C0, b'C\x00a\x00t\x00s\x00 \x00a\x00r\x00e\x00 \x00g\x00r\x00e\x00a\x00t\x00,\x00 \x00n\x00y\x00a\x00a\x00^\xffn\x00y\x00a\x00a\x00^\xff.\x00', 'Les chats, c’est génial !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I wanna be a cat just once.
    (0x3B4518, b'I\x00 \x00w\x00a\x00n\x00n\x00a\x00 \x00b\x00e\x00 \x00a\x00 \x00c\x00a\x00t\x00 \x00j\x00u\x00s\x00t\x00 \x00o\x00n\x00c\x00e\x00.\x00', 'J’aimerais être un chat.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Riki, why don't you turn into a cat sometime too?
    (0x3B4568, b"R\x00i\x00k\x00i\x00,\x00 \x00w\x00h\x00y\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00t\x00u\x00r\x00n\x00 \x00i\x00n\x00t\x00o\x00 \x00a\x00 \x00c\x00a\x00t\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00 \x00t\x00o\x00o\x00?\x00", 'Riki, tu voudrais être un chat, toi aussi?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Riki is so hyper today.
    (0x3B45F4, b'R\x00i\x00k\x00i\x00 \x00i\x00s\x00 \x00s\x00o\x00 \x00h\x00y\x00p\x00e\x00r\x00 \x00t\x00o\x00d\x00a\x00y\x00.\x00', 'Riki est surexcité.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Riki, did something good happen to you?
    (0x3B4648, b'R\x00i\x00k\x00i\x00,\x00 \x00d\x00i\x00d\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00g\x00o\x00o\x00d\x00 \x00h\x00a\x00p\x00p\x00e\x00n\x00 \x00t\x00o\x00 \x00y\x00o\x00u\x00?\x00', 'Riki, il t’est arrivé un truc bien ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Riki looks so gloomy today.
    (0x3B46BC, b'R\x00i\x00k\x00i\x00 \x00l\x00o\x00o\x00k\x00s\x00 \x00s\x00o\x00 \x00g\x00l\x00o\x00o\x00m\x00y\x00 \x00t\x00o\x00d\x00a\x00y\x00.\x00', 'Riki broie du noir.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Riki, did something bad happen to you?
    (0x3B4710, b'R\x00i\x00k\x00i\x00,\x00 \x00d\x00i\x00d\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00b\x00a\x00d\x00 \x00h\x00a\x00p\x00p\x00e\x00n\x00 \x00t\x00o\x00 \x00y\x00o\x00u\x00?\x00', 'Riki, il t’est arrivé un truc moche ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Get away!
    (0x3B4788, b'G\x00e\x00t\x00 \x00a\x00w\x00a\x00y\x00!\x00', 'Dégage !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Die!
    (0x3B47B0, b'D\x00i\x00e\x00!\x00', 'Crève', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Zuzu～ Howa～...
    (0x3B47C8, b'Z\x00u\x00z\x00u\x00^\xff \x00H\x00o\x00w\x00a\x00^\xff.\x00.\x00.\x00', 'Slurp… Aah…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # There's good weather today～.
    (0x3B47FC, b"T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00g\x00o\x00o\x00d\x00 \x00w\x00e\x00a\x00t\x00h\x00e\x00r\x00 \x00t\x00o\x00d\x00a\x00y\x00^\xff.\x00", 'Il fait beau aujourd’hui…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haru urara～ uraura～♪
    (0x3B4858, b'H\x00a\x00r\x00u\x00 \x00u\x00r\x00a\x00r\x00a\x00^\xff \x00u\x00r\x00a\x00u\x00r\x00a\x00^\xffj&', 'Doux printemps ♪', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # The training is harsh～.
    (0x3B48A4, b'T\x00h\x00e\x00 \x00t\x00r\x00a\x00i\x00n\x00i\x00n\x00g\x00 \x00i\x00s\x00 \x00h\x00a\x00r\x00s\x00h\x00^\xff.\x00', 'Dur, l’entraînement…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Too fast～...
    (0x3B48E8, b'T\x00o\x00o\x00 \x00f\x00a\x00s\x00t\x00^\xff.\x00.\x00.\x00', 'Trop vite…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Aauuu～...
    (0x3B4918, b'A\x00a\x00u\x00u\x00u\x00^\xff.\x00.\x00.\x00', 'Aaaah…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # When a doggie barks, Komari runs away...
    (0x3B4940, b'W\x00h\x00e\x00n\x00 \x00a\x00 \x00d\x00o\x00g\x00g\x00i\x00e\x00 \x00b\x00a\x00r\x00k\x00s\x00,\x00 \x00K\x00o\x00m\x00a\x00r\x00i\x00 \x00r\x00u\x00n\x00s\x00 \x00a\x00w\x00a\x00y\x00.\x00.\x00.\x00', 'Quand un chien aboie, Komari se sauve…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Riki-kun, do your best～.
    (0x3B49C0, b'R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00,\x00 \x00d\x00o\x00 \x00y\x00o\x00u\x00r\x00 \x00b\x00e\x00s\x00t\x00^\xff.\x00', 'Courage, Riki-kun !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Wasse, wasse!
    (0x3B4A0C, b'W\x00a\x00s\x00s\x00e\x00,\x00 \x00w\x00a\x00s\x00s\x00e\x00!\x00', 'Hop, hop !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm trying my best～.
    (0x3B4A40, b"I\x00'\x00m\x00 \x00t\x00r\x00y\x00i\x00n\x00g\x00 \x00m\x00y\x00 \x00b\x00e\x00s\x00t\x00^\xff.\x00", 'Je fais de mon mieux…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Oh, a butterfly～.
    (0x3B4A84, b'O\x00h\x00,\x00 \x00a\x00 \x00b\x00u\x00t\x00t\x00e\x00r\x00f\x00l\x00y\x00^\xff.\x00', 'Oh, un papillon !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Neko-san, nyan nyan.
    (0x3B4AC4, b'N\x00e\x00k\x00o\x00-\x00s\x00a\x00n\x00,\x00 \x00n\x00y\x00a\x00n\x00 \x00n\x00y\x00a\x00n\x00.\x00', 'Petit chat, miaou.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This is fuun.
    (0x3B4B0C, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00f\x00u\x00u\x00n\x00.\x00', 'C’est drôle !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Everyone, do your best.
    (0x3B4B3C, b'E\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00,\x00 \x00d\x00o\x00 \x00y\x00o\x00u\x00r\x00 \x00b\x00e\x00s\x00t\x00.\x00', 'Allez, tout le monde !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Rin-chan, fight-o!
    (0x3B4B84, b'R\x00i\x00n\x00-\x00c\x00h\x00a\x00n\x00,\x00 \x00f\x00i\x00g\x00h\x00t\x00-\x00o\x00!\x00', 'Allez, Rin-chan !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I wonder if I should go on a diet...
    (0x3B4BD0, b'I\x00 \x00w\x00o\x00n\x00d\x00e\x00r\x00 \x00i\x00f\x00 \x00I\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00g\x00o\x00 \x00o\x00n\x00 \x00a\x00 \x00d\x00i\x00e\x00t\x00.\x00.\x00.\x00', 'Je devrais me mettre au régime…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # If you're energetic, that makes me energetic as well, fight♪
    (0x3B4C48, b"I\x00f\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00e\x00n\x00e\x00r\x00g\x00e\x00t\x00i\x00c\x00,\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00a\x00k\x00e\x00s\x00 \x00m\x00e\x00 \x00e\x00n\x00e\x00r\x00g\x00e\x00t\x00i\x00c\x00 \x00a\x00s\x00 \x00w\x00e\x00l\x00l\x00,\x00 \x00f\x00i\x00g\x00h\x00t\x00j&", 'Ton énergie me donne la pêche, courage ♪', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ha Ka Ta salt!
    (0x3B4CF4, b'H\x00a\x00 \x00K\x00a\x00 \x00T\x00a\x00 \x00s\x00a\x00l\x00t\x00!\x00', 'Sel Ha-ka-ta !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # The wind is talking to me... Tasty, too tasty...
    (0x3B4D30, b'T\x00h\x00e\x00 \x00w\x00i\x00n\x00d\x00 \x00i\x00s\x00 \x00t\x00a\x00l\x00k\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00m\x00e\x00.\x00.\x00.\x00 \x00T\x00a\x00s\x00t\x00y\x00,\x00 \x00t\x00o\x00o\x00 \x00t\x00a\x00s\x00t\x00y\x00.\x00.\x00.\x00', 'Le vent me parle… Délicieux, trop délicieux…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm getting bored.
    (0x3B4DC0, b"I\x00'\x00m\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00b\x00o\x00r\x00e\x00d\x00.\x00", 'Je m’ennuie.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Come on, keep at it.
    (0x3B4DFC, b'C\x00o\x00m\x00e\x00 \x00o\x00n\x00,\x00 \x00k\x00e\x00e\x00p\x00 \x00a\x00t\x00 \x00i\x00t\x00.\x00', 'Allez, continue.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Watch it closer.
    (0x3B4E3C, b'W\x00a\x00t\x00c\x00h\x00 \x00i\x00t\x00 \x00c\x00l\x00o\x00s\x00e\x00r\x00.\x00', 'Regarde bien.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # ...Can't you do something about the cats?
    (0x3B4E80, b".\x00.\x00.\x00C\x00a\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00d\x00o\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00t\x00h\x00e\x00 \x00c\x00a\x00t\x00s\x00?\x00", '… Tu peux pas t’occuper des chats ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Stay away from me.
    (0x3B4EF4, b'S\x00t\x00a\x00y\x00 \x00a\x00w\x00a\x00y\x00 \x00f\x00r\x00o\x00m\x00 \x00m\x00e\x00.\x00', 'Reste loin de moi.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I want to poke a cat's paw pad, but... Gumuu...
    (0x3B4F30, b"I\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00p\x00o\x00k\x00e\x00 \x00a\x00 \x00c\x00a\x00t\x00'\x00s\x00 \x00p\x00a\x00w\x00 \x00p\x00a\x00d\x00,\x00 \x00b\x00u\x00t\x00.\x00.\x00.\x00 \x00G\x00u\x00m\x00u\x00u\x00.\x00.\x00.\x00", 'Je veux toucher les coussinets d’un chat… Grr…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm doing my best!
    (0x3B4FC0, b"I\x00'\x00m\x00 \x00d\x00o\x00i\x00n\x00g\x00 \x00m\x00y\x00 \x00b\x00e\x00s\x00t\x00!\x00", 'Je fais au mieux !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Phew... Still no good～.
    (0x3B5000, b'P\x00h\x00e\x00w\x00.\x00.\x00.\x00 \x00S\x00t\x00i\x00l\x00l\x00 \x00n\x00o\x00 \x00g\x00o\x00o\x00d\x00^\xff.\x00', 'Fiou… Toujours raté…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I want to drink hot tea～.
    (0x3B504C, b'I\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00d\x00r\x00i\x00n\x00k\x00 \x00h\x00o\x00t\x00 \x00t\x00e\x00a\x00^\xff.\x00', 'Je veux du thé chaud…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Gattsun gattsun gattsun!
    (0x3B50A0, b'G\x00a\x00t\x00t\x00s\x00u\x00n\x00 \x00g\x00a\x00t\x00t\x00s\x00u\x00n\x00 \x00g\x00a\x00t\x00t\x00s\x00u\x00n\x00!\x00', 'Boum, boum, boum !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Come on, show me what you're made of～.
    (0x3B50F8, b"C\x00o\x00m\x00e\x00 \x00o\x00n\x00,\x00 \x00s\x00h\x00o\x00w\x00 \x00m\x00e\x00 \x00w\x00h\x00a\x00t\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00m\x00a\x00d\x00e\x00 \x00o\x00f\x00^\xff.\x00", 'Allez, montre de quoi t’es capable…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hit one ball here too!
    (0x3B5160, b'H\x00i\x00t\x00 \x00o\x00n\x00e\x00 \x00b\x00a\x00l\x00l\x00 \x00h\x00e\x00r\x00e\x00 \x00t\x00o\x00o\x00!\x00', 'Envoie une balle ici !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm brimming with enthusiasm!
    (0x3B51B0, b"I\x00'\x00m\x00 \x00b\x00r\x00i\x00m\x00m\x00i\x00n\x00g\x00 \x00w\x00i\x00t\x00h\x00 \x00e\x00n\x00t\x00h\x00u\x00s\x00i\x00a\x00s\x00m\x00!\x00", 'Je déborde d’enthousiasme !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # To be honest, I'm not getting to move all that much!
    (0x3B5208, b"T\x00o\x00 \x00b\x00e\x00 \x00h\x00o\x00n\x00e\x00s\x00t\x00,\x00 \x00I\x00'\x00m\x00 \x00n\x00o\x00t\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00m\x00o\x00v\x00e\x00 \x00a\x00l\x00l\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00u\x00c\x00h\x00!\x00", 'À vrai dire, j’ai pas tellement l’occasion de bouger!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Riki-kun, fight!
    (0x3B5298, b'R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00,\x00 \x00f\x00i\x00g\x00h\x00t\x00!\x00', 'Allez, Riki !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Rin-chan, fight!
    (0x3B52D8, b'R\x00i\x00n\x00-\x00c\x00h\x00a\x00n\x00,\x00 \x00f\x00i\x00g\x00h\x00t\x00!\x00', 'Allez, Rin !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Today is truly a perfect Haruchin weather. Whatever that means!
    (0x3B5318, b'T\x00o\x00d\x00a\x00y\x00 \x00i\x00s\x00 \x00t\x00r\x00u\x00l\x00y\x00 \x00a\x00 \x00p\x00e\x00r\x00f\x00e\x00c\x00t\x00 \x00H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00w\x00e\x00a\x00t\x00h\x00e\x00r\x00.\x00 \x00W\x00h\x00a\x00t\x00e\x00v\x00e\x00r\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00e\x00a\x00n\x00s\x00!\x00', 'Quel temps de Haruchin aujourd’hui ! Quoi que ça veuille dire !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It's going to be sunny across the nation tomorrow, with a hint of Haruchin in some areas.
    (0x3B53D8, b"I\x00t\x00'\x00s\x00 \x00g\x00o\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00s\x00u\x00n\x00n\x00y\x00 \x00a\x00c\x00r\x00o\x00s\x00s\x00 \x00t\x00h\x00e\x00 \x00n\x00a\x00t\x00i\x00o\x00n\x00 \x00t\x00o\x00m\x00o\x00r\x00r\x00o\x00w\x00,\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00 \x00h\x00i\x00n\x00t\x00 \x00o\x00f\x00 \x00H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00i\x00n\x00 \x00s\x00o\x00m\x00e\x00 \x00a\x00r\x00e\x00a\x00s\x00.\x00", 'Demain, du soleil sur tout le pays, avec quelques pointes de Haruchin par endroits.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This was Haruchin. Thank you for watching Countdown TV.
    (0x3B54C0, b'T\x00h\x00i\x00s\x00 \x00w\x00a\x00s\x00 \x00H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00.\x00 \x00T\x00h\x00a\x00n\x00k\x00 \x00y\x00o\x00u\x00 \x00f\x00o\x00r\x00 \x00w\x00a\x00t\x00c\x00h\x00i\x00n\x00g\x00 \x00C\x00o\x00u\x00n\x00t\x00d\x00o\x00w\x00n\x00 \x00T\x00V\x00.\x00', 'C’était Haruchin. Merci d’avoir regardé Countdown TV.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Good evening. The time is 19:55, it's Haruchin in the night.
    (0x3B5568, b"G\x00o\x00o\x00d\x00 \x00e\x00v\x00e\x00n\x00i\x00n\x00g\x00.\x00 \x00T\x00h\x00e\x00 \x00t\x00i\x00m\x00e\x00 \x00i\x00s\x00 \x001\x009\x00:\x005\x005\x00,\x00 \x00i\x00t\x00'\x00s\x00 \x00H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00i\x00n\x00 \x00t\x00h\x00e\x00 \x00n\x00i\x00g\x00h\x00t\x00.\x00", 'Bonsoir. Il est 19 h 55, c’est Haruchin dans la nuit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Everyone, please do your best.
    (0x3B5614, b'E\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00,\x00 \x00p\x00l\x00e\x00a\x00s\x00e\x00 \x00d\x00o\x00 \x00y\x00o\x00u\x00r\x00 \x00b\x00e\x00s\x00t\x00.\x00', 'Faites tous de votre mieux.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Aim for the Budokan.
    (0x3B5674, b'A\x00i\x00m\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00e\x00 \x00B\x00u\x00d\x00o\x00k\x00a\x00n\x00.\x00', 'Visons le Budokan.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Aim for the Tokyo Dome.
    (0x3B56B4, b'A\x00i\x00m\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00e\x00 \x00T\x00o\x00k\x00y\x00o\x00 \x00D\x00o\x00m\x00e\x00.\x00', 'Visons le Tokyo Dome.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fight.
    (0x3B56FC, b'F\x00i\x00g\x00h\x00t\x00.\x00', 'Allez.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Please let me know right away if you get hurt.
    (0x3B5720, b'P\x00l\x00e\x00a\x00s\x00e\x00 \x00l\x00e\x00t\x00 \x00m\x00e\x00 \x00k\x00n\x00o\x00w\x00 \x00r\x00i\x00g\x00h\x00t\x00 \x00a\x00w\x00a\x00y\x00 \x00i\x00f\x00 \x00y\x00o\x00u\x00 \x00g\x00e\x00t\x00 \x00h\x00u\x00r\x00t\x00.\x00', 'Prévenez-moi aussitôt si vous vous blessez.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # If I suddenly say Japan, will that make people laugh?
    (0x3B57B0, b'I\x00f\x00 \x00I\x00 \x00s\x00u\x00d\x00d\x00e\x00n\x00l\x00y\x00 \x00s\x00a\x00y\x00 \x00J\x00a\x00p\x00a\x00n\x00,\x00 \x00w\x00i\x00l\x00l\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00a\x00k\x00e\x00 \x00p\x00e\x00o\x00p\x00l\x00e\x00 \x00l\x00a\x00u\x00g\x00h\x00?\x00', 'Si je dis « Japon » tout à coup, ça fera rire ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # If I suddenly say I used to be a total motorcycle rider, will that make people laugh?
    (0x3B5850, b'I\x00f\x00 \x00I\x00 \x00s\x00u\x00d\x00d\x00e\x00n\x00l\x00y\x00 \x00s\x00a\x00y\x00 \x00I\x00 \x00u\x00s\x00e\x00d\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00a\x00 \x00t\x00o\x00t\x00a\x00l\x00 \x00m\x00o\x00t\x00o\x00r\x00c\x00y\x00c\x00l\x00e\x00 \x00r\x00i\x00d\x00e\x00r\x00,\x00 \x00w\x00i\x00l\x00l\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00a\x00k\x00e\x00 \x00p\x00e\x00o\x00p\x00l\x00e\x00 \x00l\x00a\x00u\x00g\x00h\x00?\x00', 'Si je dis tout à coup que j’étais une vraie motarde, ça fera rire ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I seem to have gone unnoticed...
    (0x3B5938, b'I\x00 \x00s\x00e\x00e\x00m\x00 \x00t\x00o\x00 \x00h\x00a\x00v\x00e\x00 \x00g\x00o\x00n\x00e\x00 \x00u\x00n\x00n\x00o\x00t\x00i\x00c\x00e\x00d\x00.\x00.\x00.\x00', 'Personne ne m’a remarquée…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm perfectly hidden...
    (0x3B599C, b"I\x00'\x00m\x00 \x00p\x00e\x00r\x00f\x00e\x00c\x00t\x00l\x00y\x00 \x00h\x00i\x00d\x00d\x00e\x00n\x00.\x00.\x00.\x00", 'Je suis bien cachée…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Haha, just keep playing...
    (0x3B59E4, b'H\x00a\x00h\x00a\x00,\x00 \x00j\x00u\x00s\x00t\x00 \x00k\x00e\x00e\x00p\x00 \x00p\x00l\x00a\x00y\x00i\x00n\x00g\x00.\x00.\x00.\x00', 'Ha ha, continuez à jouer…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It's so peaceful out there..
    (0x3B5A38, b"I\x00t\x00'\x00s\x00 \x00s\x00o\x00 \x00p\x00e\x00a\x00c\x00e\x00f\x00u\x00l\x00 \x00o\x00u\x00t\x00 \x00t\x00h\x00e\x00r\x00e\x00.\x00.\x00", 'Il fait si calme, ici…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # They sure are taking it easy...
    (0x3B5A88, b'T\x00h\x00e\x00y\x00 \x00s\x00u\x00r\x00e\x00 \x00a\x00r\x00e\x00 \x00t\x00a\x00k\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00e\x00a\x00s\x00y\x00.\x00.\x00.\x00', 'Ils prennent leur temps…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I wonder if that's fun...
    (0x3B5AE0, b"I\x00 \x00w\x00o\x00n\x00d\x00e\x00r\x00 \x00i\x00f\x00 \x00t\x00h\x00a\x00t\x00'\x00s\x00 \x00f\x00u\x00n\x00.\x00.\x00.\x00", 'C’est amusant, au moins…?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Not that I'm feeling envious or anything...
    (0x3B5B30, b"N\x00o\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00I\x00'\x00m\x00 \x00f\x00e\x00e\x00l\x00i\x00n\x00g\x00 \x00e\x00n\x00v\x00i\x00o\x00u\x00s\x00 \x00o\x00r\x00 \x00a\x00n\x00y\x00t\x00h\x00i\x00n\x00g\x00.\x00.\x00.\x00", 'C’est pas que je sois jalouse ou quoi…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Riki-kun, you're more manly than I thought...
    (0x3B5BB0, b"R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00,\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00m\x00o\x00r\x00e\x00 \x00m\x00a\x00n\x00l\x00y\x00 \x00t\x00h\x00a\x00n\x00 \x00I\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00t\x00.\x00.\x00.\x00", 'Riki-kun, tu es plus viril que je ne pensais…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Go for it, Riki-kun.
    (0x3B5C30, b'G\x00o\x00 \x00f\x00o\x00r\x00 \x00i\x00t\x00,\x00 \x00R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00.\x00', 'Vas-y, Riki-kun !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm rooting for you from the back, Riki-kun.
    (0x3B5C78, b"I\x00'\x00m\x00 \x00r\x00o\x00o\x00t\x00i\x00n\x00g\x00 \x00f\x00o\x00r\x00 \x00y\x00o\x00u\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00b\x00a\x00c\x00k\x00,\x00 \x00R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00.\x00", 'Je t’encourage depuis l’arrière, Riki-kun.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Nice swing.
    (0x3B5CF8, b'N\x00i\x00c\x00e\x00 \x00s\x00w\x00i\x00n\x00g\x00.\x00', 'Joli coup.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # What's your relationship with that girl!?
    (0x3B5D28, b"W\x00h\x00a\x00t\x00'\x00s\x00 \x00y\x00o\x00u\x00r\x00 \x00r\x00e\x00l\x00a\x00t\x00i\x00o\x00n\x00s\x00h\x00i\x00p\x00 \x00w\x00i\x00t\x00h\x00 \x00t\x00h\x00a\x00t\x00 \x00g\x00i\x00r\x00l\x00!\x00?\x00", 'C’est quoi ton lien avec cette fille !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That girl, I'm suspecting she has her eyes on Riki-kun...
    (0x3B5DA0, b"T\x00h\x00a\x00t\x00 \x00g\x00i\x00r\x00l\x00,\x00 \x00I\x00'\x00m\x00 \x00s\x00u\x00s\x00p\x00e\x00c\x00t\x00i\x00n\x00g\x00 \x00s\x00h\x00e\x00 \x00h\x00a\x00s\x00 \x00h\x00e\x00r\x00 \x00e\x00y\x00e\x00s\x00 \x00o\x00n\x00 \x00R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00.\x00.\x00.\x00", 'Cette fille, je crois qu’elle a des vues sur Riki-kun…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That girl, just because she's a little pretty...
    (0x3B5E40, b"T\x00h\x00a\x00t\x00 \x00g\x00i\x00r\x00l\x00,\x00 \x00j\x00u\x00s\x00t\x00 \x00b\x00e\x00c\x00a\x00u\x00s\x00e\x00 \x00s\x00h\x00e\x00'\x00s\x00 \x00a\x00 \x00l\x00i\x00t\x00t\x00l\x00e\x00 \x00p\x00r\x00e\x00t\x00t\x00y\x00.\x00.\x00.\x00", 'Cette fille… Tout ça pour un joli minois…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You're being such a blockhead, Riki-kun...
    (0x3B5EC8, b"Y\x00o\x00u\x00'\x00r\x00e\x00 \x00b\x00e\x00i\x00n\x00g\x00 \x00s\x00u\x00c\x00h\x00 \x00a\x00 \x00b\x00l\x00o\x00c\x00k\x00h\x00e\x00a\x00d\x00,\x00 \x00R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00.\x00.\x00.\x00", 'T’es vraiment bouché, Riki-kun…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Let's get it started!
    (0x3B5F38, b"L\x00e\x00t\x00'\x00s\x00 \x00g\x00e\x00t\x00 \x00i\x00t\x00 \x00s\x00t\x00a\x00r\x00t\x00e\x00d\x00!\x00", 'Allez, on s’y met !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I never know where it comes flying from.
    (0x3B5F78, b'I\x00 \x00n\x00e\x00v\x00e\x00r\x00 \x00k\x00n\x00o\x00w\x00 \x00w\x00h\x00e\x00r\x00e\x00 \x00i\x00t\x00 \x00c\x00o\x00m\x00e\x00s\x00 \x00f\x00l\x00y\x00i\x00n\x00g\x00 \x00f\x00r\x00o\x00m\x00.\x00', 'Je sais jamais d’où ça va arriver.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # That wasn't too bad, right?
    (0x3B5FF0, b"T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00n\x00'\x00t\x00 \x00t\x00o\x00o\x00 \x00b\x00a\x00d\x00,\x00 \x00r\x00i\x00g\x00h\x00t\x00?\x00", 'C’était pas trop mal, hein?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Not bad!
    (0x3B6040, b'N\x00o\x00t\x00 \x00b\x00a\x00d\x00!\x00', 'Pas mal !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I think I'm getting the hang of it.
    (0x3B6068, b"I\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00I\x00'\x00m\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00h\x00a\x00n\x00g\x00 \x00o\x00f\x00 \x00i\x00t\x00.\x00", 'Je crois que je prends le coup.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Still not there...
    (0x3B60D0, b'S\x00t\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00t\x00h\x00e\x00r\x00e\x00.\x00.\x00.\x00', 'Pas encore ça…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I don't have any energy...
    (0x3B610C, b"I\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00h\x00a\x00v\x00e\x00 \x00a\x00n\x00y\x00 \x00e\x00n\x00e\x00r\x00g\x00y\x00.\x00.\x00.\x00", 'J’ai plus d’énergie…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I think I'm only so skilled yet...
    (0x3B6160, b"I\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00I\x00'\x00m\x00 \x00o\x00n\x00l\x00y\x00 \x00s\x00o\x00 \x00s\x00k\x00i\x00l\x00l\x00e\x00d\x00 \x00y\x00e\x00t\x00.\x00.\x00.\x00", 'Je crois que j’arrive à ma limite…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Getting the hang of it, Rin?
    (0x3B61D0, b'G\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00h\x00a\x00n\x00g\x00 \x00o\x00f\x00 \x00i\x00t\x00,\x00 \x00R\x00i\x00n\x00?\x00', 'Tu prends le coup, Rin ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Looking good, Rin.
    (0x3B6224, b'L\x00o\x00o\x00k\x00i\x00n\x00g\x00 \x00g\x00o\x00o\x00d\x00,\x00 \x00R\x00i\x00n\x00.\x00', 'Ça va bien, Rin.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # It's hard to bat trying not to hit the cats...
    (0x3B6268, b"I\x00t\x00'\x00s\x00 \x00h\x00a\x00r\x00d\x00 \x00t\x00o\x00 \x00b\x00a\x00t\x00 \x00t\x00r\x00y\x00i\x00n\x00g\x00 \x00n\x00o\x00t\x00 \x00t\x00o\x00 \x00h\x00i\x00t\x00 \x00t\x00h\x00e\x00 \x00c\x00a\x00t\x00s\x00.\x00.\x00.\x00", 'Dur de frapper sans toucher les chats…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # So many cats around...
    (0x3B62E8, b'S\x00o\x00 \x00m\x00a\x00n\x00y\x00 \x00c\x00a\x00t\x00s\x00 \x00a\x00r\x00o\x00u\x00n\x00d\x00.\x00.\x00.\x00', 'Y a tant de chats…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I can't guarantee I won't hit them, you know?
    (0x3B6330, b"I\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00g\x00u\x00a\x00r\x00a\x00n\x00t\x00e\x00e\x00 \x00I\x00 \x00w\x00o\x00n\x00'\x00t\x00 \x00h\x00i\x00t\x00 \x00t\x00h\x00e\x00m\x00,\x00 \x00y\x00o\x00u\x00 \x00k\x00n\x00o\x00w\x00?\x00", 'Je te garantis pas de les éviter, hein ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I wish I'd played sports before...
    (0x3B63A8, b"I\x00 \x00w\x00i\x00s\x00h\x00 \x00I\x00'\x00d\x00 \x00p\x00l\x00a\x00y\x00e\x00d\x00 \x00s\x00p\x00o\x00r\x00t\x00s\x00 \x00b\x00e\x00f\x00o\x00r\x00e\x00.\x00.\x00.\x00", 'J’aurais dû faire du sport avant…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Can I suddenly become good, I wonder...
    (0x3B6418, b'C\x00a\x00n\x00 \x00I\x00 \x00s\x00u\x00d\x00d\x00e\x00n\x00l\x00y\x00 \x00b\x00e\x00c\x00o\x00m\x00e\x00 \x00g\x00o\x00o\x00d\x00,\x00 \x00I\x00 \x00w\x00o\x00n\x00d\x00e\x00r\x00.\x00.\x00.\x00', 'Je peux devenir fort d’un coup?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Muscles are passing by! Bulky muscles are passing by!
    (0x3B6490, b'M\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00 \x00B\x00u\x00l\x00k\x00y\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00', 'Des muscles passent ! De gros muscles passent !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Muscles are passing by! Quite some muscles are passing by!
    (0x3B6530, b'M\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00 \x00Q\x00u\x00i\x00t\x00e\x00 \x00s\x00o\x00m\x00e\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00', 'Des muscles passent ! De sacrés muscles passent !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Muscles are passing by! Thank you for your cooperation!
    (0x3B65D8, b'M\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00 \x00T\x00h\x00a\x00n\x00k\x00 \x00y\x00o\x00u\x00 \x00f\x00o\x00r\x00 \x00y\x00o\x00u\x00r\x00 \x00c\x00o\x00o\x00p\x00e\x00r\x00a\x00t\x00i\x00o\x00n\x00!\x00', 'Des muscles passent ! Merci de votre coopération !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Muscles are passing by! Enormous muscles are passing by!
    (0x3B6680, b'M\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00 \x00E\x00n\x00o\x00r\x00m\x00o\x00u\x00s\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00', 'Des muscles passent ! D’énormes muscles passent !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # The Muscle Exchange thanks you for your continued patronage.
    (0x3B6728, b'T\x00h\x00e\x00 \x00M\x00u\x00s\x00c\x00l\x00e\x00 \x00E\x00x\x00c\x00h\x00a\x00n\x00g\x00e\x00 \x00t\x00h\x00a\x00n\x00k\x00s\x00 \x00y\x00o\x00u\x00 \x00f\x00o\x00r\x00 \x00y\x00o\x00u\x00r\x00 \x00c\x00o\x00n\x00t\x00i\x00n\x00u\x00e\x00d\x00 \x00p\x00a\x00t\x00r\x00o\x00n\x00a\x00g\x00e\x00.\x00', 'La Bourse du muscle vous remercie de votre fidélité.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This is Muscles, heading out to the site now.
    (0x3B67D0, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00M\x00u\x00s\x00c\x00l\x00e\x00s\x00,\x00 \x00h\x00e\x00a\x00d\x00i\x00n\x00g\x00 \x00o\x00u\x00t\x00 \x00t\x00o\x00 \x00t\x00h\x00e\x00 \x00s\x00i\x00t\x00e\x00 \x00n\x00o\x00w\x00.\x00', 'Ici Muscles, je pars sur le terrain.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This is Quite Some Muscles, heading out to the site now.
    (0x3B6860, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00Q\x00u\x00i\x00t\x00e\x00 \x00S\x00o\x00m\x00e\x00 \x00M\x00u\x00s\x00c\x00l\x00e\x00s\x00,\x00 \x00h\x00e\x00a\x00d\x00i\x00n\x00g\x00 \x00o\x00u\x00t\x00 \x00t\x00o\x00 \x00t\x00h\x00e\x00 \x00s\x00i\x00t\x00e\x00 \x00n\x00o\x00w\x00.\x00', 'Ici Sacrés Muscles, je pars sur le terrain.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This is Enormous Muscles, heading out to the site now.
    (0x3B6910, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00E\x00n\x00o\x00r\x00m\x00o\x00u\x00s\x00 \x00M\x00u\x00s\x00c\x00l\x00e\x00s\x00,\x00 \x00h\x00e\x00a\x00d\x00i\x00n\x00g\x00 \x00o\x00u\x00t\x00 \x00t\x00o\x00 \x00t\x00h\x00e\x00 \x00s\x00i\x00t\x00e\x00 \x00n\x00o\x00w\x00.\x00', 'Ici Muscles Énormes, je pars sur le terrain.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Muscle is taking off, please mind the gap.
    (0x3B69B8, b'M\x00u\x00s\x00c\x00l\x00e\x00 \x00i\x00s\x00 \x00t\x00a\x00k\x00i\x00n\x00g\x00 \x00o\x00f\x00f\x00,\x00 \x00p\x00l\x00e\x00a\x00s\x00e\x00 \x00m\x00i\x00n\x00d\x00 \x00t\x00h\x00e\x00 \x00g\x00a\x00p\x00.\x00', 'Le Muscle part, éloignez-vous du bord.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fuu, fuuu... Muscles, muscles.
    (0x3B6A4C, b'F\x00u\x00u\x00,\x00 \x00f\x00u\x00u\x00u\x00.\x00.\x00.\x00 \x00M\x00u\x00s\x00c\x00l\x00e\x00s\x00,\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00.\x00', 'Fiou… Les muscles, les muscles.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hu... hu... my muscles are screaming! They're screaming out!
    (0x3B6AB0, b"H\x00u\x00.\x00.\x00.\x00 \x00h\x00u\x00.\x00.\x00.\x00 \x00m\x00y\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00s\x00c\x00r\x00e\x00a\x00m\x00i\x00n\x00g\x00!\x00 \x00T\x00h\x00e\x00y\x00'\x00r\x00e\x00 \x00s\x00c\x00r\x00e\x00a\x00m\x00i\x00n\x00g\x00 \x00o\x00u\x00t\x00!\x00", 'Hé… Hé… Mes muscles hurlent ! Ils hurlent !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ohh, this is one huge scream!
    (0x3B6B60, b'O\x00h\x00h\x00,\x00 \x00t\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00o\x00n\x00e\x00 \x00h\x00u\x00g\x00e\x00 \x00s\x00c\x00r\x00e\x00a\x00m\x00!\x00', 'Oh, quel hurlement !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Hu, hu...
    (0x3B6BBC, b'H\x00u\x00,\x00 \x00h\x00u\x00.\x00.\x00.\x00', 'Hé, hé…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Oh my god, this screaming is too much for me to take!
    (0x3B6BE8, b'O\x00h\x00 \x00m\x00y\x00 \x00g\x00o\x00d\x00,\x00 \x00t\x00h\x00i\x00s\x00 \x00s\x00c\x00r\x00e\x00a\x00m\x00i\x00n\x00g\x00 \x00i\x00s\x00 \x00t\x00o\x00o\x00 \x00m\x00u\x00c\x00h\x00 \x00f\x00o\x00r\x00 \x00m\x00e\x00 \x00t\x00o\x00 \x00t\x00a\x00k\x00e\x00!\x00', 'Mon Dieu, ces cris sont insupportables !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Uoooo, my muscles are running wild! They're rioting!
    (0x3B6C90, b"U\x00o\x00o\x00o\x00o\x00,\x00 \x00m\x00y\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00r\x00u\x00n\x00n\x00i\x00n\x00g\x00 \x00w\x00i\x00l\x00d\x00!\x00 \x00T\x00h\x00e\x00y\x00'\x00r\x00e\x00 \x00r\x00i\x00o\x00t\x00i\x00n\x00g\x00!\x00", 'Ouaaah, mes muscles se déchaînent! Ils se révoltent!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # This is... A muscle REVOLUUUTIOOOON!!
    (0x3B6D30, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00.\x00.\x00.\x00 \x00A\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00 \x00R\x00E\x00V\x00O\x00L\x00U\x00U\x00U\x00T\x00I\x00O\x00O\x00O\x00O\x00N\x00!\x00!\x00', 'C’est… LA RÉVOLUTION MUSCULAAIRE !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Sultry muscles are passing by. Please make way.
    (0x3B6DB0, b'S\x00u\x00l\x00t\x00r\x00y\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00.\x00 \x00P\x00l\x00e\x00a\x00s\x00e\x00 \x00m\x00a\x00k\x00e\x00 \x00w\x00a\x00y\x00.\x00', 'Des muscles sexy passent. Pardon.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Please make way, sultry muscles are passing by.
    (0x3B6E50, b'P\x00l\x00e\x00a\x00s\x00e\x00 \x00m\x00a\x00k\x00e\x00 \x00w\x00a\x00y\x00,\x00 \x00s\x00u\x00l\x00t\x00r\x00y\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00.\x00', 'Place, je vous prie. Des muscles sexy passent.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Thank you for your cooperation!
    (0x3B6EE0, b'T\x00h\x00a\x00n\x00k\x00 \x00y\x00o\x00u\x00 \x00f\x00o\x00r\x00 \x00y\x00o\x00u\x00r\x00 \x00c\x00o\x00o\x00p\x00e\x00r\x00a\x00t\x00i\x00o\x00n\x00!\x00', 'Merci de votre coopération !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Wait up, you muscles over there. You're too sultry, you need to stop.
    (0x3B6F48, b"W\x00a\x00i\x00t\x00 \x00u\x00p\x00,\x00 \x00y\x00o\x00u\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00o\x00v\x00e\x00r\x00 \x00t\x00h\x00e\x00r\x00e\x00.\x00 \x00Y\x00o\x00u\x00'\x00r\x00e\x00 \x00t\x00o\x00o\x00 \x00s\x00u\x00l\x00t\x00r\x00y\x00,\x00 \x00y\x00o\x00u\x00 \x00n\x00e\x00e\x00d\x00 \x00t\x00o\x00 \x00s\x00t\x00o\x00p\x00.\x00", 'Hé, les muscles, attendez. Vous êtes trop sexy, faut vous arrêter.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Nothing is eternal...
    (0x3B7024, b'N\x00o\x00t\x00h\x00i\x00n\x00g\x00 \x00i\x00s\x00 \x00e\x00t\x00e\x00r\x00n\x00a\x00l\x00.\x00.\x00.\x00', 'Rien n’est éternel…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # You're still inexperienced.
    (0x3B7070, b"Y\x00o\x00u\x00'\x00r\x00e\x00 \x00s\x00t\x00i\x00l\x00l\x00 \x00i\x00n\x00e\x00x\x00p\x00e\x00r\x00i\x00e\x00n\x00c\x00e\x00d\x00.\x00", 'Tu manques d’expérience.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # The most important thing is team play.
    (0x3B70C8, b'T\x00h\x00e\x00 \x00m\x00o\x00s\x00t\x00 \x00i\x00m\x00p\x00o\x00r\x00t\x00a\x00n\x00t\x00 \x00t\x00h\x00i\x00n\x00g\x00 \x00i\x00s\x00 \x00t\x00e\x00a\x00m\x00 \x00p\x00l\x00a\x00y\x00.\x00', 'L’essentiel, c’est le jeu d’équipe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # We must deepen our bonds!
    (0x3B7138, b'W\x00e\x00 \x00m\x00u\x00s\x00t\x00 \x00d\x00e\x00e\x00p\x00e\x00n\x00 \x00o\x00u\x00r\x00 \x00b\x00o\x00n\x00d\x00s\x00!\x00', 'Renforçons nos liens !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Great. Keep at it. We must deepen our bonds.
    (0x3B7190, b'G\x00r\x00e\x00a\x00t\x00.\x00 \x00K\x00e\x00e\x00p\x00 \x00a\x00t\x00 \x00i\x00t\x00.\x00 \x00W\x00e\x00 \x00m\x00u\x00s\x00t\x00 \x00d\x00e\x00e\x00p\x00e\x00n\x00 \x00o\x00u\x00r\x00 \x00b\x00o\x00n\x00d\x00s\x00.\x00', 'Très bien. Continuez. Resserrons nos liens.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Don't be afraid to ruin your clothes, there is value in that also.
    (0x3B7220, b"D\x00o\x00n\x00'\x00t\x00 \x00b\x00e\x00 \x00a\x00f\x00r\x00a\x00i\x00d\x00 \x00t\x00o\x00 \x00r\x00u\x00i\x00n\x00 \x00y\x00o\x00u\x00r\x00 \x00c\x00l\x00o\x00t\x00h\x00e\x00s\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00i\x00s\x00 \x00v\x00a\x00l\x00u\x00e\x00 \x00i\x00n\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00l\x00s\x00o\x00.\x00", 'N’aie pas peur de salir tes vêtements, ça a du bon aussi.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Don't be afraid to wear yourself out, there is value in that also.
    (0x3B72E0, b"D\x00o\x00n\x00'\x00t\x00 \x00b\x00e\x00 \x00a\x00f\x00r\x00a\x00i\x00d\x00 \x00t\x00o\x00 \x00w\x00e\x00a\x00r\x00 \x00y\x00o\x00u\x00r\x00s\x00e\x00l\x00f\x00 \x00o\x00u\x00t\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00i\x00s\x00 \x00v\x00a\x00l\x00u\x00e\x00 \x00i\x00n\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00l\x00s\x00o\x00.\x00", 'N’aie pas peur de te fatiguer, ça a du bon aussi.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Alright, we have an awesome team.
    (0x3B73A0, b'A\x00l\x00r\x00i\x00g\x00h\x00t\x00,\x00 \x00w\x00e\x00 \x00h\x00a\x00v\x00e\x00 \x00a\x00n\x00 \x00a\x00w\x00e\x00s\x00o\x00m\x00e\x00 \x00t\x00e\x00a\x00m\x00.\x00', 'On a vraiment une belle équipe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # We are the Little Busters!
    (0x3B740C, b'W\x00e\x00 \x00a\x00r\x00e\x00 \x00t\x00h\x00e\x00 \x00L\x00i\x00t\x00t\x00l\x00e\x00 \x00B\x00u\x00s\x00t\x00e\x00r\x00s\x00!\x00', 'Nous, les Little Busters !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # They can do it, I just know they can do it.
    (0x3B7468, b'T\x00h\x00e\x00y\x00 \x00c\x00a\x00n\x00 \x00d\x00o\x00 \x00i\x00t\x00,\x00 \x00I\x00 \x00j\x00u\x00s\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00t\x00h\x00e\x00y\x00 \x00c\x00a\x00n\x00 \x00d\x00o\x00 \x00i\x00t\x00.\x00', 'Ils en sont capables, j’en suis certain.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Don't forget team play!
    (0x3B74E4, b"D\x00o\x00n\x00'\x00t\x00 \x00f\x00o\x00r\x00g\x00e\x00t\x00 \x00t\x00e\x00a\x00m\x00 \x00p\x00l\x00a\x00y\x00!\x00", 'Jouez en équipe !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Do you want to rewind?
    (0x3B7D18, b'Do you want to rewind?', 'Remonter le temps ?', 'utf-8', 'Saya - reprise', 'Steam 2932384'),
    # $A1REPLAY\nGAME END
    (0x3B8308, b'$A1REPLAY\nGAME END', '$A1REJOUER\nQUITTER', 'utf-8', 'Saya - reprise', 'Steam 2932384'),
]
