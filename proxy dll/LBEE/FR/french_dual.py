# Little Busters! English Edition, Steam 2932384. FR for both language settings.
EXACT_OFFSETS = True
PATCHES = [
    # Would you like to start the game from the selected message?
    (0x393D80, b'Would you like to start the game from the selected message?', 'Reprendre la partie à partir du message sélectionné ?', 'utf-8', 'Menu système - Historique', 'Steam 2932384'),
    # 選択したメッセージからゲームを開始しますか？
    (0x393DC0, b'\xe9\x81\xb8\xe6\x8a\x9e\xe3\x81\x97\xe3\x81\x9f\xe3\x83\xa1\xe3\x83\x83\xe3\x82\xbb\xe3\x83\xbc\xe3\x82\xb8\xe3\x81\x8b\xe3\x82\x89\xe3\x82\xb2\xe3\x83\xbc\xe3\x83\xa0\xe3\x82\x92\xe9\x96\x8b\xe5\xa7\x8b\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Reprendre la partie à partir du message sélectionné ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Clear information (system data) was saved.
    (0x39405C, b'Clear information (system data) was saved.', 'Données de fin de partie enregistrées.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # クリア情報（システムデータ）をセーブしました。
    (0x394088, b'\xe3\x82\xaf\xe3\x83\xaa\xe3\x82\xa2\xe6\x83\x85\xe5\xa0\xb1\xef\xbc\x88\xe3\x82\xb7\xe3\x82\xb9\xe3\x83\x86\xe3\x83\xa0\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf\xef\xbc\x89\xe3\x82\x92\xe3\x82\xbb\xe3\x83\xbc\xe3\x83\x96\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x97\xe3\x81\x9f\xe3\x80\x82', 'Données de fin de partie enregistrées.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # はい
    (0x3941CC, b'\xe3\x81\xaf\xe3\x81\x84', 'Oui', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # いいえ
    (0x3941D4, b'\xe3\x81\x84\xe3\x81\x84\xe3\x81\x88', 'Non', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Yes
    (0x3941E0, b'Yes', 'Oui', 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # No
    (0x3941E4, b'No', 'Non', 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # Return to the title screen?
    (0x3943E4, b'Return to the title screen?', "Retour à l'écran titre ?", 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # タイトル画面へ戻りますか？
    (0x394400, b'\xe3\x82\xbf\xe3\x82\xa4\xe3\x83\x88\xe3\x83\xab\xe7\x94\xbb\xe9\x9d\xa2\xe3\x81\xb8\xe6\x88\xbb\xe3\x82\x8a\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', "Retour à l'écran titre ?", 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # System data is being saved.
    (0x394428, b'System data is being saved.', 'Sauvegarde du système…', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # システムデータをセーブ中です。
    (0x394444, b'\xe3\x82\xb7\xe3\x82\xb9\xe3\x83\x86\xe3\x83\xa0\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf\xe3\x82\x92\xe3\x82\xbb\xe3\x83\xbc\xe3\x83\x96\xe4\xb8\xad\xe3\x81\xa7\xe3\x81\x99\xe3\x80\x82', 'Sauvegarde du système…', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 閉じる
    (0x394570, b'\xe9\x96\x89\xe3\x81\x98\xe3\x82\x8b', 'Fermer', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Close
    (0x39457C, b'Close', 'Fermer', 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # 初期設定に戻す
    (0x394584, b'\xe5\x88\x9d\xe6\x9c\x9f\xe8\xa8\xad\xe5\xae\x9a\xe3\x81\xab\xe6\x88\xbb\xe3\x81\x99', 'Par défaut', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Initialize
    (0x39459C, b'Initialize', 'Remise à 0', 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # Delete
    (0x394820, b'Delete', 'Effacer', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    #  削除
    (0x394828, b' \xe5\x89\x8a\xe9\x99\xa4 ', 'Effacer', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Latest
    (0x394834, b'Latest', 'Réc.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # 最新へ
    (0x39483C, b'\xe6\x9c\x80\xe6\x96\xb0\xe3\x81\xb8', 'Réc.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Do you wish to load this?
    (0x394848, b'Do you wish to load this?', 'Charger cette partie ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # ロードしますか？
    (0x394864, b'\xe3\x83\xad\xe3\x83\xbc\xe3\x83\x89\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Charger cette partie ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # The saved data is corrupted and can not be loaded.
    (0x394880, b'The saved data is corrupted and can not be loaded.', 'Sauvegarde corrompue. Chargement impossible.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # セーブデータが破損しているため、ロードできません。
    (0x3948B8, b'\xe3\x82\xbb\xe3\x83\xbc\xe3\x83\x96\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf\xe3\x81\x8c\xe7\xa0\xb4\xe6\x90\x8d\xe3\x81\x97\xe3\x81\xa6\xe3\x81\x84\xe3\x82\x8b\xe3\x81\x9f\xe3\x82\x81\xe3\x80\x81\xe3\x83\xad\xe3\x83\xbc\xe3\x83\x89\xe3\x81\xa7\xe3\x81\x8d\xe3\x81\xbe\xe3\x81\x9b\xe3\x82\x93\xe3\x80\x82', 'Sauvegarde corrompue. Chargement impossible.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # A reading error occurred.\nThe file may be corrupted.
    (0x394904, b'A reading error occurred.\nThe file may be corrupted.', 'Erreur de lecture.\nLe fichier est peut-être corrompu.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # 読み込みエラーが発生しました。\nファイルが壊れている可能性があります。
    (0x394940, b'\xe8\xaa\xad\xe3\x81\xbf\xe8\xbe\xbc\xe3\x81\xbf\xe3\x82\xa8\xe3\x83\xa9\xe3\x83\xbc\xe3\x81\x8c\xe7\x99\xba\xe7\x94\x9f\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x97\xe3\x81\x9f\xe3\x80\x82\n\xe3\x83\x95\xe3\x82\xa1\xe3\x82\xa4\xe3\x83\xab\xe3\x81\x8c\xe5\xa3\x8a\xe3\x82\x8c\xe3\x81\xa6\xe3\x81\x84\xe3\x82\x8b\xe5\x8f\xaf\xe8\x83\xbd\xe6\x80\xa7\xe3\x81\x8c\xe3\x81\x82\xe3\x82\x8a\xe3\x81\xbe\xe3\x81\x99\xe3\x80\x82', 'Erreur de lecture.\nLe fichier est peut-être corrompu.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Do you wish to save?
    (0x3949A8, b'Do you wish to save?', 'Sauvegarder ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # セーブしますか？
    (0x3949C0, b'\xe3\x82\xbb\xe3\x83\xbc\xe3\x83\x96\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Sauvegarder ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Are you sure you wish to overwrite?
    (0x3949DC, b'Are you sure you wish to overwrite?', 'Écraser cette sauvegarde ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # 上書きしますか？
    (0x394A00, b'\xe4\xb8\x8a\xe6\x9b\xb8\xe3\x81\x8d\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Écraser cette sauvegarde ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Are you sure you wish to delete this?
    (0x394A1C, b'Are you sure you wish to delete this?', 'Supprimer cette sauvegarde ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # 削除しますか？
    (0x394A44, b'\xe5\x89\x8a\xe9\x99\xa4\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Effacer cette partie ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # It can not be deleted.
    (0x394A5C, b'It can not be deleted.', 'Suppression impossible.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # 削除できません。
    (0x394A74, b'\xe5\x89\x8a\xe9\x99\xa4\xe3\x81\xa7\xe3\x81\x8d\xe3\x81\xbe\xe3\x81\x9b\xe3\x82\x93\xe3\x80\x82', 'Suppression impossible.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Save is complete.
    (0x394A90, b'Save is complete.', 'Partie enregistrée', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # セーブが完了しました。
    (0x394AA4, b'\xe3\x82\xbb\xe3\x83\xbc\xe3\x83\x96\xe3\x81\x8c\xe5\xae\x8c\xe4\xba\x86\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x97\xe3\x81\x9f\xe3\x80\x82', 'Partie enregistrée', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Switching fonts ...
    (0x394BE4, b'Switching fonts ...', 'Police en cours…', 'utf-8', 'Menu système - Affichage', 'Steam 2932384'),
    # フォント切り替え中...
    (0x394BF8, b'\xe3\x83\x95\xe3\x82\xa9\xe3\x83\xb3\xe3\x83\x88\xe5\x88\x87\xe3\x82\x8a\xe6\x9b\xbf\xe3\x81\x88\xe4\xb8\xad...', 'Police en cours…', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Do you wish to jump to the beginning of this chapter?
    (0x394C18, b'Do you wish to jump to the beginning of this chapter?', 'Revenir au début de ce chapitre ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # このチャプターの先頭にジャンプしますか？
    (0x394C50, b'\xe3\x81\x93\xe3\x81\xae\xe3\x83\x81\xe3\x83\xa3\xe3\x83\x97\xe3\x82\xbf\xe3\x83\xbc\xe3\x81\xae\xe5\x85\x88\xe9\xa0\xad\xe3\x81\xab\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Revenir au début de ce chapitre ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Do you wish to jump to the previous chapter?
    (0x394C90, b'Do you wish to jump to the previous chapter?', 'Revenir au chapitre précédent ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # 1つ前のチャプターにジャンプしますか？
    (0x394CC0, b'1\xe3\x81\xa4\xe5\x89\x8d\xe3\x81\xae\xe3\x83\x81\xe3\x83\xa3\xe3\x83\x97\xe3\x82\xbf\xe3\x83\xbc\xe3\x81\xab\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Revenir au chapitre précédent ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Do you wish to jump to the previous choice?
    (0x394CF8, b'Do you wish to jump to the previous choice?', 'Revenir au choix précédent ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # 1つ前の選択肢にジャンプしますか？
    (0x394D24, b'1\xe3\x81\xa4\xe5\x89\x8d\xe3\x81\xae\xe9\x81\xb8\xe6\x8a\x9e\xe8\x82\xa2\xe3\x81\xab\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Revenir au choix précédent ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Do you wish to jump to the next choice or chapter?
    (0x394D58, b'Do you wish to jump to the next choice or chapter?', 'Aller au prochain choix ou chapitre ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # 次の選択肢またはチャプターまでジャンプしますか？
    (0x394D90, b'\xe6\xac\xa1\xe3\x81\xae\xe9\x81\xb8\xe6\x8a\x9e\xe8\x82\xa2\xe3\x81\xbe\xe3\x81\x9f\xe3\x81\xaf\xe3\x83\x81\xe3\x83\xa3\xe3\x83\x97\xe3\x82\xbf\xe3\x83\xbc\xe3\x81\xbe\xe3\x81\xa7\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Aller au prochain choix ou chapitre ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Do you wish to jump to the next chapter?
    (0x394DDC, b'Do you wish to jump to the next chapter?', 'Aller au chapitre suivant ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # 次のチャプターへジャンプしますか？
    (0x394E08, b'\xe6\xac\xa1\xe3\x81\xae\xe3\x83\x81\xe3\x83\xa3\xe3\x83\x97\xe3\x82\xbf\xe3\x83\xbc\xe3\x81\xb8\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Aller au chapitre suivant ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Do you wish to jump to the next choice?
    (0x394E3C, b'Do you wish to jump to the next choice?', 'Aller au choix suivant ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # 次の選択肢へジャンプしますか？
    (0x394E64, b'\xe6\xac\xa1\xe3\x81\xae\xe9\x81\xb8\xe6\x8a\x9e\xe8\x82\xa2\xe3\x81\xb8\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Aller au choix suivant ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Quick save can not be used.
    (0x39501C, b'Quick save can not be used.', 'Sauv. rapide indisponible', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # クイックセーブは使用できません。
    (0x395038, b'\xe3\x82\xaf\xe3\x82\xa4\xe3\x83\x83\xe3\x82\xaf\xe3\x82\xbb\xe3\x83\xbc\xe3\x83\x96\xe3\x81\xaf\xe4\xbd\xbf\xe7\x94\xa8\xe3\x81\xa7\xe3\x81\x8d\xe3\x81\xbe\xe3\x81\x9b\xe3\x82\x93\xe3\x80\x82', 'Sauv. rapide indisponible', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Quick save is in progress.
    (0x3951D0, b'Quick save is in progress.', 'Sauvegarde rapide en cours.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # $A1クイックセーブ中です。
    (0x3951EC, b'$A1\xe3\x82\xaf\xe3\x82\xa4\xe3\x83\x83\xe3\x82\xaf\xe3\x82\xbb\xe3\x83\xbc\xe3\x83\x96\xe4\xb8\xad\xe3\x81\xa7\xe3\x81\x99\xe3\x80\x82', '$A1Sauvegarde rapide…', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Voice Collection Data
    (0x395358, b'Voice Collection Data', 'Archives vocales', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # ボイスコレクションデータ
    (0x395370, b'\xe3\x83\x9c\xe3\x82\xa4\xe3\x82\xb9\xe3\x82\xb3\xe3\x83\xac\xe3\x82\xaf\xe3\x82\xb7\xe3\x83\xa7\xe3\x83\xb3\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf', 'Archives vocales', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # System Data
    (0x395398, b'System Data', 'Système', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # システムデータ
    (0x3953A4, b'\xe3\x82\xb7\xe3\x82\xb9\xe3\x83\x86\xe3\x83\xa0\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf', 'Système', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Because there is unread text,$djump stopped at that position.
    (0x39570C, b'Because there is unread text,$djump stopped at that position.', 'Texte non lu.$dSaut arrêté à cet endroit.', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # $A1未読のテキストがあるため、$dその位置でジャンプを停止しました。
    (0x395750, b'$A1\xe6\x9c\xaa\xe8\xaa\xad\xe3\x81\xae\xe3\x83\x86\xe3\x82\xad\xe3\x82\xb9\xe3\x83\x88\xe3\x81\x8c\xe3\x81\x82\xe3\x82\x8b\xe3\x81\x9f\xe3\x82\x81\xe3\x80\x81$d\xe3\x81\x9d\xe3\x81\xae\xe4\xbd\x8d\xe7\xbd\xae\xe3\x81\xa7\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97\xe3\x82\x92\xe5\x81\x9c\xe6\xad\xa2\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x97\xe3\x81\x9f\xe3\x80\x82', '$A1Texte non lu.$dSaut arrêté.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Jumping to the next choices ...
    (0x3957FC, b'Jumping to the next choices ...', 'Saut au prochain choix…', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # 次の選択肢へジャンプ...
    (0x39581C, b'\xe6\xac\xa1\xe3\x81\xae\xe9\x81\xb8\xe6\x8a\x9e\xe8\x82\xa2\xe3\x81\xb8\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97...', 'Saut au prochain choix…', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Do you wish to jump to the next option or chapter?
    (0x39595C, b'Do you wish to jump to the next option or chapter?', 'Aller au prochain choix ou chapitre ?', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Would you like to return this page to the default settings?
    (0x395A98, b'Would you like to return this page to the default settings?', 'Rétablir les réglages par défaut de cette page ?', 'utf-8', 'Menu système - Paramètres', 'Steam 2932384'),
    # このページを初期設定に戻しますか？
    (0x395AD4, b'\xe3\x81\x93\xe3\x81\xae\xe3\x83\x9a\xe3\x83\xbc\xe3\x82\xb8\xe3\x82\x92\xe5\x88\x9d\xe6\x9c\x9f\xe8\xa8\xad\xe5\xae\x9a\xe3\x81\xab\xe6\x88\xbb\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Rétablir les réglages par défaut de cette page ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # $K1テキスト$K0プレビュー。
    (0x395B10, b'$K1\xe3\x83\x86\xe3\x82\xad\xe3\x82\xb9\xe3\x83\x88$K0\xe3\x83\x97\xe3\x83\xac\xe3\x83\x93\xe3\x83\xa5\xe3\x83\xbc\xe3\x80\x82', '$K1Aperçu$K0 du texte.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # $K1Text$K0 preview.
    (0x395B38, b'$K1Text$K0 preview.', '$K1Aperçu$K0 du texte.', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 文字表示速度などの$K1設定$K0が反映されます。
    (0x395B50, b'\xe6\x96\x87\xe5\xad\x97\xe8\xa1\xa8\xe7\xa4\xba\xe9\x80\x9f\xe5\xba\xa6\xe3\x81\xaa\xe3\x81\xa9\xe3\x81\xae$K1\xe8\xa8\xad\xe5\xae\x9a$K0\xe3\x81\x8c\xe5\x8f\x8d\xe6\x98\xa0\xe3\x81\x95\xe3\x82\x8c\xe3\x81\xbe\xe3\x81\x99\xe3\x80\x82', '$K1Réglages$K0 appliqués à cet aperçu.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # $K1Settings$K0 such as character feed speed are reflected.
    (0x395B90, b'$K1Settings$K0 such as character feed speed are reflected.', '$K1Réglages$K0 appliqués à cet aperçu.', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Defaults
    (0x395BCC, b'Defaults', 'Par défaut', 'utf-8', 'Menu système - Paramètres', 'Steam 2932384'),
    # Sample Voice
    (0x395BD8, b'Sample Voice', 'Test de voix', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # サンプルボイス再生
    (0x395BE8, b'\xe3\x82\xb5\xe3\x83\xb3\xe3\x83\x97\xe3\x83\xab\xe3\x83\x9c\xe3\x82\xa4\xe3\x82\xb9\xe5\x86\x8d\xe7\x94\x9f', 'Test de voix', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Are you sure you wish to quit the game?
    (0x398E1C, b'Are you sure you wish to quit the game?', 'Voulez-vous quitter le jeu ?', 'utf-8', 'Menu système - Confirmation', 'Steam 2932384'),
    # ゲームを終了しますか？
    (0x398E44, b'\xe3\x82\xb2\xe3\x83\xbc\xe3\x83\xa0\xe3\x82\x92\xe7\xb5\x82\xe4\xba\x86\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Voulez-vous quitter le jeu ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # $A1Delete all saved data\n$A1Exit
    (0x399430, b'$A1Delete all saved data\n$A1Exit', '$A1Vider les sauvegardes\n$A1Sortie', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # $A1全セーブデータの削除\n$A1終了
    (0x399454, b'$A1\xe5\x85\xa8\xe3\x82\xbb\xe3\x83\xbc\xe3\x83\x96\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf\xe3\x81\xae\xe5\x89\x8a\xe9\x99\xa4\n$A1\xe7\xb5\x82\xe4\xba\x86', '$A1Vider les sauvegardes\n$A1Sortie', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Do you delete all saved data including system data from the cloud and return the game to the initial state? (Deleting it can not be undone)
    (0x399480, b'Do you delete all saved data including system data from the cloud and return the game to the initial state? (Deleting it can not be undone)', 'Supprimer toutes les sauvegardes et données système du cloud, puis réinitialiser le jeu ? Cette action est irréversible.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # システムデータを含む全セーブデータをクラウド上から削除し、\nゲームを初期状態に戻しますか？（削除すると元に戻せません）
    (0x399510, b'\xe3\x82\xb7\xe3\x82\xb9\xe3\x83\x86\xe3\x83\xa0\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf\xe3\x82\x92\xe5\x90\xab\xe3\x82\x80\xe5\x85\xa8\xe3\x82\xbb\xe3\x83\xbc\xe3\x83\x96\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf\xe3\x82\x92\xe3\x82\xaf\xe3\x83\xa9\xe3\x82\xa6\xe3\x83\x89\xe4\xb8\x8a\xe3\x81\x8b\xe3\x82\x89\xe5\x89\x8a\xe9\x99\xa4\xe3\x81\x97\xe3\x80\x81\n\xe3\x82\xb2\xe3\x83\xbc\xe3\x83\xa0\xe3\x82\x92\xe5\x88\x9d\xe6\x9c\x9f\xe7\x8a\xb6\xe6\x85\x8b\xe3\x81\xab\xe6\x88\xbb\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f\xef\xbc\x88\xe5\x89\x8a\xe9\x99\xa4\xe3\x81\x99\xe3\x82\x8b\xe3\x81\xa8\xe5\x85\x83\xe3\x81\xab\xe6\x88\xbb\xe3\x81\x9b\xe3\x81\xbe\xe3\x81\x9b\xe3\x82\x93\xef\xbc\x89', 'Supprimer toutes les sauvegardes et données système du cloud, puis réinitialiser le jeu ? Cette action est irréversible.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Deleting save data ...
    (0x3995C0, b'Deleting save data ...', 'Effacement en cours…', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # セーブデータの削除中…
    (0x3995D8, b'\xe3\x82\xbb\xe3\x83\xbc\xe3\x83\x96\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf\xe3\x81\xae\xe5\x89\x8a\xe9\x99\xa4\xe4\xb8\xad\xe2\x80\xa6', 'Effacement en cours…', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Deletion is completed.
    (0x3995FC, b'Deletion is completed.', 'Suppression terminée.', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # 削除が完了しました。
    (0x399614, b'\xe5\x89\x8a\xe9\x99\xa4\xe3\x81\x8c\xe5\xae\x8c\xe4\xba\x86\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x97\xe3\x81\x9f\xe3\x80\x82', 'Suppression terminée.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Delete system data?
    (0x399634, b'Delete system data?', 'Effacer système ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # システムデータを削除しますか？
    (0x399648, b'\xe3\x82\xb7\xe3\x82\xb9\xe3\x83\x86\xe3\x83\xa0\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf\xe3\x82\x92\xe5\x89\x8a\xe9\x99\xa4\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Effacer système ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Deleting system data ...
    (0x399678, b'Deleting system data ...', 'Effacement du système…', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # システムデータの削除中…
    (0x399694, b'\xe3\x82\xb7\xe3\x82\xb9\xe3\x83\x86\xe3\x83\xa0\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf\xe3\x81\xae\xe5\x89\x8a\xe9\x99\xa4\xe4\xb8\xad\xe2\x80\xa6', 'Effacement du système…', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Reset all Achievements. Is it OK?
    (0x3996BC, b'Reset all Achievements. Is it OK?', 'Réinitialiser tous les succès ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # 全ての実績をリセットします。よろしいですか？
    (0x3996E0, b'\xe5\x85\xa8\xe3\x81\xa6\xe3\x81\xae\xe5\xae\x9f\xe7\xb8\xbe\xe3\x82\x92\xe3\x83\xaa\xe3\x82\xbb\xe3\x83\x83\xe3\x83\x88\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x80\x82\xe3\x82\x88\xe3\x82\x8d\xe3\x81\x97\xe3\x81\x84\xe3\x81\xa7\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Réinitialiser tous les succès ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # $A1The system data is corrupted and can not be loaded. \n$A1Do you want to try again?
    (0x399728, b'$A1The system data is corrupted and can not be loaded. \n$A1Do you want to try again?', '$A1Données système corrompues. Chargement impossible.\n$A1Réessayer ?', 'utf-8', 'Menu système - Sauvegarde', 'Steam 2932384'),
    # $A1システムデータが壊れているため、\n$A1ロードできません。再試行しますか？
    (0x399780, b'$A1\xe3\x82\xb7\xe3\x82\xb9\xe3\x83\x86\xe3\x83\xa0\xe3\x83\x87\xe3\x83\xbc\xe3\x82\xbf\xe3\x81\x8c\xe5\xa3\x8a\xe3\x82\x8c\xe3\x81\xa6\xe3\x81\x84\xe3\x82\x8b\xe3\x81\x9f\xe3\x82\x81\xe3\x80\x81\n$A1\xe3\x83\xad\xe3\x83\xbc\xe3\x83\x89\xe3\x81\xa7\xe3\x81\x8d\xe3\x81\xbe\xe3\x81\x9b\xe3\x82\x93\xe3\x80\x82\xe5\x86\x8d\xe8\xa9\xa6\xe8\xa1\x8c\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', '$A1Données système corrompues. Chargement impossible.\n$A1Réessayer ?', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Play Voice
    (0x39A32C, b'Play Voice', 'Jouer voix', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # ボイス再生
    (0x39A338, b'\xe3\x83\x9c\xe3\x82\xa4\xe3\x82\xb9\xe5\x86\x8d\xe7\x94\x9f', 'Jouer voix', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Game Start
    (0x39A348, b'Game Start', 'Commencer', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # ゲーム開始
    (0x39A354, b'\xe3\x82\xb2\xe3\x83\xbc\xe3\x83\xa0\xe9\x96\x8b\xe5\xa7\x8b', 'Commencer', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 日本語
    (0x39A8E4, b'\xe6\x97\xa5\xe6\x9c\xac\xe8\xaa\x9e', 'FR (JP)', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # English
    (0x39A8F0, b'English', 'FR (EN)', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # Select BGM
    (0x39B730, b'Select BGM', 'Musique', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # BGM変更
    (0x39B73C, b'BGM\xe5\xa4\x89\xe6\x9b\xb4', 'Musique', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 戻る
    (0x39B748, b'\xe6\x88\xbb\xe3\x82\x8b ', 'Retour', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # すべて
    (0x39B860, b'\xe3\x81\x99\xe3\x81\xb9\xe3\x81\xa6', 'Tout', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 既読のみ
    (0x39B86C, b'\xe6\x97\xa2\xe8\xaa\xad\xe3\x81\xae\xe3\x81\xbf', 'Texte lu', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 早送り
    (0x39B87C, b'\xe6\x97\xa9\xe9\x80\x81\xe3\x82\x8a', 'Saut', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 下
    (0x39B888, b'\xe4\xb8\x8b', 'Bas', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 中央
    (0x39B88C, b'\xe4\xb8\xad\xe5\xa4\xae', 'Centre', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 選択肢の位置
    (0x39B894, b'\xe9\x81\xb8\xe6\x8a\x9e\xe8\x82\xa2\xe3\x81\xae\xe4\xbd\x8d\xe7\xbd\xae', 'Position des choix', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 停止しない
    (0x39B8A8, b'\xe5\x81\x9c\xe6\xad\xa2\xe3\x81\x97\xe3\x81\xaa\xe3\x81\x84', 'Continuer', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ページ送りで停止
    (0x39B8B8, b'\xe3\x83\x9a\xe3\x83\xbc\xe3\x82\xb8\xe9\x80\x81\xe3\x82\x8a\xe3\x81\xa7\xe5\x81\x9c\xe6\xad\xa2', 'Arrêt à la page', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # オフ
    (0x39B8D4, b'\xe3\x82\xaa\xe3\x83\x95', 'Non', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # オン
    (0x39B8DC, b'\xe3\x82\xaa\xe3\x83\xb3', 'Oui', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 日付表示
    (0x39B8E4, b'\xe6\x97\xa5\xe4\xbb\x98\xe8\xa1\xa8\xe7\xa4\xba', 'Date', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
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
    # 【ボイス再生】「停止しない」にすると、音声再生中にページを送っても音声が流れ続けます。$S024$C[606060]（次ページに音声がある場合停止）
    (0x39B988, b'\xe3\x80\x90\xe3\x83\x9c\xe3\x82\xa4\xe3\x82\xb9\xe5\x86\x8d\xe7\x94\x9f\xe3\x80\x91\xe3\x80\x8c\xe5\x81\x9c\xe6\xad\xa2\xe3\x81\x97\xe3\x81\xaa\xe3\x81\x84\xe3\x80\x8d\xe3\x81\xab\xe3\x81\x99\xe3\x82\x8b\xe3\x81\xa8\xe3\x80\x81\xe9\x9f\xb3\xe5\xa3\xb0\xe5\x86\x8d\xe7\x94\x9f\xe4\xb8\xad\xe3\x81\xab\xe3\x83\x9a\xe3\x83\xbc\xe3\x82\xb8\xe3\x82\x92\xe9\x80\x81\xe3\x81\xa3\xe3\x81\xa6\xe3\x82\x82\xe9\x9f\xb3\xe5\xa3\xb0\xe3\x81\x8c\xe6\xb5\x81\xe3\x82\x8c\xe7\xb6\x9a\xe3\x81\x91\xe3\x81\xbe\xe3\x81\x99\xe3\x80\x82$S024$C[606060]\xef\xbc\x88\xe6\xac\xa1\xe3\x83\x9a\xe3\x83\xbc\xe3\x82\xb8\xe3\x81\xab\xe9\x9f\xb3\xe5\xa3\xb0\xe3\x81\x8c\xe3\x81\x82\xe3\x82\x8b\xe5\xa0\xb4\xe5\x90\x88\xe5\x81\x9c\xe6\xad\xa2\xef\xbc\x89', "【Voix】Avec ❝Continuer❞, la voix continue à la page suivante.$S024$C[606060]（Elle s'arrête si une autre voix démarre.）", 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 【Voice】If you select ❝Continue❞, voice will continue to flow even if you send a page during voice playback.$S024$C[606060]（It stops if there is voice on the next page）
    (0x39BA50, b'\xe3\x80\x90Voice\xe3\x80\x91If you select \xe2\x9d\x9dContinue\xe2\x9d\x9e, voice will continue to flow even if you send a page during voice playback.$S024$C[606060]\xef\xbc\x88It stops if there is voice on the next page\xef\xbc\x89', "【Voix】Avec ❝Continuer❞, la voix continue à la page suivante.$S024$C[606060]（Elle s'arrête si une autre voix démarre.）", 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 言語
    (0x39BB04, b'\xe8\xa8\x80\xe8\xaa\x9e', 'Langue', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # モダン
    (0x39BB0C, b'\xe3\x83\xa2\xe3\x83\x80\xe3\x83\xb3', 'Moderne', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    #  明朝
    (0x39BB18, b' \xe6\x98\x8e\xe6\x9c\x9d ', 'Mincho', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 丸ゴシック
    (0x39BB24, b'\xe4\xb8\xb8\xe3\x82\xb4\xe3\x82\xb7\xe3\x83\x83\xe3\x82\xaf', 'Gothique 2', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ゴシック
    (0x39BB34, b'\xe3\x82\xb4\xe3\x82\xb7\xe3\x83\x83\xe3\x82\xaf', 'Gothique 1', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # フォント
    (0x39BB44, b'\xe3\x83\x95\xe3\x82\xa9\xe3\x83\xb3\xe3\x83\x88', 'Police', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ウィンドウ透明度
    (0x39BB54, b'\xe3\x82\xa6\xe3\x82\xa3\xe3\x83\xb3\xe3\x83\x89\xe3\x82\xa6\xe9\x80\x8f\xe6\x98\x8e\xe5\xba\xa6', 'Opacité de la fenêtre', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 選択肢のみ
    (0x39BB70, b'\xe9\x81\xb8\xe6\x8a\x9e\xe8\x82\xa2\xe3\x81\xae\xe3\x81\xbf', 'Choix seuls', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 　オフ　
    (0x39BB80, b'\xe3\x80\x80\xe3\x82\xaa\xe3\x83\x95\xe3\x80\x80', 'Non', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 　オン　
    (0x39BB90, b'\xe3\x80\x80\xe3\x82\xaa\xe3\x83\xb3\xe3\x80\x80', 'Oui', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 既読の色表示
    (0x39BBA0, b'\xe6\x97\xa2\xe8\xaa\xad\xe3\x81\xae\xe8\x89\xb2\xe8\xa1\xa8\xe7\xa4\xba', 'Couleur du lu', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # キーワード
    (0x39BBB4, b'\xe3\x82\xad\xe3\x83\xbc\xe3\x83\xaf\xe3\x83\xbc\xe3\x83\x89', 'Mot clé', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # バスターペディア
    (0x39BBC4, b'\xe3\x83\x90\xe3\x82\xb9\xe3\x82\xbf\xe3\x83\xbc\xe3\x83\x9a\xe3\x83\x87\xe3\x82\xa3\xe3\x82\xa2', 'Busterpedia', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 黄
    (0x39BBE0, b'\xe9\xbb\x84', 'Jne', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 赤
    (0x39BBE4, b'\xe8\xb5\xa4', 'Rg.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 紫
    (0x39BBE8, b'\xe7\xb4\xab', 'Vio', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 青
    (0x39BBEC, b'\xe9\x9d\x92', 'Bl.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 緑
    (0x39BBF0, b'\xe7\xb7\x91', 'Vt.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 既読/キーワード色
    (0x39BBF4, b'\xe6\x97\xa2\xe8\xaa\xad/\xe3\x82\xad\xe3\x83\xbc\xe3\x83\xaf\xe3\x83\xbc\xe3\x83\x89\xe8\x89\xb2', 'Couleur lu / mot clé', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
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
    (0x39BCB0, b'Keyword', 'Mot-cle', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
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
    # 【文字数待機時間】オートモードの時、全メッセージが表示されてから、次のメッセージに進むまでの待ち時間を、メッセージの文字数に合わせて設定できます。
    (0x39BCF0, b'\xe3\x80\x90\xe6\x96\x87\xe5\xad\x97\xe6\x95\xb0\xe5\xbe\x85\xe6\xa9\x9f\xe6\x99\x82\xe9\x96\x93\xe3\x80\x91\xe3\x82\xaa\xe3\x83\xbc\xe3\x83\x88\xe3\x83\xa2\xe3\x83\xbc\xe3\x83\x89\xe3\x81\xae\xe6\x99\x82\xe3\x80\x81\xe5\x85\xa8\xe3\x83\xa1\xe3\x83\x83\xe3\x82\xbb\xe3\x83\xbc\xe3\x82\xb8\xe3\x81\x8c\xe8\xa1\xa8\xe7\xa4\xba\xe3\x81\x95\xe3\x82\x8c\xe3\x81\xa6\xe3\x81\x8b\xe3\x82\x89\xe3\x80\x81\xe6\xac\xa1\xe3\x81\xae\xe3\x83\xa1\xe3\x83\x83\xe3\x82\xbb\xe3\x83\xbc\xe3\x82\xb8\xe3\x81\xab\xe9\x80\xb2\xe3\x82\x80\xe3\x81\xbe\xe3\x81\xa7\xe3\x81\xae\xe5\xbe\x85\xe3\x81\xa1\xe6\x99\x82\xe9\x96\x93\xe3\x82\x92\xe3\x80\x81\xe3\x83\xa1\xe3\x83\x83\xe3\x82\xbb\xe3\x83\xbc\xe3\x82\xb8\xe3\x81\xae\xe6\x96\x87\xe5\xad\x97\xe6\x95\xb0\xe3\x81\xab\xe5\x90\x88\xe3\x82\x8f\xe3\x81\x9b\xe3\x81\xa6\xe8\xa8\xad\xe5\xae\x9a\xe3\x81\xa7\xe3\x81\x8d\xe3\x81\xbe\xe3\x81\x99\xe3\x80\x82', '【Délai par caractère】En mode auto, le délai avant le message suivant dépend du nombre de caractères.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 【固定待機時間】「文字数待機時間」に追加する固定的な待ち時間を設定できます。
    (0x39BDD0, b'\xe3\x80\x90\xe5\x9b\xba\xe5\xae\x9a\xe5\xbe\x85\xe6\xa9\x9f\xe6\x99\x82\xe9\x96\x93\xe3\x80\x91\xe3\x80\x8c\xe6\x96\x87\xe5\xad\x97\xe6\x95\xb0\xe5\xbe\x85\xe6\xa9\x9f\xe6\x99\x82\xe9\x96\x93\xe3\x80\x8d\xe3\x81\xab\xe8\xbf\xbd\xe5\x8a\xa0\xe3\x81\x99\xe3\x82\x8b\xe5\x9b\xba\xe5\xae\x9a\xe7\x9a\x84\xe3\x81\xaa\xe5\xbe\x85\xe3\x81\xa1\xe6\x99\x82\xe9\x96\x93\xe3\x82\x92\xe8\xa8\xad\xe5\xae\x9a\xe3\x81\xa7\xe3\x81\x8d\xe3\x81\xbe\xe3\x81\x99\xe3\x80\x82', "【Délai de base】Ce délai s'ajoute au ❝Délai par caractère❞.", 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 【Wait Time Per Character】In auto mode, this sets the wait time until the next message is displayed based on the number of characters in text.
    (0x39BE48, b'\xe3\x80\x90Wait Time Per Character\xe3\x80\x91In auto mode, this sets the wait time until the next message is displayed based on the number of characters in text.', '【Délai par caractère】En mode auto, le délai avant le message suivant dépend du nombre de caractères.', 'utf-8', 'Menu système - Texte', 'Steam 2932384'),
    # 【Base Wait Time】You can set a Base Wait Time to add to ❝Wait Time Per Character❞.
    (0x39BEE0, b"\x100B\x00a\x00s\x00e\x00 \x00W\x00a\x00i\x00t\x00 \x00T\x00i\x00m\x00e\x00\x110Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00s\x00e\x00t\x00 \x00a\x00 \x00B\x00a\x00s\x00e\x00 \x00W\x00a\x00i\x00t\x00 \x00T\x00i\x00m\x00e\x00 \x00t\x00o\x00 \x00a\x00d\x00d\x00 \x00t\x00o\x00 \x00]'W\x00a\x00i\x00t\x00 \x00T\x00i\x00m\x00e\x00 \x00P\x00e\x00r\x00 \x00C\x00h\x00a\x00r\x00a\x00c\x00t\x00e\x00r\x00^'.\x00", "【Délai de base】Ce délai s'ajoute au ❝Délai par caractère❞.", 'utf-16-le', 'Menu système - Texte', 'Steam 2932384'),
    # 速い
    (0x39BF84, b'\xe9\x80\x9f\xe3\x81\x84', 'Vite', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 遅い
    (0x39BF8C, b'\xe9\x81\x85\xe3\x81\x84', 'Lent', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 文字表示速度
    (0x39BF94, b'\xe6\x96\x87\xe5\xad\x97\xe8\xa1\xa8\xe7\xa4\xba\xe9\x80\x9f\xe5\xba\xa6', 'Débit', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 0.2秒/文字
    (0x39BFA8, b'0.2\xe7\xa7\x92/\xe6\x96\x87\xe5\xad\x97', '0,2 s/car.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 0秒/文字
    (0x39BFB8, b'0\xe7\xa7\x92/\xe6\x96\x87\xe5\xad\x97', '0 s/car.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 文字数待機時間
    (0x39BFC4, b'\xe6\x96\x87\xe5\xad\x97\xe6\x95\xb0\xe5\xbe\x85\xe6\xa9\x9f\xe6\x99\x82\xe9\x96\x93', 'Délai par lettre', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 3秒
    (0x39BFDC, b'3\xe7\xa7\x92', '3 s', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 2秒
    (0x39BFE4, b'2\xe7\xa7\x92', '2 s', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 1秒
    (0x39BFEC, b'1\xe7\xa7\x92', '1 s', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 0秒
    (0x39BFF4, b'0\xe7\xa7\x92', '0 s', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 固定待機時間
    (0x39BFFC, b'\xe5\x9b\xba\xe5\xae\x9a\xe5\xbe\x85\xe6\xa9\x9f\xe6\x99\x82\xe9\x96\x93', 'Délai de base', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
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
    # マスター音量
    (0x39C09C, b'\xe3\x83\x9e\xe3\x82\xb9\xe3\x82\xbf\xe3\x83\xbc\xe9\x9f\xb3\xe9\x87\x8f', 'Volume global', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ボイス
    (0x39C0B0, b'\xe3\x83\x9c\xe3\x82\xa4\xe3\x82\xb9', 'Voix', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 効果音
    (0x39C0BC, b'\xe5\x8a\xb9\xe6\x9e\x9c\xe9\x9f\xb3', 'Effets', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # システム音
    (0x39C0C8, b'\xe3\x82\xb7\xe3\x82\xb9\xe3\x83\x86\xe3\x83\xa0\xe9\x9f\xb3', 'Sons UI', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Master Volume
    (0x39C0D8, b'Master Volume', 'Volume global', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # System SE
    (0x39C0E8, b'System SE', 'Sons UI', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # 小毬
    (0x39C0F4, b'\xe5\xb0\x8f\xe6\xaf\xac', 'Komari', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 鈴
    (0x39C0FC, b'\xe9\x88\xb4', 'Rin', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 葉留佳
    (0x39C100, b'\xe8\x91\x89\xe7\x95\x99\xe4\xbd\xb3', 'Haruka', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # クド
    (0x39C10C, b'\xe3\x82\xaf\xe3\x83\x89', 'Kud', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 来ヶ谷
    (0x39C114, b'\xe6\x9d\xa5\xe3\x83\xb6\xe8\xb0\xb7', 'Kurugaya', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 美魚
    (0x39C120, b'\xe7\xbe\x8e\xe9\xad\x9a', 'Mio', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 佳奈多
    (0x39C128, b'\xe4\xbd\xb3\xe5\xa5\x88\xe5\xa4\x9a', 'Kanata', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 佐々美
    (0x39C134, b'\xe4\xbd\x90\xe3\x80\x85\xe7\xbe\x8e', 'Sasami', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 沙耶
    (0x39C140, b'\xe6\xb2\x99\xe8\x80\xb6', 'Saya', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 恭介
    (0x39C148, b'\xe6\x81\xad\xe4\xbb\x8b', 'Kyosuke', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 真人
    (0x39C150, b'\xe7\x9c\x9f\xe4\xba\xba', 'Masato', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 謙吾
    (0x39C158, b'\xe8\xac\x99\xe5\x90\xbe', 'Kengo', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 理樹
    (0x39C160, b'\xe7\x90\x86\xe6\xa8\xb9', 'Riki', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # その他(男性)
    (0x39C168, b'\xe3\x81\x9d\xe3\x81\xae\xe4\xbb\x96(\xe7\x94\xb7\xe6\x80\xa7)', 'Autres H', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # その他(女性)
    (0x39C17C, b'\xe3\x81\x9d\xe3\x81\xae\xe4\xbb\x96(\xe5\xa5\xb3\xe6\x80\xa7)', 'Autres F', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Misc(Male)
    (0x39C1F4, b'Misc(Male)', 'Autres H', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # Misc(Female)
    (0x39C200, b'Misc(Female)', 'Autres F', 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # 開始／解除
    (0x39C220, b'\xe9\x96\x8b\xe5\xa7\x8b\xef\xbc\x8f\xe8\xa7\xa3\xe9\x99\xa4', 'Marche/Arrêt', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 押している間
    (0x39C230, b'\xe6\x8a\xbc\xe3\x81\x97\xe3\x81\xa6\xe3\x81\x84\xe3\x82\x8b\xe9\x96\x93', 'Touche tenue', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Cキー(早送り)　
    (0x39C244, b'C\xe3\x82\xad\xe3\x83\xbc(\xe6\x97\xa9\xe9\x80\x81\xe3\x82\x8a)\xe3\x80\x80', 'C (Saut)', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Zキー(巻き戻し)
    (0x39C25C, b'Z\xe3\x82\xad\xe3\x83\xbc(\xe5\xb7\xbb\xe3\x81\x8d\xe6\x88\xbb\xe3\x81\x97)', 'Z (Retour)', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 　なし　
    (0x39C274, b'\xe3\x80\x80\xe3\x81\xaa\xe3\x81\x97\xe3\x80\x80', 'Aucun', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 　１つ送り　
    (0x39C284, b'\xe3\x80\x80\xef\xbc\x91\xe3\x81\xa4\xe9\x80\x81\xe3\x82\x8a\xe3\x80\x80', 'Avancer (1)', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 方向キー右
    (0x39C298, b'\xe6\x96\xb9\xe5\x90\x91\xe3\x82\xad\xe3\x83\xbc\xe5\x8f\xb3', 'Flèche →', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 　１つ戻し　
    (0x39C2A8, b'\xe3\x80\x80\xef\xbc\x91\xe3\x81\xa4\xe6\x88\xbb\xe3\x81\x97\xe3\x80\x80', 'Reculer (1)', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 方向キー左
    (0x39C2BC, b'\xe6\x96\xb9\xe5\x90\x91\xe3\x82\xad\xe3\x83\xbc\xe5\xb7\xa6', 'Flèche ←', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 　バックログ　
    (0x39C2CC, b'\xe3\x80\x80\xe3\x83\x90\xe3\x83\x83\xe3\x82\xaf\xe3\x83\xad\xe3\x82\xb0\xe3\x80\x80', 'Histor.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 方向キー上
    (0x39C2E4, b'\xe6\x96\xb9\xe5\x90\x91\xe3\x82\xad\xe3\x83\xbc\xe4\xb8\x8a', 'Flèche ↑', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ウィンドウ非表示
    (0x39C2F4, b'\xe3\x82\xa6\xe3\x82\xa3\xe3\x83\xb3\xe3\x83\x89\xe3\x82\xa6\xe9\x9d\x9e\xe8\xa1\xa8\xe7\xa4\xba', 'Masquer', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # バックログ
    (0x39C310, b'\xe3\x83\x90\xe3\x83\x83\xe3\x82\xaf\xe3\x83\xad\xe3\x82\xb0', 'Histor.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Page Upキー
    (0x39C320, b'Page Up\xe3\x82\xad\xe3\x83\xbc', 'Pg haut', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 　クイックセーブ　
    (0x39C330, b'\xe3\x80\x80\xe3\x82\xaf\xe3\x82\xa4\xe3\x83\x83\xe3\x82\xaf\xe3\x82\xbb\xe3\x83\xbc\xe3\x83\x96\xe3\x80\x80', 'Sauv. flash', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Sキー
    (0x39C34C, b'S\xe3\x82\xad\xe3\x83\xbc', 'T. S', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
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
    # 　　なし　　
    (0x39C3FC, b'\xe3\x80\x80\xe3\x80\x80\xe3\x81\xaa\xe3\x81\x97\xe3\x80\x80\xe3\x80\x80', 'Aucun', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    #  バックログ
    (0x39C410, b' \xe3\x83\x90\xe3\x83\x83\xe3\x82\xaf\xe3\x83\xad\xe3\x82\xb0 ', 'Historique', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ホイール上方向
    (0x39C424, b'\xe3\x83\x9b\xe3\x82\xa4\xe3\x83\xbc\xe3\x83\xab\xe4\xb8\x8a\xe6\x96\xb9\xe5\x90\x91', 'Molette ↑', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ホイール下方向
    (0x39C43C, b'\xe3\x83\x9b\xe3\x82\xa4\xe3\x83\xbc\xe3\x83\xab\xe4\xb8\x8b\xe6\x96\xb9\xe5\x90\x91', 'Molette ↓', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ダイアログと選択肢
    (0x39C454, b'\xe3\x83\x80\xe3\x82\xa4\xe3\x82\xa2\xe3\x83\xad\xe3\x82\xb0\xe3\x81\xa8\xe9\x81\xb8\xe6\x8a\x9e\xe8\x82\xa2', 'Dialogue et choix', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 全てのカーソル
    (0x39C470, b'\xe5\x85\xa8\xe3\x81\xa6\xe3\x81\xae\xe3\x82\xab\xe3\x83\xbc\xe3\x82\xbd\xe3\x83\xab', 'Ts boutons', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 　　　自動移動
    (0x39C488, b'\xe3\x80\x80\xe3\x80\x80\xe3\x80\x80\xe8\x87\xaa\xe5\x8b\x95\xe7\xa7\xbb\xe5\x8b\x95', 'automatique', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ポインターの　　
    (0x39C4A0, b'\xe3\x83\x9d\xe3\x82\xa4\xe3\x83\xb3\xe3\x82\xbf\xe3\x83\xbc\xe3\x81\xae\xe3\x80\x80\xe3\x80\x80', 'Déplacement', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # なし
    (0x39C4BC, b'\xe3\x81\xaa\xe3\x81\x97', 'Non', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # あり
    (0x39C4C4, b'\xe3\x81\x82\xe3\x82\x8a', 'Oui', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ジェスチャー
    (0x39C4CC, b'\xe3\x82\xb8\xe3\x82\xa7\xe3\x82\xb9\xe3\x83\x81\xe3\x83\xa3\xe3\x83\xbc', 'Gestes', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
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
    # 【ジェスチャー】「あり」にするとフリック等のタッチ操作と同じジェスチャーをマウスでも使用することができます。
    (0x39C540, b'\xe3\x80\x90\xe3\x82\xb8\xe3\x82\xa7\xe3\x82\xb9\xe3\x83\x81\xe3\x83\xa3\xe3\x83\xbc\xe3\x80\x91\xe3\x80\x8c\xe3\x81\x82\xe3\x82\x8a\xe3\x80\x8d\xe3\x81\xab\xe3\x81\x99\xe3\x82\x8b\xe3\x81\xa8\xe3\x83\x95\xe3\x83\xaa\xe3\x83\x83\xe3\x82\xaf\xe7\xad\x89\xe3\x81\xae\xe3\x82\xbf\xe3\x83\x83\xe3\x83\x81\xe6\x93\x8d\xe4\xbd\x9c\xe3\x81\xa8\xe5\x90\x8c\xe3\x81\x98\xe3\x82\xb8\xe3\x82\xa7\xe3\x82\xb9\xe3\x83\x81\xe3\x83\xa3\xe3\x83\xbc\xe3\x82\x92\xe3\x83\x9e\xe3\x82\xa6\xe3\x82\xb9\xe3\x81\xa7\xe3\x82\x82\xe4\xbd\xbf\xe7\x94\xa8\xe3\x81\x99\xe3\x82\x8b\xe3\x81\x93\xe3\x81\xa8\xe3\x81\x8c\xe3\x81\xa7\xe3\x81\x8d\xe3\x81\xbe\xe3\x81\x99\xe3\x80\x82', '【Gestes】Avec ❝Oui❞, la souris reproduit les gestes tactiles, comme le balayage.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 【Gesture】If you set it to ❝On❞, you can use the same gesture as the touch operation such as flick with the mouse.
    (0x39C5E8, b'\xe3\x80\x90Gesture\xe3\x80\x91If you set it to \xe2\x9d\x9dOn\xe2\x9d\x9e, you can use the same gesture as the touch operation such as flick with the mouse.', '【Gestes】Avec ❝Oui❞, la souris reproduit les gestes tactiles, comme le balayage.', 'utf-8', 'Menu système - Souris', 'Steam 2932384'),
    # 巻き戻し
    (0x39C66C, b'\xe5\xb7\xbb\xe3\x81\x8d\xe6\x88\xbb\xe3\x81\x97', 'Retour', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ジャンプ（送り）
    (0x39C67C, b'\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97\xef\xbc\x88\xe9\x80\x81\xe3\x82\x8a\xef\xbc\x89', 'Saut avant', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ジャンプ（戻し）
    (0x39C698, b'\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97\xef\xbc\x88\xe6\x88\xbb\xe3\x81\x97\xef\xbc\x89', 'Saut retour', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 言語切り替え
    (0x39C6B4, b'\xe8\xa8\x80\xe8\xaa\x9e\xe5\x88\x87\xe3\x82\x8a\xe6\x9b\xbf\xe3\x81\x88', 'Choisir langue', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 2本指タップ
    (0x39C6C8, b'2\xe6\x9c\xac\xe6\x8c\x87\xe3\x82\xbf\xe3\x83\x83\xe3\x83\x97', 'Appui 2 doigts', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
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
    # メッセージウィンドウ内でドラッグすると早送り。\nフリックすると自動早送り（タップで解除）。
    (0x39C720, b'\xe3\x83\xa1\xe3\x83\x83\xe3\x82\xbb\xe3\x83\xbc\xe3\x82\xb8\xe3\x82\xa6\xe3\x82\xa3\xe3\x83\xb3\xe3\x83\x89\xe3\x82\xa6\xe5\x86\x85\xe3\x81\xa7\xe3\x83\x89\xe3\x83\xa9\xe3\x83\x83\xe3\x82\xb0\xe3\x81\x99\xe3\x82\x8b\xe3\x81\xa8\xe6\x97\xa9\xe9\x80\x81\xe3\x82\x8a\xe3\x80\x82\n\xe3\x83\x95\xe3\x83\xaa\xe3\x83\x83\xe3\x82\xaf\xe3\x81\x99\xe3\x82\x8b\xe3\x81\xa8\xe8\x87\xaa\xe5\x8b\x95\xe6\x97\xa9\xe9\x80\x81\xe3\x82\x8a\xef\xbc\x88\xe3\x82\xbf\xe3\x83\x83\xe3\x83\x97\xe3\x81\xa7\xe8\xa7\xa3\xe9\x99\xa4\xef\xbc\x89\xe3\x80\x82', 'Glisse dans le texte pour sauter.\nBalaye pour défiler, touche pour arrêter.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # メッセージウィンドウ内でドラッグすると巻き戻し。\nフリックすると自動巻き戻し（タップで解除）。
    (0x39C7A8, b'\xe3\x83\xa1\xe3\x83\x83\xe3\x82\xbb\xe3\x83\xbc\xe3\x82\xb8\xe3\x82\xa6\xe3\x82\xa3\xe3\x83\xb3\xe3\x83\x89\xe3\x82\xa6\xe5\x86\x85\xe3\x81\xa7\xe3\x83\x89\xe3\x83\xa9\xe3\x83\x83\xe3\x82\xb0\xe3\x81\x99\xe3\x82\x8b\xe3\x81\xa8\xe5\xb7\xbb\xe3\x81\x8d\xe6\x88\xbb\xe3\x81\x97\xe3\x80\x82\n\xe3\x83\x95\xe3\x83\xaa\xe3\x83\x83\xe3\x82\xaf\xe3\x81\x99\xe3\x82\x8b\xe3\x81\xa8\xe8\x87\xaa\xe5\x8b\x95\xe5\xb7\xbb\xe3\x81\x8d\xe6\x88\xbb\xe3\x81\x97\xef\xbc\x88\xe3\x82\xbf\xe3\x83\x83\xe3\x83\x97\xe3\x81\xa7\xe8\xa7\xa3\xe9\x99\xa4\xef\xbc\x89\xe3\x80\x82', 'Glisse dans le texte pour reculer.\nBalaye pour défiler, puis touche pour arrêter.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # メッセージウィンドウ外でフリックすると「選択肢」もしくは「既読部分の最後」までジャンプ。
    (0x39C838, b'\xe3\x83\xa1\xe3\x83\x83\xe3\x82\xbb\xe3\x83\xbc\xe3\x82\xb8\xe3\x82\xa6\xe3\x82\xa3\xe3\x83\xb3\xe3\x83\x89\xe3\x82\xa6\xe5\xa4\x96\xe3\x81\xa7\xe3\x83\x95\xe3\x83\xaa\xe3\x83\x83\xe3\x82\xaf\xe3\x81\x99\xe3\x82\x8b\xe3\x81\xa8\xe3\x80\x8c\xe9\x81\xb8\xe6\x8a\x9e\xe8\x82\xa2\xe3\x80\x8d\xe3\x82\x82\xe3\x81\x97\xe3\x81\x8f\xe3\x81\xaf\xe3\x80\x8c\xe6\x97\xa2\xe8\xaa\xad\xe9\x83\xa8\xe5\x88\x86\xe3\x81\xae\xe6\x9c\x80\xe5\xbe\x8c\xe3\x80\x8d\xe3\x81\xbe\xe3\x81\xa7\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97\xe3\x80\x82', 'Balaye hors du texte pour atteindre le prochain choix ou la fin du texte lu.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # メッセージウィンドウ外でフリックすると「選択肢」までジャンプ。
    (0x39C8C0, b'\xe3\x83\xa1\xe3\x83\x83\xe3\x82\xbb\xe3\x83\xbc\xe3\x82\xb8\xe3\x82\xa6\xe3\x82\xa3\xe3\x83\xb3\xe3\x83\x89\xe3\x82\xa6\xe5\xa4\x96\xe3\x81\xa7\xe3\x83\x95\xe3\x83\xaa\xe3\x83\x83\xe3\x82\xaf\xe3\x81\x99\xe3\x82\x8b\xe3\x81\xa8\xe3\x80\x8c\xe9\x81\xb8\xe6\x8a\x9e\xe8\x82\xa2\xe3\x80\x8d\xe3\x81\xbe\xe3\x81\xa7\xe3\x82\xb8\xe3\x83\xa3\xe3\x83\xb3\xe3\x83\x97\xe3\x80\x82', 'Balaye hors du texte pour revenir au choix précédent.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Drag in the message window to skip.\nAuto skip by swiping (unlock by tapping).
    (0x39C920, b'Drag in the message window to skip.\nAuto skip by swiping (unlock by tapping).', 'Glisse dans le texte pour sauter.\nBalaye pour défiler, touche pour arrêter.', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Drag in the message window to rewind.\nFlick and auto swiping (unlock by tapping).
    (0x39C970, b'Drag in the message window to rewind.\nFlick and auto swiping (unlock by tapping).', 'Glisse dans le texte pour reculer.\nBalaye pour défiler, puis touche pour arrêter.', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Swipe outside the message window jumps to next choice, or the end of previously read text.
    (0x39C9C8, b'Swipe outside the message window jumps to next choice, or the end of previously read text.', 'Balaye hors du texte pour atteindre le prochain choix ou la fin du texte lu.', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # Swipe outside the message window to jump to previous choice.
    (0x39CA24, b'Swipe outside the message window to jump to previous choice.', 'Balaye hors du texte pour revenir au choix précédent.', 'utf-8', 'Menu système - Gestes', 'Steam 2932384'),
    # フルスクリーン
    (0x39CA64, b'\xe3\x83\x95\xe3\x83\xab\xe3\x82\xb9\xe3\x82\xaf\xe3\x83\xaa\xe3\x83\xbc\xe3\x83\xb3', 'Plein écran', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ウィンドウ
    (0x39CA7C, b'\xe3\x82\xa6\xe3\x82\xa3\xe3\x83\xb3\xe3\x83\x89\xe3\x82\xa6', 'Fenêtre', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 画面モード
    (0x39CA8C, b'\xe7\x94\xbb\xe9\x9d\xa2\xe3\x83\xa2\xe3\x83\xbc\xe3\x83\x89', 'Mode écran', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 自動
    (0x39CADC, b'\xe8\x87\xaa\xe5\x8b\x95', 'Auto', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ウィンドウサイズ
    (0x39CAE4, b'\xe3\x82\xa6\xe3\x82\xa3\xe3\x83\xb3\xe3\x83\x89\xe3\x82\xa6\xe3\x82\xb5\xe3\x82\xa4\xe3\x82\xba', 'Dim. écran', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 低解像度
    (0x39CB00, b'\xe4\xbd\x8e\xe8\xa7\xa3\xe5\x83\x8f\xe5\xba\xa6', 'Basse résol.', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 標準
    (0x39CB10, b'\xe6\xa8\x99\xe6\xba\x96', 'Norme', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # ムービー画質
    (0x39CB18, b'\xe3\x83\xa0\xe3\x83\xbc\xe3\x83\x93\xe3\x83\xbc\xe7\x94\xbb\xe8\xb3\xaa', 'Qualité vidéo', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 高
    (0x39CB2C, b'\xe9\xab\x98', 'Hte', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 通常以上
    (0x39CB30, b'\xe9\x80\x9a\xe5\xb8\xb8\xe4\xbb\xa5\xe4\xb8\x8a', 'Supérieure', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # 通常
    (0x39CB40, b'\xe9\x80\x9a\xe5\xb8\xb8', 'Normale', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # プロセス優先度
    (0x39CB48, b'\xe3\x83\x97\xe3\x83\xad\xe3\x82\xbb\xe3\x82\xb9\xe5\x84\xaa\xe5\x85\x88\xe5\xba\xa6', 'Priorité du jeu', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # サウンドAPI
    (0x39CB74, b'\xe3\x82\xb5\xe3\x82\xa6\xe3\x83\xb3\xe3\x83\x89API', 'API audio', 'utf-8', 'Config et menus JP', 'Steam 2932384'),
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
    # サウンドAPI設定の変更は次回起動時に有効になります。
    (0x39CC30, b'\xe3\x82\xb5\xe3\x82\xa6\xe3\x83\xb3\xe3\x83\x89API\xe8\xa8\xad\xe5\xae\x9a\xe3\x81\xae\xe5\xa4\x89\xe6\x9b\xb4\xe3\x81\xaf\xe6\xac\xa1\xe5\x9b\x9e\xe8\xb5\xb7\xe5\x8b\x95\xe6\x99\x82\xe3\x81\xab\xe6\x9c\x89\xe5\x8a\xb9\xe3\x81\xab\xe3\x81\xaa\xe3\x82\x8a\xe3\x81\xbe\xe3\x81\x99\xe3\x80\x82', "Relance le jeu pour appliquer le changement d'API audio.", 'utf-8', 'Config et menus JP', 'Steam 2932384'),
    # Changes to the sound API settings will not take effect until the game is restarted.
    (0x39CC80, b'Changes to the sound API settings will not take effect until the game is restarted.', "Relance le jeu pour appliquer le changement d'API audio.", 'utf-8', 'Menu système - Audio', 'Steam 2932384'),
    # There are no keywords.
    (0x39CF10, b'There are no keywords.', 'Aucun mot-clé.', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # Next
    (0x39CF50, b'Next', 'Suivant', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # 鈴VS佐々美＆ソフト部三人組とのバトルをオンにしますか？\n（オフにしても物語を進める上で支障はありません）
    (0x39F5B8, b'4\x92V\x00S\x00PO\x050\x8e\x7f\x06\xff\xbd0\xd50\xc80\xe8\x90\tN\xbaND}h0n0\xd00\xc80\xeb0\x920\xaa0\xf30k0W0~0Y0K0\x1f\xff\n\x00\x08\xff\xaa0\xd50k0W0f0\x820ir\x9e\x8a\x9202\x90\x810\x8b0\nNg0/e\x9c\x96o0B0\x8a0~0[0\x930\t\xff', "Activer les combats de Rin ?\nSans effet sur l'histoire.", 'utf-16-le', 'Options et classement', 'Steam 2932384'),
    # Do you want to turn on the Battle Sequence?\n(Turning it off will not hinder the story progression.)
    (0x39F628, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00t\x00u\x00r\x00n\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00B\x00a\x00t\x00t\x00l\x00e\x00 \x00S\x00e\x00q\x00u\x00e\x00n\x00c\x00e\x00?\x00\n\x00(\x00T\x00u\x00r\x00n\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00o\x00f\x00f\x00 \x00w\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00h\x00i\x00n\x00d\x00e\x00r\x00 \x00t\x00h\x00e\x00 \x00s\x00t\x00o\x00r\x00y\x00 \x00p\x00r\x00o\x00g\x00r\x00e\x00s\x00s\x00i\x00o\x00n\x00.\x00)\x00', "Activer les combats ?\n(Les désactiver ne bloque pas l'histoire.)", 'utf-16-le', 'Options des mini-jeux', 'Steam 2932384'),
    # バッティング練習をオンにしますか？\n（オフにしても物語を進める上で支障はありません）
    (0x39F6F0, b'\xd00\xc30\xc60\xa30\xf30\xb00\xf4}\xd2\x7f\x920\xaa0\xf30k0W0~0Y0K0\x1f\xff\n\x00\x08\xff\xaa0\xd50k0W0f0\x820ir\x9e\x8a\x9202\x90\x810\x8b0\nNg0/e\x9c\x96o0B0\x8a0~0[0\x930\t\xff', "Baseball ?\nSans effet sur l'histoire.", 'utf-16-le', 'Options et classement', 'Steam 2932384'),
    # Do you want to turn on the Batting Practice?\n(Turning it off will not hinder the story progression.)
    (0x39F748, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00t\x00u\x00r\x00n\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00B\x00a\x00t\x00t\x00i\x00n\x00g\x00 \x00P\x00r\x00a\x00c\x00t\x00i\x00c\x00e\x00?\x00\n\x00(\x00T\x00u\x00r\x00n\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00o\x00f\x00f\x00 \x00w\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00h\x00i\x00n\x00d\x00e\x00r\x00 \x00t\x00h\x00e\x00 \x00s\x00t\x00o\x00r\x00y\x00 \x00p\x00r\x00o\x00g\x00r\x00e\x00s\x00s\x00i\x00o\x00n\x00.\x00)\x00', "Activer l'entraînement de baseball ?\n(Le désactiver ne bloque pas l'histoire.)", 'utf-16-le', 'Options des mini-jeux', 'Steam 2932384'),
    # バトルランキングをオンにしますか？\n（オフにしても物語を進める上で支障はありません）
    (0x39F818, b'\xd00\xc80\xeb0\xe90\xf30\xad0\xf30\xb00\x920\xaa0\xf30k0W0~0Y0K0\x1f\xff\n\x00\x08\xff\xaa0\xd50k0W0f0\x820ir\x9e\x8a\x9202\x90\x810\x8b0\nNg0/e\x9c\x96o0B0\x8a0~0[0\x930\t\xff', "Classement ?\nSans effet sur l'histoire.", 'utf-16-le', 'Options et classement', 'Steam 2932384'),
    # Do you want to turn on the Battle Rankings?\n(Turning it off will not hinder the story progression.)
    (0x39F870, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00t\x00u\x00r\x00n\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00B\x00a\x00t\x00t\x00l\x00e\x00 \x00R\x00a\x00n\x00k\x00i\x00n\x00g\x00s\x00?\x00\n\x00(\x00T\x00u\x00r\x00n\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00o\x00f\x00f\x00 \x00w\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00h\x00i\x00n\x00d\x00e\x00r\x00 \x00t\x00h\x00e\x00 \x00s\x00t\x00o\x00r\x00y\x00 \x00p\x00r\x00o\x00g\x00r\x00e\x00s\x00s\x00i\x00o\x00n\x00.\x00)\x00', "Activer le classement des combats ?\n(Ce choix ne change pas l'histoire.)", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # 射撃ゲームをオンにしますか？\nオンの場合、ノーマルモードと難易度を下げたイージーモードが選べます。\n（オフやイージーモードにしても物語を進める上で支障はありません）
    (0x39F938, b'\x04\\\x83d\xb20\xfc0\xe00\x920\xaa0\xf30k0W0~0Y0K0\x1f\xff\n\x00\xaa0\xf30n04X\x08T\x010\xce0\xfc0\xde0\xeb0\xe20\xfc0\xc90h0\xe3\x96\x13f\xa6^\x920\x0bNR0_0\xa40\xfc0\xb80\xfc0\xe20\xfc0\xc90L0x\x90y0~0Y0\x020\n\x00\x08\xff\xaa0\xd50\x840\xa40\xfc0\xb80\xfc0\xe20\xfc0\xc90k0W0f0\x820ir\x9e\x8a\x9202\x90\x810\x8b0\nNg0/e\x9c\x96o0B0\x8a0~0[0\x930\t\xff', "Activer le tir ? Mode normal ou facile.\nSans effet sur l'histoire.", 'utf-16-le', 'Options et classement', 'Steam 2932384'),
    # Do you want to turn on the shooting game?\nIf turned on, you can choose normal mode or easy mode.\n(Turning it on or changing to easy will not affect the story.)
    (0x39F9E0, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00t\x00u\x00r\x00n\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00s\x00h\x00o\x00o\x00t\x00i\x00n\x00g\x00 \x00g\x00a\x00m\x00e\x00?\x00\n\x00I\x00f\x00 \x00t\x00u\x00r\x00n\x00e\x00d\x00 \x00o\x00n\x00,\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00c\x00h\x00o\x00o\x00s\x00e\x00 \x00n\x00o\x00r\x00m\x00a\x00l\x00 \x00m\x00o\x00d\x00e\x00 \x00o\x00r\x00 \x00e\x00a\x00s\x00y\x00 \x00m\x00o\x00d\x00e\x00.\x00\n\x00(\x00T\x00u\x00r\x00n\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00o\x00n\x00 \x00o\x00r\x00 \x00c\x00h\x00a\x00n\x00g\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00e\x00a\x00s\x00y\x00 \x00w\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00a\x00f\x00f\x00e\x00c\x00t\x00 \x00t\x00h\x00e\x00 \x00s\x00t\x00o\x00r\x00y\x00.\x00)\x00', "Activer le jeu de tir ?\nTu pourras choisir le mode normal ou facile.\n(Ce choix ne change pas l'histoire.)", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # Do you want to reset Saya's root?\n(If yes, you will get to start over her route.)
    (0x39FB88, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00r\x00e\x00s\x00e\x00t\x00 \x00S\x00a\x00y\x00a\x00'\x00s\x00 \x00r\x00o\x00o\x00t\x00?\x00\n\x00(\x00I\x00f\x00 \x00y\x00e\x00s\x00,\x00 \x00y\x00o\x00u\x00 \x00w\x00i\x00l\x00l\x00 \x00g\x00e\x00t\x00 \x00t\x00o\x00 \x00s\x00t\x00a\x00r\x00t\x00 \x00o\x00v\x00e\x00r\x00 \x00h\x00e\x00r\x00 \x00r\x00o\x00u\x00t\x00e\x00.\x00)\x00", 'Recommencer la route de Saya ?\n(Oui permet de la reprendre du début.)', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # %sは『%s』の称号を得た！
    (0x3A0A2C, b'%\x00s\x00o0\x0e0%\x00s\x00\x0f0n0\xf0y\xf7S\x920\x97__0\x01\xff', '%s gagne «%s» !', 'utf-16-le', 'Options et classement', 'Steam 2932384'),
    # %s received the title ❝%s❞！
    (0x3A0A4C, b"%\x00s\x00 \x00r\x00e\x00c\x00e\x00i\x00v\x00e\x00d\x00 \x00t\x00h\x00e\x00 \x00t\x00i\x00t\x00l\x00e\x00 \x00]'%\x00s\x00^'\x01\xff", '%s reçoit le titre ❝%s❞ !', 'utf-16-le', 'Combat - classement', 'Steam 2932384'),
    # バトルランキング暫定王者
    (0x3A0A84, b'\xd00\xc80\xeb0\xe90\xf30\xad0\xf30\xb00\xabf\x9a[\x8bs\x05\x80', 'Champion', 'utf-16-le', 'Options et classement', 'Steam 2932384'),
    # %sは『%s』を返上して『バトルランキング暫定王者』の称号を得た！
    (0x3A0AA0, b'%\x00s\x00o0\x0e0%\x00s\x00\x0f0\x920\xd4\x8f\nNW0f0\x0e0\xd00\xc80\xeb0\xe90\xf30\xad0\xf30\xb00\xabf\x9a[\x8bs\x05\x80\x0f0n0\xf0y\xf7S\x920\x97__0\x01\xff', '%s rend «%s» et prend la tête !', 'utf-16-le', 'Options et classement', 'Steam 2932384'),
    # %s returned the title ❝%s❞ and became the ❝Provisional Ruler of the Battle Rankings❞
    (0x3A0AE8, b"%\x00s\x00 \x00r\x00e\x00t\x00u\x00r\x00n\x00e\x00d\x00 \x00t\x00h\x00e\x00 \x00t\x00i\x00t\x00l\x00e\x00 \x00]'%\x00s\x00^' \x00a\x00n\x00d\x00 \x00b\x00e\x00c\x00a\x00m\x00e\x00 \x00t\x00h\x00e\x00 \x00]'P\x00r\x00o\x00v\x00i\x00s\x00i\x00o\x00n\x00a\x00l\x00 \x00R\x00u\x00l\x00e\x00r\x00 \x00o\x00f\x00 \x00t\x00h\x00e\x00 \x00B\x00a\x00t\x00t\x00l\x00e\x00 \x00R\x00a\x00n\x00k\x00i\x00n\x00g\x00s\x00^'", '%s rend le titre ❝%s❞ et devient ❝Champion provisoire du classement❞', 'utf-16-le', 'Combat - classement', 'Steam 2932384'),
    # %sは『バトルランキング暫定王者』の称号を得た！
    (0x3A0B94, b'%\x00s\x00o0\x0e0\xd00\xc80\xeb0\xe90\xf30\xad0\xf30\xb00\xabf\x9a[\x8bs\x05\x80\x0f0n0\xf0y\xf7S\x920\x97__0\x01\xff', '%s prend la tête !', 'utf-16-le', 'Options et classement', 'Steam 2932384'),
    # %s received the title❝Provisional Ruler of the Battle Rankings❞！
    (0x3A0BC8, b"%\x00s\x00 \x00r\x00e\x00c\x00e\x00i\x00v\x00e\x00d\x00 \x00t\x00h\x00e\x00 \x00t\x00i\x00t\x00l\x00e\x00]'P\x00r\x00o\x00v\x00i\x00s\x00i\x00o\x00n\x00a\x00l\x00 \x00R\x00u\x00l\x00e\x00r\x00 \x00o\x00f\x00 \x00t\x00h\x00e\x00 \x00B\x00a\x00t\x00t\x00l\x00e\x00 \x00R\x00a\x00n\x00k\x00i\x00n\x00g\x00s\x00^'\x01\xff", '%s reçoit le titre ❝Champion provisoire du classement❞ !', 'utf-16-le', 'Combat - classement', 'Steam 2932384'),
    # 野次馬達から次々と武器が投げ込まれる！
    (0x3A18E0, b'\xce\x91!k\xac\x99T\x90K0\x890!k\x050h0fkhVL0\x95bR0\xbc\x8f~0\x8c0\x8b0\x01\xff', "Pluie d'armes !", 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # The gathered onlookers throw in one weapon after another!
    (0x3A1908, b'T\x00h\x00e\x00 \x00g\x00a\x00t\x00h\x00e\x00r\x00e\x00d\x00 \x00o\x00n\x00l\x00o\x00o\x00k\x00e\x00r\x00s\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00i\x00n\x00 \x00o\x00n\x00e\x00 \x00w\x00e\x00a\x00p\x00o\x00n\x00 \x00a\x00f\x00t\x00e\x00r\x00 \x00a\x00n\x00o\x00t\x00h\x00e\x00r\x00!\x00', 'Les spectateurs lancent des armes à la chaîne !', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # %sの元に『%s』が集まった！
    (0x3A19A4, b'%\x00s\x00n0CQk0\x0e0%\x00s\x00\x0f0L0\xc6\x96~0c0_0\x01\xff', '%s attire %s !', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # %sの元に『%s』が現れた！
    (0x3A19C4, b'%\x00s\x00n0CQk0\x0e0%\x00s\x00\x0f0L0\xfes\x8c0_0\x01\xff', '%s appelle %s !', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # %sの元に『%s』が駆けつけた！
    (0x3A19E4, b'%\x00s\x00n0CQk0\x0e0%\x00s\x00\x0f0L0\xc6\x99Q0d0Q0_0\x01\xff', '%s invoque %s !', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # %sは『%s』を手に取った！
    (0x3A1A08, b'%\x00s\x00o0\x0e0%\x00s\x00\x0f0\x920Kbk0\xd6Sc0_0\x01\xff', '%s prend %s !', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # %sは『%s』を選び取った！
    (0x3A1A28, b'%\x00s\x00o0\x0e0%\x00s\x00\x0f0\x920x\x90s0\xd6Sc0_0\x01\xff', '%s choisit %s !', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # %s gathers %s!
    (0x3A1A48, b'%\x00s\x00 \x00g\x00a\x00t\x00h\x00e\x00r\x00s\x00 \x00%\x00s\x00!\x00', '%s attire %s !', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # %s summons %s to her aid!
    (0x3A1A68, b'%\x00s\x00 \x00s\x00u\x00m\x00m\x00o\x00n\x00s\x00 \x00%\x00s\x00 \x00t\x00o\x00 \x00h\x00e\x00r\x00 \x00a\x00i\x00d\x00!\x00', "%s appelle %s à l'aide !", 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # %s: %s picked up!
    (0x3A1A9C, b'%\x00s\x00:\x00 \x00%\x00s\x00 \x00p\x00i\x00c\x00k\x00e\x00d\x00 \x00u\x00p\x00!\x00', '%s ramasse %s !', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # %s: %s chosen!
    (0x3A1AC0, b'%\x00s\x00:\x00 \x00%\x00s\x00 \x00c\x00h\x00o\x00s\x00e\x00n\x00!\x00', '%s choisit %s !', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Do you Give Up?
    (0x3A1AEC, b'Do you Give Up?', 'Abandonner ?', 'utf-8', 'Menu système - Combat', 'Steam 2932384'),
    # ギブアップしますか？
    (0x3A1AFC, b'\xe3\x82\xae\xe3\x83\x96\xe3\x82\xa2\xe3\x83\x83\xe3\x83\x97\xe3\x81\x97\xe3\x81\xbe\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Abandonner ?', 'utf-8', 'Combat JP', 'Steam 2932384'),
    # 小毬
    (0x3A1EAC, b'\x0f\\\xeck', 'Kom', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 来ヶ谷
    (0x3A1EC4, b'eg\xf607\x8c', 'Kur', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # クド
    (0x3A1EE0, b'\xaf0\xc90', 'Kud', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 葉留佳
    (0x3A1EF0, b'I\x84YusO', 'Har', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 美魚
    (0x3A1F08, b'\x8e\x7fZ\x9b', 'Mio', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 真人
    (0x3A1F24, b'\x1fw\xbaN', 'Mas', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 謙吾
    (0x3A1F3C, b'\x19\x8b>T', 'Ken', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 恭介
    (0x3A1F50, b'm`\xcbN', 'Kyo', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # マスクザ斉藤
    (0x3A1F6C, b'\xde0\xb90\xaf0\xb60\x89e\xe4\x85', 'Saito', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 佐々美
    (0x3A1F9C, b'PO\x050\x8e\x7f', 'Sas', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ソフト部員
    (0x3A1FB4, b'\xbd0\xd50\xc80\xe8\x90\xe1T', 'Club', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Club Member
    (0x3A1FC0, b'C\x00l\x00u\x00b\x00 \x00M\x00e\x00m\x00b\x00e\x00r\x00', 'Équipière', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # 謎の生命体
    (0x3A1FD8, b'\x0e\x8bn0\x1fu}TSO', 'Bête', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Unknown Lifeform
    (0x3A1FE4, b'U\x00n\x00k\x00n\x00o\x00w\x00n\x00 \x00L\x00i\x00f\x00e\x00f\x00o\x00r\x00m\x00', 'Créature inconnue', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 他４
    (0x3A2008, b'\xd6N\x14\xff', '4', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Other 4
    (0x3A2010, b'O\x00t\x00h\x00e\x00r\x00 \x004\x00', 'Quatuor', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ピンポン球
    (0x3A2020, b'\xd40\xf30\xdd0\xf30\x03t', 'Ping', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Ping Pong Ball
    (0x3A202C, b'P\x00i\x00n\x00g\x00 \x00P\x00o\x00n\x00g\x00 \x00B\x00a\x00l\x00l\x00', 'Balle de ping', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 軟球
    (0x3A204C, b'\xdf\x8e\x03t', 'BB', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Baseball
    (0x3A2054, b'B\x00a\x00s\x00e\x00b\x00a\x00l\x00l\x00', 'Baseball', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # バレーボール
    (0x3A2068, b'\xd00\xec0\xfc0\xdc0\xfc0\xeb0', 'Volley', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Volleyball
    (0x3A2078, b'V\x00o\x00l\x00l\x00e\x00y\x00b\x00a\x00l\x00l\x00', 'Volley', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # バスケットボール
    (0x3A2090, b'\xd00\xb90\xb10\xc30\xc80\xdc0\xfc0\xeb0', 'Basket', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Basketball
    (0x3A20A4, b'B\x00a\x00s\x00k\x00e\x00t\x00b\x00a\x00l\x00l\x00', 'Basket', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # かごごとバスケットボール
    (0x3A20BC, b'K0T0T0h0\xd00\xb90\xb10\xc30\xc80\xdc0\xfc0\xeb0', 'Panier plein', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Basket of Basketballs
    (0x3A20D8, b'B\x00a\x00s\x00k\x00e\x00t\x00 \x00o\x00f\x00 \x00B\x00a\x00s\x00k\x00e\x00t\x00b\x00a\x00l\x00l\x00s\x00', 'Panier de ballons', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # スーパーボール
    (0x3A2104, b'\xb90\xfc0\xd10\xfc0\xdc0\xfc0\xeb0', 'Rebond', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Super Ball
    (0x3A2114, b'S\x00u\x00p\x00e\x00r\x00 \x00B\x00a\x00l\x00l\x00', 'Super-balle', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 消しゴム
    (0x3A212C, b'\x88mW0\xb40\xe00', 'Gomme', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Eraser
    (0x3A2138, b'E\x00r\x00a\x00s\x00e\x00r\x00', 'Gomme', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # チョーク
    (0x3A2148, b'\xc10\xe70\xfc0\xaf0', 'Craie', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Chalk
    (0x3A2154, b'C\x00h\x00a\x00l\x00k\x00', 'Craie', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Pillow
    (0x3A2164, b'P\x00i\x00l\x00l\x00o\x00w\x00', 'Coussin', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 甲子園の土
    (0x3A2174, b'2uP[\x12Wn0\x1fW', 'Terre', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Soil from Koshien
    (0x3A2180, b'S\x00o\x00i\x00l\x00 \x00f\x00r\x00o\x00m\x00 \x00K\x00o\x00s\x00h\x00i\x00e\x00n\x00', 'Terre du Koshien', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # うに
    (0x3A21A4, b'F0k0', 'Our', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Sea Urchin
    (0x3A21AC, b'S\x00e\x00a\x00 \x00U\x00r\x00c\x00h\x00i\x00n\x00', 'Oursin', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # かごごとうに
    (0x3A21C4, b'K0T0T0h0F0k0', 'Oursins', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Basket of Sea Urchins
    (0x3A21D4, b'B\x00a\x00s\x00k\x00e\x00t\x00 \x00o\x00f\x00 \x00S\x00e\x00a\x00 \x00U\x00r\x00c\x00h\x00i\x00n\x00s\x00', "Panier d'oursins", 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # サッカーボール
    (0x3A2200, b'\xb50\xc30\xab0\xfc0\xdc0\xfc0\xeb0', 'Foot', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Soccer Ball
    (0x3A2210, b'S\x00o\x00c\x00c\x00e\x00r\x00 \x00B\x00a\x00l\x00l\x00', 'Ballon foot', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ラグビーボール
    (0x3A2228, b'\xe90\xb00\xd30\xfc0\xdc0\xfc0\xeb0', 'Rugby', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Rugby Ball
    (0x3A2238, b'R\x00u\x00g\x00b\x00y\x00 \x00B\x00a\x00l\x00l\x00', 'Balle rugby', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 卓球ラケット
    (0x3A2250, b'SS\x03t\xe90\xb10\xc30\xc80', 'Raqu.PP', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Ping Pong Paddle
    (0x3A2260, b'P\x00i\x00n\x00g\x00 \x00P\x00o\x00n\x00g\x00 \x00P\x00a\x00d\x00d\x00l\x00e\x00', 'Raquette de ping', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # バドミントンラケット
    (0x3A2284, b'\xd00\xc90\xdf0\xf30\xc80\xf30\xe90\xb10\xc30\xc80', 'Badminton', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Badminton Racket
    (0x3A229C, b'B\x00a\x00d\x00m\x00i\x00n\x00t\x00o\x00n\x00 \x00R\x00a\x00c\x00k\x00e\x00t\x00', 'Raquette de bad', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # テニスラケット
    (0x3A22C0, b'\xc60\xcb0\xb90\xe90\xb10\xc30\xc80', 'Tennis', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Tennis Racket
    (0x3A22D0, b'T\x00e\x00n\x00n\x00i\x00s\x00 \x00R\x00a\x00c\x00k\x00e\x00t\x00', 'Raquette', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ごぼう
    (0x3A22EC, b'T0|0F0', 'Bar', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Burdock
    (0x3A22F4, b'B\x00u\x00r\x00d\x00o\x00c\x00k\x00', 'Bardane', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 太いごぼう
    (0x3A2304, b'*YD0T0|0F0', 'Bard+', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Thick Burdock
    (0x3A2310, b'T\x00h\x00i\x00c\x00k\x00 \x00B\x00u\x00r\x00d\x00o\x00c\x00k\x00', 'Bardane XXL', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # うなぎパイ
    (0x3A232C, b'F0j0N0\xd10\xa40', 'Unagi', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Eel Pie
    (0x3A2338, b'E\x00e\x00l\x00 \x00P\x00i\x00e\x00', 'Unagi', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 田中さんの判子
    (0x3A2348, b'0u-NU0\x930n0$RP[', 'Tanaka', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Tanaka Family Seal
    (0x3A2358, b'T\x00a\x00n\x00a\x00k\x00a\x00 \x00F\x00a\x00m\x00i\x00l\x00y\x00 \x00S\x00e\x00a\x00l\x00', 'Sceau de Tanaka', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 斉藤さんの判子
    (0x3A2380, b'\x89e\xe4\x85U0\x930n0$RP[', 'Saito', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Saito Family Seal
    (0x3A2390, b'S\x00a\x00i\x00t\x00o\x00 \x00F\x00a\x00m\x00i\x00l\x00y\x00 \x00S\x00e\x00a\x00l\x00', 'Sceau de Saito', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # あぶらとり紙
    (0x3A23B4, b'B0v0\x890h0\x8a0\x19}', 'Papier', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Cosmetic Paper
    (0x3A23C4, b'C\x00o\x00s\x00m\x00e\x00t\x00i\x00c\x00 \x00P\x00a\x00p\x00e\x00r\x00', 'Papier mat', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 高級あぶらとり紙
    (0x3A23E4, b'\xd8\x9a\x1a}B0v0\x890h0\x8a0\x19}', 'Papier +', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Expensive Cosmetic Paper
    (0x3A23F8, b'E\x00x\x00p\x00e\x00n\x00s\x00i\x00v\x00e\x00 \x00C\x00o\x00s\x00m\x00e\x00t\x00i\x00c\x00 \x00P\x00a\x00p\x00e\x00r\x00', 'Papier matifiant de luxe', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ソフビ製のヒーロー
    (0x3A242C, b'\xbd0\xd50\xd30\xfd\x88n0\xd20\xfc0\xed0\xfc0', 'Héros', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Vinyl Hero Figure
    (0x3A2440, b'V\x00i\x00n\x00y\x00l\x00 \x00H\x00e\x00r\x00o\x00 \x00F\x00i\x00g\x00u\x00r\x00e\x00', 'Héros en vinyle', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ソフビ製の怪人
    (0x3A2464, b'\xbd0\xd50\xd30\xfd\x88n0*`\xbaN', 'Monstre', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Vinyl Phantom Figure
    (0x3A2474, b'V\x00i\x00n\x00y\x00l\x00 \x00P\x00h\x00a\x00n\x00t\x00o\x00m\x00 \x00F\x00i\x00g\x00u\x00r\x00e\x00', 'Monstre en vinyle', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 超合金のロボット
    (0x3A24A0, b'\x85\x8d\x08T\xd1\x91n0\xed0\xdc0\xc30\xc80', 'Robot', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Superalloy Robot
    (0x3A24B4, b'S\x00u\x00p\x00e\x00r\x00a\x00l\x00l\x00o\x00y\x00 \x00R\x00o\x00b\x00o\x00t\x00', 'Robot en alliage', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 乗れる車のおもちゃ
    (0x3A24D8, b'WN\x8c0\x8b0\xca\x8en0J0\x820a0\x830', 'Voiture', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Ride-on Toy Car
    (0x3A24EC, b'R\x00i\x00d\x00e\x00-\x00o\x00n\x00 \x00T\x00o\x00y\x00 \x00C\x00a\x00r\x00', 'Auto à pédales', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 三輪車
    (0x3A250C, b'\tN*\x8f\xca\x8e', 'Tri', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Tricycle
    (0x3A2514, b'T\x00r\x00i\x00c\x00y\x00c\x00l\x00e\x00', 'Tricycle', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ママチャリ
    (0x3A2528, b'\xde0\xde0\xc10\xe30\xea0', 'Vélo', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Granny's Bike
    (0x3A2534, b"G\x00r\x00a\x00n\x00n\x00y\x00'\x00s\x00 \x00B\x00i\x00k\x00e\x00", 'Vélo de ville', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # MP3プレイヤー(mini)
    (0x3A2550, b'M\x00P\x003\x00\xd70\xec0\xa40\xe40\xfc0(\x00m\x00i\x00n\x00i\x00)\x00', 'Mini MP3', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Mini MP3 Player
    (0x3A2570, b'M\x00i\x00n\x00i\x00 \x00M\x00P\x003\x00 \x00P\x00l\x00a\x00y\x00e\x00r\x00', 'Mini MP3', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # MP3プレイヤー(60GB)
    (0x3A2590, b'M\x00P\x003\x00\xd70\xec0\xa40\xe40\xfc0(\x006\x000\x00G\x00B\x00)\x00', 'MP3 de 60 Go', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 60GB MP3 Player
    (0x3A25B0, b'6\x000\x00G\x00B\x00 \x00M\x00P\x003\x00 \x00P\x00l\x00a\x00y\x00e\x00r\x00', 'MP3 de 60 Go', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 新聞紙
    (0x3A25D0, b'\xb0e^\x80\x19}', 'Jnl', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Newspaper
    (0x3A25D8, b'N\x00e\x00w\x00s\x00p\x00a\x00p\x00e\x00r\x00', 'Journal', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 週刊誌
    (0x3A25EC, b'1\x90\nR\x8c\x8a', 'Mag', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Magazine
    (0x3A25F4, b'M\x00a\x00g\x00a\x00z\x00i\x00n\x00e\x00', 'Hebdo', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 名刺
    (0x3A2608, b'\rT:R', 'Pro', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Business card
    (0x3A2610, b'B\x00u\x00s\x00i\x00n\x00e\x00s\x00s\x00 \x00c\x00a\x00r\x00d\x00', 'Carte pro', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # お中元
    (0x3A262C, b'J0-NCQ', 'Cdo', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Bon Lantern Festival Gift
    (0x3A2634, b'B\x00o\x00n\x00 \x00L\x00a\x00n\x00t\x00e\x00r\x00n\x00 \x00F\x00e\x00s\x00t\x00i\x00v\x00a\x00l\x00 \x00G\x00i\x00f\x00t\x00', 'Cadeau de mi-année', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 毛布
    (0x3A2668, b'\xdbk\x03^', 'Pla', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Blanket
    (0x3A2670, b'B\x00l\x00a\x00n\x00k\x00e\x00t\x00', 'Plaid', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 体育館のネット
    (0x3A2680, b'SO\xb2\x80(\x99n0\xcd0\xc30\xc80', 'Filet', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Gym Net
    (0x3A2690, b'G\x00y\x00m\x00 \x00N\x00e\x00t\x00', 'Filet', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 虎模様のペルシャじゅうたん
    (0x3A26A0, b'N\x86!j\xd8in0\xda0\xeb0\xb70\xe30X0\x850F0_0\x930', 'Tapis tigre', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Persian Tiger Carpet
    (0x3A26BC, b'P\x00e\x00r\x00s\x00i\x00a\x00n\x00 \x00T\x00i\x00g\x00e\x00r\x00 \x00C\x00a\x00r\x00p\x00e\x00t\x00', 'Tapis persan tigré', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 輪ゴム
    (0x3A26E8, b'*\x8f\xb40\xe00', 'Éla', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Rubber Band
    (0x3A26F0, b'R\x00u\x00b\x00b\x00e\x00r\x00 \x00B\x00a\x00n\x00d\x00', 'Élastique', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 銀玉鉄砲
    (0x3A2708, b'\x80\x92\x89sD\x922x', 'Bille', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Pellet Gun
    (0x3A2714, b'P\x00e\x00l\x00l\x00e\x00t\x00 \x00G\x00u\x00n\x00', 'Pistolet BB', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ゴム風船・小
    (0x3A272C, b'\xb40\xe00\xa8\x989\x82\xfb0\x0f\\', 'Petit', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Small-sized Balloon
    (0x3A273C, b'S\x00m\x00a\x00l\x00l\x00-\x00s\x00i\x00z\x00e\x00d\x00 \x00B\x00a\x00l\x00l\x00o\x00o\x00n\x00', 'Petit ballon', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ゴム風船・中
    (0x3A2764, b'\xb40\xe00\xa8\x989\x82\xfb0-N', 'Moyen', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Medium-sized Balloon
    (0x3A2774, b'M\x00e\x00d\x00i\x00u\x00m\x00-\x00s\x00i\x00z\x00e\x00d\x00 \x00B\x00a\x00l\x00l\x00o\x00o\x00n\x00', 'Ballon moyen', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ゴム風船・大
    (0x3A27A0, b"\xb40\xe00\xa8\x989\x82\xfb0'Y", 'Grand', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Large-sized Balloon
    (0x3A27B0, b'L\x00a\x00r\x00g\x00e\x00-\x00s\x00i\x00z\x00e\x00d\x00 \x00B\x00a\x00l\x00l\x00o\x00o\x00n\x00', 'Grand ballon', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 噛み捨てたガム
    (0x3A27D8, b'[V\x7f0hcf0_0\xac0\xe00', 'Gomme', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Chewed Gum
    (0x3A27E8, b'C\x00h\x00e\x00w\x00e\x00d\x00 \x00G\x00u\x00m\x00', 'Gum mâché', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # バナナの皮
    (0x3A2800, b'\xd00\xca0\xca0n0\xaev', 'Peau', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Banana Peel
    (0x3A280C, b'B\x00a\x00n\x00a\x00n\x00a\x00 \x00P\x00e\x00e\x00l\x00', 'Banane', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # バケツ
    (0x3A2824, b'\xd00\xb10\xc40', 'Bac', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Bucket
    (0x3A282C, b'B\x00u\x00c\x00k\x00e\x00t\x00', 'Seau', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ねずみ捕り
    (0x3A283C, b'm0Z0\x7f0Uc\x8a0', 'Piège', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Mouse Trap
    (0x3A2848, b'M\x00o\x00u\x00s\x00e\x00 \x00T\x00r\x00a\x00p\x00', 'Souricière', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ハンドソープ
    (0x3A2860, b'\xcf0\xf30\xc90\xbd0\xfc0\xd70', 'Savon', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Hand Soap
    (0x3A2870, b'H\x00a\x00n\x00d\x00 \x00S\x00o\x00a\x00p\x00', 'Savon', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 洗顔用石けん
    (0x3A2884, b'\x17mT\x98(u\xf3wQ0\x930', 'Visage', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Cleansing Soap
    (0x3A2894, b'C\x00l\x00e\x00a\x00n\x00s\x00i\x00n\x00g\x00 \x00S\x00o\x00a\x00p\x00', 'Savon visage', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ボディーシャンプー
    (0x3A28B4, b'\xdc0\xc70\xa30\xfc0\xb70\xe30\xf30\xd70\xfc0', 'Gel', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Body Shampoo
    (0x3A28C8, b'B\x00o\x00d\x00y\x00 \x00S\x00h\x00a\x00m\x00p\x00o\x00o\x00', 'Gel douche', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # コロコロ
    (0x3A28E4, b'\xb30\xed0\xb30\xed0', 'Roul.', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Adhesive roller
    (0x3A28F0, b'A\x00d\x00h\x00e\x00s\x00i\x00v\x00e\x00 \x00r\x00o\x00l\x00l\x00e\x00r\x00', 'Rouleau adhésif', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ほうき
    (0x3A2910, b'{0F0M0', 'Bal', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Broom
    (0x3A2918, b'B\x00r\x00o\x00o\x00m\x00', 'Balai', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # モップ
    (0x3A2924, b'\xe20\xc30\xd70', 'Srp', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Mop
    (0x3A292C, b'M\x00o\x00p\x00', 'Srp', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # トイレブラシ
    (0x3A2934, b'\xc80\xa40\xec0\xd60\xe90\xb70', 'WC', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Toilet Brush
    (0x3A2944, b'T\x00o\x00i\x00l\x00e\x00t\x00 \x00B\x00r\x00u\x00s\x00h\x00', 'Brosse WC', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ぞうきん
    (0x3A2960, b'^0F0M0\x930', 'Tissu', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Dust Cloth
    (0x3A296C, b'D\x00u\x00s\x00t\x00 \x00C\x00l\x00o\x00t\x00h\x00', 'Chiffon', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ねずみ花火
    (0x3A2984, b'm0Z0\x7f0\xb1\x82kp', 'Boum', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Firecracker
    (0x3A2990, b'F\x00i\x00r\x00e\x00c\x00r\x00a\x00c\x00k\x00e\x00r\x00', 'Pétard', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ロケット花火
    (0x3A29A8, b'\xed0\xb10\xc30\xc80\xb1\x82kp', 'Fusée', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Skyrocket
    (0x3A29B8, b'S\x00k\x00y\x00r\x00o\x00c\x00k\x00e\x00t\x00', 'Fusée', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 打ち上げ花火
    (0x3A29CC, b'Sba0\nNR0\xb1\x82kp', 'Fusées', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Fireworks Launcher
    (0x3A29DC, b'F\x00i\x00r\x00e\x00w\x00o\x00r\x00k\x00s\x00 \x00L\x00a\x00u\x00n\x00c\x00h\x00e\x00r\x00', 'Lance-fusées', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ミニカー
    (0x3A2A04, b'\xdf0\xcb0\xab0\xfc0', 'Auto', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Mini Car
    (0x3A2A10, b'M\x00i\x00n\x00i\x00 \x00C\x00a\x00r\x00', 'Mini-auto', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ラジコン
    (0x3A2A24, b'\xe90\xb80\xb30\xf30', 'Télé', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Remote-controlled Car
    (0x3A2A30, b'R\x00e\x00m\x00o\x00t\x00e\x00-\x00c\x00o\x00n\x00t\x00r\x00o\x00l\x00l\x00e\x00d\x00 \x00C\x00a\x00r\x00', 'Auto télécommandée', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ペーパークラフト（飛行機）
    (0x3A2A5C, b'\xda0\xfc0\xd10\xfc0\xaf0\xe90\xd50\xc80\x08\xff\xdb\x98L\x88_j\t\xff', 'Avion', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Papercraft Plane
    (0x3A2A78, b'P\x00a\x00p\x00e\x00r\x00c\x00r\x00a\x00f\x00t\x00 \x00P\x00l\x00a\x00n\x00e\x00', 'Avion en papier', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ペーパークラフト（ステゴザウルス）
    (0x3A2A9C, b'\xda0\xfc0\xd10\xfc0\xaf0\xe90\xd50\xc80\x08\xff\xb90\xc60\xb40\xb60\xa60\xeb0\xb90\t\xff', 'Stégosaure', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Papercraft Stegosaurus
    (0x3A2AC0, b'P\x00a\x00p\x00e\x00r\x00c\x00r\x00a\x00f\x00t\x00 \x00S\x00t\x00e\x00g\x00o\x00s\x00a\x00u\x00r\x00u\x00s\x00', 'Stégosaure en papier', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ペーパークラフト（姫路城）
    (0x3A2AF0, b'\xda0\xfc0\xd10\xfc0\xaf0\xe90\xd50\xc80\x08\xff\xebY\xef\x8d\xceW\t\xff', 'Himeji', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Papercraft Himeji Castle
    (0x3A2B0C, b'P\x00a\x00p\x00e\x00r\x00c\x00r\x00a\x00f\x00t\x00 \x00H\x00i\x00m\x00e\x00j\x00i\x00 \x00C\x00a\x00s\x00t\x00l\x00e\x00', 'Himeji en papier', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ペーパークラフト（機動戦艦）
    (0x3A2B40, b'\xda0\xfc0\xd10\xfc0\xaf0\xe90\xd50\xc80\x08\xff_j\xd5R&bf\x82\t\xff', 'Cuirassé', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Papercraft Mobile Battleship
    (0x3A2B60, b'P\x00a\x00p\x00e\x00r\x00c\x00r\x00a\x00f\x00t\x00 \x00M\x00o\x00b\x00i\x00l\x00e\x00 \x00B\x00a\x00t\x00t\x00l\x00e\x00s\x00h\x00i\x00p\x00', 'Cuirassé en papier', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 粘着テープ
    (0x3A2B9C, b'\x98|@w\xc60\xfc0\xd70', 'Ruban', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Sticky Tape
    (0x3A2BA8, b'S\x00t\x00i\x00c\x00k\x00y\x00 \x00T\x00a\x00p\x00e\x00', 'Adhésif', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ガムテープ
    (0x3A2BC0, b'\xac0\xe00\xc60\xfc0\xd70', 'Colis', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Box Tape
    (0x3A2BCC, b'B\x00o\x00x\x00 \x00T\x00a\x00p\x00e\x00', 'Adh.colis', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 工業用耐熱超強力粘着テープ
    (0x3A2BE0, b'\xe5]mi(u\x10\x80\xb1q\x85\x8d7_\x9bR\x98|@w\xc60\xfc0\xd70', 'Ruban renforcé', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Super-powerful Industrial Heat-resistant Adhesive Tape
    (0x3A2C00, b'S\x00u\x00p\x00e\x00r\x00-\x00p\x00o\x00w\x00e\x00r\x00f\x00u\x00l\x00 \x00I\x00n\x00d\x00u\x00s\x00t\x00r\x00i\x00a\x00l\x00 \x00H\x00e\x00a\x00t\x00-\x00r\x00e\x00s\x00i\x00s\x00t\x00a\x00n\x00t\x00 \x00A\x00d\x00h\x00e\x00s\x00i\x00v\x00e\x00 \x00T\x00a\x00p\x00e\x00', 'Adhésif industriel ultrarésistant à la chaleur', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # スティックのり
    (0x3A2C70, b'\xb90\xc60\xa30\xc30\xaf0n0\x8a0', 'Colle', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Glue Stick
    (0x3A2C80, b'G\x00l\x00u\x00e\x00 \x00S\x00t\x00i\x00c\x00k\x00', 'Bâton colle', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 業務用液状のり
    (0x3A2C98, b'mi\xd9R(u\xb2m\xb6rn0\x8a0', 'Liquide', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Industrial Liquid Glue
    (0x3A2CA8, b'I\x00n\x00d\x00u\x00s\x00t\x00r\x00i\x00a\x00l\x00 \x00L\x00i\x00q\x00u\x00i\x00d\x00 \x00G\x00l\x00u\x00e\x00', 'Colle industrielle', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 瞬間接着剤
    (0x3A2CD8, b'\xacw\x93\x95\xa5c@wdR', 'Glue', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Instant Glue
    (0x3A2CE4, b'I\x00n\x00s\x00t\x00a\x00n\x00t\x00 \x00G\x00l\x00u\x00e\x00', 'Colle express', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 歯ブラシ
    (0x3A2D00, b'ok\xd60\xe90\xb70', 'Dents', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Toothbrush
    (0x3A2D0C, b'T\x00o\x00o\x00t\x00h\x00b\x00r\x00u\x00s\x00h\x00', 'Brosse', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 電動歯ブラシ
    (0x3A2D24, b'\xfb\x96\xd5Rok\xd60\xe90\xb70', 'Électr.', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Electric Toothbrush
    (0x3A2D34, b'E\x00l\x00e\x00c\x00t\x00r\x00i\x00c\x00 \x00T\x00o\x00o\x00t\x00h\x00b\x00r\x00u\x00s\x00h\x00', 'Brosse électrique', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # キッチンミトン
    (0x3A2D5C, b'\xad0\xc30\xc10\xf30\xdf0\xc80\xf30', 'Gant', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Kitchen Mitten
    (0x3A2D6C, b'K\x00i\x00t\x00c\x00h\x00e\x00n\x00 \x00M\x00i\x00t\x00t\x00e\x00n\x00', 'Gant de cuisine', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 割り箸
    (0x3A2D8C, b'rR\x8a0\xb8{', 'Bag', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Chopsticks
    (0x3A2D94, b'C\x00h\x00o\x00p\x00s\x00t\x00i\x00c\x00k\x00s\x00', 'Baguettes', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # トング
    (0x3A2DAC, b'\xc80\xf30\xb00', 'Pin', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Tong
    (0x3A2DB4, b'T\x00o\x00n\x00g\x00', 'Pince', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ペンチ
    (0x3A2DC0, b'\xda0\xf30\xc10', 'Ten', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Pliers
    (0x3A2DC8, b'P\x00l\x00i\x00e\x00r\x00s\x00', 'Pince', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 洗濯バサミ
    (0x3A2DD8, b'\x17m\xefo\xd00\xb50\xdf0', 'Pince', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Laundry Peg
    (0x3A2DE4, b'L\x00a\x00u\x00n\x00d\x00r\x00y\x00 \x00P\x00e\x00g\x00', 'Pince linge', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # アルミピンチ
    (0x3A2DFC, b'\xa20\xeb0\xdf0\xd40\xf30\xc10', 'Alu', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Aluminium Peg
    (0x3A2E0C, b'A\x00l\x00u\x00m\x00i\x00n\x00i\x00u\x00m\x00 \x00P\x00e\x00g\x00', 'Pince en alu', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # クリップ式小型扇風機
    (0x3A2E28, b'\xaf0\xea0\xc30\xd70\x0f_\x0f\\\x8bWGb\xa8\x98_j', 'Ventilo', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Small Clip-on Fan
    (0x3A2E40, b'S\x00m\x00a\x00l\x00l\x00 \x00C\x00l\x00i\x00p\x00-\x00o\x00n\x00 \x00F\x00a\x00n\x00', 'Mini-ventilateur', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # おもちゃのナイフ
    (0x3A2E64, b'J0\x820a0\x830n0\xca0\xa40\xd50', 'Jouet', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Toy Knife
    (0x3A2E78, b'T\x00o\x00y\x00 \x00K\x00n\x00i\x00f\x00e\x00', 'Poignard', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # あおひげ
    (0x3A2E8C, b'B0J0r0R0', 'Pir.', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Pop up Pirate
    (0x3A2E98, b'P\x00o\x00p\x00 \x00u\x00p\x00 \x00P\x00i\x00r\x00a\x00t\x00e\x00', 'Pirate jouet', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ボクシンググローブ
    (0x3A2EB4, b'\xdc0\xaf0\xb70\xf30\xb00\xb00\xed0\xfc0\xd60', 'Gants', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Boxing Gloves
    (0x3A2EC8, b'B\x00o\x00x\x00i\x00n\x00g\x00 \x00G\x00l\x00o\x00v\x00e\x00s\x00', 'Gants de boxe', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # パドル
    (0x3A2EE4, b'\xd10\xc90\xeb0', 'Av.', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Oar
    (0x3A2EEC, b'O\x00a\x00r\x00', 'Av.', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 三節棍
    (0x3A2EF4, b'\tN\xc0{\xcdh', 'Bât', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Three Section Staff
    (0x3A2EFC, b'T\x00h\x00r\x00e\x00e\x00 \x00S\x00e\x00c\x00t\x00i\x00o\x00n\x00 \x00S\x00t\x00a\x00f\x00f\x00', 'Bâton articulé', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 黒板消し
    (0x3A2F24, b'\xd2\x9e\x7fg\x88mW0', 'Bros.', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Blackboard Eraser
    (0x3A2F30, b'B\x00l\x00a\x00c\x00k\x00b\x00o\x00a\x00r\x00d\x00 \x00E\x00r\x00a\x00s\x00e\x00r\x00', 'Brosse à tableau', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 寝袋
    (0x3A2F54, b'\xdd[\x8b\x88', 'Sac', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Sleeping Bag
    (0x3A2F5C, b'S\x00l\x00e\x00e\x00p\x00i\x00n\x00g\x00 \x00B\x00a\x00g\x00', 'Sac de nuit', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # かなぶん
    (0x3A2F78, b'K0j0v0\x930', 'Cerf', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Stag Beetle
    (0x3A2F84, b'S\x00t\x00a\x00g\x00 \x00B\x00e\x00e\x00t\x00l\x00e\x00', 'Lucane', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 手品セット
    (0x3A2F9C, b'Kb\xc1T\xbb0\xc30\xc80', 'Haut', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Magic Hat
    (0x3A2FA8, b'M\x00a\x00g\x00i\x00c\x00 \x00H\x00a\x00t\x00', 'Chapeau', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 弓曳童子
    (0x3A2FBC, b'\x13_\xf3f\xe5zP[', 'Arc', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Child Archer Figure
    (0x3A2FC8, b'C\x00h\x00i\x00l\x00d\x00 \x00A\x00r\x00c\x00h\x00e\x00r\x00 \x00F\x00i\x00g\x00u\x00r\x00e\x00', "Figurine d'archer", 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 実験プリズムキット
    (0x3A2FF0, b'\x9f[\x13\x9a\xd70\xea0\xba0\xe00\xad0\xc30\xc80', 'Prisme', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Prism Experiment Kit
    (0x3A3004, b'P\x00r\x00i\x00s\x00m\x00 \x00E\x00x\x00p\x00e\x00r\x00i\x00m\x00e\x00n\x00t\x00 \x00K\x00i\x00t\x00', 'Kit de prismes', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ３Ｄ眼鏡
    (0x3A3030, b'\x13\xff$\xff<w\xe1\x93', '3D', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 3D Glasses
    (0x3A303C, b'3\x00D\x00 \x00G\x00l\x00a\x00s\x00s\x00e\x00s\x00', 'Lunettes 3D', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # デジタルカメラ
    (0x3A3054, b'\xc70\xb80\xbf0\xeb0\xab0\xe10\xe90', 'Photo', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Digital Cameras
    (0x3A3064, b'D\x00i\x00g\x00i\x00t\x00a\x00l\x00 \x00C\x00a\x00m\x00e\x00r\x00a\x00s\x00', 'Appareil photo', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 爪切り
    (0x3A3084, b'*r\x07R\x8a0', 'Cou', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Nail Clipper
    (0x3A308C, b'N\x00a\x00i\x00l\x00 \x00C\x00l\x00i\x00p\x00p\x00e\x00r\x00', 'Coupe-ongles', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # トイレットペーパー
    (0x3A30A8, b'\xc80\xa40\xec0\xc30\xc80\xda0\xfc0\xd10\xfc0', 'Papier', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Toilet Paper
    (0x3A30BC, b'T\x00o\x00i\x00l\x00e\x00t\x00 \x00P\x00a\x00p\x00e\x00r\x00', 'Papier WC', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 数取器
    (0x3A30D8, b'pe\xd6ShV', 'Cpt', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Counting Machine
    (0x3A30E0, b'C\x00o\x00u\x00n\x00t\x00i\x00n\x00g\x00 \x00M\x00a\x00c\x00h\x00i\x00n\x00e\x00', 'Compteur', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # サイコロ
    (0x3A3104, b'\xb50\xa40\xb30\xed0', 'Dé', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Dice
    (0x3A3110, b'D\x00i\x00c\x00e\x00', 'Dé', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Cat
    (0x3A3120, b'C\x00a\x00t\x00', 'Ch.', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫１匹
    (0x3A3128, b'+s\x11\xff9S', '1ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 1 Cat
    (0x3A3130, b'1\x00 \x00C\x00a\x00t\x00', '1chat', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫２匹
    (0x3A313C, b'+s\x12\xff9S', '2ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 2 Cats
    (0x3A3144, b'2\x00 \x00C\x00a\x00t\x00s\x00', '2 chats', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫３匹
    (0x3A3154, b'+s\x13\xff9S', '3ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 3 Cats
    (0x3A315C, b'3\x00 \x00C\x00a\x00t\x00s\x00', '3 chats', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫４匹
    (0x3A316C, b'+s\x14\xff9S', '4ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 4 Cats
    (0x3A3174, b'4\x00 \x00C\x00a\x00t\x00s\x00', '4 chats', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫５匹
    (0x3A3184, b'+s\x15\xff9S', '5ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 5 Cats
    (0x3A318C, b'5\x00 \x00C\x00a\x00t\x00s\x00', '5 chats', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫６匹
    (0x3A319C, b'+s\x16\xff9S', '6ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 6 Cats
    (0x3A31A4, b'6\x00 \x00C\x00a\x00t\x00s\x00', '6 chats', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫７匹
    (0x3A31B4, b'+s\x17\xff9S', '7ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 7 Cats
    (0x3A31BC, b'7\x00 \x00C\x00a\x00t\x00s\x00', '7 chats', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫８匹
    (0x3A31CC, b'+s\x18\xff9S', '8ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 8 Cats
    (0x3A31D4, b'8\x00 \x00C\x00a\x00t\x00s\x00', '8 chats', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫９匹
    (0x3A31E4, b'+s\x19\xff9S', '9ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 9 Cats
    (0x3A31EC, b'9\x00 \x00C\x00a\x00t\x00s\x00', '9 chats', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫１０匹
    (0x3A31FC, b'+s\x11\xff\x10\xff9S', '10ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 10 Cats
    (0x3A3208, b'1\x000\x00 \x00C\x00a\x00t\x00s\x00', '10chats', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫１１匹
    (0x3A3218, b'+s\x11\xff\x11\xff9S', '11ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 11 Cats
    (0x3A3224, b'1\x001\x00 \x00C\x00a\x00t\x00s\x00', '11chats', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 猫１２匹
    (0x3A3234, b'+s\x11\xff\x12\xff9S', '12ch', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 12 Cats
    (0x3A3240, b'1\x002\x00 \x00C\x00a\x00t\x00s\x00', '12chats', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ドルジ
    (0x3A3250, b'\xc90\xeb0\xb80', 'Dor', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Dorj
    (0x3A3258, b'D\x00o\x00r\x00j\x00', 'Dorj', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ぺんぎんぬいぐるみ
    (0x3A3264, b'z0\x930N0\x930l0D0P0\x8b0\x7f0', 'Peluche', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Plush Penguin
    (0x3A3278, b'P\x00l\x00u\x00s\x00h\x00 \x00P\x00e\x00n\x00g\x00u\x00i\x00n\x00', 'Pingouin', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ノート
    (0x3A3294, b'\xce0\xfc0\xc80', 'Cah', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Notebook
    (0x3A329C, b'N\x00o\x00t\x00e\x00b\x00o\x00o\x00k\x00', 'Cahier', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # レプリカノリムネ
    (0x3A32B0, b'\xec0\xd70\xea0\xab0\xce0\xea0\xe00\xcd0', 'Norimune', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Replica of Norimune
    (0x3A32C4, b'R\x00e\x00p\x00l\x00i\x00c\x00a\x00 \x00o\x00f\x00 \x00N\x00o\x00r\x00i\x00m\x00u\x00n\x00e\x00', 'Copie de Norimune', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # マシンガン
    (0x3A32EC, b'\xde0\xb70\xf30\xac0\xf30', 'Mitra', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Machine Gun
    (0x3A32F8, b'M\x00a\x00c\x00h\x00i\x00n\x00e\x00 \x00G\x00u\x00n\x00', 'Arme auto.', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ストレルカ
    (0x3A3310, b'\xb90\xc80\xec0\xeb0\xab0', 'Strel', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Strelka
    (0x3A331C, b'S\x00t\x00r\x00e\x00l\x00k\x00a\x00', 'Strelka', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ヴェルカ
    (0x3A332C, b'\xf40\xa70\xeb0\xab0', 'Belka', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Belka
    (0x3A3338, b'B\x00e\x00l\x00k\x00a\x00', 'Belka', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ヴェルカ＆ストレルカ
    (0x3A3344, b'\xf40\xa70\xeb0\xab0\x06\xff\xb90\xc80\xec0\xeb0\xab0', 'Duo canin', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Belka and Strelka
    (0x3A335C, b'B\x00e\x00l\x00k\x00a\x00 \x00a\x00n\x00d\x00 \x00S\x00t\x00r\x00e\x00l\x00k\x00a\x00', 'Belka et Strelka', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ビーだま
    (0x3A3380, b'\xd30\xfc0`0~0', 'Bille', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Marble
    (0x3A338C, b'M\x00a\x00r\x00b\x00l\x00e\x00', 'Bille', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # べーごま
    (0x3A339C, b'y0\xfc0T0~0', 'Toup.', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Beigoma
    (0x3A33A8, b'B\x00e\x00i\x00g\x00o\x00m\x00a\x00', 'Toupie', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 日傘
    (0x3A33B8, b'\xe5e\x98P', 'Omb', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # parasol
    (0x3A33C0, b'p\x00a\x00r\x00a\x00s\x00o\x00l\x00', 'Parasol', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 薄っぺらい本
    (0x3A33D0, b'\x84\x85c0z0\x890D0,g', 'Hebdo', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Cheap Magazine
    (0x3A33E0, b'C\x00h\x00e\x00a\x00p\x00 \x00M\x00a\x00g\x00a\x00z\x00i\x00n\x00e\x00', 'Revue à 2 sous', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # サイバーヨーヨー
    (0x3A3400, b'\xb50\xa40\xd00\xfc0\xe80\xfc0\xe80\xfc0', 'Yo-yo', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Cyber Yoyo
    (0x3A3414, b'C\x00y\x00b\x00e\x00r\x00 \x00Y\x00o\x00y\x00o\x00', 'Cyber yo-yo', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ウィルス
    (0x3A342C, b'\xa60\xa30\xeb0\xb90', 'Virus', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Computer Virus
    (0x3A3438, b'C\x00o\x00m\x00p\x00u\x00t\x00e\x00r\x00 \x00V\x00i\x00r\x00u\x00s\x00', 'Virus PC', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 電磁バリア
    (0x3A3458, b'\xfb\x96\xc1x\xd00\xea0\xa20', 'Écran', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Electromagneic Barrier
    (0x3A3464, b'E\x00l\x00e\x00c\x00t\x00r\x00o\x00m\x00a\x00g\x00n\x00e\x00i\x00c\x00 \x00B\x00a\x00r\x00r\x00i\x00e\x00r\x00', 'Bouclier magnétique', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ライトセイバー
    (0x3A3494, b'\xe90\xa40\xc80\xbb0\xa40\xd00\xfc0', 'Laser', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Lightsaber
    (0x3A34A4, b'L\x00i\x00g\x00h\x00t\x00s\x00a\x00b\x00e\x00r\x00', 'Sabre laser', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # ビームライフル
    (0x3A34BC, b'\xd30\xfc0\xe00\xe90\xa40\xd50\xeb0', 'Fusil', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Beam Rifle
    (0x3A34CC, b'B\x00e\x00a\x00m\x00 \x00R\x00i\x00f\x00l\x00e\x00', 'Fusil laser', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # メガバズーカランチャー
    (0x3A34E4, b'\xe10\xac0\xd00\xba0\xfc0\xab0\xe90\xf30\xc10\xe30\xfc0', 'Bazooka', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # Mega Bazooka
    (0x3A34FC, b'M\x00e\x00g\x00a\x00 \x00B\x00a\x00z\x00o\x00o\x00k\x00a\x00', 'Méga-bazooka', 'utf-16-le', 'Combat - libellés natifs', 'Steam 2932384'),
    # 女子は丸めてブレード化してよし(By恭介)
    (0x3A3518, b'sYP[o08N\x810f0\xd60\xec0\xfc0\xc90\x16SW0f0\x880W0(\x00B\x00y\x00m`\xcbN)\x00', 'Filles : roulez-le !', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # Girls can roll it up and use it as a sword. (By Kyousuke)
    (0x3A3548, b'G\x00i\x00r\x00l\x00s\x00 \x00c\x00a\x00n\x00 \x00r\x00o\x00l\x00l\x00 \x00i\x00t\x00 \x00u\x00p\x00 \x00a\x00n\x00d\x00 \x00u\x00s\x00e\x00 \x00i\x00t\x00 \x00a\x00s\x00 \x00a\x00 \x00s\x00w\x00o\x00r\x00d\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', "Les filles peuvent le rouler en guise d'épée. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 授業中にちぎって投げつける奴がいるからな、それは許可しよう(By恭介)
    (0x3A35C0, b'\x88cmi-Nk0a0N0c0f0\x95bR0d0Q0\x8b0tYL0D0\x8b0K0\x890j0\x010]0\x8c0o01\x8a\xefSW0\x880F0(\x00B\x00y\x00m`\xcbN)\x00', 'Lancez-la, comme en classe.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # Since some people throw pieces of eraser during classes, I give the green light. (By Kyousuke)
    (0x3A3608, b'S\x00i\x00n\x00c\x00e\x00 \x00s\x00o\x00m\x00e\x00 \x00p\x00e\x00o\x00p\x00l\x00e\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00p\x00i\x00e\x00c\x00e\x00s\x00 \x00o\x00f\x00 \x00e\x00r\x00a\x00s\x00e\x00r\x00 \x00d\x00u\x00r\x00i\x00n\x00g\x00 \x00c\x00l\x00a\x00s\x00s\x00e\x00s\x00,\x00 \x00I\x00 \x00g\x00i\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00g\x00r\x00e\x00e\x00n\x00 \x00l\x00i\x00g\x00h\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', "Certains lancent déjà des bouts de gomme en classe, alors j'autorise. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # まあ、投げつけてもいいだろ。教師もそうする奴がいるからな(By恭介)
    (0x3A36C8, b'~0B0\x010\x95bR0d0Q0f0\x820D0D0`0\x8d0\x020Ye+^\x820]0F0Y0\x8b0tYL0D0\x8b0K0\x890j0(\x00B\x00y\x00m`\xcbN)\x00', 'Même les profs en lancent !', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # Well, it's okay to throw it. Some teachers do that. (By Kyousuke)
    (0x3A3710, b"W\x00e\x00l\x00l\x00,\x00 \x00i\x00t\x00'\x00s\x00 \x00o\x00k\x00a\x00y\x00 \x00t\x00o\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00i\x00t\x00.\x00 \x00S\x00o\x00m\x00e\x00 \x00t\x00e\x00a\x00c\x00h\x00e\x00r\x00s\x00 \x00d\x00o\x00 \x00t\x00h\x00a\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'On peut le lancer. Même certains profs le font. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 枕投げの要領で投げつけてよし(By恭介)
    (0x3A3794, b'\x95g\x95bR0n0\x81\x89\x18\x98g0\x95bR0d0Q0f0\x880W0(\x00B\x00y\x00m`\xcbN)\x00', "Jet d'oreillers !", 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # It's okay to throw pillows like you would in a pillow fight. (By Kyousuke)
    (0x3A37C0, b"I\x00t\x00'\x00s\x00 \x00o\x00k\x00a\x00y\x00 \x00t\x00o\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00p\x00i\x00l\x00l\x00o\x00w\x00s\x00 \x00l\x00i\x00k\x00e\x00 \x00y\x00o\x00u\x00 \x00w\x00o\x00u\x00l\x00d\x00 \x00i\x00n\x00 \x00a\x00 \x00p\x00i\x00l\x00l\x00o\x00w\x00 \x00f\x00i\x00g\x00h\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Lancez les oreillers comme en pleine bataille de polochons. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 願掛けとして投げつけてよし(By恭介)
    (0x3A3858, b'X\x98\x9bcQ0h0W0f0\x95bR0d0Q0f0\x880W0(\x00B\x00y\x00m`\xcbN)\x00', 'Lancez et priez !', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # It's okay to throw the soil from Koshien like you would be praying. (By Kyousuke)
    (0x3A3880, b"I\x00t\x00'\x00s\x00 \x00o\x00k\x00a\x00y\x00 \x00t\x00o\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00t\x00h\x00e\x00 \x00s\x00o\x00i\x00l\x00 \x00f\x00r\x00o\x00m\x00 \x00K\x00o\x00s\x00h\x00i\x00e\x00n\x00 \x00l\x00i\x00k\x00e\x00 \x00y\x00o\x00u\x00 \x00w\x00o\x00u\x00l\x00d\x00 \x00b\x00e\x00 \x00p\x00r\x00a\x00y\x00i\x00n\x00g\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Vous pouvez jeter la terre du Koshien comme pour une prière. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 投げつけるために生まれてきたようなフォルムだな。投げつけることを許可しよう(By恭介)
    (0x3A3928, b'\x95bR0d0Q0\x8b0_0\x810k0\x1fu~0\x8c0f0M0_0\x880F0j0\xd50\xa90\xeb0\xe00`0j0\x020\x95bR0d0Q0\x8b0S0h0\x9201\x8a\xefSW0\x880F0(\x00B\x00y\x00m`\xcbN)\x00', 'Vu sa forme, elle est faite pour le lancer.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # His shape is just asking to be thrown anyway, I give the green light. (By Kyousuke)
    (0x3A3980, b'H\x00i\x00s\x00 \x00s\x00h\x00a\x00p\x00e\x00 \x00i\x00s\x00 \x00j\x00u\x00s\x00t\x00 \x00a\x00s\x00k\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00t\x00h\x00r\x00o\x00w\x00n\x00 \x00a\x00n\x00y\x00w\x00a\x00y\x00,\x00 \x00I\x00 \x00g\x00i\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00g\x00r\x00e\x00e\x00n\x00 \x00l\x00i\x00g\x00h\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', "Sa forme donne envie de le lancer, alors j'autorise. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 男子はやわっこいラバー部分でのみ攻撃可とする(By恭介)
    (0x3A3A28, b'7uP[o0\x840\x8f0c0S0D0\xe90\xd00\xfc0\xe8\x90\x06Rg0n0\x7f0;e\x83d\xefSh0Y0\x8b0(\x00B\x00y\x00m`\xcbN)\x00', 'Garçons : le caoutchouc seul.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # Guys can only use the soft rubber part. (By Kyousuke)
    (0x3A3A68, b'G\x00u\x00y\x00s\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00u\x00s\x00e\x00 \x00t\x00h\x00e\x00 \x00s\x00o\x00f\x00t\x00 \x00r\x00u\x00b\x00b\x00e\x00r\x00 \x00p\x00a\x00r\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Garçons : utilisez le caoutchouc mou seul. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 男子はやわっこい網の部分でのみ攻撃可とする(By恭介)
    (0x3A3AD4, b'7uP[o0\x840\x8f0c0S0D0\xb2}n0\xe8\x90\x06Rg0n0\x7f0;e\x83d\xefSh0Y0\x8b0(\x00B\x00y\x00m`\xcbN)\x00', 'Garçons : le filet seul.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # Guys can only use the netting. (By Kyousuke)
    (0x3A3B10, b'G\x00u\x00y\x00s\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00u\x00s\x00e\x00 \x00t\x00h\x00e\x00 \x00n\x00e\x00t\x00t\x00i\x00n\x00g\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', "Garçons : n'utilisez que le filet. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 前テレビでごぼうで殴りあいしてたから、それは直接叩きつけてよし(By恭介)
    (0x3A3B70, b'MR\xc60\xec0\xd30g0T0|0F0g0\xb4k\x8a0B0D0W0f0_0K0\x890\x010]0\x8c0o0\xf4v\xa5c\xe9SM0d0Q0f0\x880W0(\x00B\x00y\x00m`\xcbN)\x00', 'Frappez avec, comme à la télé !', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # I saw people striking each other with burdock on TV, so it's ok to just hit with it. (By Kyousuke)
    (0x3A3BC0, b"I\x00 \x00s\x00a\x00w\x00 \x00p\x00e\x00o\x00p\x00l\x00e\x00 \x00s\x00t\x00r\x00i\x00k\x00i\x00n\x00g\x00 \x00e\x00a\x00c\x00h\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00w\x00i\x00t\x00h\x00 \x00b\x00u\x00r\x00d\x00o\x00c\x00k\x00 \x00o\x00n\x00 \x00T\x00V\x00,\x00 \x00s\x00o\x00 \x00i\x00t\x00'\x00s\x00 \x00o\x00k\x00 \x00t\x00o\x00 \x00j\x00u\x00s\x00t\x00 \x00h\x00i\x00t\x00 \x00w\x00i\x00t\x00h\x00 \x00i\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", "J'ai vu des gens se frapper avec de la bardane à la télé, alors j'autorise. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # すでに真人がこれで戦っていたな。よし、叩きつけることを許可しよう(By恭介)
    (0x3A3C88, b'Y0g0k0\x1fw\xbaNL0S0\x8c0g0&bc0f0D0_0j0\x020\x880W0\x010\xe9SM0d0Q0\x8b0S0h0\x9201\x8a\xefSW0\x880F0(\x00B\x00y\x00m`\xcbN)\x00', "Masato l'a fait, alors j'autorise.", 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # Masato has already used it in a battle, so I give the green light. (By Kyousuke)
    (0x3A3CD8, b'M\x00a\x00s\x00a\x00t\x00o\x00 \x00h\x00a\x00s\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00 \x00u\x00s\x00e\x00d\x00 \x00i\x00t\x00 \x00i\x00n\x00 \x00a\x00 \x00b\x00a\x00t\x00t\x00l\x00e\x00,\x00 \x00s\x00o\x00 \x00I\x00 \x00g\x00i\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00g\x00r\x00e\x00e\x00n\x00 \x00l\x00i\x00g\x00h\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', "Masato s'en est déjà servi en combat, alors j'autorise. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 手で動かして、あくまでもヒーローに戦わせること(By恭介)
    (0x3A3D7C, b'Kbg0\xd5RK0W0f0\x010B0O0~0g0\x820\xd20\xfc0\xed0\xfc0k0&b\x8f0[0\x8b0S0h0(\x00B\x00y\x00m`\xcbN)\x00', 'Seul le héros peut se battre.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # You can only fight by manipulating the hero. (By Kyousuke)
    (0x3A3DB8, b'Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00f\x00i\x00g\x00h\x00t\x00 \x00b\x00y\x00 \x00m\x00a\x00n\x00i\x00p\x00u\x00l\x00a\x00t\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00h\x00e\x00r\x00o\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Pour combattre, manipulez seulement le héros. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 手で動かして、あくまでも怪人に戦わせること(By恭介)
    (0x3A3E30, b'Kbg0\xd5RK0W0f0\x010B0O0~0g0\x820*`\xbaNk0&b\x8f0[0\x8b0S0h0(\x00B\x00y\x00m`\xcbN)\x00', 'Seul le monstre se bat.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # You can only fight by manipulating the phantom. (By Kyousuke)
    (0x3A3E68, b'Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00f\x00i\x00g\x00h\x00t\x00 \x00b\x00y\x00 \x00m\x00a\x00n\x00i\x00p\x00u\x00l\x00a\x00t\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00p\x00h\x00a\x00n\x00t\x00o\x00m\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Pour combattre, manipulez seulement le fantôme. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 手で動かして、あくまでもロボットに戦わせること(By恭介)
    (0x3A3EE4, b'Kbg0\xd5RK0W0f0\x010B0O0~0g0\x820\xed0\xdc0\xc30\xc80k0&b\x8f0[0\x8b0S0h0(\x00B\x00y\x00m`\xcbN)\x00', 'Seul le robot peut se battre.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # You can only fight by manipulating the robot.(By Kyousuke)
    (0x3A3F20, b'Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00f\x00i\x00g\x00h\x00t\x00 \x00b\x00y\x00 \x00m\x00a\x00n\x00i\x00p\x00u\x00l\x00a\x00t\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00r\x00o\x00b\x00o\x00t\x00.\x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Pour combattre, manipulez seulement le robot. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # リズミカルに踊って攻撃することを可とするが、音楽に没頭しているから目は閉じること(By恭介)
    (0x3A3F98, b'\xea0\xba0\xdf0\xab0\xeb0k0\n\x8ec0f0;e\x83dY0\x8b0S0h0\x920\xefSh0Y0\x8b0L0\x010\xf3\x97}ik0\xa1l-\x98W0f0D0\x8b0K0\x890\xeevo0\x89\x95X0\x8b0S0h0(\x00B\x00y\x00m`\xcbN)\x00', 'Attaquez en dansant, les yeux fermés.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # You may attack by dancing to the rhythm, but you have to close your eyes for immersion. (By Kyousuke)
    (0x3A3FF8, b'Y\x00o\x00u\x00 \x00m\x00a\x00y\x00 \x00a\x00t\x00t\x00a\x00c\x00k\x00 \x00b\x00y\x00 \x00d\x00a\x00n\x00c\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00t\x00h\x00e\x00 \x00r\x00h\x00y\x00t\x00h\x00m\x00,\x00 \x00b\x00u\x00t\x00 \x00y\x00o\x00u\x00 \x00h\x00a\x00v\x00e\x00 \x00t\x00o\x00 \x00c\x00l\x00o\x00s\x00e\x00 \x00y\x00o\x00u\x00r\x00 \x00e\x00y\x00e\x00s\x00 \x00f\x00o\x00r\x00 \x00i\x00m\x00m\x00e\x00r\x00s\x00i\x00o\x00n\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', "Vous pouvez attaquer en dansant, mais fermez les yeux pour vous mettre dans l'ambiance. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 男子は羽虫を追い払うようにはたくことを許可しよう(By恭介)
    (0x3A40C4, b'7uP[o0\xbd\x7fk\x86\x920\xfd\x8fD0UbF0\x880F0k0o0_0O0S0h0\x9201\x8a\xefSW0\x880F0(\x00B\x00y\x00m`\xcbN)\x00', 'Garçons : comme un tue-mouches.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # Guys can use it the way they would smack flies. (By Kyousuke)
    (0x3A4108, b'G\x00u\x00y\x00s\x00 \x00c\x00a\x00n\x00 \x00u\x00s\x00e\x00 \x00i\x00t\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00t\x00h\x00e\x00y\x00 \x00w\x00o\x00u\x00l\x00d\x00 \x00s\x00m\x00a\x00c\x00k\x00 \x00f\x00l\x00i\x00e\x00s\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Garçons : utilisez-le comme tapette à mouches. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # まあ、指でっぽうで撃ってもいいだろ。子供もそうして遊ぶぐらいだ(By恭介)
    (0x3A4188, b'~0B0\x010\x07cg0c0}0F0g0\x83dc0f0\x820D0D0`0\x8d0\x020P[\x9bO\x820]0F0W0f0J\x90v0P0\x890D0`0(\x00B\x00y\x00m`\xcbN)\x00', 'Tirez avec le doigt, comme les gamins.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # It's okay to shoot the rubber band from your finger. Kids play like that all the time. (By Kyousuke)
    (0x3A41D8, b"I\x00t\x00'\x00s\x00 \x00o\x00k\x00a\x00y\x00 \x00t\x00o\x00 \x00s\x00h\x00o\x00o\x00t\x00 \x00t\x00h\x00e\x00 \x00r\x00u\x00b\x00b\x00e\x00r\x00 \x00b\x00a\x00n\x00d\x00 \x00f\x00r\x00o\x00m\x00 \x00y\x00o\x00u\x00r\x00 \x00f\x00i\x00n\x00g\x00e\x00r\x00.\x00 \x00K\x00i\x00d\x00s\x00 \x00p\x00l\x00a\x00y\x00 \x00l\x00i\x00k\x00e\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00l\x00l\x00 \x00t\x00h\x00e\x00 \x00t\x00i\x00m\x00e\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", "Vous pouvez lancer l'élastique avec le doigt. Les gamins font ça tout le temps. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 本当は人に向けちゃ危険なのでマネしないように(By恭介)
    (0x3A42A4, b',gS_o0\xbaNk0\x11TQ0a0\x830qSz\x96j0n0g0\xde0\xcd0W0j0D0\x880F0k0(\x00B\x00y\x00m`\xcbN)\x00', 'Ne visez personne en vrai !', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # It's actually dangerous to point fireworks at someone, don't try this at home. (By Kyousuke)
    (0x3A42E0, b"I\x00t\x00'\x00s\x00 \x00a\x00c\x00t\x00u\x00a\x00l\x00l\x00y\x00 \x00d\x00a\x00n\x00g\x00e\x00r\x00o\x00u\x00s\x00 \x00t\x00o\x00 \x00p\x00o\x00i\x00n\x00t\x00 \x00f\x00i\x00r\x00e\x00w\x00o\x00r\x00k\x00s\x00 \x00a\x00t\x00 \x00s\x00o\x00m\x00e\x00o\x00n\x00e\x00,\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00t\x00r\x00y\x00 \x00t\x00h\x00i\x00s\x00 \x00a\x00t\x00 \x00h\x00o\x00m\x00e\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", "Pointer des feux d'artifice sur quelqu'un est dangereux. Ne faites pas ça chez vous. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 組み立てて完成したら、ぶつけてよしとしよう。どうせ紙だしな(By恭介)
    (0x3A43A0, b'D}\x7f0\xcbzf0f0\x8c[\x10bW0_0\x890\x010v0d0Q0f0\x880W0h0W0\x880F0\x020i0F0[0\x19}`0W0j0(\x00B\x00y\x00m`\xcbN)\x00', 'Lancez après montage. Du papier !', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # Just go ahead and throw it after you're done folding it. It's just paper anyway. (By Kyousuke)
    (0x3A43E8, b"J\x00u\x00s\x00t\x00 \x00g\x00o\x00 \x00a\x00h\x00e\x00a\x00d\x00 \x00a\x00n\x00d\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00i\x00t\x00 \x00a\x00f\x00t\x00e\x00r\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00d\x00o\x00n\x00e\x00 \x00f\x00o\x00l\x00d\x00i\x00n\x00g\x00 \x00i\x00t\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00j\x00u\x00s\x00t\x00 \x00p\x00a\x00p\x00e\x00r\x00 \x00a\x00n\x00y\x00w\x00a\x00y\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", "Lancez-le une fois le pliage fini. Après tout, ce n'est que du papier. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 虫嫌いな女子に対しては効果的な武器だな(By恭介)
    (0x3A44A8, b'k\x86\xccZD0j0sYP[k0\xfe[W0f0o0\xb9R\x9cg\x84vj0fkhV`0j0(\x00B\x00y\x00m`\xcbN)\x00', 'Idéal contre qui hait ça !', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # It's a weapon of great potential against girls who hate bugs. (By Kyousuke)
    (0x3A44E0, b"I\x00t\x00'\x00s\x00 \x00a\x00 \x00w\x00e\x00a\x00p\x00o\x00n\x00 \x00o\x00f\x00 \x00g\x00r\x00e\x00a\x00t\x00 \x00p\x00o\x00t\x00e\x00n\x00t\x00i\x00a\x00l\x00 \x00a\x00g\x00a\x00i\x00n\x00s\x00t\x00 \x00g\x00i\x00r\x00l\x00s\x00 \x00w\x00h\x00o\x00 \x00h\x00a\x00t\x00e\x00 \x00b\x00u\x00g\x00s\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Arme redoutable contre les filles qui détestent les insectes. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # まあ、必死な時は乱舞もするだろう。舞わせてよしとする(By恭介)
    (0x3A4578, b'~0B0\x010\xc5_{kj0Bfo0qN\x1e\x82\x820Y0\x8b0`0\x8d0F0\x020\x1e\x82\x8f0[0f0\x880W0h0Y0\x8b0(\x00B\x00y\x00m`\xcbN)\x00', 'Faites-le voler en dernier recours.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # Well, if worse comes to worst, you may throw it too. I give the green light. (By Kyousuke)
    (0x3A45C0, b'W\x00e\x00l\x00l\x00,\x00 \x00i\x00f\x00 \x00w\x00o\x00r\x00s\x00e\x00 \x00c\x00o\x00m\x00e\x00s\x00 \x00t\x00o\x00 \x00w\x00o\x00r\x00s\x00t\x00,\x00 \x00y\x00o\x00u\x00 \x00m\x00a\x00y\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00i\x00t\x00 \x00t\x00o\x00o\x00.\x00 \x00I\x00 \x00g\x00i\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00g\x00r\x00e\x00e\x00n\x00 \x00l\x00i\x00g\x00h\x00t\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', "Vous pouvez aussi le lancer en dernier recours. J'autorise. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # ９９９９でカウントストップできたらその時点で相手の負けとする(By恭介)
    (0x3A4678, b'\x19\xff\x19\xff\x19\xff\x19\xffg0\xab0\xa60\xf30\xc80\xb90\xc80\xc30\xd70g0M0_0\x890]0n0Bf\xb9pg0\xf8vKbn0\xa0\x8cQ0h0Y0\x8b0(\x00B\x00y\x00m`\xcbN)\x00', 'À 9 999, vous gagnez la partie !', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # If you can count up to 9999, it's your victory. (By Kyousuke)
    (0x3A46C8, b"I\x00f\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00c\x00o\x00u\x00n\x00t\x00 \x00u\x00p\x00 \x00t\x00o\x00 \x009\x009\x009\x009\x00,\x00 \x00i\x00t\x00'\x00s\x00 \x00y\x00o\x00u\x00r\x00 \x00v\x00i\x00c\x00t\x00o\x00r\x00y\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", "Si vous comptez jusqu'à 9999, vous gagnez. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # ゾロ目が出たら相手が即死、としよう(By恭介)
    (0x3A4744, b'\xbe0\xed0\xeevL0\xfaQ_0\x890\xf8vKbL0sS{k\x010h0W0\x880F0(\x00B\x00y\x00m`\xcbN)\x00', 'Un double et il meurt !', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # Rolling the same numbers equals your opponent's death. (By Kyousuke)
    (0x3A4778, b"R\x00o\x00l\x00l\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00s\x00a\x00m\x00e\x00 \x00n\x00u\x00m\x00b\x00e\x00r\x00s\x00 \x00e\x00q\x00u\x00a\x00l\x00s\x00 \x00y\x00o\x00u\x00r\x00 \x00o\x00p\x00p\x00o\x00n\x00e\x00n\x00t\x00'\x00s\x00 \x00d\x00e\x00a\x00t\x00h\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", 'Si les dés font un double, votre adversaire meurt. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 叩くことを許可しよう。男子に対してだけは、本気で叩くことを許可する(By恭介)
    (0x3A4808, b'\xe9SO0S0h0\x9201\x8a\xefSW0\x880F0\x0207uP[k0\xfe[W0f0`0Q0o0\x010,g\x17lg0\xe9SO0S0h0\x9201\x8a\xefSY0\x8b0(\x00B\x00y\x00m`\xcbN)\x00', 'Ne frappez fort que les garçons.', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # I give permission to hit with the parasol. But you can only hit guys seriously. (By Kyousuke)
    (0x3A4858, b'I\x00 \x00g\x00i\x00v\x00e\x00 \x00p\x00e\x00r\x00m\x00i\x00s\x00s\x00i\x00o\x00n\x00 \x00t\x00o\x00 \x00h\x00i\x00t\x00 \x00w\x00i\x00t\x00h\x00 \x00t\x00h\x00e\x00 \x00p\x00a\x00r\x00a\x00s\x00o\x00l\x00.\x00 \x00B\x00u\x00t\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00h\x00i\x00t\x00 \x00g\x00u\x00y\x00s\x00 \x00s\x00e\x00r\x00i\x00o\x00u\x00s\x00l\x00y\x00.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00', 'Je permets les coups de parasol. On peut frapper fort sur les garçons seulement. (Kyousuke)', 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # 「おまんら、許さんぜよ！」と言ったら攻撃を許可しよう(By恭介)
    (0x3A4918, b'\x0c0J0~0\x930\x890\x0101\x8aU0\x930\\0\x880\x01\xff\r0h0\x00\x8ac0_0\x890;e\x83d\x9201\x8a\xefSW0\x880F0(\x00B\x00y\x00m`\xcbN)\x00', 'Dites « Je ne pardonne pas ! »', 'utf-16-le', 'Combat - remarques de Kyousuke JP', 'Steam 2932384'),
    # Before you attack, you must say ❝I will not forgive the lot of you!❞. (By Kyousuke)
    (0x3A4960, b"B\x00e\x00f\x00o\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00a\x00t\x00t\x00a\x00c\x00k\x00,\x00 \x00y\x00o\x00u\x00 \x00m\x00u\x00s\x00t\x00 \x00s\x00a\x00y\x00 \x00]'I\x00 \x00w\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00f\x00o\x00r\x00g\x00i\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00l\x00o\x00t\x00 \x00o\x00f\x00 \x00y\x00o\x00u\x00!\x00^'.\x00 \x00(\x00B\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00)\x00", "Avant d'attaquer, dites ❝Je ne pardonnerai à aucun de vous !❞. (Kyousuke)", 'utf-16-le', 'Combat - remarques de Kyousuke', 'Steam 2932384'),
    # Exit
    (0x3A516C, b'Exit', 'Quitter', 'utf-8', 'Menu système - Navigation', 'Steam 2932384'),
    # さて、どうしよう…。
    (0x3A517C, b'U0f0\x010i0F0W0\x880F0& \x020', 'Que faire…', 'utf-16-le', 'Baseball - composition de l’équipe JP', 'Steam 2932384'),
    # Now then, what should I do...
    (0x3A5194, b'N\x00o\x00w\x00 \x00t\x00h\x00e\x00n\x00,\x00 \x00w\x00h\x00a\x00t\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00I\x00 \x00d\x00o\x00.\x00.\x00.\x00', 'Alors, que faire…', 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # さて、どうしよう…。センターがいないから変則的でよくわからない…。
    (0x3A51D0, b'U0f0\x010i0F0W0\x880F0& \x020\xbb0\xf30\xbf0\xfc0L0D0j0D0K0\x890\tYGR\x84vg0\x880O0\x8f0K0\x890j0D0& \x020', 'Pas de champ centre… Que faire ?', 'utf-16-le', 'Baseball - composition de l’équipe JP', 'Steam 2932384'),
    # Now then, what should I do... We don't have anyone to play center field so it's rather tricky...
    (0x3A5218, b"N\x00o\x00w\x00 \x00t\x00h\x00e\x00n\x00,\x00 \x00w\x00h\x00a\x00t\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00I\x00 \x00d\x00o\x00.\x00.\x00.\x00 \x00W\x00e\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00h\x00a\x00v\x00e\x00 \x00a\x00n\x00y\x00o\x00n\x00e\x00 \x00t\x00o\x00 \x00p\x00l\x00a\x00y\x00 \x00c\x00e\x00n\x00t\x00e\x00r\x00 \x00f\x00i\x00e\x00l\x00d\x00 \x00s\x00o\x00 \x00i\x00t\x00'\x00s\x00 \x00r\x00a\x00t\x00h\x00e\x00r\x00 \x00t\x00r\x00i\x00c\x00k\x00y\x00.\x00.\x00.\x00", "Que faire… On n'a personne au champ centre, ça se complique…", 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # 変えるならこれが最後だ。このままでいくか慎重に決めよう。
    (0x3A52DC, b'\tYH0\x8b0j0\x890S0\x8c0L0\x00g\x8c_`0\x020S0n0~0~0g0D0O0K0Na\xcd\x91k0zl\x810\x880F0\x020', 'Dernière chance. Réfléchis…', 'utf-16-le', 'Baseball - composition de l’équipe JP', 'Steam 2932384'),
    # This is my last chance to make changes. I should decide this carefully.
    (0x3A5318, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00m\x00y\x00 \x00l\x00a\x00s\x00t\x00 \x00c\x00h\x00a\x00n\x00c\x00e\x00 \x00t\x00o\x00 \x00m\x00a\x00k\x00e\x00 \x00c\x00h\x00a\x00n\x00g\x00e\x00s\x00.\x00 \x00I\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00d\x00e\x00c\x00i\x00d\x00e\x00 \x00t\x00h\x00i\x00s\x00 \x00c\x00a\x00r\x00e\x00f\x00u\x00l\x00l\x00y\x00.\x00', "C'est ma dernière chance de changer l'équipe. Je dois bien réfléchir.", 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # さすが恭介。こんなに早くぱぱっと決めて、しかもちゃんと考えてある…。
    (0x3A53A8, b'U0Y0L0m`\xcbN\x020S0\x930j0k0\xe9eO0q0q0c0h0zl\x810f0\x010W0K0\x820a0\x830\x930h0\x03\x80H0f0B0\x8b0& \x020', 'Kyousuke a déjà pensé à tout…', 'utf-16-le', 'Baseball - composition de l’équipe JP', 'Steam 2932384'),
    # That's Kyousuke for you. He decided everything in an instant, and he certainly thought it through...
    (0x3A53F0, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00 \x00f\x00o\x00r\x00 \x00y\x00o\x00u\x00.\x00 \x00H\x00e\x00 \x00d\x00e\x00c\x00i\x00d\x00e\x00d\x00 \x00e\x00v\x00e\x00r\x00y\x00t\x00h\x00i\x00n\x00g\x00 \x00i\x00n\x00 \x00a\x00n\x00 \x00i\x00n\x00s\x00t\x00a\x00n\x00t\x00,\x00 \x00a\x00n\x00d\x00 \x00h\x00e\x00 \x00c\x00e\x00r\x00t\x00a\x00i\x00n\x00l\x00y\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00t\x00 \x00i\x00t\x00 \x00t\x00h\x00r\x00o\x00u\x00g\x00h\x00.\x00.\x00.\x00", "C'est bien Kyousuke. Il a tout décidé en un instant, et il a pensé à tout…", 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # 鉄壁の内野陣だ…。って、単に自分を囲んでほしいだけのポジションじゃん！
    (0x3A54C0, b'D\x92\xc1Xn0\x85Q\xce\x91c\x96`0& \x020c0f0\x010XSk0\xea\x81\x06R\x920\xf2V\x930g0{0W0D0`0Q0n0\xdd0\xb80\xb70\xe70\xf30X0\x830\x930\x01\xff', 'Elle veut juste être au centre !', 'utf-16-le', 'Baseball - composition de l’équipe JP', 'Steam 2932384'),
    # An impenetrable formation... Wait, she just wants everyone around herself!
    (0x3A5508, b'A\x00n\x00 \x00i\x00m\x00p\x00e\x00n\x00e\x00t\x00r\x00a\x00b\x00l\x00e\x00 \x00f\x00o\x00r\x00m\x00a\x00t\x00i\x00o\x00n\x00.\x00.\x00.\x00 \x00W\x00a\x00i\x00t\x00,\x00 \x00s\x00h\x00e\x00 \x00j\x00u\x00s\x00t\x00 \x00w\x00a\x00n\x00t\x00s\x00 \x00e\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00 \x00a\x00r\x00o\x00u\x00n\x00d\x00 \x00h\x00e\x00r\x00s\x00e\x00l\x00f\x00!\x00', 'Une formation impénétrable… Attends, elle veut juste être au milieu !', 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # お、意外にまともだ。…って、真人がふたりもいるじゃん！
    (0x3A55A0, b'J0\x010\x0fa\x16Yk0~0h0\x820`0\x020& c0f0\x010\x1fw\xbaNL0u0_0\x8a0\x820D0\x8b0X0\x830\x930\x01\xff', 'Quoi ? Deux Masato !', 'utf-16-le', 'Baseball - composition de l’équipe JP', 'Steam 2932384'),
    # Wow, that's actually not bad at all... Wait, there are two Masatos!
    (0x3A55D8, b"W\x00o\x00w\x00,\x00 \x00t\x00h\x00a\x00t\x00'\x00s\x00 \x00a\x00c\x00t\x00u\x00a\x00l\x00l\x00y\x00 \x00n\x00o\x00t\x00 \x00b\x00a\x00d\x00 \x00a\x00t\x00 \x00a\x00l\x00l\x00.\x00.\x00.\x00 \x00W\x00a\x00i\x00t\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00a\x00r\x00e\x00 \x00t\x00w\x00o\x00 \x00M\x00a\x00s\x00a\x00t\x00o\x00s\x00!\x00", "C'est pas mal du tout… Attends, il y a deux Masato !", 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # 異世界だ…。
    (0x3A5660, b'pu\x16NLu`0& \x020', 'Où ça…', 'utf-16-le', 'Baseball - composition de l’équipe JP', 'Steam 2932384'),
    # What sort of parallel world is that...
    (0x3A5670, b'W\x00h\x00a\x00t\x00 \x00s\x00o\x00r\x00t\x00 \x00o\x00f\x00 \x00p\x00a\x00r\x00a\x00l\x00l\x00e\x00l\x00 \x00w\x00o\x00r\x00l\x00d\x00 \x00i\x00s\x00 \x00t\x00h\x00a\x00t\x00.\x00.\x00.\x00', "C'est quoi, ce monde parallèle…", 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # 可能でもお断りします…。
    (0x3A56E0, b'\xefS\xfd\x80g0\x820J0\xade\x8a0W0~0Y0& \x020', 'Non merci…', 'utf-16-le', 'Baseball - composition de l’équipe JP', 'Steam 2932384'),
    # Rejected on the grounds of plain impossibility...
    (0x3A5700, b'R\x00e\x00j\x00e\x00c\x00t\x00e\x00d\x00 \x00o\x00n\x00 \x00t\x00h\x00e\x00 \x00g\x00r\x00o\x00u\x00n\x00d\x00s\x00 \x00o\x00f\x00 \x00p\x00l\x00a\x00i\x00n\x00 \x00i\x00m\x00p\x00o\x00s\x00s\x00i\x00b\x00i\x00l\x00i\x00t\x00y\x00.\x00.\x00.\x00', "Refusé. C'est tout simplement impossible…", 'utf-16-le', 'Baseball - composition de l’équipe', 'Steam 2932384'),
    # 彼らは誰に何を問いかけているのだろう…。
    (0x3A5764, b'|_\x890o0\xb0\x8ak0UO\x920OUD0K0Q0f0D0\x8b0n0`0\x8d0F0& \x020', 'Qui demande quoi ?', 'utf-16-le', 'Baseball - composition de l’équipe JP', 'Steam 2932384'),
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
    (0x3A5C40, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'Y\x00o\x00u\x00 \x00o\x00n\x00l\x00y\x00 \x00g\x00a\x00v\x00e\x00 \x00m\x00e\x00 \x00t\x00h\x00e\x00 \x00p\x00l\x00a\x00t\x00e\x00!\x00^'", "`Élève@❝J'ai juste une assiette !❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, you only gave me the plate!❞
    (0x3A5CC0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00y\x00o\x00u\x00 \x00o\x00n\x00l\x00y\x00 \x00g\x00a\x00v\x00e\x00 \x00m\x00e\x00 \x00t\x00h\x00e\x00 \x00p\x00l\x00a\x00t\x00e\x00!\x00^'", "`Élève@❝Hé, j'ai juste une assiette !❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Is that a cabbage special!?❞
    (0x3A5D48, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00 \x00c\x00a\x00b\x00b\x00a\x00g\x00e\x00 \x00s\x00p\x00e\x00c\x00i\x00a\x00l\x00!\x00?\x00^'", "`Élève@❝C'est le menu spécial chou ?❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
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
    (0x3A6268, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00o\x00n\x00 \x00i\x00t\x00!\x00^'", "`Élève@❝Il n'y a que de la gelée !❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, there's only jelly on it!❞
    (0x3A62E8, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00o\x00n\x00 \x00i\x00t\x00!\x00^'", "`Élève@❝Hé, il n'y a que de la gelée !❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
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
    (0x3A68F8, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00s\x00 \x00t\x00h\x00i\x00s\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00c\x00o\x00r\x00r\x00e\x00c\x00t\x00.\x00.\x00.\x00?\x00^'", "`Élève@❝C'est bien ça… ?❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Isn't there something wrong with this?❞
    (0x3A6980, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00w\x00r\x00o\x00n\x00g\x00 \x00w\x00i\x00t\x00h\x00 \x00t\x00h\x00i\x00s\x00?\x00^'", '`Élève@❝Il y a pas une erreur ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, isn't there something wrong with this?❞
    (0x3A6A20, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00i\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00w\x00r\x00o\x00n\x00g\x00 \x00w\x00i\x00t\x00h\x00 \x00t\x00h\x00i\x00s\x00?\x00^'", '`Élève@❝Hé, il y a pas une erreur ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey! It's totally not right!❞
    (0x3A6AD0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00!\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00n\x00o\x00t\x00 \x00r\x00i\x00g\x00h\x00t\x00!\x00^'", "`Élève@❝Hé ! C'est pas du tout ça !❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, what the hell is this!?❞
    (0x3A6B90, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00w\x00h\x00a\x00t\x00 \x00t\x00h\x00e\x00 \x00h\x00e\x00l\x00l\x00 \x00i\x00s\x00 \x00t\x00h\x00i\x00s\x00!\x00?\x00^'", "`Élève@❝Hé, c'est quoi ça ?❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, what kind of joke is that!?❞
    (0x3A6BF0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00w\x00h\x00a\x00t\x00 \x00k\x00i\x00n\x00d\x00 \x00o\x00f\x00 \x00j\x00o\x00k\x00e\x00 \x00i\x00s\x00 \x00t\x00h\x00a\x00t\x00!\x00?\x00^'", "`Élève@❝Hé, c'est une blague ?❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝You didn't put anything on it...❞
    (0x3A6C80, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'Y\x00o\x00u\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00p\x00u\x00t\x00 \x00a\x00n\x00y\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00n\x00 \x00i\x00t\x00.\x00.\x00.\x00^'", '`Élève@❝Le plateau est vide…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝You didn't put anything on it...?❞
    (0x3A6D18, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'Y\x00o\x00u\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00p\x00u\x00t\x00 \x00a\x00n\x00y\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00n\x00 \x00i\x00t\x00.\x00.\x00.\x00?\x00^'", '`Élève@❝Le plateau est vide… ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝There's no onigiri...❞
    (0x3A6DB0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00o\x00n\x00i\x00g\x00i\x00r\x00i\x00.\x00.\x00.\x00^'", "`Élève@❝Il manque l'onigiri…❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Where's my miso soup?❞
    (0x3A6E30, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00m\x00y\x00 \x00m\x00i\x00s\x00o\x00 \x00s\x00o\x00u\x00p\x00?\x00^'", '`Élève@❝Où est ma soupe miso ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝There's no miso soup...❞
    (0x3A6EB0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00m\x00i\x00s\x00o\x00 \x00s\x00o\x00u\x00p\x00.\x00.\x00.\x00^'", '`Élève@❝Il manque la soupe miso…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝There's no jelly...❞
    (0x3A6F30, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00j\x00e\x00l\x00l\x00y\x00.\x00.\x00.\x00^'", '`Élève@❝Il manque la gelée…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Where's my jelly?❞
    (0x3A6FA8, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00m\x00y\x00 \x00j\x00e\x00l\x00l\x00y\x00?\x00^'", '`Élève@❝Où est ma gelée ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝There's no jelly... I didn't really want it, though.❞
    (0x3A7038, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00n\x00o\x00 \x00j\x00e\x00l\x00l\x00y\x00.\x00.\x00.\x00 \x00I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00w\x00a\x00n\x00t\x00 \x00i\x00t\x00,\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00.\x00^'", "`Élève@❝Pas de gelée… Ça tombe bien, j'en voulais pas.❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝I can't eat all this miso soup...❞
    (0x3A7100, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00e\x00a\x00t\x00 \x00a\x00l\x00l\x00 \x00t\x00h\x00i\x00s\x00 \x00m\x00i\x00s\x00o\x00 \x00s\x00o\x00u\x00p\x00.\x00.\x00.\x00^'", '`Élève@❝Je peux pas boire toute cette soupe miso…❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Is this croquette a bonus!?❞
    (0x3A7198, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00s\x00 \x00t\x00h\x00i\x00s\x00 \x00c\x00r\x00o\x00q\x00u\x00e\x00t\x00t\x00e\x00 \x00a\x00 \x00b\x00o\x00n\x00u\x00s\x00!\x00?\x00^'", '`Élève@❝La croquette est en plus ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝I didn't order a cutlet...❞
    (0x3A7228, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00o\x00r\x00d\x00e\x00r\x00 \x00a\x00 \x00c\x00u\x00t\x00l\x00e\x00t\x00.\x00.\x00.\x00^'", "`Élève@❝J'ai pas commandé d'escalope…❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝What's that cutlet for!?❞
    (0x3A72B0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00a\x00t\x00'\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00c\x00u\x00t\x00l\x00e\x00t\x00 \x00f\x00o\x00r\x00!\x00?\x00^'", '`Élève@❝Pourquoi cette escalope ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Why did you give me a cutlet...?❞
    (0x3A7338, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00y\x00 \x00d\x00i\x00d\x00 \x00y\x00o\x00u\x00 \x00g\x00i\x00v\x00e\x00 \x00m\x00e\x00 \x00a\x00 \x00c\x00u\x00t\x00l\x00e\x00t\x00.\x00.\x00.\x00?\x00^'", '`Élève@❝Pourquoi me donner une escalope… ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝When did I ask for fried prawns?❞
    (0x3A73D0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00e\x00n\x00 \x00d\x00i\x00d\x00 \x00I\x00 \x00a\x00s\x00k\x00 \x00f\x00o\x00r\x00 \x00f\x00r\x00i\x00e\x00d\x00 \x00p\x00r\x00a\x00w\x00n\x00s\x00?\x00^'", "`Élève@❝J'ai commandé des crevettes panées, moi ?❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝I didn't order fries?❞
    (0x3A7468, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00o\x00r\x00d\x00e\x00r\x00 \x00f\x00r\x00i\x00e\x00s\x00?\x00^'", "`Élève@❝J'ai pas demandé de frites.❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Onigiri with cabbage?❞
    (0x3A74E0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'O\x00n\x00i\x00g\x00i\x00r\x00i\x00 \x00w\x00i\x00t\x00h\x00 \x00c\x00a\x00b\x00b\x00a\x00g\x00e\x00?\x00^'", '`Élève@❝Un onigiri au chou ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Thank you.❞
    (0x3A754C, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00a\x00n\x00k\x00 \x00y\x00o\x00u\x00.\x00^'", '`Élève@❝Merci.❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝There's only jelly...❞
    (0x3A75B8, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00j\x00e\x00l\x00l\x00y\x00.\x00.\x00.\x00^'", "`Élève@❝Il n'y a que de la gelée…❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Why is there nothing but jelly?❞
    (0x3A7638, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00y\x00 \x00i\x00s\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00n\x00o\x00t\x00h\x00i\x00n\x00g\x00 \x00b\x00u\x00t\x00 \x00j\x00e\x00l\x00l\x00y\x00?\x00^'", '`Élève@❝Pourquoi que de la gelée ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Should the jelly really be there?❞
    (0x3A76C8, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'S\x00h\x00o\x00u\x00l\x00d\x00 \x00t\x00h\x00e\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00b\x00e\x00 \x00t\x00h\x00e\x00r\x00e\x00?\x00^'", '`Élève@❝La gelée est censée être là ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Is that a jelly special...?❞
    (0x3A7758, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00s\x00p\x00e\x00c\x00i\x00a\x00l\x00.\x00.\x00.\x00?\x00^'", "`Élève@❝C'est le menu spécial gelée… ?❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝I'd never order something so high on calories!?❞
    (0x3A77F0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'I\x00'\x00d\x00 \x00n\x00e\x00v\x00e\x00r\x00 \x00o\x00r\x00d\x00e\x00r\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00s\x00o\x00 \x00h\x00i\x00g\x00h\x00 \x00o\x00n\x00 \x00c\x00a\x00l\x00o\x00r\x00i\x00e\x00s\x00!\x00?\x00^'", '`Élève@❝Je commanderais jamais un truc aussi calorique !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝That's not even a lunch set!❞
    (0x3A78A0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00a\x00t\x00'\x00s\x00 \x00n\x00o\x00t\x00 \x00e\x00v\x00e\x00n\x00 \x00a\x00 \x00l\x00u\x00n\x00c\x00h\x00 \x00s\x00e\x00t\x00!\x00^'", "`Élève@❝C'est même pas un menu !❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝This isn't even a lunch set!❞
    (0x3A7900, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00i\x00s\x00 \x00i\x00s\x00n\x00'\x00t\x00 \x00e\x00v\x00e\x00n\x00 \x00a\x00 \x00l\x00u\x00n\x00c\x00h\x00 \x00s\x00e\x00t\x00!\x00^'", "`Élève@❝C'est même pas un menu !❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝What's with this weird combination!?❞
    (0x3A7990, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00a\x00t\x00'\x00s\x00 \x00w\x00i\x00t\x00h\x00 \x00t\x00h\x00i\x00s\x00 \x00w\x00e\x00i\x00r\x00d\x00 \x00c\x00o\x00m\x00b\x00i\x00n\x00a\x00t\x00i\x00o\x00n\x00!\x00?\x00^'", "`Élève@❝C'est quoi ce mélange bizarre ?❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝How can you even serve this with a straight face...❞
    (0x3A7A38, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00o\x00w\x00 \x00c\x00a\x00n\x00 \x00y\x00o\x00u\x00 \x00e\x00v\x00e\x00n\x00 \x00s\x00e\x00r\x00v\x00e\x00 \x00t\x00h\x00i\x00s\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00 \x00s\x00t\x00r\x00a\x00i\x00g\x00h\x00t\x00 \x00f\x00a\x00c\x00e\x00.\x00.\x00.\x00^'", '`Élève@❝Comment tu peux servir ça sans rire… ?❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝This is a mess!❞
    (0x3A7AF0, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00a\x00 \x00m\x00e\x00s\x00s\x00!\x00^'", '`Élève@❝Quel bazar !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Female Student@❝Hey... I really hope it's a joke...❞
    (0x3A7B70, b"`\x00F\x00e\x00m\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00.\x00.\x00.\x00 \x00I\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00h\x00o\x00p\x00e\x00 \x00i\x00t\x00'\x00s\x00 \x00a\x00 \x00j\x00o\x00k\x00e\x00.\x00.\x00.\x00^'", "`Élève@❝Dis… J'espère que c'est une blague.❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝There's only rice!❞
    (0x3A7CC0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00r\x00i\x00c\x00e\x00!\x00^'", "`Élève@❝Il n'y a que du riz !❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Hey, there's only rice!❞
    (0x3A7D30, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'H\x00e\x00y\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00r\x00i\x00c\x00e\x00!\x00^'", "`Élève@❝Hé, il n'y a que du riz !❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝What am I supposed to do with jelly and rice!?❞
    (0x3A7DB8, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'W\x00h\x00a\x00t\x00 \x00a\x00m\x00 \x00I\x00 \x00s\x00u\x00p\x00p\x00o\x00s\x00e\x00d\x00 \x00t\x00o\x00 \x00d\x00o\x00 \x00w\x00i\x00t\x00h\x00 \x00j\x00e\x00l\x00l\x00y\x00 \x00a\x00n\x00d\x00 \x00r\x00i\x00c\x00e\x00!\x00?\x00^'", "`Élève@❝Qu'est-ce que je fais avec du riz et de la gelée ?❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Croquette curry, how lucky!❞
    (0x3A7EA0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'C\x00r\x00o\x00q\x00u\x00e\x00t\x00t\x00e\x00 \x00c\x00u\x00r\x00r\x00y\x00,\x00 \x00h\x00o\x00w\x00 \x00l\x00u\x00c\x00k\x00y\x00!\x00^'", '`Élève@❝Curry aux croquettes, super !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Cutlet curry, how lucky!❞
    (0x3A7F28, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'C\x00u\x00t\x00l\x00e\x00t\x00 \x00c\x00u\x00r\x00r\x00y\x00,\x00 \x00h\x00o\x00w\x00 \x00l\x00u\x00c\x00k\x00y\x00!\x00^'", "`Élève@❝Curry à l'escalope, super !❞", 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Fried prawn curry, how lucky!❞
    (0x3A7FB0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'F\x00r\x00i\x00e\x00d\x00 \x00p\x00r\x00a\x00w\x00n\x00 \x00c\x00u\x00r\x00r\x00y\x00,\x00 \x00h\x00o\x00w\x00 \x00l\x00u\x00c\x00k\x00y\x00!\x00^'", '`Élève@❝Curry aux crevettes, chouette !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Assorted curry, how lucky!❞
    (0x3A8040, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'A\x00s\x00s\x00o\x00r\x00t\x00e\x00d\x00 \x00c\x00u\x00r\x00r\x00y\x00,\x00 \x00h\x00o\x00w\x00 \x00l\x00u\x00c\x00k\x00y\x00!\x00^'", '`Élève@❝Curry aux fritures, super !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # `Male Student@❝Cabbage doesn't go well with curry!❞
    (0x3A80D0, b"`\x00M\x00a\x00l\x00e\x00 \x00S\x00t\x00u\x00d\x00e\x00n\x00t\x00@\x00]'C\x00a\x00b\x00b\x00a\x00g\x00e\x00 \x00d\x00o\x00e\x00s\x00n\x00'\x00t\x00 \x00g\x00o\x00 \x00w\x00e\x00l\x00l\x00 \x00w\x00i\x00t\x00h\x00 \x00c\x00u\x00r\x00r\x00y\x00!\x00^'", '`Élève@❝Le chou ne va pas avec le curry !❞', 'utf-16-le', 'Mini-jeux FR', 'Steam 2932384'),
    # Are you sure you want to end practice?
    (0x3A8430, b'Are you sure you want to end practice?', "Terminer l'entraînement ?", 'utf-8', 'Baseball - sortie', 'Steam 2932384'),
    # 練習を終了してもよろしいですか？
    (0x3A8458, b'\xe7\xb7\xb4\xe7\xbf\x92\xe3\x82\x92\xe7\xb5\x82\xe4\xba\x86\xe3\x81\x97\xe3\x81\xa6\xe3\x82\x82\xe3\x82\x88\xe3\x82\x8d\xe3\x81\x97\xe3\x81\x84\xe3\x81\xa7\xe3\x81\x99\xe3\x81\x8b\xef\xbc\x9f', 'Fin de la séance ?', 'utf-8', 'Baseball JP', 'Steam 2932384'),
    # `Kyousuke@❝Here we go!❞
    (0x3A8498, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'H\x00e\x00r\x00e\x00 \x00w\x00e\x00 \x00g\x00o\x00!\x00^'", '`Kyousuke@❝En avant !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「しまっていくぞ！」
    (0x3A84C8, b'`\x00m`\xcbN@\x00\x0c0W0~0c0f0D0O0^0\x01\xff\r0', '`Kyo@❝Allez !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Then, let's start!❞
    (0x3A84E8, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'T\x00h\x00e\x00n\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00s\x00t\x00a\x00r\x00t\x00!\x00^'", '`Kyousuke@❝On commence !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「じゃあ、始めるぞ！」
    (0x3A8528, b'`\x00m`\xcbN@\x00\x0c0X0\x830B0\x010\xcbY\x810\x8b0^0\x01\xff\r0', '`Kyo@❝Allons-y❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Batting exercise, start!❞
    (0x3A8548, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'B\x00a\x00t\x00t\x00i\x00n\x00g\x00 \x00e\x00x\x00e\x00r\x00c\x00i\x00s\x00e\x00,\x00 \x00s\x00t\x00a\x00r\x00t\x00!\x00^'", '`Kyousuke@❝À vos battes !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「練習開始だ！」
    (0x3A8594, b'`\x00m`\xcbN@\x00\x0c0\xf4}\xd2\x7f\x8b\x95\xcbY`0\x01\xff\r0', '`Kyo@❝Go !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Batting and defense practice, start!❞
    (0x3A85B0, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'B\x00a\x00t\x00t\x00i\x00n\x00g\x00 \x00a\x00n\x00d\x00 \x00d\x00e\x00f\x00e\x00n\x00s\x00e\x00 \x00p\x00r\x00a\x00c\x00t\x00i\x00c\x00e\x00,\x00 \x00s\x00t\x00a\x00r\x00t\x00!\x00^'", "`Kyousuke@❝Batte et défense, c'est parti !❞", 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「バッティングと守備練習スタートだ！」
    (0x3A8614, b'`\x00m`\xcbN@\x00\x0c0\xd00\xc30\xc60\xa30\xf30\xb00h0\x88[\x99P\xf4}\xd2\x7f\xb90\xbf0\xfc0\xc80`0\x01\xff\r0', '`Kyo@❝Batte et défense !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝There's still some time until the game, but don't get careless!❞
    (0x3A8648, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00s\x00t\x00i\x00l\x00l\x00 \x00s\x00o\x00m\x00e\x00 \x00t\x00i\x00m\x00e\x00 \x00u\x00n\x00t\x00i\x00l\x00 \x00t\x00h\x00e\x00 \x00g\x00a\x00m\x00e\x00,\x00 \x00b\x00u\x00t\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00g\x00e\x00t\x00 \x00c\x00a\x00r\x00e\x00l\x00e\x00s\x00s\x00!\x00^'", "`Kyousuke@❝Le match n'est pas pour tout de suite. Restez concentrés !❞", 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「試合までまだあるが、気を抜くなよ！」
    (0x3A86E0, b'`\x00m`\xcbN@\x00\x0c0f\x8a\x08T~0g0~0`0B0\x8b0L0\x010\x17l\x920\x9cbO0j0\x880\x01\xff\r0', '`Kyo@❝Concentration !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝It's almost time for the game, put your spirit into it!❞
    (0x3A8710, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'I\x00t\x00'\x00s\x00 \x00a\x00l\x00m\x00o\x00s\x00t\x00 \x00t\x00i\x00m\x00e\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00e\x00 \x00g\x00a\x00m\x00e\x00,\x00 \x00p\x00u\x00t\x00 \x00y\x00o\x00u\x00r\x00 \x00s\x00p\x00i\x00r\x00i\x00t\x00 \x00i\x00n\x00t\x00o\x00 \x00i\x00t\x00!\x00^'", "`Kyousuke@❝Le match approche. Donnez tout à l'entraînement !❞", 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「試合はもうすぐだ。しまっていくぞ！」
    (0x3A8798, b'`\x00m`\xcbN@\x00\x0c0f\x8a\x08To0\x820F0Y0P0`0\x020W0~0c0f0D0O0^0\x01\xff\r0', '`Kyo@❝Match en vue !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝The game is tomorrow, Riki, let loose the dogs of war!❞
    (0x3A87C8, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'T\x00h\x00e\x00 \x00g\x00a\x00m\x00e\x00 \x00i\x00s\x00 \x00t\x00o\x00m\x00o\x00r\x00r\x00o\x00w\x00,\x00 \x00R\x00i\x00k\x00i\x00,\x00 \x00l\x00e\x00t\x00 \x00l\x00o\x00o\x00s\x00e\x00 \x00t\x00h\x00e\x00 \x00d\x00o\x00g\x00s\x00 \x00o\x00f\x00 \x00w\x00a\x00r\x00!\x00^'", "`Kyousuke@❝Le match est demain, Riki. Donne tout ce que t'as !❞", 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「明日は試合だ、理樹、しまっていくぞって声を掛けろ！」
    (0x3A8850, b'`\x00m`\xcbN@\x00\x0c0\x0ef\xe5eo0f\x8a\x08T`0\x010\x06t9j\x010W0~0c0f0D0O0^0c0f0\xf0X\x920\x9bcQ0\x8d0\x01\xff\r0', '`Kyo@❝Demain, le match, Riki !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Resuming practice!❞
    (0x3A8890, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'R\x00e\x00s\x00u\x00m\x00i\x00n\x00g\x00 \x00p\x00r\x00a\x00c\x00t\x00i\x00c\x00e\x00!\x00^'", '`Kyousuke@❝On reprend !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「練習再開だ！」
    (0x3A88D0, b'`\x00m`\xcbN@\x00\x0c0\xf4}\xd2\x7f\x8dQ\x8b\x95`0\x01\xff\r0', '`Kyo@❝Reprise❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, let's take a break.❞
    (0x3A88F0, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00t\x00a\x00k\x00e\x00 \x00a\x00 \x00b\x00r\x00e\x00a\x00k\x00.\x00^'", '`Kyousuke@❝Bon, on fait une pause.❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「よし、いったん休憩にしよう」
    (0x3A8940, b'`\x00m`\xcbN@\x00\x0c0\x880W0\x010D0c0_0\x930\x11O\xa9ak0W0\x880F0\r0', '`Kyo@❝Une pause !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, let's take a break here.❞
    (0x3A8968, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00t\x00a\x00k\x00e\x00 \x00a\x00 \x00b\x00r\x00e\x00a\x00k\x00 \x00h\x00e\x00r\x00e\x00.\x00^'", '`Kyousuke@❝Bon, faisons une pause ici.❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「よし、ここらで休憩にしよう」
    (0x3A89C0, b'`\x00m`\xcbN@\x00\x0c0\x880W0\x010S0S0\x890g0\x11O\xa9ak0W0\x880F0\r0', '`Kyo@❝On souffle !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, let's call it a day here.❞
    (0x3A89E8, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00c\x00a\x00l\x00l\x00 \x00i\x00t\x00 \x00a\x00 \x00d\x00a\x00y\x00 \x00h\x00e\x00r\x00e\x00.\x00^'", "`Kyousuke@❝On arrête là pour aujourd'hui.❞", 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「よし、今日はこのくらいにしておこう」
    (0x3A8A44, b'`\x00m`\xcbN@\x00\x0c0\x880W0\x010\xcaN\xe5eo0S0n0O0\x890D0k0W0f0J0S0F0\r0', '`Kyo@❝On arrête là !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, that was a good sweat, let's end it here.❞
    (0x3A8A78, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00t\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00a\x00 \x00g\x00o\x00o\x00d\x00 \x00s\x00w\x00e\x00a\x00t\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00e\x00n\x00d\x00 \x00i\x00t\x00 \x00h\x00e\x00r\x00e\x00.\x00^'", "`Kyousuke@❝On a bien transpiré. On va s'arrêter là.❞", 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「よし、終わろう。いい汗かいたな」
    (0x3A8AF4, b'`\x00m`\xcbN@\x00\x0c0\x880W0\x010B}\x8f0\x8d0F0\x020D0D0WlK0D0_0j0\r0', '`Kyo@❝Bien joué !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, that's enough for today❞
    (0x3A8B20, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00t\x00h\x00a\x00t\x00'\x00s\x00 \x00e\x00n\x00o\x00u\x00g\x00h\x00 \x00f\x00o\x00r\x00 \x00t\x00o\x00d\x00a\x00y\x00^'", "`Kyousuke@❝Ça suffit pour aujourd'hui.❞", 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「よし、今日はここまでだ」
    (0x3A8B78, b'`\x00m`\xcbN@\x00\x0c0\x880W0\x010\xcaN\xe5eo0S0S0~0g0`0\r0', '`Kyo@❝Ça suffit !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, let's end it here. We really have been getting better by the day.❞
    (0x3A8BA0, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00l\x00e\x00t\x00'\x00s\x00 \x00e\x00n\x00d\x00 \x00i\x00t\x00 \x00h\x00e\x00r\x00e\x00.\x00 \x00W\x00e\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00h\x00a\x00v\x00e\x00 \x00b\x00e\x00e\x00n\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00b\x00e\x00t\x00t\x00e\x00r\x00 \x00b\x00y\x00 \x00t\x00h\x00e\x00 \x00d\x00a\x00y\x00.\x00^'", "`Kyousuke@❝Bon, on s'arrête là. On progresse de jour en jour, ça se voit.❞", 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「よし、終わろう。日に日によくなっていくじゃないか、さすがだな」
    (0x3A8C50, b'`\x00m`\xcbN@\x00\x0c0\x880W0\x010B}\x8f0\x8d0F0\x020\xe5ek0\xe5ek0\x880O0j0c0f0D0O0X0\x830j0D0K0\x010U0Y0L0`0j0\r0', '`Kyo@❝On arrête. Quel progrès !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Aight, over here next!❞
    (0x3A8CA0, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'A\x00i\x00g\x00h\x00t\x00,\x00 \x00o\x00v\x00e\x00r\x00 \x00h\x00e\x00r\x00e\x00 \x00n\x00e\x00x\x00t\x00!\x00^'", '`Kyousuke@❝Bon, par ici ensuite !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「よし、次はこっちだ！」
    (0x3A8CE8, b'`\x00m`\xcbN@\x00\x0c0\x880W0\x010!ko0S0c0a0`0\x01\xff\r0', '`Kyo@❝Par ici !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Riki, this way now!❞
    (0x3A8D10, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'R\x00i\x00k\x00i\x00,\x00 \x00t\x00h\x00i\x00s\x00 \x00w\x00a\x00y\x00 \x00n\x00o\x00w\x00!\x00^'", '`Kyousuke@❝Par ici, Riki !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「理樹、今度はこっちだ！」
    (0x3A8D50, b'`\x00m`\xcbN@\x00\x0c0\x06t9j\x010\xcaN\xa6^o0S0c0a0`0\x01\xff\r0', '`Kyo@❝Ici, Riki❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kyousuke@❝Here next, Riki!❞
    (0x3A8D74, b"`\x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00@\x00]'H\x00e\x00r\x00e\x00 \x00n\x00e\x00x\x00t\x00,\x00 \x00R\x00i\x00k\x00i\x00!\x00^'", '`Kyousuke@❝Ici, Riki !❞', 'utf-16-le', 'Baseball - entrainement', 'Steam 2932384'),
    # `恭介@「理樹、次はここだ！」
    (0x3A8DB0, b'`\x00m`\xcbN@\x00\x0c0\x06t9j\x010!ko0S0S0`0\x01\xff\r0', '`Kyo@❝Ici !❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # Is, isn't Rin looking different from usual!?
    (0x3A8DD0, b"I\x00s\x00,\x00 \x00i\x00s\x00n\x00'\x00t\x00 \x00R\x00i\x00n\x00 \x00l\x00o\x00o\x00k\x00i\x00n\x00g\x00 \x00d\x00i\x00f\x00f\x00e\x00r\x00e\x00n\x00t\x00 \x00f\x00r\x00o\x00m\x00 \x00u\x00s\x00u\x00a\x00l\x00!\x00?\x00", "Rin n'a pas l'air comme d'habitude !?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「な、なんだ！？　鈴の様子がいつもと違うぞ！？」
    (0x3A8E2C, b'\x0c0j0\x010j0\x930`0\x01\xff\x1f\xff\x0004\x92n0\xd8iP[L0D0d0\x820h0U\x90F0^0\x01\xff\x1f\xff\r0', 'Rin a changé, non !?', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # S, she...
    (0x3A8E60, b'S\x00,\x00 \x00s\x00h\x00e\x00.\x00.\x00.\x00', 'E-elle…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こ、こいつは…」
    (0x3A8E74, b'\x0c0S0\x010S0D0d0o0& \r0', 'E-elle…', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Riki@❝Whoa, are you okay!?❞
    (0x3A8E88, b"`\x00R\x00i\x00k\x00i\x00@\x00]'W\x00h\x00o\x00a\x00,\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00o\x00k\x00a\x00y\x00!\x00?\x00^'", '`Riki@❝Hé, ça va !?❞', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # `理樹@「うわっ、だいじょうぶ！？」
    (0x3A8EC4, b'`\x00\x06t9j@\x00\x0c0F0\x8f0c0\x010`0D0X0\x870F0v0\x01\xff\x1f\xff\r0', '`Riki@❝Ça va !?❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Komari@❝It hurts, but I'm okay～.❞
    (0x3A8EF0, b"`\x00K\x00o\x00m\x00a\x00r\x00i\x00@\x00]'I\x00t\x00 \x00h\x00u\x00r\x00t\x00s\x00,\x00 \x00b\x00u\x00t\x00 \x00I\x00'\x00m\x00 \x00o\x00k\x00a\x00y\x00^\xff.\x00^'", "`Komari@❝J'ai mal, mais ça va…❞", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # `小毬@「痛いけどだいじょうぶ～」
    (0x3A8F38, b'`\x00\x0f\\\xeck@\x00\x0c0\xdbuD0Q0i0`0D0X0\x870F0v0^\xff\r0', '`Komari@❝Ça va…❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # Fortunately she didn't seem to be hurt.
    (0x3A8F60, b"F\x00o\x00r\x00t\x00u\x00n\x00a\x00t\x00e\x00l\x00y\x00 \x00s\x00h\x00e\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00s\x00e\x00e\x00m\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00h\x00u\x00r\x00t\x00.\x00", 'Heureusement, elle semble indemne.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 幸い、怪我はなかったみたいだ。
    (0x3A8FB0, b'x^D0\x010*`\x11bo0j0K0c0_0\x7f0_0D0`0\x020', 'Rien de grave…', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Riki@❝Kud, are you okay!?❞
    (0x3A8FD0, b"`\x00R\x00i\x00k\x00i\x00@\x00]'K\x00u\x00d\x00,\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00o\x00k\x00a\x00y\x00!\x00?\x00^'", '`Riki@❝Kud, ça va !?❞', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # `理樹@「クドーっ、大丈夫！？」
    (0x3A9008, b"`\x00\x06t9j@\x00\x0c0\xaf0\xc90\xfc0c0\x010'Y\x08N+Y\x01\xff\x1f\xff\r0", '`Riki@❝Ça va, Kud?❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # `Kud@❝wa, wafu～ ... toraburu teriburu akushindento desu ...❞
    (0x3A9030, b"`\x00K\x00u\x00d\x00@\x00]'w\x00a\x00,\x00 \x00w\x00a\x00f\x00u\x00^\xff \x00.\x00.\x00.\x00 \x00t\x00o\x00r\x00a\x00b\x00u\x00r\x00u\x00 \x00t\x00e\x00r\x00i\x00b\x00u\x00r\x00u\x00 \x00a\x00k\x00u\x00s\x00h\x00i\x00n\x00d\x00e\x00n\x00t\x00o\x00 \x00d\x00e\x00s\x00u\x00 \x00.\x00.\x00.\x00^'", '`Kud@❝Wafou… toraburu… terrible accident…❞', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # `クド@「わ、わふー…とらぶるてりぶるあくしでんとです…」
    (0x3A90AC, b'`\x00\xaf0\xc90@\x00\x0c0\x8f0\x010\x8f0u0\xfc0& h0\x890v0\x8b0f0\x8a0v0\x8b0B0O0W0g0\x930h0g0Y0& \r0', '`Kud@❝Wafou… Quel accident…❞', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # Everyone else worriedly rushed to her, but it didn't seem like a big deal.
    (0x3A90E8, b"E\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00 \x00e\x00l\x00s\x00e\x00 \x00w\x00o\x00r\x00r\x00i\x00e\x00d\x00l\x00y\x00 \x00r\x00u\x00s\x00h\x00e\x00d\x00 \x00t\x00o\x00 \x00h\x00e\x00r\x00,\x00 \x00b\x00u\x00t\x00 \x00i\x00t\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00s\x00e\x00e\x00m\x00 \x00l\x00i\x00k\x00e\x00 \x00a\x00 \x00b\x00i\x00g\x00 \x00d\x00e\x00a\x00l\x00.\x00", "Tout le monde accourt, inquiet. Ça n'a pas l'air grave.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # みんなも心配そうに駆け寄ったけど、たいしたことはなかったようだ。
    (0x3A9180, b'\x7f0\x930j0\x820\xc3_M\x91]0F0k0\xc6\x99Q0\xc4[c0_0Q0i0\x010_0D0W0_0S0h0o0j0K0c0_0\x880F0`0\x020', 'Tous accourent. Rien de grave…', 'utf-16-le', 'Baseball JP - entraînement', 'Steam 2932384'),
    # No sense.
    (0x3AA124, b'N\x00o\x00 \x00s\x00e\x00n\x00s\x00e\x00.\x00', 'Inutile.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「益体もない」
    (0x3AA138, b'\x0c0\xcavSO\x820j0D0\r0', 'Du vent', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # No principles.
    (0x3AA148, b'N\x00o\x00 \x00p\x00r\x00i\x00n\x00c\x00i\x00p\x00l\x00e\x00s\x00.\x00', 'Sans principes.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「節操もない」
    (0x3AA168, b'\x0c0\xc0{\xcdd\x820j0D0\r0', 'Amoral', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haruchin Dynamic Throwing!!
    (0x3AA178, b'H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00D\x00y\x00n\x00a\x00m\x00i\x00c\x00 \x00T\x00h\x00r\x00o\x00w\x00i\x00n\x00g\x00!\x00!\x00', 'Lancer tonique de Haruchin!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はるちんダイナミック投げー！！」
    (0x3AA1B0, b'\x0c0o0\x8b0a0\x930\xc00\xa40\xca0\xdf0\xc30\xaf0\x95bR0\xfc0\x01\xff\x01\xff\r0', 'Haruchin lance !!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haruchin's stories are long!!
    (0x3AA1D4, b"H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00'\x00s\x00 \x00s\x00t\x00o\x00r\x00i\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00l\x00o\x00n\x00g\x00!\x00!\x00", 'Haruchin parle trop longtemps', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はるちん話がなげー！！」
    (0x3AA210, b'\x0c0o0\x8b0a0\x930q\x8aL0j0R0\xfc0\x01\xff\x01\xff\r0', 'Je parle trop !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haruchin's nape looks so wistful!!
    (0x3AA230, b"H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00'\x00s\x00 \x00n\x00a\x00p\x00e\x00 \x00l\x00o\x00o\x00k\x00s\x00 \x00s\x00o\x00 \x00w\x00i\x00s\x00t\x00f\x00u\x00l\x00!\x00!\x00", 'Quelle nuque triste, Haruchin!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はるちんうなじがせつなげー！！」
    (0x3AA278, b'\x0c0o0\x8b0a0\x930F0j0X0L0[0d0j0R0\xfc0\x01\xff\x01\xff\r0', 'Ma nuque est triste', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Let me finish what I have to say～.
    (0x3AA2A0, b'L\x00e\x00t\x00 \x00m\x00e\x00 \x00f\x00i\x00n\x00i\x00s\x00h\x00 \x00w\x00h\x00a\x00t\x00 \x00I\x00 \x00h\x00a\x00v\x00e\x00 \x00t\x00o\x00 \x00s\x00a\x00y\x00^\xff.\x00', 'Laisse-moi finir, voyons !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「最後まで言わせて～」
    (0x3AA2E8, b'\x0c0\x00g\x8c_~0g0\x00\x8a\x8f0[0f0^\xff\r0', 'Laisse-moi…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Are you craving for a hamburger that bad? It's clear from the way you bat.
    (0x3AA300, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00c\x00r\x00a\x00v\x00i\x00n\x00g\x00 \x00f\x00o\x00r\x00 \x00a\x00 \x00h\x00a\x00m\x00b\x00u\x00r\x00g\x00e\x00r\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "T'as tant envie d'un hamburger ? Ça se voit à ta frappe.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなにハンバーグが食いたいのかい。球筋に出てるぜ？」
    (0x3AA398, b'\x0c0]0\x930j0k0\xcf0\xf30\xd00\xfc0\xb00L0\xdf\x98D0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Envie de steak ? Ça se voit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about hamburger again? It's clear from the way you bat.
    (0x3AA3D8, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00h\x00a\x00m\x00b\x00u\x00r\x00g\x00e\x00r\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore les hamburgers ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「またハンバーグかい。球筋に出てるぜ？」
    (0x3AA45C, b'\x0c0~0_0\xcf0\xf30\xd00\xfc0\xb00K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore du steak ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into hamburgers, Riki. It's totally clear from the way you bat.
    (0x3AA488, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00h\x00a\x00m\x00b\x00u\x00r\x00g\x00e\x00r\x00s\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas aussi fan de burgers, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹はハンバーグが好きだなあ。球筋に出まくってるぜ？」
    (0x3AA53C, b'\x0c0\x06t9jo0\xcf0\xf30\xd00\xfc0\xb00L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki adore le steak, hein ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think of something other than hamburgers for once.
    (0x3AA578, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00h\x00a\x00m\x00b\x00u\x00r\x00g\x00e\x00r\x00s\x00 \x00f\x00o\x00r\x00 \x00o\x00n\x00c\x00e\x00.\x00', "Ça suffit, pense à autre chose qu'aux burgers pour une fois.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もうハンバーグはいいだろ、少しはハンバーグ以外のことも考えろよ」
    (0x3AA610, b'\x0c0\x820F0\xcf0\xf30\xd00\xfc0\xb00o0D0D0`0\x8d0\x010\x11\\W0o0\xcf0\xf30\xd00\xfc0\xb00\xe5N\x16Yn0S0h0\x820\x03\x80H0\x8d0\x880\r0', 'Ça suffit, pense à autre chose !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want to eat a Tongari Corn that bad? It's clear from the way you bat.
    (0x3AA658, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00a\x00 \x00T\x00o\x00n\x00g\x00a\x00r\x00i\x00 \x00C\x00o\x00r\x00n\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "T'as tant envie de Tongari Corn ? Ça se voit à ta frappe.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなにとんがりコーンが食いたいのかい。球筋に出てるぜ？」
    (0x3AA6F4, b'\x0c0]0\x930j0k0h0\x930L0\x8a0\xb30\xfc0\xf30L0\xdf\x98D0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Des cônes de maïs, hein ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about Tongari Corn again? It's clear from the way you bat.
    (0x3AA738, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00T\x00o\x00n\x00g\x00a\x00r\x00i\x00 \x00C\x00o\x00r\x00n\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore les Tongari Corn ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「またとんがりコーンかい。球筋に出てるぜ？」
    (0x3AA7C0, b'\x0c0~0_0h0\x930L0\x8a0\xb30\xfc0\xf30K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore des cônes ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into Tongari Corn, Riki. It's totally clear from the way you bat.
    (0x3AA7F0, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00T\x00o\x00n\x00g\x00a\x00r\x00i\x00 \x00C\x00o\x00r\x00n\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas aussi fan de Tongari Corn, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹はとんがりコーンが好きだなあ。球筋に出まくってるぜ？」
    (0x3AA8A8, b'\x0c0\x06t9jo0h0\x930L0\x8a0\xb30\xfc0\xf30L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki adore les cônes de maïs !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think of something other than Tongari Corn too.
    (0x3AA8E8, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00T\x00o\x00n\x00g\x00a\x00r\x00i\x00 \x00C\x00o\x00r\x00n\x00 \x00t\x00o\x00o\x00.\x00', "Ça suffit, pense un peu à autre chose qu'aux Tongari Corn.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もうとんがりコーンはいいだろ、少しはとんがりコーン以外のことも考えろよ」
    (0x3AA978, b'\x0c0\x820F0h0\x930L0\x8a0\xb30\xfc0\xf30o0D0D0`0\x8d0\x010\x11\\W0o0h0\x930L0\x8a0\xb30\xfc0\xf30\xe5N\x16Yn0S0h0\x820\x03\x80H0\x8d0\x880\r0', 'Oublie un peu les cônes de maïs !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want to eat Gari in a conveyor belt sushi bar that bad? It's clear from the way you bat.
    (0x3AA9C8, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00G\x00a\x00r\x00i\x00 \x00i\x00n\x00 \x00a\x00 \x00c\x00o\x00n\x00v\x00e\x00y\x00o\x00r\x00 \x00b\x00e\x00l\x00t\x00 \x00s\x00u\x00s\x00h\x00i\x00 \x00b\x00a\x00r\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu rêves de gingembre mariné au bar à sushis ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなに回転寿司でがりだけ食いまくりたいのかい。球筋に出てるぜ？」
    (0x3AAA88, b'\x0c0]0\x930j0k0\xdeV\xe2\x8e\xff[\xf8Sg0L0\x8a0`0Q0\xdf\x98D0~0O0\x8a0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Du gingembre seul ? Ça se voit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about Gari again? It's clear from the way you bat.
    (0x3AAAD0, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00G\x00a\x00r\x00i\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore le gingembre ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「また回転寿司のがりかい。球筋に出てるぜ？」
    (0x3AAB48, b'\x0c0~0_0\xdeV\xe2\x8e\xff[\xf8Sn0L0\x8a0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore du gingembre ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into Gari, Riki. It's totally clear from the way you bat.
    (0x3AAB78, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00G\x00a\x00r\x00i\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de gingembre mariné, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹は回転寿司のがりが好きだなあ。球筋に出まくってるぜ？」
    (0x3AAC20, b'\x0c0\x06t9jo0\xdeV\xe2\x8e\xff[\xf8Sn0L0\x8a0L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki raffole du gingembre !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think of something other than conveyor belt sushi bars and Gari.
    (0x3AAC60, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00c\x00o\x00n\x00v\x00e\x00y\x00o\x00r\x00 \x00b\x00e\x00l\x00t\x00 \x00s\x00u\x00s\x00h\x00i\x00 \x00b\x00a\x00r\x00s\x00 \x00a\x00n\x00d\x00 \x00G\x00a\x00r\x00i\x00.\x00', "Ça suffit, pense à autre chose qu'aux bars à sushis et à leur gingembre.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もう回転寿司でがりはいいだろ、少しはがり以外のネタのことも考えてやれよ」
    (0x3AAD18, b'\x0c0\x820F0\xdeV\xe2\x8e\xff[\xf8Sg0L0\x8a0o0D0D0`0\x8d0\x010\x11\\W0o0L0\x8a0\xe5N\x16Yn0\xcd0\xbf0n0S0h0\x820\x03\x80H0f0\x840\x8c0\x880\r0', 'Et le poisson ? Pense aux sushis !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You want raw yatsuhashi with no red bean paste that bad? It's clear from the way you bat.
    (0x3AAD68, b"Y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00r\x00a\x00w\x00 \x00y\x00a\x00t\x00s\x00u\x00h\x00a\x00s\x00h\x00i\x00 \x00w\x00i\x00t\x00h\x00 \x00n\x00o\x00 \x00r\x00e\x00d\x00 \x00b\x00e\x00a\x00n\x00 \x00p\x00a\x00s\x00t\x00e\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu rêves de yatsuhashi crus sans pâte de haricots rouges ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなに餡の入っていない生八つ橋だけを食いたいのかい。球筋に出てるぜ？」
    (0x3AAE20, b'\x0c0]0\x930j0k0!\x99n0eQc0f0D0j0D0\x1fukQd0Kj`0Q0\x920\xdf\x98D0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Des yatsuhashi nature ? Ça se voit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Yatsuhashi again? It's clear from the way you bat. You really want no red bean paste?
    (0x3AAE70, b"Y\x00a\x00t\x00s\x00u\x00h\x00a\x00s\x00h\x00i\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00 \x00Y\x00o\x00u\x00 \x00r\x00e\x00a\x00l\x00l\x00y\x00 \x00w\x00a\x00n\x00t\x00 \x00n\x00o\x00 \x00r\x00e\x00d\x00 \x00b\x00e\x00a\x00n\x00 \x00p\x00a\x00s\x00t\x00e\x00?\x00", 'Encore les yatsuhashi ? Ça se voit. Vraiment sans pâte de haricots rouges ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「また餡の入っていない生八つ橋かい。球筋に出てるぜ？　ほんとに餡なしのほうがいいのか？」
    (0x3AAF20, b'\x0c0~0_0!\x99n0eQc0f0D0j0D0\x1fukQd0KjK0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\x000{0\x930h0k0!\x99j0W0n0{0F0L0D0D0n0K0\x1f\xff\r0', "Encore sans garniture ? T'es sûr, Riki ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so against red bean paste in yatsuhashi. It's totally clear from how you bat.
    (0x3AAF80, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00a\x00g\x00a\x00i\x00n\x00s\x00t\x00 \x00r\x00e\x00d\x00 \x00b\x00e\x00a\x00n\x00 \x00p\x00a\x00s\x00t\x00e\x00 \x00i\x00n\x00 \x00y\x00a\x00t\x00s\x00u\x00h\x00a\x00s\x00h\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00h\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te savais pas si opposé aux haricots rouges dans les yatsuhashi. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹は餡の入っていない生八つ橋が好きだなあ。球筋に出まくってるぜ？」
    (0x3AB050, b'\x0c0\x06t9jo0!\x99n0eQc0f0D0j0D0\x1fukQd0KjL0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki les aime nature, ça se voit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think of something other than raw yatsuhashi with no red bean jam.
    (0x3AB098, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00r\x00a\x00w\x00 \x00y\x00a\x00t\x00s\x00u\x00h\x00a\x00s\x00h\x00i\x00 \x00w\x00i\x00t\x00h\x00 \x00n\x00o\x00 \x00r\x00e\x00d\x00 \x00b\x00e\x00a\x00n\x00 \x00j\x00a\x00m\x00.\x00', "Ça suffit, pense à autre chose qu'aux yatsuhashi crus sans pâte de haricots.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もう餡の入っていない生八つ橋はいいだろ、少しは餡が入ってるほうの生八つ橋のことも考えてやれよ」
    (0x3AB150, b'\x0c0\x820F0!\x99n0eQc0f0D0j0D0\x1fukQd0Kjo0D0D0`0\x8d0\x010\x11\\W0o0!\x99L0eQc0f0\x8b0{0F0n0\x1fukQd0Kjn0S0h0\x820\x03\x80H0f0\x840\x8c0\x880\r0', 'Pense un peu aux yatsuhashi fourrés aussi !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want to eat poisonous mushrooms that bad? It's clear from the way you bat.
    (0x3AB1B8, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00p\x00o\x00i\x00s\x00o\x00n\x00o\x00u\x00s\x00 \x00m\x00u\x00s\x00h\x00r\x00o\x00o\x00m\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu tiens tant à manger des champignons vénéneux ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなにあきらかな毒キノコが食いたいのかい。球筋に出てるぜ？」
    (0x3AB260, b'\x0c0]0\x930j0k0B0M0\x890K0j0\xd2k\xad0\xce0\xb30L0\xdf\x98D0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Envie de champignons vénéneux ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about obviously poisonous mushrooms again? It's clear from the way you bat.
    (0x3AB2A8, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00o\x00b\x00v\x00i\x00o\x00u\x00s\x00l\x00y\x00 \x00p\x00o\x00i\x00s\x00o\x00n\x00o\x00u\x00s\x00 \x00m\x00u\x00s\x00h\x00r\x00o\x00o\x00m\x00s\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore ces champignons clairement vénéneux ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「またあきらかな毒キノコかい。球筋に出てるぜ？」
    (0x3AB354, b'\x0c0~0_0B0M0\x890K0j0\xd2k\xad0\xce0\xb30K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore du poison ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into poisonous mushrooms, Riki. It's totally clear from the way you bat.
    (0x3AB388, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00p\x00o\x00i\x00s\x00o\x00n\x00o\x00u\x00s\x00 \x00m\x00u\x00s\x00h\x00r\x00o\x00o\x00m\x00s\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de champignons vénéneux, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹はあきらかな毒キノコが好きだなあ。球筋に出まくってるぜ？」
    (0x3AB450, b'\x0c0\x06t9jo0B0M0\x890K0j0\xd2k\xad0\xce0\xb30L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki aime les champignons toxiques', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, at least think about edible mushrooms sometimes too.
    (0x3AB498, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00a\x00t\x00 \x00l\x00e\x00a\x00s\x00t\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00e\x00d\x00i\x00b\x00l\x00e\x00 \x00m\x00u\x00s\x00h\x00r\x00o\x00o\x00m\x00s\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense à des champignons comestibles de temps en temps.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もうあきらかな毒キノコはいいだろ、せめて食えるキノコのことを考えろよ」
    (0x3AB538, b'\x0c0\x820F0B0M0\x890K0j0\xd2k\xad0\xce0\xb30o0D0D0`0\x8d0\x010[0\x810f0\xdf\x98H0\x8b0\xad0\xce0\xb30n0S0h0\x920\x03\x80H0\x8d0\x880\r0', 'Essaie les comestibles, pour voir !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want to eat bruised bananas that bad? It's clear from the way you bat.
    (0x3AB588, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00b\x00r\x00u\x00i\x00s\x00e\x00d\x00 \x00b\x00a\x00n\x00a\x00n\x00a\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu tiens tant à manger des bananes abîmées ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなに真っ黒に変色したバナナが食いたいのかい。球筋に出てるぜ？」
    (0x3AB628, b'\x0c0]0\x930j0k0\x1fwc0\xd2\x9ek0\tYr\x82W0_0\xd00\xca0\xca0L0\xdf\x98D0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Une banane noire ? Ça se voit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about bruised bananas again? It's clear from the way you bat.
    (0x3AB670, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00b\x00r\x00u\x00i\x00s\x00e\x00d\x00 \x00b\x00a\x00n\x00a\x00n\x00a\x00s\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore les bananes abîmées ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「また真っ黒に変色したバナナかい。球筋に出てるぜ？」
    (0x3AB700, b'\x0c0~0_0\x1fwc0\xd2\x9ek0\tYr\x82W0_0\xd00\xca0\xca0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore une banane noire ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into gambling with raw oysters, Riki. It's totally clear from the way you bat.
    (0x3AB738, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00g\x00a\x00m\x00b\x00l\x00i\x00n\x00g\x00 \x00w\x00i\x00t\x00h\x00 \x00r\x00a\x00w\x00 \x00o\x00y\x00s\x00t\x00e\x00r\x00s\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je savais pas que tu jouais ta vie aux huîtres crues, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹は真っ黒に変色したバナナが好きだなあ。球筋に出まくってるぜ？」
    (0x3AB810, b'\x0c0\x06t9jo0\x1fwc0\xd2\x9ek0\tYr\x82W0_0\xd00\xca0\xca0L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki aime les bananes bien noires !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think about ripe yellow bananas sometimes too.
    (0x3AB858, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00r\x00i\x00p\x00e\x00 \x00y\x00e\x00l\x00l\x00o\x00w\x00 \x00b\x00a\x00n\x00a\x00n\x00a\x00s\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense à des bananes bien mûres et jaunes, parfois.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もう真っ黒なバナナはいいだろ、少しは食べ頃の黄色いバナナのことも考えろよ」
    (0x3AB8E8, b'\x0c0\x820F0\x1fwc0\xd2\x9ej0\xd00\xca0\xca0o0D0D0`0\x8d0\x010\x11\\W0o0\xdf\x98y0\x03\x98n0\xc4\x9er\x82D0\xd00\xca0\xca0n0S0h0\x820\x03\x80H0\x8d0\x880\r0', 'Et une belle banane jaune, pour voir ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want to eat an omelette with a ketchup heart that bad? It's clear from the way you bat.
    (0x3AB938, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00a\x00n\x00 \x00o\x00m\x00e\x00l\x00e\x00t\x00t\x00e\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00 \x00k\x00e\x00t\x00c\x00h\x00u\x00p\x00 \x00h\x00e\x00a\x00r\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "Tu rêves d'une omelette avec un cœur en ketchup ? Ça se voit à ta frappe.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなにケチャップでハートマークが書かれたオムレツが食いたいのかい。球筋に出てるぜ？」
    (0x3AB9F8, b'\x0c0]0\x930j0k0\xb10\xc10\xe30\xc30\xd70g0\xcf0\xfc0\xc80\xde0\xfc0\xaf0L0\xf8fK0\x8c0_0\xaa0\xe00\xec0\xc40L0\xdf\x98D0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Une omelette avec un cœur en ketchup, hein ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about a heart-marked omelette again? It's clear from the way you bat.
    (0x3ABA58, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00a\x00 \x00h\x00e\x00a\x00r\x00t\x00-\x00m\x00a\x00r\x00k\x00e\x00d\x00 \x00o\x00m\x00e\x00l\x00e\x00t\x00t\x00e\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore cette omelette au cœur en ketchup ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「またケチャップでハートマークが書かれたオムレツかい。球筋に出てるぜ？」
    (0x3ABAF8, b'\x0c0~0_0\xb10\xc10\xe30\xc30\xd70g0\xcf0\xfc0\xc80\xde0\xfc0\xaf0L0\xf8fK0\x8c0_0\xaa0\xe00\xec0\xc40K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore ce cœur en ketchup, hein ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into heart-marked omelette, Riki. It's totally clear from the way you bat.
    (0x3ABB48, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00h\x00e\x00a\x00r\x00t\x00-\x00m\x00a\x00r\x00k\x00e\x00d\x00 \x00o\x00m\x00e\x00l\x00e\x00t\x00t\x00e\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te savais pas si fan des omelettes au cœur en ketchup, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹はケチャップでハートマークが書かれたオムレツが好きだなあ。球筋に出まくってるぜ？」
    (0x3ABC18, b'\x0c0\x06t9jo0\xb10\xc10\xe30\xc30\xd70g0\xcf0\xfc0\xc80\xde0\xfc0\xaf0L0\xf8fK0\x8c0_0\xaa0\xe00\xec0\xc40L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki adore ces omelettes au cœur en ketchup !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think about ordinary omelettes sometimes too.
    (0x3ABC78, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00o\x00r\x00d\x00i\x00n\x00a\x00r\x00y\x00 \x00o\x00m\x00e\x00l\x00e\x00t\x00t\x00e\x00s\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense à une omelette toute simple de temps en temps.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もうケチャップでハートマークが書かれたオムレツはいいだろ、少しは地味なオムレツのことも考えろよ」
    (0x3ABD08, b'\x0c0\x820F0\xb10\xc10\xe30\xc30\xd70g0\xcf0\xfc0\xc80\xde0\xfc0\xaf0L0\xf8fK0\x8c0_0\xaa0\xe00\xec0\xc40o0D0D0`0\x8d0\x010\x11\\W0o00WsTj0\xaa0\xe00\xec0\xc40n0S0h0\x820\x03\x80H0\x8d0\x880\r0', 'Pense aussi à la pauvre omelette nature !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want to gamble your life eating a raw oyster that bad? It's clear from the way you bat.
    (0x3ABD70, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00g\x00a\x00m\x00b\x00l\x00e\x00 \x00y\x00o\x00u\x00r\x00 \x00l\x00i\x00f\x00e\x00 \x00e\x00a\x00t\x00i\x00n\x00g\x00 \x00a\x00 \x00r\x00a\x00w\x00 \x00o\x00y\x00s\x00t\x00e\x00r\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu veux tant risquer ta vie sur une huître crue ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなに一か八かの生牡蠣が食いたいのかい。球筋に出てるぜ？」
    (0x3ABE30, b'\x0c0]0\x930j0k0\x00NK0kQK0n0\x1fuar#\x88L0\xdf\x98D0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Des huîtres crues ? Tu oses !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about gambling your life on a raw oyster again? It's clear from the way you bat.
    (0x3ABE70, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00g\x00a\x00m\x00b\x00l\x00i\x00n\x00g\x00 \x00y\x00o\x00u\x00r\x00 \x00l\x00i\x00f\x00e\x00 \x00o\x00n\x00 \x00a\x00 \x00r\x00a\x00w\x00 \x00o\x00y\x00s\x00t\x00e\x00r\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu penses encore à jouer ta vie sur une huître crue ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「また一か八かの生牡蠣かい。球筋に出てるぜ？」
    (0x3ABF24, b'\x0c0~0_0\x00NK0kQK0n0\x1fuar#\x88K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore ce pari risqué ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「理樹は一か八かの生牡蠣が好きだなあ。球筋に出まくってるぜ？」
    (0x3ABF58, b'\x0c0\x06t9jo0\x00NK0kQK0n0\x1fuar#\x88L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki aime les huîtres risquées', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already. You should think of how painful it'd be to get food poisoning from it sometimes.
    (0x3ABF98, b"G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00.\x00 \x00Y\x00o\x00u\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00h\x00o\x00w\x00 \x00p\x00a\x00i\x00n\x00f\x00u\x00l\x00 \x00i\x00t\x00'\x00d\x00 \x00b\x00e\x00 \x00t\x00o\x00 \x00g\x00e\x00t\x00 \x00f\x00o\x00o\x00d\x00 \x00p\x00o\x00i\x00s\x00o\x00n\x00i\x00n\x00g\x00 \x00f\x00r\x00o\x00m\x00 \x00i\x00t\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00.\x00", 'Ça suffit. Rappelle-toi à quel point une intoxication alimentaire fait mal.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もう一か八かの生牡蠣はいいだろ、あたった時の苦しみも考えろよ」
    (0x3AC070, b'\x0c0\x820F0\x00NK0kQK0n0\x1fuar#\x88o0D0D0`0\x8d0\x010B0_0c0_0Bfn0\xe6\x82W0\x7f0\x820\x03\x80H0\x8d0\x880\r0', "Pense à l'intoxication, un peu !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want to eat an unknown lifeform with 15 feet that bad? It's clear from the way you bat.
    (0x3AC0B8, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00e\x00a\x00t\x00 \x00a\x00n\x00 \x00u\x00n\x00k\x00n\x00o\x00w\x00n\x00 \x00l\x00i\x00f\x00e\x00f\x00o\x00r\x00m\x00 \x00w\x00i\x00t\x00h\x00 \x001\x005\x00 \x00f\x00e\x00e\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "T'as tant envie de manger une créature à quinze pattes ? Ta frappe te trahit.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなに足が１５本生えた未知の生物が食いたいのかい。球筋に出てるぜ？」
    (0x3AC178, b'\x0c0]0\x930j0k0\xb3\x8dL0\x11\xff\x15\xff,g\x1fuH0_0*g\xe5wn0\x1fuirL0\xdf\x98D0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Une bête à quinze pattes ? Vraiment ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into 15-foot unknown lifeforms, Riki. It's totally clear from the way you bat.
    (0x3AC1C8, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x001\x005\x00-\x00f\x00o\x00o\x00t\x00 \x00u\x00n\x00k\x00n\x00o\x00w\x00n\x00 \x00l\x00i\x00f\x00e\x00f\x00o\x00r\x00m\x00s\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te savais pas si fan des créatures à quinze pattes, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「また足が１５本生えた未知の生物かい。球筋に出てるぜ？」
    (0x3AC29C, b'\x0c0~0_0\xb3\x8dL0\x11\xff\x15\xff,g\x1fuH0_0*g\xe5wn0\x1fuirK0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore les quinze pattes ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「理樹は足が１５本生えた未知の生物が好きだなあ。球筋に出まくってるぜ？」
    (0x3AC2D8, b'\x0c0\x06t9jo0\xb3\x8dL0\x11\xff\x15\xff,g\x1fuH0_0*g\xe5wn0\x1fuirL0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki adore les bêtes à quinze pattes !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think about those lifeforms with 8 or 10 feet sometimes too.
    (0x3AC328, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00t\x00h\x00o\x00s\x00e\x00 \x00l\x00i\x00f\x00e\x00f\x00o\x00r\x00m\x00s\x00 \x00w\x00i\x00t\x00h\x00 \x008\x00 \x00o\x00r\x00 \x001\x000\x00 \x00f\x00e\x00e\x00t\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense aussi aux créatures à huit ou dix pattes de temps en temps.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もう足が１５本生えた未知の生物はいいだろ、少しは八本や十本の足の生物のことも考えろよ」
    (0x3AC3D8, b'\x0c0\x820F0\xb3\x8dL0\x11\xff\x15\xff,g\x1fuH0_0*g\xe5wn0\x1fuiro0D0D0`0\x8d0\x010\x11\\W0o0kQ,g\x840AS,gn0\xb3\x8dn0\x1fuirn0S0h0\x820\x03\x80H0\x8d0\x880\r0', 'Huit ou dix pattes, ça suffit aussi, non ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want yogurt that bad? It's clear from the way you bat.
    (0x3AC438, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00y\x00o\x00g\x00u\x00r\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "T'as tant envie de Yakult ? Ça se voit à ta frappe.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなにヤクルトが飲みたいのかい。球筋に出てるぜ？」
    (0x3AC4B4, b'\x0c0]0\x930j0k0\xe40\xaf0\xeb0\xc80L0\xf2\x98\x7f0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Du Yakult ? Ça se voit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about yogurt again? It's clear from the way you bat.
    (0x3AC4F0, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00y\x00o\x00g\x00u\x00r\x00t\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore du yaourt ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「またヤクルトかい。球筋に出てるぜ？」
    (0x3AC56C, b'\x0c0~0_0\xe40\xaf0\xeb0\xc80K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore du Yakult ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into yogurt, Riki. It's totally clear from the way you bat.
    (0x3AC598, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00y\x00o\x00g\x00u\x00r\x00t\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas aussi fan de yaourt, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹はヤクルトが好きだなあ。球筋に出まくってるぜ？」
    (0x3AC644, b'\x0c0\x06t9jo0\xe40\xaf0\xeb0\xc80L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki raffole du Yakult !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think of something other than yogurt too.
    (0x3AC680, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00y\x00o\x00g\x00u\x00r\x00t\x00 \x00t\x00o\x00o\x00.\x00', "Ça suffit, pense un peu à autre chose qu'au yaourt.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もうヤクルトはいいだろ、少しはヤクルト以外のことも考えろよ」
    (0x3AC708, b'\x0c0\x820F0\xe40\xaf0\xeb0\xc80o0D0D0`0\x8d0\x010\x11\\W0o0\xe40\xaf0\xeb0\xc80\xe5N\x16Yn0S0h0\x820\x03\x80H0\x8d0\x880\r0', 'Pense un peu à autre chose !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want fresh milk that bad? It's clear from the way you bat.
    (0x3AC748, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00f\x00r\x00e\x00s\x00h\x00 \x00m\x00i\x00l\x00k\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "T'as tant envie de lait frais ? Ta frappe te trahit.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなに搾り立ての牛乳が飲みたいのかい。球筋に出てるぜ？」
    (0x3AC7CC, b'\x0c0]0\x930j0k0>d\x8a0\xcbzf0n0[rsNL0\xf2\x98\x7f0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Du lait frais ? Ça se voit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about fresh milk again? It's clear from the way you bat.
    (0x3AC810, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00f\x00r\x00e\x00s\x00h\x00 \x00m\x00i\x00l\x00k\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore le lait frais ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「また搾り立ての牛乳かい。球筋に出てるぜ？」
    (0x3AC894, b'\x0c0~0_0>d\x8a0\xcbzf0n0[rsNK0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore du lait frais ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into fresh milk, Riki. It's totally clear from the way you bat.
    (0x3AC8C8, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00f\x00r\x00e\x00s\x00h\x00 \x00m\x00i\x00l\x00k\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de lait frais, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹は搾り立ての牛乳が好きだなあ。球筋に出まくってるぜ？」
    (0x3AC97C, b'\x0c0\x06t9jo0>d\x8a0\xcbzf0n0[rsNL0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki adore le lait tout frais !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think of something other than fresh milk too.
    (0x3AC9C0, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00f\x00r\x00e\x00s\x00h\x00 \x00m\x00i\x00l\x00k\x00 \x00t\x00o\x00o\x00.\x00', "Ça suffit, pense un peu à autre chose qu'au lait frais.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もう搾り立ての牛乳はいいだろ、少しは搾り立ての牛乳以外のことも考えろよ」
    (0x3ACA50, b'\x0c0\x820F0>d\x8a0\xcbzf0n0[rsNo0D0D0`0\x8d0\x010\x11\\W0o0>d\x8a0\xcbzf0n0[rsN\xe5N\x16Yn0S0h0\x820\x03\x80H0\x8d0\x880\r0', "Pense à autre chose qu'au lait frais !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want tropical coconut milk that bad? It's clear from the way you bat.
    (0x3ACAA0, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00r\x00o\x00p\x00i\x00c\x00a\x00l\x00 \x00c\x00o\x00c\x00o\x00n\x00u\x00t\x00 \x00m\x00i\x00l\x00k\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "T'as tant envie de lait de coco tropical ? Ta frappe te trahit.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなにトロピカルなココナッツミルクが飲みたいのかい。球筋に出まくってるぜ？」
    (0x3ACB40, b'\x0c0]0\x930j0k0\xc80\xed0\xd40\xab0\xeb0j0\xb30\xb30\xca0\xc30\xc40\xdf0\xeb0\xaf0L0\xf2\x98\x7f0_0D0n0K0D0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Du lait de coco des îles ? Ça se voit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about tropical coconut milk again? It's clear from the way you bat.
    (0x3ACB98, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00t\x00r\x00o\x00p\x00i\x00c\x00a\x00l\x00 \x00c\x00o\x00c\x00o\x00n\x00u\x00t\x00 \x00m\x00i\x00l\x00k\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore le lait de coco tropical ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「またトロピカルなココナッツミルクかい。球筋に出てるぜ？」
    (0x3ACC34, b'\x0c0~0_0\xc80\xed0\xd40\xab0\xeb0j0\xb30\xb30\xca0\xc30\xc40\xdf0\xeb0\xaf0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore du lait de coco ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into coconut milk, Riki. It's totally clear from the way you bat.
    (0x3ACC70, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00c\x00o\x00c\x00o\x00n\x00u\x00t\x00 \x00m\x00i\x00l\x00k\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de lait de coco, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹はトロピカルなココナッツミルクが好きだなあ。球筋に出まくってるぜ？」
    (0x3ACD28, b'\x0c0\x06t9jo0\xc80\xed0\xd40\xab0\xeb0j0\xb30\xb30\xca0\xc30\xc40\xdf0\xeb0\xaf0L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki adore le lait de coco des îles !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think of something other than tropical coconut milk too.
    (0x3ACD78, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00t\x00r\x00o\x00p\x00i\x00c\x00a\x00l\x00 \x00c\x00o\x00c\x00o\x00n\x00u\x00t\x00 \x00m\x00i\x00l\x00k\x00 \x00t\x00o\x00o\x00.\x00', "Ça suffit, pense un peu à autre chose qu'au lait de coco tropical.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もうトロピカルなココナッツミルクはいいだろ、少しはココナッツミルク以外のことも考えろよ」
    (0x3ACE20, b'\x0c0\x820F0\xc80\xed0\xd40\xab0\xeb0j0\xb30\xb30\xca0\xc30\xc40\xdf0\xeb0\xaf0o0D0D0`0\x8d0\x010\x11\\W0o0\xb30\xb30\xca0\xc30\xc40\xdf0\xeb0\xaf0\xe5N\x16Yn0S0h0\x820\x03\x80H0\x8d0\x880\r0', 'Oublie un peu ton lait de coco des îles !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want erotic juice that bad? It's clear from the way you bat.
    (0x3ACE80, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00e\x00r\x00o\x00t\x00i\x00c\x00 \x00j\x00u\x00i\x00c\x00e\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "T'as tant envie de jus érotique ? Ça se voit à ta frappe.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなにエロティックなジュースが飲みたいのかい。球筋に出てるぜ？」
    (0x3ACF08, b'\x0c0]0\x930j0k0\xa80\xed0\xc60\xa30\xc30\xaf0j0\xb80\xe50\xfc0\xb90L0\xf2\x98\x7f0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', "Envie d'un jus coquin, hein ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about erotic juice again? It's clear from the way you bat.
    (0x3ACF50, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00e\x00r\x00o\x00t\x00i\x00c\x00 \x00j\x00u\x00i\x00c\x00e\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore le jus érotique ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「またエロティックなジュースかい。球筋に出てるぜ？」
    (0x3ACFD8, b'\x0c0~0_0\xa80\xed0\xc60\xa30\xc30\xaf0j0\xb80\xe50\xfc0\xb90K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore du jus coquin ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into erotic juice, Riki. It's totally clear from the way you bat.
    (0x3AD010, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00e\x00r\x00o\x00t\x00i\x00c\x00 \x00j\x00u\x00i\x00c\x00e\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de jus érotique, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹はエロティックなジュースが好きだなあ。球筋に出まくってるぜ？」
    (0x3AD0C8, b'\x0c0\x06t9jo0\xa80\xed0\xc60\xa30\xc30\xaf0j0\xb80\xe50\xfc0\xb90L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki adore le jus coquin, hein ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think of something other than erotic juice too.
    (0x3AD110, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00e\x00r\x00o\x00t\x00i\x00c\x00 \x00j\x00u\x00i\x00c\x00e\x00 \x00t\x00o\x00o\x00.\x00', "Ça suffit, pense un peu à autre chose qu'au jus érotique.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もうエロティックなジュースはいいだろ、少しはエロティックなジュース以外のことも考えろよ」
    (0x3AD1A0, b'\x0c0\x820F0\xa80\xed0\xc60\xa30\xc30\xaf0j0\xb80\xe50\xfc0\xb90o0D0D0`0\x8d0\x010\x11\\W0o0\xa80\xed0\xc60\xa30\xc30\xaf0j0\xb80\xe50\xfc0\xb90\xe5N\x16Yn0S0h0\x820\x03\x80H0\x8d0\x880\r0', "Pense à autre chose qu'à ton jus coquin !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want to drink mayonnaise that bad? It's clear from the way you bat.
    (0x3AD200, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00d\x00r\x00i\x00n\x00k\x00 \x00m\x00a\x00y\x00o\x00n\x00n\x00a\x00i\x00s\x00e\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu veux tant boire de la mayonnaise ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなにマヨネーズが飲みたいのかい。球筋に出てるぜ？」
    (0x3AD298, b'\x0c0]0\x930j0k0\xde0\xe80\xcd0\xfc0\xba0L0\xf2\x98\x7f0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Boire de la mayo ? Ça se voit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about mayonnaise again? It's clear from the way you bat.
    (0x3AD2D8, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00m\x00a\x00y\x00o\x00n\x00n\x00a\x00i\x00s\x00e\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Encore la mayonnaise ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「またマヨネーズかい。球筋に出てるぜ？」
    (0x3AD35C, b'\x0c0~0_0\xde0\xe80\xcd0\xfc0\xba0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore de la mayo ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into mayonnaise, Riki. It's totally clear from the way you bat.
    (0x3AD388, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00m\x00a\x00y\x00o\x00n\x00n\x00a\x00i\x00s\x00e\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de mayonnaise, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹はマヨネーズが好きだなあ。球筋に出まくってるぜ？」
    (0x3AD43C, b'\x0c0\x06t9jo0\xde0\xe80\xcd0\xfc0\xba0L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki adore la mayo, hein ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already, think of something other than mayonnaise sometimes too.
    (0x3AD478, b'G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00o\x00f\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00m\x00a\x00y\x00o\x00n\x00n\x00a\x00i\x00s\x00e\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Ça suffit, pense à autre chose que la mayonnaise de temps en temps.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もうマヨネーズはいいだろ、少しはマヨネーズ以外のことも考えろよ」
    (0x3AD518, b'\x0c0\x820F0\xde0\xe80\xcd0\xfc0\xba0o0D0D0`0\x8d0\x010\x11\\W0o0\xde0\xe80\xcd0\xfc0\xba0\xe5N\x16Yn0S0h0\x820\x03\x80H0\x8d0\x880\r0', 'Arrête un peu avec ta mayo !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want to drink hot coffee with a straw that bad? It's clear from the way you bat.
    (0x3AD560, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00d\x00r\x00i\x00n\x00k\x00 \x00h\x00o\x00t\x00 \x00c\x00o\x00f\x00f\x00e\x00e\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00 \x00s\x00t\x00r\x00a\x00w\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu tiens tant à boire du café brûlant à la paille ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなに熱いコーヒーをストローで飲みたいのかい。球筋に出てるぜ？」
    (0x3AD610, b'\x0c0]0\x930j0k0\xb1qD0\xb30\xfc0\xd20\xfc0\x920\xb90\xc80\xed0\xfc0g0\xf2\x98\x7f0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Du café chaud à la paille, hein ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about drinking hot coffee with a straw again? It's clear from the way you bat.
    (0x3AD658, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00d\x00r\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00h\x00o\x00t\x00 \x00c\x00o\x00f\x00f\x00e\x00e\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00 \x00s\x00t\x00r\x00a\x00w\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu penses encore au café brûlant à la paille ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「また熱いコーヒーをストローでかい。球筋に出てるぜ？」
    (0x3AD708, b'\x0c0~0_0\xb1qD0\xb30\xfc0\xd20\xfc0\x920\xb90\xc80\xed0\xfc0g0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore à la paille ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into hot coffee, Riki. It's totally clear from the way you bat.
    (0x3AD740, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00h\x00o\x00t\x00 \x00c\x00o\x00f\x00f\x00e\x00e\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de café brûlant, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹は熱いコーヒーをストローで飲むのが好きだなあ。球筋に出まくってるぜ？」
    (0x3AD7F8, b'\x0c0\x06t9jo0\xb1qD0\xb30\xfc0\xd20\xfc0\x920\xb90\xc80\xed0\xfc0g0\xf2\x98\x800n0L0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki aime le café chaud à la paille !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Give it a rest already. You should learn you can't avoid getting burned forever.
    (0x3AD848, b"G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00.\x00 \x00Y\x00o\x00u\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00l\x00e\x00a\x00r\x00n\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00a\x00v\x00o\x00i\x00d\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00b\x00u\x00r\x00n\x00e\x00d\x00 \x00f\x00o\x00r\x00e\x00v\x00e\x00r\x00.\x00", 'Ça suffit, tu pourras pas éviter de te brûler éternellement.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もう熱いコーヒーをストローで飲むのはいいだろ、火傷するってことも学習しろよ」
    (0x3AD8F0, b'\x0c0\x820F0\xb1qD0\xb30\xfc0\xd20\xfc0\x920\xb90\xc80\xed0\xfc0g0\xf2\x98\x800n0o0D0D0`0\x8d0\x010kp\xb7PY0\x8b0c0f0S0h0\x820f[\xd2\x7fW0\x8d0\x880\r0', "Tu n'as pas peur de te brûler, toi !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want to drink undiluted Calpis that bad? It's clear from the way you bat.
    (0x3AD940, b"D\x00o\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00d\x00r\x00i\x00n\x00k\x00 \x00u\x00n\x00d\x00i\x00l\x00u\x00t\x00e\x00d\x00 \x00C\x00a\x00l\x00p\x00i\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00b\x00a\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu veux tant boire du Calpis pur ? Ça se voit à ta frappe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなにカルピスを原液のまま飲みたいのかい。球筋に出てるぜ？」
    (0x3AD9E8, b'\x0c0]0\x930j0k0\xab0\xeb0\xd40\xb90\x920\x9fS\xb2mn0~0~0\xf2\x98\x7f0_0D0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Du Calpis pur ? Ça se voit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thinking about undiluted Calpis again? It's clear from the way you bat.
    (0x3ADA30, b"T\x00h\x00i\x00n\x00k\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00u\x00n\x00d\x00i\x00l\x00u\x00t\x00e\x00d\x00 \x00C\x00a\x00l\x00p\x00i\x00s\x00 \x00a\x00g\x00a\x00i\x00n\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Tu penses encore au Calpis pur ? Ta frappe te trahit.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「またカルピスの原液かい。球筋に出てるぜ？」
    (0x3ADAC0, b'\x0c0~0_0\xab0\xeb0\xd40\xb90n0\x9fS\xb2mK0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Encore du Calpis pur ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't know you were so into undiluted Calpis, Riki. It's totally clear from the way you bat.
    (0x3ADAF0, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00s\x00o\x00 \x00i\x00n\x00t\x00o\x00 \x00u\x00n\x00d\x00i\x00l\x00u\x00t\x00e\x00d\x00 \x00C\x00a\x00l\x00p\x00i\x00s\x00,\x00 \x00R\x00i\x00k\x00i\x00.\x00 \x00I\x00t\x00'\x00s\x00 \x00t\x00o\x00t\x00a\x00l\x00l\x00y\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", 'Je te croyais pas si fan de Calpis pur, Riki. Ta frappe te trahit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹はカルピスの原液が好きだなあ。球筋に出まくってるぜ？」
    (0x3ADBB0, b'\x0c0\x06t9jo0\xab0\xeb0\xd40\xb90n0\x9fS\xb2mL0}YM0`0j0B0\x020\x03tK{k0\xfaQ~0O0c0f0\x8b0\\0\x1f\xff\r0', 'Riki adore le Calpis pur !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # "Give it a rest already. You should mix it with some water."
    (0x3ADBF0, b'"\x00G\x00i\x00v\x00e\x00 \x00i\x00t\x00 \x00a\x00 \x00r\x00e\x00s\x00t\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00.\x00 \x00Y\x00o\x00u\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00m\x00i\x00x\x00 \x00i\x00t\x00 \x00w\x00i\x00t\x00h\x00 \x00s\x00o\x00m\x00e\x00 \x00w\x00a\x00t\x00e\x00r\x00.\x00"\x00', '"Ça suffit. Tu devrais le couper avec un peu d\'eau."', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もうカルピスの原液はいいだろ、少しは割って飲めよ」
    (0x3ADC6C, b'\x0c0\x820F0\xab0\xeb0\xd40\xb90n0\x9fS\xb2mo0D0D0`0\x8d0\x010\x11\\W0o0rRc0f0\xf2\x98\x810\x880\r0', 'Dilue ton Calpis, un peu !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Awesome!
    (0x3ADCA4, b'A\x00w\x00e\x00s\x00o\x00m\x00e\x00!\x00', 'Génial !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「やるな！」
    (0x3ADCB8, b'\x0c0\x840\x8b0j0\x01\xff\r0', 'Pas mal', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That's the spirit!
    (0x3ADCC8, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00t\x00h\x00e\x00 \x00s\x00p\x00i\x00r\x00i\x00t\x00!\x00", "C'est ça, l'esprit!", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「やるじゃないか！」
    (0x3ADCF0, b'\x0c0\x840\x8b0X0\x830j0D0K0\x01\xff\r0', 'Bien joué !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Leave it to me!
    (0x3ADD08, b'L\x00e\x00a\x00v\x00e\x00 \x00i\x00t\x00 \x00t\x00o\x00 \x00m\x00e\x00!\x00', "Je m'en charge!", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「よし、きた！」
    (0x3ADD28, b'\x0c0\x880W0\x010M0_0\x01\xff\r0', 'Voilà !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Nice!
    (0x3ADD3C, b'N\x00i\x00c\x00e\x00!\x00', 'Bien!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いいぞ！」
    (0x3ADD48, b'\x0c0D0D0^0\x01\xff\r0', 'Bien!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Nice, turkey!
    (0x3ADD58, b'N\x00i\x00c\x00e\x00,\x00 \x00t\x00u\x00r\x00k\x00e\x00y\x00!\x00', 'Beau dindon!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「よし、ターキーだ！」
    (0x3ADD74, b'\x0c0\x880W0\x010\xbf0\xfc0\xad0\xfc0`0\x01\xff\r0', 'Un triplé !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Isn't this great!
    (0x3ADD8C, b"I\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00i\x00s\x00 \x00g\x00r\x00e\x00a\x00t\x00!\x00", 'Génial, hein?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「すごいじゃないか！」
    (0x3ADDB0, b'\x0c0Y0T0D0X0\x830j0D0K0\x01\xff\r0', 'Quel as !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That's three in a row!
    (0x3ADDC8, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00t\x00h\x00r\x00e\x00e\x00 \x00i\x00n\x00 \x00a\x00 \x00r\x00o\x00w\x00!\x00", 'Trois à la suite !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「三連続だぜ！」
    (0x3ADDF8, b'\x0c0\tN#\x90\x9a}`0\\0\x01\xff\r0', 'Trois !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This guy's full of surprises!
    (0x3ADE0C, b"T\x00h\x00i\x00s\x00 \x00g\x00u\x00y\x00'\x00s\x00 \x00f\x00u\x00l\x00l\x00 \x00o\x00f\x00 \x00s\x00u\x00r\x00p\x00r\x00i\x00s\x00e\x00s\x00!\x00", 'Il cache bien son jeu !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こいつはびっくりだぜ！」
    (0x3ADE48, b'\x0c0S0D0d0o0s0c0O0\x8a0`0\\0\x01\xff\r0', 'Incroyable !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Four!
    (0x3ADE64, b'F\x00o\x00u\x00r\x00!\x00', '4!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「よん！」
    (0x3ADE70, b'\x0c0\x880\x930\x01\xff\r0', '4!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fuyuu～.
    (0x3ADE7C, b'F\x00u\x00y\x00u\x00u\x00^\xff.\x00', 'Fiou…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふゅ～」
    (0x3ADE8C, b'\x0c0u0\x850^\xff\r0', 'Fiou…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Five!
    (0x3ADE98, b'F\x00i\x00v\x00e\x00!\x00', 'Cinq!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ご！」
    (0x3ADEA4, b'\x0c0T0\x01\xff\r0', 'Cinq!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Don't tell me that's everything!
    (0x3ADEB0, b"D\x00o\x00n\x00'\x00t\x00 \x00t\x00e\x00l\x00l\x00 \x00m\x00e\x00 \x00t\x00h\x00a\x00t\x00'\x00s\x00 \x00e\x00v\x00e\x00r\x00y\x00t\x00h\x00i\x00n\x00g\x00!\x00", "T'as déjà tout donné, dis-moi pas", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「まさか、ここまでとはっ」
    (0x3ADEF4, b'\x0c0~0U0K0\x010S0S0~0g0h0o0c0\r0', 'À ce point ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Six. Holy crap!
    (0x3ADF10, b'S\x00i\x00x\x00.\x00 \x00H\x00o\x00l\x00y\x00 \x00c\x00r\x00a\x00p\x00!\x00', 'Six. La vache !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ろくっ、とすげぇぞ！」
    (0x3ADF30, b'\x0c0\x8d0O0c0\x010h0Y0R0G0^0\x01\xff\r0', 'Six. La vache !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Incredible... Never expected to find such a raw diamond here.
    (0x3ADF50, b'I\x00n\x00c\x00r\x00e\x00d\x00i\x00b\x00l\x00e\x00.\x00.\x00.\x00 \x00N\x00e\x00v\x00e\x00r\x00 \x00e\x00x\x00p\x00e\x00c\x00t\x00e\x00d\x00 \x00t\x00o\x00 \x00f\x00i\x00n\x00d\x00 \x00s\x00u\x00c\x00h\x00 \x00a\x00 \x00r\x00a\x00w\x00 \x00d\x00i\x00a\x00m\x00o\x00n\x00d\x00 \x00h\x00e\x00r\x00e\x00.\x00', "Incroyable… Je m'attendais pas à trouver un diamant brut ici.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「すげぇ…とんでもないダイヤの原石だぜ」
    (0x3ADFCC, b'\x0c0Y0R0G0& h0\x930g0\x820j0D0\xc00\xa40\xe40n0\x9fS\xf3w`0\\0\r0', 'Un diamant brut…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This makes it seven!
    (0x3ADFF8, b'T\x00h\x00i\x00s\x00 \x00m\x00a\x00k\x00e\x00s\x00 \x00i\x00t\x00 \x00s\x00e\x00v\x00e\x00n\x00!\x00', 'Et de sept !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「これで、ななかよっ！」
    (0x3AE024, b'\x0c0S0\x8c0g0\x010j0j0K0\x880c0\x01\xff\r0', 'Et de sept !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # If you keep playing baseball, you can even aim for the pros...
    (0x3AE040, b'I\x00f\x00 \x00y\x00o\x00u\x00 \x00k\x00e\x00e\x00p\x00 \x00p\x00l\x00a\x00y\x00i\x00n\x00g\x00 \x00b\x00a\x00s\x00e\x00b\x00a\x00l\x00l\x00,\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00e\x00v\x00e\x00n\x00 \x00a\x00i\x00m\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00e\x00 \x00p\x00r\x00o\x00s\x00.\x00.\x00.\x00', 'Si tu continues le baseball, tu pourrais même passer pro…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もっと昔から野球やってたら、プロ目指せたぜ…」
    (0x3AE0C0, b'\x0c0\x820c0h0\x14fK0\x890\xce\x91\x03t\x840c0f0_0\x890\x010\xd70\xed0\xeev\x07c[0_0\\0& \r0', "T'aurais pu passer pro…", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Eight! Am I witnessing a miracle!?
    (0x3AE0F8, b'E\x00i\x00g\x00h\x00t\x00!\x00 \x00A\x00m\x00 \x00I\x00 \x00w\x00i\x00t\x00n\x00e\x00s\x00s\x00i\x00n\x00g\x00 \x00a\x00 \x00m\x00i\x00r\x00a\x00c\x00l\x00e\x00!\x00?\x00', "Huit! Je rêve ou c'est un miracle!?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はちっ、奇跡か！？」
    (0x3AE140, b'\x0c0o0a0c0\x010GY\xe1\x8dK0\x01\xff\x1f\xff\r0', '8 ! Un don', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Weren't you born to play baseball!?
    (0x3AE158, b"W\x00e\x00r\x00e\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00b\x00o\x00r\x00n\x00 \x00t\x00o\x00 \x00p\x00l\x00a\x00y\x00 \x00b\x00a\x00s\x00e\x00b\x00a\x00l\x00l\x00!\x00?\x00", 'Tu serais pas né pour le baseball!?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おまえは野球をするために生まれてきたんじゃないか！？」
    (0x3AE1A0, b'\x0c0J0~0H0o0\xce\x91\x03t\x920Y0\x8b0_0\x810k0\x1fu~0\x8c0f0M0_0\x930X0\x830j0D0K0\x01\xff\x1f\xff\r0', "T'es né pour le baseball !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Nine! Impossible!
    (0x3AE1DC, b'N\x00i\x00n\x00e\x00!\x00 \x00I\x00m\x00p\x00o\x00s\x00s\x00i\x00b\x00l\x00e\x00!\x00', 'Neuf! Incroyable!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「きゅう！　ありえねぇぜ！」
    (0x3AE200, b'\x0c0M0\x850F0\x01\xff\x000B0\x8a0H0m0G0\\0\x01\xff\r0', 'Neuf ! Dingue !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Why are you wasting your time here, you have some serious talent!
    (0x3AE220, b'W\x00h\x00y\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00w\x00a\x00s\x00t\x00i\x00n\x00g\x00 \x00y\x00o\x00u\x00r\x00 \x00t\x00i\x00m\x00e\x00 \x00h\x00e\x00r\x00e\x00,\x00 \x00y\x00o\x00u\x00 \x00h\x00a\x00v\x00e\x00 \x00s\x00o\x00m\x00e\x00 \x00s\x00e\x00r\x00i\x00o\x00u\x00s\x00 \x00t\x00a\x00l\x00e\x00n\x00t\x00!\x00', "Pourquoi tu perds ton temps ici ? T'as un talent fou !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おまえ、こんなところでくすぶってていいのか、すごい才能じゃないかっ！」
    (0x3AE2A8, b'\x0c0J0~0H0\x010S0\x930j0h0S0\x8d0g0O0Y0v0c0f0f0D0D0n0K0\x010Y0T0D0Mb\xfd\x80X0\x830j0D0K0c0\x01\xff\r0', 'Avec ce talent, que fais-tu ici !?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ten... What the hell are you!?
    (0x3AE2F4, b'T\x00e\x00n\x00.\x00.\x00.\x00 \x00W\x00h\x00a\x00t\x00 \x00t\x00h\x00e\x00 \x00h\x00e\x00l\x00l\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00!\x00?\x00', "Dix… Mais t'es quoi au juste !?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「じゅう、っと、なんなんだ、おまえ！？」
    (0x3AE334, b'\x0c0X0\x850F0\x010c0h0\x010j0\x930j0\x930`0\x010J0~0H0\x01\xff\x1f\xff\r0', "Dix ! T'es qui, toi ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You can even beat the pros as you are now!
    (0x3AE360, b'Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00e\x00v\x00e\x00n\x00 \x00b\x00e\x00a\x00t\x00 \x00t\x00h\x00e\x00 \x00p\x00r\x00o\x00s\x00 \x00a\x00s\x00 \x00y\x00o\x00u\x00 \x00a\x00r\x00e\x00 \x00n\x00o\x00w\x00!\x00', 'Même les pros, tu les bats déjà !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いますぐプロの門を叩け」
    (0x3AE3B8, b'\x0c0D0~0Y0P0\xd70\xed0n0\x80\x95\x920\xe9SQ0\r0', 'Passe pro !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Eleven, o-hoo!
    (0x3AE3D4, b'E\x00l\x00e\x00v\x00e\x00n\x00,\x00 \x00o\x00-\x00h\x00o\x00o\x00!\x00', 'Onze, oh là !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「じゅういちっ、ひゅ～！」
    (0x3AE3F4, b'\x0c0X0\x850F0D0a0c0\x010r0\x850^\xff\x01\xff\r0', 'Onze, oh là !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That's enough, I already understand well how great you are.
    (0x3AE410, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00e\x00n\x00o\x00u\x00g\x00h\x00,\x00 \x00I\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00 \x00u\x00n\x00d\x00e\x00r\x00s\x00t\x00a\x00n\x00d\x00 \x00w\x00e\x00l\x00l\x00 \x00h\x00o\x00w\x00 \x00g\x00r\x00e\x00a\x00t\x00 \x00y\x00o\x00u\x00 \x00a\x00r\x00e\x00.\x00", "Ça suffit, j'ai bien compris à quel point t'es doué.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もうおまえのすごさはわかったから」
    (0x3AE488, b'\x0c0\x820F0J0~0H0n0Y0T0U0o0\x8f0K0c0_0K0\x890\r0', 'On a compris, hein…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Twelve, you're a God of Batting!
    (0x3AE4B0, b"T\x00w\x00e\x00l\x00v\x00e\x00,\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00a\x00 \x00G\x00o\x00d\x00 \x00o\x00f\x00 \x00B\x00a\x00t\x00t\x00i\x00n\x00g\x00!\x00", "Douze, t'es le dieu de la batte !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「じゅうにっ、おまえはバッティングの神様だ！」
    (0x3AE4F4, b'\x0c0X0\x850F0k0c0\x010J0~0H0o0\xd00\xc30\xc60\xa30\xf30\xb00n0^y\xd8i`0\x01\xff\r0', 'Douze ! As de la batte', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Let's wrap it up.
    (0x3AE524, b"L\x00e\x00t\x00'\x00s\x00 \x00w\x00r\x00a\x00p\x00 \x00i\x00t\x00 \x00u\x00p\x00.\x00", 'On remballe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そろそろこれ終わろうぜ」
    (0x3AE548, b'\x0c0]0\x8d0]0\x8d0S0\x8c0B}\x8f0\x8d0F0\\0\r0', 'On remballe.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'm already tired.
    (0x3AE564, b"I\x00'\x00m\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00 \x00t\x00i\x00r\x00e\x00d\x00.\x00", 'Je suis déjà crevé.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「飽きてきたんだが」
    (0x3AE58C, b'\x0c0\xfd\x98M0f0M0_0\x930`0L0\r0', "Je m'ennuie…", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That's enough, you are doing great.
    (0x3AE5A8, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00e\x00n\x00o\x00u\x00g\x00h\x00,\x00 \x00y\x00o\x00u\x00 \x00a\x00r\x00e\x00 \x00d\x00o\x00i\x00n\x00g\x00 \x00g\x00r\x00e\x00a\x00t\x00.\x00", 'Ça suffit, tu te débrouilles bien.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もう十分おまえはすごいぜ」
    (0x3AE5F0, b'\x0c0\x820F0AS\x06RJ0~0H0o0Y0T0D0\\0\r0', 'Quel exploit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It was just a small compliment, don't get carried away!
    (0x3AE610, b"I\x00t\x00 \x00w\x00a\x00s\x00 \x00j\x00u\x00s\x00t\x00 \x00a\x00 \x00s\x00m\x00a\x00l\x00l\x00 \x00c\x00o\x00m\x00p\x00l\x00i\x00m\x00e\x00n\x00t\x00,\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00g\x00e\x00t\x00 \x00c\x00a\x00r\x00r\x00i\x00e\x00d\x00 \x00a\x00w\x00a\x00y\x00!\x00", "C'était un petit compliment, prends pas la grosse tête!", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ちょっと褒められたからって調子に乗ってるなっ」
    (0x3AE680, b'\x0c0a0\x870c0h0\x12\x89\x810\x890\x8c0_0K0\x890c0f0\xbf\x8aP[k0WNc0f0\x8b0j0c0\r0', 'Fais pas le malin !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Or rather, you're scaring me.
    (0x3AE6B4, b"O\x00r\x00 \x00r\x00a\x00t\x00h\x00e\x00r\x00,\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00s\x00c\x00a\x00r\x00i\x00n\x00g\x00 \x00m\x00e\x00.\x00", 'Tu me fais peur, en fait.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「むしろ、不気味だぞ」
    (0x3AE6F0, b'\x0c0\x800W0\x8d0\x010\rN\x17lsT`0^0\r0', 'Flippant…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Just how good are you at sports?
    (0x3AE708, b'J\x00u\x00s\x00t\x00 \x00h\x00o\x00w\x00 \x00g\x00o\x00o\x00d\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00a\x00t\x00 \x00s\x00p\x00o\x00r\x00t\x00s\x00?\x00', "T'es doué à ce point en sport ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「どれだけ運動神経いいんだよ、おまえ」
    (0x3AE74C, b'\x0c0i0\x8c0`0Q0K\x90\xd5R^yL}D0D0\x930`0\x880\x010J0~0H0\r0', 'Quel athlète, toi !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Eii!
    (0x3AE774, b'E\x00i\x00i\x00!\x00', 'Hé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「えいっ」
    (0x3AE780, b'\x0c0H0D0c0\r0', 'Hé !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # How's this!
    (0x3AE78C, b"H\x00o\x00w\x00'\x00s\x00 \x00t\x00h\x00i\x00s\x00!\x00", 'Et ça !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「どうだっ」
    (0x3AE7A4, b'\x0c0i0F0`0c0\r0', 'Et ça !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # There's more.
    (0x3AE7B4, b"T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00m\x00o\x00r\x00e\x00.\x00", 'Pas fini.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「まだまだっ」
    (0x3AE7D0, b'\x0c0~0`0~0`0c0\r0', 'Encore', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Go on!
    (0x3AE7E0, b'G\x00o\x00 \x00o\x00n\x00!\x00', 'Vas-y !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「続けっ」
    (0x3AE7F0, b'\x0c0\x9a}Q0c0\r0', 'Hop !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You can do it!
    (0x3AE7FC, b'Y\x00o\x00u\x00 \x00c\x00a\x00n\x00 \x00d\x00o\x00 \x00i\x00t\x00!\x00', 'Tu y arriveras!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いけるっ」
    (0x3AE81C, b'\x0c0D0Q0\x8b0c0\r0', 'Ça va !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # A miracle...
    (0x3AE82C, b'A\x00 \x00m\x00i\x00r\x00a\x00c\x00l\x00e\x00.\x00.\x00.\x00', 'Un miracle…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「奇跡をっ」
    (0x3AE848, b'\x0c0GY\xe1\x8d\x920c0\r0', 'Miracle', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「すごいぞっ」
    (0x3AE858, b'\x0c0Y0T0D0^0c0\r0', 'Bravo !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Yahhooo!
    (0x3AE868, b'Y\x00a\x00h\x00h\x00o\x00o\x00o\x00!\x00', 'Youhou !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「やっほーぅ！」
    (0x3AE87C, b'\x0c0\x840c0{0\xfc0E0\x01\xff\r0', 'Youhou !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haha, can't help it.
    (0x3AE890, b"H\x00a\x00h\x00a\x00,\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00h\x00e\x00l\x00p\x00 \x00i\x00t\x00.\x00", "Ha ha, j'y peux rien.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はは、止まらないよ」
    (0x3AE8BC, b'\x0c0o0o0\x010bk~0\x890j0D0\x880\r0', 'Non-stop !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hahaha, I can only laugh.
    (0x3AE8D4, b'H\x00a\x00h\x00a\x00h\x00a\x00,\x00 \x00I\x00 \x00c\x00a\x00n\x00 \x00o\x00n\x00l\x00y\x00 \x00l\x00a\x00u\x00g\x00h\x00.\x00', "Ha ha ha, j'en peux plus!", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ははは、笑うしかないよ」
    (0x3AE908, b'\x0c0o0o0o0\x010\x11{F0W0K0j0D0\x880\r0', 'Hahaha… Ah !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Wonderful teamwork!
    (0x3AE924, b'W\x00o\x00n\x00d\x00e\x00r\x00f\x00u\x00l\x00 \x00t\x00e\x00a\x00m\x00w\x00o\x00r\x00k\x00!\x00', "Quel jeu d'équipe !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「すごいチームワークだよ！」
    (0x3AE94C, b'\x0c0Y0T0D0\xc10\xfc0\xe00\xef0\xfc0\xaf0`0\x880\x01\xff\r0', 'Belle équipe !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thank you, everyone!
    (0x3AE96C, b'T\x00h\x00a\x00n\x00k\x00 \x00y\x00o\x00u\x00,\x00 \x00e\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00!\x00', 'Merci à tous !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「みんな、ありがとう！」
    (0x3AE998, b'\x0c0\x7f0\x930j0\x010B0\x8a0L0h0F0\x01\xff\r0', 'Merci à tous', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'll never forget this!
    (0x3AE9B4, b"I\x00'\x00l\x00l\x00 \x00n\x00e\x00v\x00e\x00r\x00 \x00f\x00o\x00r\x00g\x00e\x00t\x00 \x00t\x00h\x00i\x00s\x00!\x00", "J'oublierai jamais ça !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「僕はずっと忘れないよ！」
    (0x3AE9E4, b'\x0c0\xd5Po0Z0c0h0\xd8_\x8c0j0D0\x880\x01\xff\r0', 'Inoubliable !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ha!
    (0x3AEA00, b'H\x00a\x00!\x00', 'Ha!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はっ！」
    (0x3AEA08, b'\x0c0o0c0\x01\xff\r0', 'Ha!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't mean to aim at you, but I hope you now understand how the cats felt.
    (0x3AEA18, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00m\x00e\x00a\x00n\x00 \x00t\x00o\x00 \x00a\x00i\x00m\x00 \x00a\x00t\x00 \x00y\x00o\x00u\x00,\x00 \x00b\x00u\x00t\x00 \x00I\x00 \x00h\x00o\x00p\x00e\x00 \x00y\x00o\x00u\x00 \x00n\x00o\x00w\x00 \x00u\x00n\x00d\x00e\x00r\x00s\x00t\x00a\x00n\x00d\x00 \x00h\x00o\x00w\x00 \x00t\x00h\x00e\x00 \x00c\x00a\x00t\x00s\x00 \x00f\x00e\x00l\x00t\x00.\x00", "Je visais pas sur toi. Tu comprends mieux ce qu'ont ressenti les chats ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「狙ったわけじゃないが猫の苦しみがわかったかっ」
    (0x3AEAB4, b'\x0c0\xd9rc0_0\x8f0Q0X0\x830j0D0L0+sn0\xe6\x82W0\x7f0L0\x8f0K0c0_0K0c0\r0', 'Tu vois ce que ça fait ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That ball was from the cats.
    (0x3AEAE8, b'T\x00h\x00a\x00t\x00 \x00b\x00a\x00l\x00l\x00 \x00w\x00a\x00s\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00c\x00a\x00t\x00s\x00.\x00', "C'était de la part des chats.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「今のは猫たちからの一球だ」
    (0x3AEB24, b'\x0c0\xcaNn0o0+s_0a0K0\x890n0\x00N\x03t`0\r0', 'Ça, des chats !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # S, sorry!
    (0x3AEB44, b'S\x00,\x00 \x00s\x00o\x00r\x00r\x00y\x00!\x00', 'D-désolé!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ご、ごめん！」
    (0x3AEB58, b'\x0c0T0\x010T0\x810\x930\x01\xff\r0', 'D-désolé!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Uwa...
    (0x3AEB6C, b'U\x00w\x00a\x00.\x00.\x00.\x00', 'Ouaa…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うわ…」
    (0x3AEB7C, b'\x0c0F0\x8f0& \r0', 'Ouaa…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Now I've done it...
    (0x3AEB88, b"N\x00o\x00w\x00 \x00I\x00'\x00v\x00e\x00 \x00d\x00o\x00n\x00e\x00 \x00i\x00t\x00.\x00.\x00.\x00", "J'ai fait fort…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「えらいことになった…」
    (0x3AEBB0, b'\x0c0H0\x890D0S0h0k0j0c0_0& \r0', 'La cata…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That looked like it hurt...
    (0x3AEBCC, b'T\x00h\x00a\x00t\x00 \x00l\x00o\x00o\x00k\x00e\x00d\x00 \x00l\x00i\x00k\x00e\x00 \x00i\x00t\x00 \x00h\x00u\x00r\x00t\x00.\x00.\x00.\x00', 'Ça a dû faire mal…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いたそうだ…」
    (0x3AEC04, b'\x0c0D0_0]0F0`0& \r0', 'Aïe, aïe…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # ...Sorry.
    (0x3AEC18, b'.\x00.\x00.\x00S\x00o\x00r\x00r\x00y\x00.\x00', '… Pardon.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「…すまん」
    (0x3AEC2C, b'\x0c0& Y0~0\x930\r0', 'Pardon…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # My hand slipped...
    (0x3AEC3C, b'M\x00y\x00 \x00h\x00a\x00n\x00d\x00 \x00s\x00l\x00i\x00p\x00p\x00e\x00d\x00.\x00.\x00.\x00', "Ça m'a échappé…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「てもとが狂った…」
    (0x3AEC64, b'\x0c0f0\x820h0L0\xc2rc0_0& \r0', "J'ai dévié…", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It's not like I'm aiming at you!
    (0x3AEC80, b"I\x00t\x00'\x00s\x00 \x00n\x00o\x00t\x00 \x00l\x00i\x00k\x00e\x00 \x00I\x00'\x00m\x00 \x00a\x00i\x00m\x00i\x00n\x00g\x00 \x00a\x00t\x00 \x00y\x00o\x00u\x00!\x00", "C'est pas comme si je te visais !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「狙ってるわけじゃないんだぞっ」
    (0x3AECC4, b'\x0c0\xd9rc0f0\x8b0\x8f0Q0X0\x830j0D0\x930`0^0c0\r0', 'Pas fait exprès !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Nh!
    (0x3AECE8, b'N\x00h\x00!\x00', 'Nh!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「んっ」
    (0x3AECF0, b'\x0c0\x930c0\r0', 'Nh!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ho!
    (0x3AECFC, b'H\x00o\x00!\x00', 'Ho!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ほっ」
    (0x3AED04, b'\x0c0{0c0\r0', 'Ho!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Yo!
    (0x3AED10, b'Y\x00o\x00!\x00', 'Yo!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「よっ」
    (0x3AED18, b'\x0c0\x880c0\r0', 'Yo!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Tei!
    (0x3AED24, b'T\x00e\x00i\x00!\x00', 'Tei !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ていっ」
    (0x3AED30, b'\x0c0f0D0c0\r0', 'Tei !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Oh!
    (0x3AED3C, b'O\x00h\x00!\x00', 'Oh!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おっ」
    (0x3AED44, b'\x0c0J0c0\r0', 'Oh!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Careful!
    (0x3AED50, b'C\x00a\x00r\x00e\x00f\x00u\x00l\x00!\x00', 'Gare !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あぶなっ」
    (0x3AED64, b'\x0c0B0v0j0c0\r0', 'Gare !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Was it me!? Was it my fault!?
    (0x3AED74, b'W\x00a\x00s\x00 \x00i\x00t\x00 \x00m\x00e\x00!\x00?\x00 \x00W\x00a\x00s\x00 \x00i\x00t\x00 \x00m\x00y\x00 \x00f\x00a\x00u\x00l\x00t\x00!\x00?\x00', "Moi!? C'est ma faute!?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あたしかっ！　あたしのせいなのか！？」
    (0x3AEDB0, b'\x0c0B0_0W0K0c0\x01\xff\x000B0_0W0n0[0D0j0n0K0\x01\xff\x1f\xff\r0', "C'est ma faute, là !?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Uaaa, you all right!?
    (0x3AEDDC, b'U\x00a\x00a\x00a\x00,\x00 \x00y\x00o\x00u\x00 \x00a\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00!\x00?\x00', 'Ouah ! Ça va !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うあぁっ、大丈夫か！？」
    (0x3AEE08, b"\x0c0F0B0A0c0\x010'Y\x08N+YK0\x01\xff\x1f\xff\r0", 'Hé, ça va !?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Oh no!
    (0x3AEE24, b'O\x00h\x00 \x00n\x00o\x00!\x00', 'Oh non!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「しまったあぁぁ！」
    (0x3AEE34, b'\x0c0W0~0c0_0B0A0A0\x01\xff\r0', 'Oh non!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haah!?
    (0x3AEE4C, b'H\x00a\x00a\x00h\x00!\x00?\x00', 'Hein !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はっ！？」
    (0x3AEE5C, b'\x0c0o0c0\x01\xff\x1f\xff\r0', 'Hein !?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I didn't mean to do that!!
    (0x3AEE6C, b"I\x00 \x00d\x00i\x00d\x00n\x00'\x00t\x00 \x00m\x00e\x00a\x00n\x00 \x00t\x00o\x00 \x00d\x00o\x00 \x00t\x00h\x00a\x00t\x00!\x00!\x00", "J'ai pas fait exprès !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「やってしまった！！」
    (0x3AEEA4, b'\x0c0\x840c0f0W0~0c0_0\x01\xff\x01\xff\r0', 'La boulette', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Heyy!
    (0x3AEEBC, b'H\x00e\x00y\x00y\x00!\x00', 'Héé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こらー！」
    (0x3AEEC8, b'\x0c0S0\x890\xfc0\x01\xff\r0', 'Héé !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hey!
    (0x3AEED8, b'H\x00e\x00y\x00!\x00', 'Hé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こらっ」
    (0x3AEEE4, b'\x0c0S0\x890c0\r0', 'Hé !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # What was that!
    (0x3AEEF0, b'W\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00t\x00h\x00a\x00t\x00!\x00', "C'était quoi !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「なにすんじゃっ」
    (0x3AEF10, b'\x0c0j0k0Y0\x930X0\x830c0\r0', 'Mais hé !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That's so pitiful!
    (0x3AEF24, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00s\x00o\x00 \x00p\x00i\x00t\x00i\x00f\x00u\x00l\x00!\x00", 'Pauvre bête !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「かわいそうだろ！」
    (0x3AEF4C, b'\x0c0K0\x8f0D0]0F0`0\x8d0\x01\xff\r0', 'Le pauvre !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Whaaa-!?
    (0x3AEF64, b'W\x00h\x00a\x00a\x00a\x00-\x00!\x00?\x00', 'Quoi !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「なああぁっ！？」
    (0x3AEF78, b'\x0c0j0B0B0A0c0\x01\xff\x1f\xff\r0', 'Quoi !?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You hurt it!
    (0x3AEF8C, b'Y\x00o\x00u\x00 \x00h\x00u\x00r\x00t\x00 \x00i\x00t\x00!\x00', 'Il est blessé', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いたそーだろっ！」
    (0x3AEFA8, b'\x0c0D0_0]0\xfc0`0\x8d0c0\x01\xff\r0', 'Ça fait mal', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You made it cry!
    (0x3AEFC0, b'Y\x00o\x00u\x00 \x00m\x00a\x00d\x00e\x00 \x00i\x00t\x00 \x00c\x00r\x00y\x00!\x00', 'Il en pleure!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あんなに鳴いてるだろっ！」
    (0x3AEFE4, b'\x0c0B0\x930j0k0\xf4\x9cD0f0\x8b0`0\x8d0c0\x01\xff\r0', 'Il en pleure!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # They'll start avoiding me because of you!
    (0x3AF008, b"T\x00h\x00e\x00y\x00'\x00l\x00l\x00 \x00s\x00t\x00a\x00r\x00t\x00 \x00a\x00v\x00o\x00i\x00d\x00i\x00n\x00g\x00 \x00m\x00e\x00 \x00b\x00e\x00c\x00a\x00u\x00s\x00e\x00 \x00o\x00f\x00 \x00y\x00o\x00u\x00!\x00", "Ils vont m'éviter à cause de toi !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あたしに寄ってこなくなるだろっ！」
    (0x3AF05C, b'\x0c0B0_0W0k0\xc4[c0f0S0j0O0j0\x8b0`0\x8d0c0\x01\xff\r0', 'Ils vont me fuir !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Still not done!?
    (0x3AF084, b'S\x00t\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00d\x00o\x00n\x00e\x00!\x00?\x00', "T'as pas fini !?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「またかっ」
    (0x3AF0A8, b'\x0c0~0_0K0c0\r0', 'Encore', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # How many times does this make!?
    (0x3AF0B8, b'H\x00o\x00w\x00 \x00m\x00a\x00n\x00y\x00 \x00t\x00i\x00m\x00e\x00s\x00 \x00d\x00o\x00e\x00s\x00 \x00t\x00h\x00i\x00s\x00 \x00m\x00a\x00k\x00e\x00!\x00?\x00', 'Combien de fois, là !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「なんど当てるんだっ」
    (0x3AF0F8, b'\x0c0j0\x930i0S_f0\x8b0\x930`0c0\r0', 'Combien !?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Are you aiming at them!?
    (0x3AF110, b'A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00a\x00i\x00m\x00i\x00n\x00g\x00 \x00a\x00t\x00 \x00t\x00h\x00e\x00m\x00!\x00?\x00', 'Tu les vises ou quoi !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「狙ってるのかっ」
    (0x3AF144, b'\x0c0\xd9rc0f0\x8b0n0K0c0\r0', 'Exprès !?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # How many times does that make!
    (0x3AF158, b'H\x00o\x00w\x00 \x00m\x00a\x00n\x00y\x00 \x00t\x00i\x00m\x00e\x00s\x00 \x00d\x00o\x00e\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00a\x00k\x00e\x00!\x00', 'Ça fait combien de fois !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「これで何度目だっ」
    (0x3AF198, b'\x0c0S0\x8c0g0UO\xa6^\xeev`0c0\r0', 'Encore !?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you hate cats!?
    (0x3AF1B0, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00h\x00a\x00t\x00e\x00 \x00c\x00a\x00t\x00s\x00!\x00?\x00', 'Tu hais les chats!?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おまえ猫きらいなのかっ」
    (0x3AF1D8, b'\x0c0J0~0H0+sM0\x890D0j0n0K0c0\r0', 'Tu les hais ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'm gonna hit you!
    (0x3AF1F4, b"I\x00'\x00m\x00 \x00g\x00o\x00n\x00n\x00a\x00 \x00h\x00i\x00t\x00 \x00y\x00o\x00u\x00!\x00", 'Je vais te frapper!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あたしもおまえにぶつけるぞっ」
    (0x3AF21C, b'\x0c0B0_0W0\x820J0~0H0k0v0d0Q0\x8b0^0c0\r0', 'Tu vas voir, toi', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you have unpleasant memories with cats, or what!?
    (0x3AF240, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00h\x00a\x00v\x00e\x00 \x00u\x00n\x00p\x00l\x00e\x00a\x00s\x00a\x00n\x00t\x00 \x00m\x00e\x00m\x00o\x00r\x00i\x00e\x00s\x00 \x00w\x00i\x00t\x00h\x00 \x00c\x00a\x00t\x00s\x00,\x00 \x00o\x00r\x00 \x00w\x00h\x00a\x00t\x00!\x00?\x00', 'Tu as de mauvais souvenirs avec les chats ou quoi !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「なんだ猫で嫌な思い出でもあるのかっ」
    (0x3AF2AC, b'\x0c0j0\x930`0+sg0\xccZj0\x1d`D0\xfaQg0\x820B0\x8b0n0K0c0\r0', 'Un trauma de chat ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Stop venting your anger on cats!
    (0x3AF2D8, b'S\x00t\x00o\x00p\x00 \x00v\x00e\x00n\x00t\x00i\x00n\x00g\x00 \x00y\x00o\x00u\x00r\x00 \x00a\x00n\x00g\x00e\x00r\x00 \x00o\x00n\x00 \x00c\x00a\x00t\x00s\x00!\x00', 'Arrête de te défouler sur eux !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「猫に八つ当たりかっ」
    (0x3AF31C, b'\x0c0+sk0kQd0S__0\x8a0K0c0\r0', 'Vengeance ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Is that your idea of fun!?
    (0x3AF334, b'I\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00y\x00o\x00u\x00r\x00 \x00i\x00d\x00e\x00a\x00 \x00o\x00f\x00 \x00f\x00u\x00n\x00!\x00?\x00', 'Tu trouves ça drôle !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなことし続けて楽しいかっ」
    (0x3AF36C, b'\x0c0]0\x930j0S0h0W0\x9a}Q0f0}iW0D0K0c0\r0', "Ça t'amuse, ça ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I hate you, Riki!
    (0x3AF390, b'I\x00 \x00h\x00a\x00t\x00e\x00 \x00y\x00o\x00u\x00,\x00 \x00R\x00i\x00k\x00i\x00!\x00', 'Je te hais, Riki!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹なんて嫌いだっ」
    (0x3AF3B4, b'\x0c0\x06t9jj0\x930f0\xccZD0`0c0\r0', 'Je te hais !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you have unpleasant memories with cats, or what!
    (0x3AF3D0, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00h\x00a\x00v\x00e\x00 \x00u\x00n\x00p\x00l\x00e\x00a\x00s\x00a\x00n\x00t\x00 \x00m\x00e\x00m\x00o\x00r\x00i\x00e\x00s\x00 \x00w\x00i\x00t\x00h\x00 \x00c\x00a\x00t\x00s\x00,\x00 \x00o\x00r\x00 \x00w\x00h\x00a\x00t\x00!\x00', "T'as un mauvais souvenir avec les chats ou quoi !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Fuka――!
    (0x3AF438, b'F\x00u\x00k\x00a\x00\x15 \x15 !\x00', 'Frrr !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふかーっ！」
    (0x3AF448, b'\x0c0u0K0\xfc0c0\x01\xff\r0', 'Frrr !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You're gonna die!
    (0x3AF458, b"Y\x00o\x00u\x00'\x00r\x00e\x00 \x00g\x00o\x00n\x00n\x00a\x00 \x00d\x00i\x00e\x00!\x00", 'Tu vas mourir !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おまえは…死ぬ」
    (0x3AF47C, b'\x0c0J0~0H0o0& {kl0\r0', "T'es mort", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Riki, bad!
    (0x3AF490, b'R\x00i\x00k\x00i\x00,\x00 \x00b\x00a\x00d\x00!\x00', 'Vilain Riki', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹、めっだ！」
    (0x3AF4A8, b'\x0c0\x06t9j\x010\x810c0`0\x01\xff\r0', 'Non, Riki', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You must not do that!
    (0x3AF4BC, b'Y\x00o\x00u\x00 \x00m\x00u\x00s\x00t\x00 \x00n\x00o\x00t\x00 \x00d\x00o\x00 \x00t\x00h\x00a\x00t\x00!\x00', 'Il faut pas faire ça!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなことしたらめーっ！　だっ」
    (0x3AF4E8, b'\x0c0]0\x930j0S0h0W0_0\x890\x810\xfc0c0\x01\xff\x000`0c0\r0', 'Pas ça, voyons !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Howaa-!?
    (0x3AF50C, b'H\x00o\x00w\x00a\x00a\x00-\x00!\x00?\x00', 'Qu-quoi!?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ほわぁー！？」
    (0x3AF520, b'\x0c0{0\x8f0A0\xfc0\x01\xff\x1f\xff\r0', 'Qu-quoi!?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # U, uee-n!
    (0x3AF534, b'U\x00,\x00 \x00u\x00e\x00e\x00-\x00n\x00!\x00', 'O-ouin !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「う、うえぇーんっ」
    (0x3AF548, b'\x0c0F0\x010F0H0G0\xfc0\x930c0\r0', 'O-ouin !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ha ra ho ro hi ree...
    (0x3AF560, b'H\x00a\x00 \x00r\x00a\x00 \x00h\x00o\x00 \x00r\x00o\x00 \x00h\x00i\x00 \x00r\x00e\x00e\x00.\x00.\x00.\x00', 'Ha ra ho ro hi rii…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はらほろひれー」
    (0x3AF58C, b'\x0c0o0\x890{0\x8d0r0\x8c0\xfc0\r0', 'Houlala…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hauu～... it came.
    (0x3AF5A0, b'H\x00a\x00u\x00u\x00^\xff.\x00.\x00.\x00 \x00i\x00t\x00 \x00c\x00a\x00m\x00e\x00.\x00', 'Aaah… La voilà.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はうぁ～…きゅう」
    (0x3AF5C4, b'\x0c0o0F0A0^\xff& M0\x850F0\r0', 'Haa… Couic…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Aau～!
    (0x3AF5DC, b'A\x00a\x00u\x00^\xff!\x00', 'Aah !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ああう～」
    (0x3AF5E8, b'\x0c0B0B0F0^\xff\r0', 'Aah !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fuee!
    (0x3AF5F8, b'F\x00u\x00e\x00e\x00!\x00', 'Foui!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふええっ」
    (0x3AF604, b'\x0c0u0H0H0c0\r0', 'Foui!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Careful～!
    (0x3AF614, b'C\x00a\x00r\x00e\x00f\x00u\x00l\x00^\xff!\x00', 'Gare !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あぶなーいっ」
    (0x3AF628, b'\x0c0B0v0j0\xfc0D0c0\r0', 'Gare !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It came here～!
    (0x3AF63C, b'I\x00t\x00 \x00c\x00a\x00m\x00e\x00 \x00h\x00e\x00r\x00e\x00^\xff!\x00', 'Elle arrive !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こっちきたーっ」
    (0x3AF65C, b'\x0c0S0c0a0M0_0\xfc0c0\r0', 'Par ici !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I got it～.
    (0x3AF670, b'I\x00 \x00g\x00o\x00t\x00 \x00i\x00t\x00^\xff.\x00', "Je l'ai !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「とったよ～」
    (0x3AF688, b'\x0c0h0c0_0\x880^\xff\r0', "Je l'ai", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # We got a point～.
    (0x3AF698, b'W\x00e\x00 \x00g\x00o\x00t\x00 \x00a\x00 \x00p\x00o\x00i\x00n\x00t\x00^\xff.\x00', 'Un point à nous!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「げっとですよ～」
    (0x3AF6BC, b'\x0c0R0c0h0g0Y0\x880^\xff\r0', "Je l'ai !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Yeah.
    (0x3AF6D0, b'Y\x00e\x00a\x00h\x00.\x00', 'Oui.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うんー」
    (0x3AF6DC, b'\x0c0F0\x930\xfc0\r0', 'Oui.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It's OK～.
    (0x3AF6E8, b"I\x00t\x00'\x00s\x00 \x00O\x00K\x00^\xff.\x00", 'Ça va…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おっけーですよ～」
    (0x3AF6FC, b'\x0c0J0c0Q0\xfc0g0Y0\x880^\xff\r0', 'Ça va…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I made it.
    (0x3AF714, b'I\x00 \x00m\x00a\x00d\x00e\x00 \x00i\x00t\x00.\x00', 'Réussi !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うまくできたよー」
    (0x3AF72C, b'\x0c0F0~0O0g0M0_0\x880\xfc0\r0', 'Réussi !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'll throw it back now～.
    (0x3AF744, b"I\x00'\x00l\x00l\x00 \x00t\x00h\x00r\x00o\x00w\x00 \x00i\x00t\x00 \x00b\x00a\x00c\x00k\x00 \x00n\x00o\x00w\x00^\xff.\x00", 'Je la relance, là !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「すぐなげるよー」
    (0x3AF778, b'\x0c0Y0P0j0R0\x8b0\x880\xfc0\r0', 'Je lance', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Back home!
    (0x3AF78C, b'B\x00a\x00c\x00k\x00 \x00h\x00o\x00m\x00e\x00!\x00', 'Au marbre !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ばっくほーむー」
    (0x3AF7A4, b'\x0c0p0c0O0{0\xfc0\x800\xfc0\r0', 'Au marbre', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Catch!
    (0x3AF7B8, b'C\x00a\x00t\x00c\x00h\x00!\x00', 'Tiens !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「きゃっちー」
    (0x3AF7C8, b'\x0c0M0\x830c0a0\xfc0\r0', 'Tiens !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Wait a little.
    (0x3AF7D8, b'W\x00a\x00i\x00t\x00 \x00a\x00 \x00l\x00i\x00t\x00t\x00l\x00e\x00.\x00', 'Attends un peu.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ちょっとまってねー」
    (0x3AF7F8, b'\x0c0a0\x870c0h0~0c0f0m0\xfc0\r0', 'Attends !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'm sending it back～.
    (0x3AF810, b"I\x00'\x00m\x00 \x00s\x00e\x00n\x00d\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00b\x00a\x00c\x00k\x00^\xff.\x00", 'Je te la renvoie !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「かえすよ～」
    (0x3AF83C, b'\x0c0K0H0Y0\x880^\xff\r0', 'Tiens !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ta-daah～.
    (0x3AF84C, b'T\x00a\x00-\x00d\x00a\x00a\x00h\x00^\xff.\x00', 'Tadam !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「たらった～」
    (0x3AF860, b'\x0c0_0\x890c0_0^\xff\r0', 'Tadam !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Today just became my catching anniversary day.
    (0x3AF870, b'T\x00o\x00d\x00a\x00y\x00 \x00j\x00u\x00s\x00t\x00 \x00b\x00e\x00c\x00a\x00m\x00e\x00 \x00m\x00y\x00 \x00c\x00a\x00t\x00c\x00h\x00i\x00n\x00g\x00 \x00a\x00n\x00n\x00i\x00v\x00e\x00r\x00s\x00a\x00r\x00y\x00 \x00d\x00a\x00y\x00.\x00', "Aujourd'hui, c'est l'anniversaire de ma prise !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「今日が私のきゃっち記念日ー」
    (0x3AF8D0, b'\x0c0\xcaN\xe5eL0\xc1yn0M0\x830c0a0\x18\x8a\xf5_\xe5e\xfc0\r0', 'Super prise !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Okay!
    (0x3AF8F0, b'O\x00k\x00a\x00y\x00!\x00', 'OK!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はいっ！」
    (0x3AF8FC, b'\x0c0o0D0c0\x01\xff\r0', 'OK!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Bull's eye.
    (0x3AF90C, b"B\x00u\x00l\x00l\x00'\x00s\x00 \x00e\x00y\x00e\x00.\x00", 'En plein !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ばっちりー」
    (0x3AF924, b'\x0c0p0c0a0\x8a0\xfc0\r0', 'Nickel', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fine play～.
    (0x3AF934, b'F\x00i\x00n\x00e\x00 \x00p\x00l\x00a\x00y\x00^\xff.\x00', 'Joli!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふぁいんぷれ～」
    (0x3AF94C, b'\x0c0u0A0D0\x930w0\x8c0^\xff\r0', 'Joli!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It's okay～.
    (0x3AF960, b"I\x00t\x00'\x00s\x00 \x00o\x00k\x00a\x00y\x00^\xff.\x00", 'Ça va…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おっけーだねー」
    (0x3AF978, b'\x0c0J0c0Q0\xfc0`0m0\xfc0\r0', 'Ça va…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It disappeared～.
    (0x3AF98C, b'I\x00t\x00 \x00d\x00i\x00s\x00a\x00p\x00p\x00e\x00a\x00r\x00e\x00d\x00^\xff.\x00', 'Elle a disparu !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「とれたよ～」
    (0x3AF9B0, b'\x0c0h0\x8c0_0\x880^\xff\r0', "Je l'ai", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Watch out-!
    (0x3AF9C0, b'W\x00a\x00t\x00c\x00h\x00 \x00o\x00u\x00t\x00-\x00!\x00', 'Attention !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あぶないあぶないー」
    (0x3AF9D8, b'\x0c0B0v0j0D0B0v0j0D0\xfc0\r0', 'Attention !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ran ran ra～.
    (0x3AF9F0, b'R\x00a\x00n\x00 \x00r\x00a\x00n\x00 \x00r\x00a\x00^\xff.\x00', 'La la la…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「らんらんら～」
    (0x3AFA0C, b'\x0c0\x890\x930\x890\x930\x890^\xff\r0', 'La la la…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hun hun hu-n.
    (0x3AFA20, b'H\x00u\x00n\x00 \x00h\x00u\x00n\x00 \x00h\x00u\x00-\x00n\x00.\x00', 'Hum hum hum…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふんふんふーん」
    (0x3AFA3C, b'\x0c0u0\x930u0\x930u0\xfc0\x930\r0', 'Hum hum…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fue～?
    (0x3AFA50, b'F\x00u\x00e\x00^\xff?\x00', 'Hein?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふえ～」
    (0x3AFA5C, b'\x0c0u0H0^\xff\r0', 'Hein?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This is fun～.
    (0x3AFA68, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00f\x00u\x00n\x00^\xff.\x00', "C'est super!", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「たのしいねー」
    (0x3AFA84, b'\x0c0_0n0W0D0m0\xfc0\r0', "C'est fun", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # My dolly has the flu.
    (0x3AFA98, b'M\x00y\x00 \x00d\x00o\x00l\x00l\x00y\x00 \x00h\x00a\x00s\x00 \x00t\x00h\x00e\x00 \x00f\x00l\x00u\x00.\x00', 'Ma poupée a la grippe', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おちゃらかほいっ」
    (0x3AFAC4, b'\x0c0J0a0\x830\x890K0{0D0c0\r0', 'Et hop là !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ichiro-san threw a laser beam in the pasture.
    (0x3AFAE0, b'I\x00c\x00h\x00i\x00r\x00o\x00-\x00s\x00a\x00n\x00 \x00t\x00h\x00r\x00e\x00w\x00 \x00a\x00 \x00l\x00a\x00s\x00e\x00r\x00 \x00b\x00e\x00a\x00m\x00 \x00i\x00n\x00 \x00t\x00h\x00e\x00 \x00p\x00a\x00s\x00t\x00u\x00r\x00e\x00.\x00', 'Ichiro a lancé un rayon laser au pré.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いちろーさんがまきばでれーざーびーむ～」
    (0x3AFB3C, b'\x0c0D0a0\x8d0\xfc0U0\x930L0~0M0p0g0\x8c0\xfc0V0\xfc0s0\xfc0\x800^\xff\r0', 'Ichiro, tir laser !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # The throwing method directly taught by Kyousuke-san!
    (0x3AFB68, b'T\x00h\x00e\x00 \x00t\x00h\x00r\x00o\x00w\x00i\x00n\x00g\x00 \x00m\x00e\x00t\x00h\x00o\x00d\x00 \x00d\x00i\x00r\x00e\x00c\x00t\x00l\x00y\x00 \x00t\x00a\x00u\x00g\x00h\x00t\x00 \x00b\x00y\x00 \x00K\x00y\x00o\x00u\x00s\x00u\x00k\x00e\x00-\x00s\x00a\x00n\x00!\x00', 'La technique de lancer enseignée par Kyousuke !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「恭介さん直伝とうほうっ」
    (0x3AFBD4, b'\x0c0m`\xcbNU0\x930\xf4v\x1dOh0F0{0F0c0\r0', 'Vu avec Kyo !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Easy.
    (0x3AFBF0, b'E\x00a\x00s\x00y\x00.\x00', 'Aisé.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「容易い」
    (0x3AFBFC, b'\x0c0\xb9[\x13fD0\r0', 'Aisé.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Umu.
    (0x3AFC08, b'U\x00m\x00u\x00.\x00', 'Hum.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うむ」
    (0x3AFC14, b'\x0c0F0\x800\r0', 'Hum.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Is that all?
    (0x3AFC20, b'I\x00s\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00l\x00l\x00?\x00', "C'est tout ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「この程度か」
    (0x3AFC3C, b'\x0c0S0n0\x0bz\xa6^K0\r0', 'Déjà ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hit the ball properly.
    (0x3AFC4C, b'H\x00i\x00t\x00 \x00t\x00h\x00e\x00 \x00b\x00a\x00l\x00l\x00 \x00p\x00r\x00o\x00p\x00e\x00r\x00l\x00y\x00.\x00', 'Frappe correctement.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ちゃんと打て」
    (0x3AFC7C, b'\x0c0a0\x830\x930h0Sbf0\r0', 'Frappe !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Still a ways to go.
    (0x3AFC90, b'S\x00t\x00i\x00l\x00l\x00 \x00a\x00 \x00w\x00a\x00y\x00s\x00 \x00t\x00o\x00 \x00g\x00o\x00.\x00', 'Il y a du chemin.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「まだまだだな」
    (0x3AFCB8, b'\x0c0~0`0~0`0`0j0\r0', 'Moyen…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Remove the cats!
    (0x3AFCCC, b'R\x00e\x00m\x00o\x00v\x00e\x00 \x00t\x00h\x00e\x00 \x00c\x00a\x00t\x00s\x00!\x00', 'Écartez les chats', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「猫どかせ」
    (0x3AFCF0, b'\x0c0+si0K0[0\r0', 'Chats !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Well, work hard.
    (0x3AFD00, b'W\x00e\x00l\x00l\x00,\x00 \x00w\x00o\x00r\x00k\x00 \x00h\x00a\x00r\x00d\x00.\x00', 'Allez, au boulot.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「まあがんばれ」
    (0x3AFD24, b'\x0c0~0B0L0\x930p0\x8c0\r0', 'Vas-y !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Watch closely.
    (0x3AFD38, b'W\x00a\x00t\x00c\x00h\x00 \x00c\x00l\x00o\x00s\x00e\x00l\x00y\x00.\x00', 'Regarde bien.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「見るといい」
    (0x3AFD58, b'\x0c0\x8b\x89\x8b0h0D0D0\r0', 'Mate ça', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hu.
    (0x3AFD68, b'H\x00u\x00.\x00', 'Hm.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふっ」
    (0x3AFD70, b'\x0c0u0c0\r0', 'Hm.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Naive.
    (0x3AFD7C, b'N\x00a\x00i\x00v\x00e\x00.\x00', 'Naïf.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「甘い」
    (0x3AFD8C, b'\x0c0\x18uD0\r0', 'Naïf.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I won't let it go.
    (0x3AFD98, b"I\x00 \x00w\x00o\x00n\x00'\x00t\x00 \x00l\x00e\x00t\x00 \x00i\x00t\x00 \x00g\x00o\x00.\x00", 'Je la lâche pas.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「抜かせん」
    (0x3AFDC0, b'\x0c0\x9cbK0[0\x930\r0', 'Bloqué', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It's an illusion.
    (0x3AFDD0, b"I\x00t\x00'\x00s\x00 \x00a\x00n\x00 \x00i\x00l\x00l\x00u\x00s\x00i\x00o\x00n\x00.\x00", "C'est un mirage.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「イリュージョンだ」
    (0x3AFDF4, b'\x0c0\xa40\xea0\xe50\xfc0\xb80\xe70\xf30`0\r0', 'Illusion !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It's an afterimage.
    (0x3AFE0C, b"I\x00t\x00'\x00s\x00 \x00a\x00n\x00 \x00a\x00f\x00t\x00e\x00r\x00i\x00m\x00a\x00g\x00e\x00.\x00", 'Image résiduelle', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「残像だ」
    (0x3AFE34, b'\x0c0\x8bk\xcfP`0\r0', 'Ombre', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Out!
    (0x3AFE40, b'O\x00u\x00t\x00!\x00', 'Out !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「アウトだ」
    (0x3AFE4C, b'\x0c0\xa20\xa60\xc80`0\r0', 'Out !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Bring on a challenge.
    (0x3AFE5C, b'B\x00r\x00i\x00n\x00g\x00 \x00o\x00n\x00 \x00a\x00 \x00c\x00h\x00a\x00l\x00l\x00e\x00n\x00g\x00e\x00.\x00', "J'attends le défi.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「次回にチャレンジ」
    (0x3AFE88, b'\x0c0!k\xdeVk0\xc10\xe30\xec0\xf30\xb80\r0', 'Réessaie !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fufufu...
    (0x3AFEA0, b'F\x00u\x00f\x00u\x00f\x00u\x00.\x00.\x00.\x00', 'Hé hé hé…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「フフフ…」
    (0x3AFEB4, b'\x0c0\xd50\xd50\xd50& \r0', 'Fufufu…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fuhahahahahahaha!
    (0x3AFEC4, b'F\x00u\x00h\x00a\x00h\x00a\x00h\x00a\x00h\x00a\x00h\x00a\x00h\x00a\x00h\x00a\x00!\x00', 'Mouahahahahaha !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「フハハハハハハハ」
    (0x3AFEE8, b'\x0c0\xd50\xcf0\xcf0\xcf0\xcf0\xcf0\xcf0\xcf0\r0', 'Wahahaha !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # No trouble.
    (0x3AFF00, b'N\x00o\x00 \x00t\x00r\x00o\x00u\x00b\x00l\x00e\x00.\x00', 'Sans souci.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「造作もない」
    (0x3AFF18, b'\x0c0 \x90\\O\x820j0D0\r0', 'Facile', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Find the balls.
    (0x3AFF28, b'F\x00i\x00n\x00d\x00 \x00t\x00h\x00e\x00 \x00b\x00a\x00l\x00l\x00s\x00.\x00', 'Vite les balles', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「つかもうぜ」
    (0x3AFF48, b'\x0c0d0K0\x820F0\\0\r0', 'Chope !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Look out for them all.
    (0x3AFF58, b'L\x00o\x00o\x00k\x00 \x00o\x00u\x00t\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00e\x00m\x00 \x00a\x00l\x00l\x00.\x00', 'Surveillez-les toutes.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「追いかけろ」
    (0x3AFF88, b'\x0c0\xfd\x8fD0K0Q0\x8d0\r0', 'Cours !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Incidentally, I'm getting tired.
    (0x3AFF98, b"I\x00n\x00c\x00i\x00d\x00e\x00n\x00t\x00a\x00l\x00l\x00y\x00,\x00 \x00I\x00'\x00m\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00t\x00i\x00r\x00e\x00d\x00.\x00", 'Au fait, je commence à fatiguer.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ちなみに結構疲れる」
    (0x3AFFDC, b'\x0c0a0j0\x7f0k0P}\xcbi\xb2u\x8c0\x8b0\r0', 'Crevant, ça…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you know why baseballs are white?
    (0x3AFFF8, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00k\x00n\x00o\x00w\x00 \x00w\x00h\x00y\x00 \x00b\x00a\x00s\x00e\x00b\x00a\x00l\x00l\x00s\x00 \x00a\x00r\x00e\x00 \x00w\x00h\x00i\x00t\x00e\x00?\x00', 'Tu sais pourquoi elles sont blanches?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「何故ボールが白いか知っているか」
    (0x3B0044, b'\x0c0UOEe\xdc0\xfc0\xeb0L0}vD0K0\xe5wc0f0D0\x8b0K0\r0', 'Balle blanche ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Maybe you should consider switching to some other sport.
    (0x3B0068, b'M\x00a\x00y\x00b\x00e\x00 \x00y\x00o\x00u\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00c\x00o\x00n\x00s\x00i\x00d\x00e\x00r\x00 \x00s\x00w\x00i\x00t\x00c\x00h\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00s\x00o\x00m\x00e\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00s\x00p\x00o\x00r\x00t\x00.\x00', 'Tu devrais peut-être te mettre à un autre sport.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「何か別の競技のほうが向いてるんじゃないか」
    (0x3B00DC, b'\x0c0UOK0%Rn0\xf6z\x80bn0{0F0L0\x11TD0f0\x8b0\x930X0\x830j0D0K0\r0', 'Essaie un autre sport !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Won't you hit a ❛Terrifying: the Vanishing Ball❜ or something, sometimes?
    (0x3B0110, b"W\x00o\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00h\x00i\x00t\x00 \x00a\x00 \x00['T\x00e\x00r\x00r\x00i\x00f\x00y\x00i\x00n\x00g\x00:\x00 \x00t\x00h\x00e\x00 \x00V\x00a\x00n\x00i\x00s\x00h\x00i\x00n\x00g\x00 \x00B\x00a\x00l\x00l\x00\\' \x00o\x00r\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00,\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00s\x00?\x00", 'Tu nous fais pas ta ❛Terrifiante balle fantôme❜ pour une fois ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「たまには『恐怖・消える打球』くらい打ってくれ」
    (0x3B01A4, b'\x0c0_0~0k0o0\x0e0P`\x16`\xfb0\x88mH0\x8b0Sb\x03t\x0f0O0\x890D0Sbc0f0O0\x8c0\r0', 'Une frappe fantôme, vas-y', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # At least try to get it past the infield.
    (0x3B01D8, b'A\x00t\x00 \x00l\x00e\x00a\x00s\x00t\x00 \x00t\x00r\x00y\x00 \x00t\x00o\x00 \x00g\x00e\x00t\x00 \x00i\x00t\x00 \x00p\x00a\x00s\x00t\x00 \x00t\x00h\x00e\x00 \x00i\x00n\x00f\x00i\x00e\x00l\x00d\x00.\x00', 'Essaie de dépasser le champ intérieur.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「内野くらい越えろ」
    (0x3B022C, b'\x0c0\x85Q\xce\x91O0\x890D0\x8a\x8dH0\x8d0\r0', 'Plus loin !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Here.
    (0x3B0244, b'H\x00e\x00r\x00e\x00.\x00', 'Hop.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ほら」
    (0x3B0250, b'\x0c0{0\x890\r0', 'Hop.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hmm.
    (0x3B025C, b'H\x00m\x00m\x00.\x00', 'Hum.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふん」
    (0x3B0268, b'\x0c0u0\x930\r0', 'Hum.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Taking your time, huh?
    (0x3B0274, b'T\x00a\x00k\x00i\x00n\x00g\x00 \x00y\x00o\x00u\x00r\x00 \x00t\x00i\x00m\x00e\x00,\x00 \x00h\x00u\x00h\x00?\x00', 'Tu prends ton temps ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「手緩いな」
    (0x3B02A4, b'\x0c0Kb\xe9}D0j0\r0', 'Faible', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ha ha ha.
    (0x3B02B4, b'H\x00a\x00 \x00h\x00a\x00 \x00h\x00a\x00.\x00', 'Ha ha ha.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はっはっは」
    (0x3B02C8, b'\x0c0o0c0o0c0o0\r0', 'Hahaha', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Humu.
    (0x3B02D8, b'H\x00u\x00m\x00u\x00.\x00', 'Hum.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふむ」
    (0x3B02E4, b'\x0c0u0\x800\r0', 'Hum.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Have it back.
    (0x3B02F0, b'H\x00a\x00v\x00e\x00 \x00i\x00t\x00 \x00b\x00a\x00c\x00k\x00.\x00', 'Je la rends.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「返すぞ」
    (0x3B030C, b'\x0c0\xd4\x8fY0^0\r0', 'Hop !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # U menya bolit (It hurts)!
    (0x3B0318, b'U\x00 \x00m\x00e\x00n\x00y\x00a\x00 \x00b\x00o\x00l\x00i\x00t\x00 \x00(\x00I\x00t\x00 \x00h\x00u\x00r\x00t\x00s\x00)\x00!\x00', "U menya bolit (J'ai mal)!", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うめにゃー・ばりーとー（いたいですー）」
    (0x3B034C, b'\x0c0F0\x810k0\x830\xfc0\xfb0p0\x8a0\xfc0h0\xfc0\x08\xffD0_0D0g0Y0\xfc0\t\xff\r0', 'Bolit… Ça fait mal !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Bolit golova (My head hurts)!
    (0x3B0378, b'B\x00o\x00l\x00i\x00t\x00 \x00g\x00o\x00l\x00o\x00v\x00a\x00 \x00(\x00M\x00y\x00 \x00h\x00e\x00a\x00d\x00 \x00h\x00u\x00r\x00t\x00s\x00)\x00!\x00', 'Bolit golova (Mal à la tête)!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ばりーと・がらばー（頭が痛いですー）」
    (0x3B03B4, b'\x0c0p0\x8a0\xfc0h0\xfb0L0\x890p0\xfc0\x08\xff-\x98L0\xdbuD0g0Y0\xfc0\t\xff\r0', 'Bolit… Ma tête !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Bolit zhivot (My stomach hurts)!
    (0x3B03E0, b'B\x00o\x00l\x00i\x00t\x00 \x00z\x00h\x00i\x00v\x00o\x00t\x00 \x00(\x00M\x00y\x00 \x00s\x00t\x00o\x00m\x00a\x00c\x00h\x00 \x00h\x00u\x00r\x00t\x00s\x00)\x00!\x00', 'Bolit zhivot (Mal au ventre) !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ばりーと・じおー（おなかがいたいですー）」
    (0x3B0424, b'\x0c0p0\x8a0\xfc0h0\xfb0X0J0\xfc0\x08\xffJ0j0K0L0D0_0D0g0Y0\xfc0\t\xff\r0', 'Bolit… Mon ventre !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Wafu!!
    (0x3B0454, b'W\x00a\x00f\x00u\x00!\x00!\x00', 'Wafou !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「わふっ！」
    (0x3B0464, b'\x0c0\x8f0u0c0\x01\xff\r0', 'Wafou !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Bolit (Hurts)!
    (0x3B0474, b'B\x00o\x00l\x00i\x00t\x00 \x00(\x00H\x00u\x00r\x00t\x00s\x00)\x00!\x00', 'Bolit (Mal) !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ばりーとー！（いたいっ）」
    (0x3B0494, b'\x0c0p0\x8a0\xfc0h0\xfc0\x01\xff\x08\xffD0_0D0c0\t\xff\r0', 'Bolit (Mal) !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # There is danger!
    (0x3B04B4, b'T\x00h\x00e\x00r\x00e\x00 \x00i\x00s\x00 \x00d\x00a\x00n\x00g\x00e\x00r\x00!\x00', 'Il y a un danger!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「でんじゃぁーですっ」
    (0x3B04D8, b'\x0c0g0\x930X0\x830A0\xfc0g0Y0c0\r0', 'Danger !!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ouch!
    (0x3B04F0, b'O\x00u\x00c\x00h\x00!\x00', 'Aïe !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ぁうちーっ」
    (0x3B04FC, b'\x0c0A0F0a0\xfc0c0\r0', 'Aïe !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Uyaa!
    (0x3B050C, b'U\x00y\x00a\x00a\x00!\x00', 'Ouaa!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うゃ～っ」
    (0x3B0518, b'\x0c0F0\x830^\xffc0\r0', 'Ouaa!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fuyaa!
    (0x3B0528, b'F\x00u\x00y\x00a\x00a\x00!\x00', 'Fouaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふゃーっ」
    (0x3B0538, b'\x0c0u0\x830\xfc0c0\r0', 'Fouaa !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Here!
    (0x3B0548, b'H\x00e\x00r\x00e\x00!\x00', 'Hop!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はいっ」
    (0x3B0554, b'\x0c0o0D0c0\r0', 'Hop!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Odin!
    (0x3B0560, b'O\x00d\x00i\x00n\x00!\x00', 'Odin!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あじーん！」
    (0x3B056C, b'\x0c0B0X0\xfc0\x930\x01\xff\r0', 'Odin!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Dva!
    (0x3B057C, b'D\x00v\x00a\x00!\x00', 'Dva !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「どう゛ぁ！」
    (0x3B0588, b'\x0c0i0F0\x9b0A0\x01\xff\r0', 'Dva !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Tri!
    (0x3B0598, b'T\x00r\x00i\x00!\x00', 'Tri !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「とぅり！」
    (0x3B05A4, b'\x0c0h0E0\x8a0\x01\xff\r0', 'Tri !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Chetire!
    (0x3B05B4, b'C\x00h\x00e\x00t\x00i\x00r\x00e\x00!\x00', 'Tchetyré!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ちとーり！」
    (0x3B05C8, b'\x0c0a0h0\xfc0\x8a0\x01\xff\r0', 'Tchetyr', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Pyat!
    (0x3B05D8, b'P\x00y\x00a\x00t\x00!\x00', 'Piat!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「びゃーち！」
    (0x3B05E4, b'\x0c0s0\x830\xfc0a0\x01\xff\r0', 'Piat!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Shest!
    (0x3B05F4, b'S\x00h\x00e\x00s\x00t\x00!\x00', 'Chest !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「しぇすちー！」
    (0x3B0604, b'\x0c0W0G0Y0a0\xfc0\x01\xff\r0', 'Chest !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Okay, wan tsu-!
    (0x3B0618, b'O\x00k\x00a\x00y\x00,\x00 \x00w\x00a\x00n\x00 \x00t\x00s\x00u\x00-\x00!\x00', 'Bon, ouane tou!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はい、わん・つー！」
    (0x3B0638, b'\x0c0o0D0\x010\x8f0\x930\xfb0d0\xfc0\x01\xff\r0', 'Un, deux !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That was a breeze!
    (0x3B0650, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00a\x00 \x00b\x00r\x00e\x00e\x00z\x00e\x00!\x00', "Un jeu d'enfant !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おちゃのこさいさいっ！」
    (0x3B0678, b'\x0c0J0a0\x830n0S0U0D0U0D0c0\x01\xff\r0', 'Du gâteau !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Piece of cake!
    (0x3B0694, b'P\x00i\x00e\x00c\x00e\x00 \x00o\x00f\x00 \x00c\x00a\x00k\x00e\x00!\x00', 'Trop facile !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「朝飯前ですっ」
    (0x3B06B4, b'\x0c0\x1dg\xef\x98MRg0Y0c0\r0', 'Facile !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Yes, my lord!
    (0x3B06C8, b'Y\x00e\x00s\x00,\x00 \x00m\x00y\x00 \x00l\x00o\x00r\x00d\x00!\x00', 'Oui, maître !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いえす、まいろーどっ」
    (0x3B06E4, b'\x0c0D0H0Y0\x010~0D0\x8d0\xfc0i0c0\r0', 'Oui, maître !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Yessir!
    (0x3B0700, b'Y\x00e\x00s\x00s\x00i\x00r\x00!\x00', 'Chef!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いえっさー！」
    (0x3B0710, b'\x0c0D0H0c0U0\xfc0\x01\xff\r0', 'Chef!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Okno means window!
    (0x3B0724, b'O\x00k\x00n\x00o\x00 \x00m\x00e\x00a\x00n\x00s\x00 \x00w\x00i\x00n\x00d\x00o\x00w\x00!\x00', 'Okno: fenêtre!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「窓はあくのーですっ」
    (0x3B074C, b'\x0c0\x93zo0B0O0n0\xfc0g0Y0c0\r0', 'Okno, vitre', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Kyacchingu! Aimu kyacchinga-!
    (0x3B0764, b'K\x00y\x00a\x00c\x00c\x00h\x00i\x00n\x00g\x00u\x00!\x00 \x00A\x00i\x00m\x00u\x00 \x00k\x00y\x00a\x00c\x00c\x00h\x00i\x00n\x00g\x00a\x00-\x00!\x00', 'Kyacchingu! Aimu kyacchinga!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「きゃっちんぐ！　あいむきゃっちんがーですっ！」
    (0x3B07A0, b'\x0c0M0\x830c0a0\x930P0\x01\xff\x000B0D0\x800M0\x830c0a0\x930L0\xfc0g0Y0c0\x01\xff\r0', 'Catch ! Je suis catcheuse', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ei!
    (0x3B07D4, b'E\x00i\x00!\x00', 'Hé!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Sem!
    (0x3B07DC, b'S\x00e\x00m\x00!\x00', 'Sem !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「すいえー！」
    (0x3B07E8, b'\x0c0Y0D0H0\xfc0\x01\xff\r0', 'Sem !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Vosem!
    (0x3B07F8, b'V\x00o\x00s\x00e\x00m\x00!\x00', 'Vosem !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「う゛ぉーすみー！」
    (0x3B0808, b'\x0c0F0\x9b0I0\xfc0Y0\x7f0\xfc0\x01\xff\r0', 'Vosem !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Devyat!
    (0x3B0820, b'D\x00e\x00v\x00y\x00a\x00t\x00!\x00', 'Deviat!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「じぇーびゃー！」
    (0x3B0830, b'\x0c0X0G0\xfc0s0\x830\xfc0\x01\xff\r0', 'Deviat!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「じぇーしゃー」
    (0x3B0844, b'\x0c0X0G0\xfc0W0\x830\xfc0\r0', 'Dessiat !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Odinnadtsat!
    (0x3B0858, b'O\x00d\x00i\x00n\x00n\x00a\x00d\x00t\x00s\x00a\x00t\x00!\x00', 'Odinnadtsat !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あじなーつぁー！」
    (0x3B0874, b'\x0c0B0X0j0\xfc0d0A0\xfc0\x01\xff\r0', 'Odinnadsat', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Nichego!
    (0x3B088C, b'N\x00i\x00c\x00h\x00e\x00g\x00o\x00!\x00', 'Nitchego!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「にちぇぼー！」
    (0x3B08A0, b'\x0c0k0a0G0|0\xfc0\x01\xff\r0', 'Nitchego!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Horosho～.
    (0x3B08B4, b'H\x00o\x00r\x00o\x00s\x00h\x00o\x00^\xff.\x00', 'Khorosho…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はらしょ～」
    (0x3B08C8, b'\x0c0o0\x890W0\x870^\xff\r0', 'Bravo !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Da, da!
    (0x3B08D8, b'D\x00a\x00,\x00 \x00d\x00a\x00!\x00', 'Da, da!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「だーだー！」
    (0x3B08E8, b'\x0c0`0\xfc0`0\xfc0\x01\xff\r0', 'Da, da!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Seibingu! Aimu seibinga-!
    (0x3B08F8, b'S\x00e\x00i\x00b\x00i\x00n\x00g\x00u\x00!\x00 \x00A\x00i\x00m\x00u\x00 \x00s\x00e\x00i\x00b\x00i\x00n\x00g\x00a\x00-\x00!\x00', 'Seibingu! Aimu seibinga!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「せいびんぐ！　あいむせいびんがーですっ！」
    (0x3B092C, b'\x0c0[0D0s0\x930P0\x01\xff\x000B0D0\x800[0D0s0\x930L0\xfc0g0Y0c0\x01\xff\r0', 'Seibingu! Aimu seibinga!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Suro-ingu! Aimu suro-inga-... That's so hard to pronounce...
    (0x3B0960, b"S\x00u\x00r\x00o\x00-\x00i\x00n\x00g\x00u\x00!\x00 \x00A\x00i\x00m\x00u\x00 \x00s\x00u\x00r\x00o\x00-\x00i\x00n\x00g\x00a\x00-\x00.\x00.\x00.\x00 \x00T\x00h\x00a\x00t\x00'\x00s\x00 \x00s\x00o\x00 \x00h\x00a\x00r\x00d\x00 \x00t\x00o\x00 \x00p\x00r\x00o\x00n\x00o\x00u\x00n\x00c\x00e\x00.\x00.\x00.\x00", "Suro-ingu ! Aimu suro-inga… C'est dur à prononcer…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「すろーいんぐ！　あいむすろーいんがー…長いのですっ」
    (0x3B09DC, b'\x0c0Y0\x8d0\xfc0D0\x930P0\x01\xff\x000B0D0\x800Y0\x8d0\xfc0D0\x930L0\xfc0& w\x95D0n0g0Y0c0\r0', 'Throw ! Je suis… Trop long', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Horyasa!
    (0x3B0A14, b'H\x00o\x00r\x00y\x00a\x00s\x00a\x00!\x00', 'Horyasa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ほりゃさっ」
    (0x3B0A28, b'\x0c0{0\x8a0\x830U0c0\r0', 'Hop là', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # OK, OK.
    (0x3B0A38, b'O\x00K\x00,\x00 \x00O\x00K\x00.\x00', 'OK, OK.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はいはい」
    (0x3B0A48, b'\x0c0o0D0o0D0\r0', 'OK, OK.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It's a catch!
    (0x3B0A58, b"I\x00t\x00'\x00s\x00 \x00a\x00 \x00c\x00a\x00t\x00c\x00h\x00!\x00", 'Attrapée !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「キャッチですヨ」
    (0x3B0A74, b'\x0c0\xad0\xe30\xc30\xc10g0Y0\xe80\r0', "Je l'ai !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That was perfect.
    (0x3B0A88, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00p\x00e\x00r\x00f\x00e\x00c\x00t\x00.\x00', "C'était parfait.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「バッチリですヨ」
    (0x3B0AAC, b'\x0c0\xd00\xc30\xc10\xea0g0Y0\xe80\r0', 'Nickel !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Caught!
    (0x3B0AC0, b'C\x00a\x00u\x00g\x00h\x00t\x00!\x00', 'Prise !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「とったー」
    (0x3B0AD0, b'\x0c0h0c0_0\xfc0\r0', 'Prise !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Got it!
    (0x3B0AE0, b'G\x00o\x00t\x00 \x00i\x00t\x00!\x00', "Je l'ai", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「げーっと」
    (0x3B0AF0, b'\x0c0R0\xfc0c0h0\r0', "Je l'ai", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Genius!
    (0x3B0B00, b'G\x00e\x00n\x00i\x00u\x00s\x00!\x00', 'Génie !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「天才的っ」
    (0x3B0B10, b'\x0c0)YMb\x84vc0\r0', 'Génie !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Splendid, wasn't it?
    (0x3B0B20, b"S\x00p\x00l\x00e\x00n\x00d\x00i\x00d\x00,\x00 \x00w\x00a\x00s\x00n\x00'\x00t\x00 \x00i\x00t\x00?\x00", 'Superbe, non ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「華麗だねー」
    (0x3B0B4C, b'\x0c0\xef\x83\x97\x9e`0m0\xfc0\r0', 'Classe', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Watch and be surprised～.
    (0x3B0B5C, b'W\x00a\x00t\x00c\x00h\x00 \x00a\x00n\x00d\x00 \x00b\x00e\x00 \x00s\x00u\x00r\x00p\x00r\x00i\x00s\x00e\x00d\x00^\xff.\x00', 'Regarde et admire !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「見て見て～」
    (0x3B0B90, b'\x0c0\x8b\x89f0\x8b\x89f0^\xff\r0', 'Regarde', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Even Ryan's surprised!
    (0x3B0BA0, b"E\x00v\x00e\x00n\x00 \x00R\x00y\x00a\x00n\x00'\x00s\x00 \x00s\x00u\x00r\x00p\x00r\x00i\x00s\x00e\x00d\x00!\x00", 'Même Ryan est bluffé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ライアンもびっくり！」
    (0x3B0BD0, b'\x0c0\xe90\xa40\xa20\xf30\x820s0c0O0\x8a0\x01\xff\r0', 'Même Ryan !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「私に任せてっ」
    (0x3B0BEC, b'\x0c0\xc1yk0\xfbN[0f0c0\r0', 'À moi !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # My ball!
    (0x3B0C00, b'M\x00y\x00 \x00b\x00a\x00l\x00l\x00!\x00', 'À moi !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「私のボールっ」
    (0x3B0C14, b'\x0c0\xc1yn0\xdc0\xfc0\xeb0c0\r0', 'À moi !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Getting cold feet, huh?
    (0x3B0C28, b'G\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00c\x00o\x00l\x00d\x00 \x00f\x00e\x00e\x00t\x00,\x00 \x00h\x00u\x00h\x00?\x00', 'Tu perds ton courage ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「足元が怖いですネ」
    (0x3B0C58, b'\x0c0\xb3\x8dCQL0\x16`D0g0Y0\xcd0\r0', 'Mes pieds !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # The cat's in the way!
    (0x3B0C70, b"T\x00h\x00e\x00 \x00c\x00a\x00t\x00'\x00s\x00 \x00i\x00n\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00!\x00", 'Le chat est au milieu', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「猫じゃまーっ」
    (0x3B0C9C, b'\x0c0+sX0\x830~0\xfc0c0\r0', 'Ouste !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haruchin good!
    (0x3B0CB0, b'H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00g\x00o\x00o\x00d\x00!\x00', 'Bravo Haruchin!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はるちんうまいっ」
    (0x3B0CD0, b'\x0c0o0\x8b0a0\x930F0~0D0c0\r0', 'Haru gère !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Not yet～.
    (0x3B0CE8, b'N\x00o\x00t\x00 \x00y\x00e\x00t\x00^\xff.\x00', 'Toujours…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「まだまだ～」
    (0x3B0CFC, b'\x0c0~0`0~0`0^\xff\r0', 'Encore', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Moshi moshi ball!
    (0x3B0D0C, b'M\x00o\x00s\x00h\x00i\x00 \x00m\x00o\x00s\x00h\x00i\x00 \x00b\x00a\x00l\x00l\x00!\x00', 'Balle allô-allô !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「むちむちぼーるっ」
    (0x3B0D30, b'\x0c0\x800a0\x800a0|0\xfc0\x8b0c0\r0', 'Balle molle', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fumble!
    (0x3B0D48, b'F\x00u\x00m\x00b\x00l\x00e\x00!\x00', 'Raté !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ファンブル！」
    (0x3B0D58, b'\x0c0\xd50\xa10\xf30\xd60\xeb0\x01\xff\r0', 'Raté !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That was low!
    (0x3B0D6C, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00l\x00o\x00w\x00!\x00', "C'était bas !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「最低だね！」
    (0x3B0D88, b'\x0c0\x00gNO`0m0\x01\xff\r0', 'Nul !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Humph!
    (0x3B0D98, b'H\x00u\x00m\x00p\x00h\x00!\x00', 'Peuh !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふんっ！」
    (0x3B0DA8, b'\x0c0u0\x930c0\x01\xff\r0', 'Peuh !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # And I'm not useless anymore!
    (0x3B0DB8, b"A\x00n\x00d\x00 \x00I\x00'\x00m\x00 \x00n\x00o\x00t\x00 \x00u\x00s\x00e\x00l\x00e\x00s\x00s\x00 \x00a\x00n\x00y\x00m\x00o\x00r\x00e\x00!\x00", 'Et je suis plus inutile !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ダメな子返上！」
    (0x3B0DF4, b'\x0c0\xc00\xe10j0P[\xd4\x8f\nN\x01\xff\r0', 'Je gère !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Don't say I'm useless!
    (0x3B0E08, b"D\x00o\x00n\x00'\x00t\x00 \x00s\x00a\x00y\x00 \x00I\x00'\x00m\x00 \x00u\x00s\x00e\x00l\x00e\x00s\x00s\x00!\x00", 'Me traite pas de nul!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ヤクタタズってゆーなー！」
    (0x3B0E38, b'\x0c0\xe40\xaf0\xbf0\xbf0\xba0c0f0\x860\xfc0j0\xfc0\x01\xff\r0', 'Pas inutile !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haruchin Ultra Throwing!!
    (0x3B0E58, b'H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00U\x00l\x00t\x00r\x00a\x00 \x00T\x00h\x00r\x00o\x00w\x00i\x00n\x00g\x00!\x00!\x00', 'Ultra-lancer de Haruchin!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はるちんウルトラ投げー！！」
    (0x3B0E8C, b'\x0c0o0\x8b0a0\x930\xa60\xeb0\xc80\xe90\x95bR0\xfc0\x01\xff\x01\xff\r0', 'Ultra-lancer !!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haruchin Unlimited Ultra Super Dynamic Miracle Hyper Ultimate Global Excellent Delicious Bombard Power Throwing!!
    (0x3B0EB0, b'H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00U\x00n\x00l\x00i\x00m\x00i\x00t\x00e\x00d\x00 \x00U\x00l\x00t\x00r\x00a\x00 \x00S\x00u\x00p\x00e\x00r\x00 \x00D\x00y\x00n\x00a\x00m\x00i\x00c\x00 \x00M\x00i\x00r\x00a\x00c\x00l\x00e\x00 \x00H\x00y\x00p\x00e\x00r\x00 \x00U\x00l\x00t\x00i\x00m\x00a\x00t\x00e\x00 \x00G\x00l\x00o\x00b\x00a\x00l\x00 \x00E\x00x\x00c\x00e\x00l\x00l\x00e\x00n\x00t\x00 \x00D\x00e\x00l\x00i\x00c\x00i\x00o\x00u\x00s\x00 \x00B\x00o\x00m\x00b\x00a\x00r\x00d\x00 \x00P\x00o\x00w\x00e\x00r\x00 \x00T\x00h\x00r\x00o\x00w\x00i\x00n\x00g\x00!\x00!\x00', 'Hyper-ultra-super lancer miracle dynamique ultime mondial délicieux et surpuissant de Haruchin !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はるちん超ウルトラスーパーダイナミックミラクルハイパーアルティメットグローバルエクセレントデリシャスボンバード迫力スローイングッ！！」
    (0x3B0F98, b'\x0c0o0\x8b0a0\x930\x85\x8d\xa60\xeb0\xc80\xe90\xb90\xfc0\xd10\xfc0\xc00\xa40\xca0\xdf0\xc30\xaf0\xdf0\xe90\xaf0\xeb0\xcf0\xa40\xd10\xfc0\xa20\xeb0\xc60\xa30\xe10\xc30\xc80\xb00\xed0\xfc0\xd00\xeb0\xa80\xaf0\xbb0\xec0\xf30\xc80\xc70\xea0\xb70\xe30\xb90\xdc0\xf30\xd00\xfc0\xc90\xeb\x8f\x9bR\xb90\xed0\xfc0\xa40\xf30\xb00\xc30\x01\xff\x01\xff\r0', 'Haruchin lance son super-méga-hyper-ultra-ultime attaque… !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「それっ」
    (0x3B1024, b'\x0c0]0\x8c0c0\r0', 'Hop !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Look here!
    (0x3B1030, b'L\x00o\x00o\x00k\x00 \x00h\x00e\x00r\x00e\x00!\x00', 'Par ici !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こりゃさっ」
    (0x3B1048, b'\x0c0S0\x8a0\x830U0c0\r0', 'Et hop', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This way, huh!?
    (0x3B1058, b'T\x00h\x00i\x00s\x00 \x00w\x00a\x00y\x00,\x00 \x00h\x00u\x00h\x00!\x00?\x00', 'Par ici, hein!?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こっちかっ」
    (0x3B1078, b'\x0c0S0c0a0K0c0\r0', 'Ici !?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Yeah, yeah!
    (0x3B1088, b'Y\x00e\x00a\x00h\x00,\x00 \x00y\x00e\x00a\x00h\x00!\x00', 'Oui, oui!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はいはいーっ」
    (0x3B10A0, b'\x0c0o0D0o0D0\xfc0c0\r0', 'Oui, oui!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'm trying my best.
    (0x3B10B4, b"I\x00'\x00m\x00 \x00t\x00r\x00y\x00i\x00n\x00g\x00 \x00m\x00y\x00 \x00b\x00e\x00s\x00t\x00.\x00", 'Je fais au mieux.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「がんばってるよん」
    (0x3B10DC, b'\x0c0L0\x930p0c0f0\x8b0\x880\x930\r0', 'À fond !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'll get it, I'll get it～.
    (0x3B10F4, b"I\x00'\x00l\x00l\x00 \x00g\x00e\x00t\x00 \x00i\x00t\x00,\x00 \x00I\x00'\x00l\x00l\x00 \x00g\x00e\x00t\x00 \x00i\x00t\x00^\xff.\x00", "Je l'ai, je l'ai !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「とれるとれる～」
    (0x3B112C, b'\x0c0h0\x8c0\x8b0h0\x8c0\x8b0^\xff\r0', "Je l'ai !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That was weak～.
    (0x3B1140, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00w\x00e\x00a\x00k\x00^\xff.\x00', "C'était mou…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「よわいね～」
    (0x3B1160, b'\x0c0\x880\x8f0D0m0^\xff\r0', 'Faible', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You are out!
    (0x3B1170, b'Y\x00o\x00u\x00 \x00a\x00r\x00e\x00 \x00o\x00u\x00t\x00!\x00', 'Éliminé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「アウトですヨ」
    (0x3B118C, b'\x0c0\xa20\xa60\xc80g0Y0\xe80\r0', 'Éliminé !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Double play!
    (0x3B11A0, b'D\x00o\x00u\x00b\x00l\x00e\x00 \x00p\x00l\x00a\x00y\x00!\x00', 'Double jeu !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ゲッツーですヨ」
    (0x3B11BC, b'\x0c0\xb20\xc30\xc40\xfc0g0Y0\xe80\r0', 'Doublé !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fine play!
    (0x3B11D0, b'F\x00i\x00n\x00e\x00 \x00p\x00l\x00a\x00y\x00!\x00', 'Beau jeu !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ファインプレーっ」
    (0x3B11E8, b'\x0c0\xd50\xa10\xa40\xf30\xd70\xec0\xfc0c0\r0', 'Beau jeu !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This isn't the majors, you know.
    (0x3B1200, b"T\x00h\x00i\x00s\x00 \x00i\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00e\x00 \x00m\x00a\x00j\x00o\x00r\x00s\x00,\x00 \x00y\x00o\x00u\x00 \x00k\x00n\x00o\x00w\x00.\x00", "On n'est pas en ligue majeure.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「メジャーも目じゃないですヨ」
    (0x3B1244, b'\x0c0\xe10\xb80\xe30\xfc0\x820\xeevX0\x830j0D0g0Y0\xe80\r0', 'Même les pros !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Yahoo!
    (0x3B1264, b'Y\x00a\x00h\x00o\x00o\x00!\x00', 'Youhou!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「やふー！」
    (0x3B1274, b'\x0c0\x840u0\xfc0\x01\xff\r0', 'Youhou!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Exciting!!
    (0x3B1284, b'E\x00x\x00c\x00i\x00t\x00i\x00n\x00g\x00!\x00!\x00', 'Trop bien !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「えきさいと！！」
    (0x3B129C, b'\x0c0H0M0U0D0h0\x01\xff\x01\xff\r0', 'Génial !!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Natural high!
    (0x3B12B0, b'N\x00a\x00t\x00u\x00r\x00a\x00l\x00 \x00h\x00i\x00g\x00h\x00!\x00', 'Ça plane !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ナチュラルハイ！」
    (0x3B12CC, b'\x0c0\xca0\xc10\xe50\xe90\xeb0\xcf0\xa40\x01\xff\r0', 'Ça plane !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Alright!
    (0x3B12E4, b'A\x00l\x00r\x00i\x00g\x00h\x00t\x00!\x00', 'Super !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おーらいー」
    (0x3B12F8, b'\x0c0J0\xfc0\x890D0\xfc0\r0', 'Super !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Sweet!
    (0x3B1308, b'S\x00w\x00e\x00e\x00t\x00!\x00', 'Super!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うまいっ」
    (0x3B1318, b'\x0c0F0~0D0c0\r0', 'Super!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Oshambe!
    (0x3B1328, b'O\x00s\x00h\x00a\x00m\x00b\x00e\x00!\x00', 'Ochambe !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おしゃまんべ！」
    (0x3B133C, b'\x0c0J0W0\x830~0\x930y0\x01\xff\r0', 'Ochambe !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Tan yao!
    (0x3B1350, b'T\x00a\x00n\x00 \x00y\x00a\x00o\x00!\x00', 'Tan yao !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「タンヤオ！」
    (0x3B1364, b'\x0c0\xbf0\xf30\xe40\xaa0\x01\xff\r0', 'Tanyao', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Full house!
    (0x3B1374, b'F\x00u\x00l\x00l\x00 \x00h\x00o\x00u\x00s\x00e\x00!\x00', 'Un full !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「フルハウスっ」
    (0x3B138C, b'\x0c0\xd50\xeb0\xcf0\xa60\xb90c0\r0', 'Un full !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Yamada Satou Saitou Uno!
    (0x3B13A0, b'Y\x00a\x00m\x00a\x00d\x00a\x00 \x00S\x00a\x00t\x00o\x00u\x00 \x00S\x00a\x00i\x00t\x00o\x00u\x00 \x00U\x00n\x00o\x00!\x00', 'Yamada, Satou, Saitou,Uno', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「山田佐藤斉藤宇野！」
    (0x3B13D4, b'\x0c0q\\0uPO\xe4\x85\x89e\xe4\x85\x87[\xce\x91\x01\xff\r0', 'Yama, Sato…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That was the best!
    (0x3B13EC, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00t\x00h\x00e\x00 \x00b\x00e\x00s\x00t\x00!\x00', "C'était génial !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「最高だね！」
    (0x3B1414, b'\x0c0\x00g\xd8\x9a`0m0\x01\xff\r0', 'Génial !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # $S020「はるちん超ウルトラスーパーダイナミックミラクルハイパーアルティメットグローバルエクセレントデリシャスボンバード迫力スローイングッ！！」
    (0x3B1428, b'$\x00S\x000\x002\x000\x00\x0c0o0\x8b0a0\x930\x85\x8d\xa60\xeb0\xc80\xe90\xb90\xfc0\xd10\xfc0\xc00\xa40\xca0\xdf0\xc30\xaf0\xdf0\xe90\xaf0\xeb0\xcf0\xa40\xd10\xfc0\xa20\xeb0\xc60\xa30\xe10\xc30\xc80\xb00\xed0\xfc0\xd00\xeb0\xa80\xaf0\xbb0\xec0\xf30\xc80\xc70\xea0\xb70\xe30\xb90\xdc0\xf30\xd00\xfc0\xc90\xeb\x8f\x9bR\xb90\xed0\xfc0\xa40\xf30\xb00\xc30\x01\xff\x01\xff\r0', '$S020Super-méga-hyper-ultra-ultime lancer cosmique de Haruchin !!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ho-!!
    (0x3B14BC, b'H\x00o\x00-\x00!\x00!\x00', 'Ho !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ほーっ！」
    (0x3B14C8, b'\x0c0{0\xfc0c0\x01\xff\r0', 'Ho !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Jump!
    (0x3B14D8, b'J\x00u\x00m\x00p\x00!\x00', 'Saute', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「じゃーんぷっ」
    (0x3B14E4, b'\x0c0X0\x830\xfc0\x930w0c0\r0', 'Saute', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Dive!
    (0x3B14F8, b'D\x00i\x00v\x00e\x00!\x00', 'Bas!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「だーいぶっ」
    (0x3B1504, b'\x0c0`0\xfc0D0v0c0\r0', 'Bas!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haruchin's awesome!!!
    (0x3B1514, b"H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00'\x00s\x00 \x00a\x00w\x00e\x00s\x00o\x00m\x00e\x00!\x00!\x00!\x00", 'Haruchin est géniale!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はるちんかっこいーっ！！」
    (0x3B1540, b'\x0c0o0\x8b0a0\x930K0c0S0D0\xfc0c0\x01\xff\x01\xff\r0', 'Haru, la classe', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Splendid catch!
    (0x3B1560, b'S\x00p\x00l\x00e\x00n\x00d\x00i\x00d\x00 \x00c\x00a\x00t\x00c\x00h\x00!\x00', 'Superbe prise!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「華麗にキャッチ！」
    (0x3B1580, b'\x0c0\xef\x83\x97\x9ek0\xad0\xe30\xc30\xc10\x01\xff\r0', 'Joli gant !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Juump!
    (0x3B1598, b'J\x00u\x00u\x00m\x00p\x00!\x00', 'Saute !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「とびまーすっ」
    (0x3B15A8, b'\x0c0h0s0~0\xfc0Y0c0\r0', 'Saute !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # My clothes are getting dirty.
    (0x3B15BC, b'M\x00y\x00 \x00c\x00l\x00o\x00t\x00h\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00d\x00i\x00r\x00t\x00y\x00.\x00', 'Je salis tous mes vêtements.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「服汚れますネ」
    (0x3B15F8, b'\x0c0\rgZl\x8c0~0Y0\xcd0\r0', 'Ça salit…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haruchin Max Power!
    (0x3B160C, b'H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00M\x00a\x00x\x00 \x00P\x00o\x00w\x00e\x00r\x00!\x00', 'Haruchin à fond !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はるちんまくすぱわー！」
    (0x3B1634, b'\x0c0o0\x8b0a0\x930~0O0Y0q0\x8f0\xfc0\x01\xff\r0', 'Haru à fond !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # There!!
    (0x3B1650, b'T\x00h\x00e\x00r\x00e\x00!\x00!\x00', 'Là !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ていっ！」
    (0x3B1660, b'\x0c0f0D0c0\x01\xff\r0', 'Là !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You're not getting away!
    (0x3B1670, b"Y\x00o\x00u\x00'\x00r\x00e\x00 \x00n\x00o\x00t\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00a\x00w\x00a\x00y\x00!\x00", "Tu vas pas t'en tirer !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ぬかせるかーっ」
    (0x3B16A4, b'\x0c0l0K0[0\x8b0K0\xfc0c0\r0', 'Bloquée !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That was easy!
    (0x3B16B8, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00e\x00a\x00s\x00y\x00!\x00', 'Trop facile !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「余裕でキャッチ！」
    (0x3B16D8, b'\x0c0YO\xd5\x88g0\xad0\xe30\xc30\xc10\x01\xff\r0', 'Trop facile', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fly, fly!
    (0x3B16F0, b'F\x00l\x00y\x00,\x00 \x00f\x00l\x00y\x00!\x00', 'Vole !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「とんでとんでーっ」
    (0x3B1704, b'\x0c0h0\x930g0h0\x930g0\xfc0c0\r0', 'Vole !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ehehe!
    (0x3B171C, b'E\x00h\x00e\x00h\x00e\x00!\x00', 'Hé hé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「えへへっ」
    (0x3B172C, b'\x0c0H0x0x0c0\r0', 'Hé hé !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Eh, uh, oh?
    (0x3B173C, b'E\x00h\x00,\x00 \x00u\x00h\x00,\x00 \x00o\x00h\x00?\x00', 'Hein? Euh?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ありゃりゃ？」
    (0x3B1754, b'\x0c0B0\x8a0\x830\x8a0\x830\x1f\xff\r0', 'Euh… ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Think I messed up...
    (0x3B1768, b'T\x00h\x00i\x00n\x00k\x00 \x00I\x00 \x00m\x00e\x00s\x00s\x00e\x00d\x00 \x00u\x00p\x00.\x00.\x00.\x00', "J'ai dû rater…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「しっぱいしちゃった」
    (0x3B1794, b'\x0c0W0c0q0D0W0a0\x830c0_0\r0', "J'ai raté…", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Don't mind!
    (0x3B17AC, b"D\x00o\x00n\x00'\x00t\x00 \x00m\x00i\x00n\x00d\x00!\x00", 'Pas grave !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ドンマイですヨ」
    (0x3B17C4, b'\x0c0\xc90\xf30\xde0\xa40g0Y0\xe80\r0', 'Ça va !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Well, there are days like this too.
    (0x3B17D8, b'W\x00e\x00l\x00l\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00a\x00r\x00e\x00 \x00d\x00a\x00y\x00s\x00 \x00l\x00i\x00k\x00e\x00 \x00t\x00h\x00i\x00s\x00 \x00t\x00o\x00o\x00.\x00', 'Bon, y a des jours comme ça.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あーまあそんな日もありますヨ」
    (0x3B1820, b'\x0c0B0\xfc0~0B0]0\x930j0\xe5e\x820B0\x8a0~0Y0\xe80\r0', 'Ça arrive, hein…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Even Haruchin makes mistakes!
    (0x3B1844, b'E\x00v\x00e\x00n\x00 \x00H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00m\x00a\x00k\x00e\x00s\x00 \x00m\x00i\x00s\x00t\x00a\x00k\x00e\x00s\x00!\x00', 'Même Haruchin se trompe !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はるちんも筆の誤り！」
    (0x3B1880, b'\x0c0o0\x8b0a0\x930\x820F{n0\xa4\x8a\x8a0\x01\xff\r0', 'Même moi… !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Quiet, you!
    (0x3B189C, b'Q\x00u\x00i\x00e\x00t\x00,\x00 \x00y\x00o\x00u\x00!\x00', 'Tais-toi !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「お静かに」
    (0x3B18B4, b'\x0c0J0Y\x97K0k0\r0', 'Silence', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Don't get in the way.
    (0x3B18C4, b"D\x00o\x00n\x00'\x00t\x00 \x00g\x00e\x00t\x00 \x00i\x00n\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00.\x00", 'Gêne pas le jeu.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「邪魔しないように」
    (0x3B18F0, b'\x0c0\xaa\x90T\x9bW0j0D0\x880F0k0\r0', 'Du calme !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Wasn't that dangerous?
    (0x3B1908, b"W\x00a\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00d\x00a\x00n\x00g\x00e\x00r\x00o\x00u\x00s\x00?\x00", "C'était dangereux, non?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「危ないですよ？」
    (0x3B1938, b'\x0c0qSj0D0g0Y0\x880\x1f\xff\r0', 'Danger !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Why don't you aim?
    (0x3B194C, b"W\x00h\x00y\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00a\x00i\x00m\x00?\x00", 'Et si tu visais ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「狙ってませんか」
    (0x3B1974, b'\x0c0\xd9rc0f0~0[0\x930K0\r0', 'Exprès ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # ...Defense not working.
    (0x3B1988, b'.\x00.\x00.\x00D\x00e\x00f\x00e\x00n\x00s\x00e\x00 \x00n\x00o\x00t\x00 \x00w\x00o\x00r\x00k\x00i\x00n\x00g\x00.\x00', '… Défense inefficace.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「…守備、やってません」
    (0x3B19B8, b'\x0c0& \x88[\x99P\x010\x840c0f0~0[0\x930\r0', 'Pas de garde…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # The other way?
    (0x3B19D4, b'T\x00h\x00e\x00 \x00o\x00t\x00h\x00e\x00r\x00 \x00w\x00a\x00y\x00?\x00', "De l'autre côté", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「他の方を」
    (0x3B19F4, b'\x0c0\xd6Nn0\xb9e\x920\r0', 'Là-bas', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That sucked...
    (0x3B1A04, b'T\x00h\x00a\x00t\x00 \x00s\x00u\x00c\x00k\x00e\x00d\x00.\x00.\x00.\x00', "C'était nul…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「最悪です…」
    (0x3B1A24, b'\x0c0\x00g\xaa`g0Y0& \r0', "L'horreur", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Every dog has its day, as the saying goes...
    (0x3B1A38, b'E\x00v\x00e\x00r\x00y\x00 \x00d\x00o\x00g\x00 \x00h\x00a\x00s\x00 \x00i\x00t\x00s\x00 \x00d\x00a\x00y\x00,\x00 \x00a\x00s\x00 \x00t\x00h\x00e\x00 \x00s\x00a\x00y\x00i\x00n\x00g\x00 \x00g\x00o\x00e\x00s\x00.\x00.\x00.\x00', 'Même un chien a son heure de gloire…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「犬も歩けば棒に当たる、とは言いますが…」
    (0x3B1A94, b'\x0c0\xacr\x820ikQ0p0\xd2hk0S__0\x8b0\x010h0o0\x00\x8aD0~0Y0L0& \r0', 'Le coup du sort, hein', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Please be careful.
    (0x3B1AC0, b'P\x00l\x00e\x00a\x00s\x00e\x00 \x00b\x00e\x00 \x00c\x00a\x00r\x00e\x00f\x00u\x00l\x00.\x00', 'Fais attention.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「気をつけてください」
    (0x3B1AE8, b'\x0c0\x17l\x920d0Q0f0O0`0U0D0\r0', 'Attention !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # And you hit me again.
    (0x3B1B00, b'A\x00n\x00d\x00 \x00y\x00o\x00u\x00 \x00h\x00i\x00t\x00 \x00m\x00e\x00 \x00a\x00g\x00a\x00i\x00n\x00.\x00', "Tu m'as encore eue.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「また、ぶつけましたね」
    (0x3B1B2C, b'\x0c0~0_0\x010v0d0Q0~0W0_0m0\r0', 'Encore moi ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you hold a grudge against me or something...
    (0x3B1B48, b'D\x00o\x00 \x00y\x00o\x00u\x00 \x00h\x00o\x00l\x00d\x00 \x00a\x00 \x00g\x00r\x00u\x00d\x00g\x00e\x00 \x00a\x00g\x00a\x00i\x00n\x00s\x00t\x00 \x00m\x00e\x00 \x00o\x00r\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00.\x00.\x00.\x00', "Tu m'en veux ou quoi…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「わたしに何か恨みでも…」
    (0x3B1BA8, b'\x0c0\x8f0_0W0k0UOK0h`\x7f0g0\x820& \r0', "Tu m'en veux…", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Shot!
    (0x3B1BC4, b'S\x00h\x00o\x00t\x00!\x00', 'Tir !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ショット！」
    (0x3B1BD0, b'\x0c0\xb70\xe70\xc30\xc80\x01\xff\r0', 'Tir !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Whoo, cool!
    (0x3B1BE0, b'W\x00h\x00o\x00o\x00,\x00 \x00c\x00o\x00o\x00l\x00!\x00', 'Oh, classe!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ひゅークール！」
    (0x3B1BF8, b'\x0c0r0\x850\xfc0\xaf0\xfc0\xeb0\x01\xff\r0', 'Trop cool', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Clear!
    (0x3B1C0C, b'C\x00l\x00e\x00a\x00r\x00!\x00', 'Dégagé!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「クリア！」
    (0x3B1C1C, b'\x0c0\xaf0\xea0\xa20\x01\xff\r0', 'Dégagé!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Guu!
    (0x3B1C2C, b'G\x00u\x00u\x00!\x00', 'Grr !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「グゥッ！」
    (0x3B1C38, b'\x0c0\xb00\xa50\xc30\x01\xff\r0', 'Grr !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Exciting!
    (0x3B1C48, b'E\x00x\x00c\x00i\x00t\x00i\x00n\x00g\x00!\x00', 'Trop bien', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「エキサイティング！」
    (0x3B1C5C, b'\x0c0\xa80\xad0\xb50\xa40\xc60\xa30\xf30\xb00\x01\xff\r0', 'Trop bien', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It's a miracle!
    (0x3B1C74, b"I\x00t\x00'\x00s\x00 \x00a\x00 \x00m\x00i\x00r\x00a\x00c\x00l\x00e\x00!\x00", 'Un miracle !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「イッツミラクゥ！」
    (0x3B1C94, b'\x0c0\xa40\xc30\xc40\xdf0\xe90\xaf0\xa50\x01\xff\r0', 'Un miracle', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # So good!
    (0x3B1CAC, b'S\x00o\x00 \x00g\x00o\x00o\x00d\x00!\x00', 'Bravo !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ソーグッ！」
    (0x3B1CC0, b'\x0c0\xbd0\xfc0\xb00\xc30\x01\xff\r0', 'Bravo !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「ナイス！」
    (0x3B1CD0, b'\x0c0\xca0\xa40\xb90\x01\xff\r0', 'Bravo !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hu!
    (0x3B1CE0, b'H\x00u\x00!\x00', 'Hu!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Ya!
    (0x3B1CE8, b'Y\x00a\x00!\x00', 'Ya!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「やっ」
    (0x3B1CF0, b'\x0c0\x840c0\r0', 'Ya!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「はっ」
    (0x3B1CFC, b'\x0c0o0c0\r0', 'Ha !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ta!
    (0x3B1D08, b'T\x00a\x00!\x00', 'Ta!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「たっ」
    (0x3B1D10, b'\x0c0_0c0\r0', 'Ta!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Heere!
    (0x3B1D1C, b'H\x00e\x00e\x00r\x00e\x00!\x00', 'Ici !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そーれっ」
    (0x3B1D2C, b'\x0c0]0\xfc0\x8c0c0\r0', 'Ici !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # There.
    (0x3B1D3C, b'T\x00h\x00e\x00r\x00e\x00.\x00', 'Voilà.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Yaa!
    (0x3B1D4C, b'Y\x00a\x00a\x00!\x00', 'Yaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「やあっ」
    (0x3B1D58, b'\x0c0\x840B0c0\r0', 'Yaa !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Dou!
    (0x3B1D64, b'D\x00o\x00u\x00!\x00', 'Dou !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「とうっ」
    (0x3B1D70, b'\x0c0h0F0c0\r0', 'Dou !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fuah!
    (0x3B1D7C, b'F\x00u\x00a\x00h\x00!\x00', 'Wouh!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふんっ」
    (0x3B1D88, b'\x0c0u0\x930c0\r0', 'Wouh!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hyah!
    (0x3B1D94, b'H\x00y\x00a\x00h\x00!\x00', 'Hyah!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「てあっ」
    (0x3B1DA0, b'\x0c0f0B0c0\r0', 'Hyah!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Taah!
    (0x3B1DAC, b'T\x00a\x00a\x00h\x00!\x00', 'Taah!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「たあっ」
    (0x3B1DB8, b'\x0c0_0B0c0\r0', 'Taah!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「いてっ！」
    (0x3B1DC4, b'\x0c0D0f0c0\x01\xff\r0', 'Aïe !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Gofu!
    (0x3B1DD4, b'G\x00o\x00f\x00u\x00!\x00', 'Gof !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ごふっ」
    (0x3B1DE0, b'\x0c0T0u0c0\r0', 'Gof !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Gufu!
    (0x3B1DEC, b'G\x00u\x00f\x00u\x00!\x00', 'Gouf!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ぐふっ」
    (0x3B1DF8, b'\x0c0P0u0c0\r0', 'Gouf!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ugh!
    (0x3B1E04, b'U\x00g\x00h\x00!\x00', 'Argh!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うぐっ」
    (0x3B1E10, b'\x0c0F0P0c0\r0', 'Argh!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # ...Sorry!
    (0x3B1E1C, b'.\x00.\x00.\x00S\x00o\x00r\x00r\x00y\x00!\x00', '… Pardon!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「…ごめん！」
    (0x3B1E30, b'\x0c0& T0\x810\x930\x01\xff\r0', 'Pardon', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Uwaa...
    (0x3B1E40, b'U\x00w\x00a\x00a\x00.\x00.\x00.\x00', 'Ouaa…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うわぁ…」
    (0x3B1E50, b'\x0c0F0\x8f0A0& \r0', 'Ouaa…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ouchie...
    (0x3B1E60, b'O\x00u\x00c\x00h\x00i\x00e\x00.\x00.\x00.\x00', 'Aïe aïe…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「わちゃー…」
    (0x3B1E74, b'\x0c0\x8f0a0\x830\xfc0& \r0', 'Oups…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Now I did it...
    (0x3B1E84, b'N\x00o\x00w\x00 \x00I\x00 \x00d\x00i\x00d\x00 \x00i\x00t\x00.\x00.\x00.\x00', "J'ai fait fort…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「やっちゃった…」
    (0x3B1EA4, b'\x0c0\x840c0a0\x830c0_0& \r0', 'Mince…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # No way...
    (0x3B1EB8, b'N\x00o\x00 \x00w\x00a\x00y\x00.\x00.\x00.\x00', 'Pas vrai…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなぁ…」
    (0x3B1ECC, b'\x0c0]0\x930j0A0& \r0', 'Oh non…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Eep, again...
    (0x3B1EDC, b'E\x00e\x00p\x00,\x00 \x00a\x00g\x00a\x00i\x00n\x00.\x00.\x00.\x00', 'Ah, encore…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ああ、またっ」
    (0x3B1EF8, b'\x0c0B0B0\x010~0_0c0\r0', 'Ah, encore…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This time, wasn't it clearly its own fault!?
    (0x3B1F10, b"T\x00h\x00i\x00s\x00 \x00t\x00i\x00m\x00e\x00,\x00 \x00w\x00a\x00s\x00n\x00'\x00t\x00 \x00i\x00t\x00 \x00c\x00l\x00e\x00a\x00r\x00l\x00y\x00 \x00i\x00t\x00s\x00 \x00o\x00w\x00n\x00 \x00f\x00a\x00u\x00l\x00t\x00!\x00?\x00", "Cette fois, c'était clairement sa faute !?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「今の自ら当たりにいったよね！？」
    (0x3B1F6C, b'\x0c0\xcaNn0\xea\x81\x890S__0\x8a0k0D0c0_0\x880m0\x01\xff\x1f\xff\r0', "Tu l'as cherché !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You could've dodged that just now...
    (0x3B1F90, b"Y\x00o\x00u\x00 \x00c\x00o\x00u\x00l\x00d\x00'\x00v\x00e\x00 \x00d\x00o\x00d\x00g\x00e\x00d\x00 \x00t\x00h\x00a\x00t\x00 \x00j\x00u\x00s\x00t\x00 \x00n\x00o\x00w\x00.\x00.\x00.\x00", "T'aurais pu esquiver, là…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「今のはよけてよっ」
    (0x3B1FDC, b'\x0c0\xcaNn0o0\x880Q0f0\x880c0\r0', 'Esquive !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ehh...
    (0x3B1FF4, b'E\x00h\x00h\x00.\x00.\x00.\x00', 'Hein…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「えぇー…」
    (0x3B2004, b'\x0c0H0G0\xfc0& \r0', 'Hein…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Eeh!?
    (0x3B2014, b'E\x00e\x00h\x00!\x00?\x00', 'Hein?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ええっ！？」
    (0x3B2020, b'\x0c0H0H0c0\x01\xff\x1f\xff\r0', 'Hein?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ehh!
    (0x3B2030, b'E\x00h\x00h\x00!\x00', 'Hé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ええー」
    (0x3B203C, b'\x0c0H0H0\xfc0\r0', 'Hé !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Eeeh!
    (0x3B2048, b'E\x00e\x00e\x00h\x00!\x00', 'Héé !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「えええーっ」
    (0x3B2054, b'\x0c0H0H0H0\xfc0c0\r0', 'Héé !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Aight
    (0x3B2064, b'A\x00i\x00g\x00h\x00t\x00', 'Bon.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「しゃあーっ！！」
    (0x3B2070, b'\x0c0W0\x830B0\xfc0c0\x01\xff\x01\xff\r0', 'Bon.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # All right, here I go!!
    (0x3B2084, b'A\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00,\x00 \x00h\x00e\x00r\x00e\x00 \x00I\x00 \x00g\x00o\x00!\x00!\x00', "Bon, c'est parti !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「よしきたーーっ！！」
    (0x3B20B4, b'\x0c0\x880W0M0_0\xfc0\xfc0c0\x01\xff\x01\xff\r0', 'Ça y est !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I've been waiting for this!
    (0x3B20CC, b"I\x00'\x00v\x00e\x00 \x00b\x00e\x00e\x00n\x00 \x00w\x00a\x00i\x00t\x00i\x00n\x00g\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00i\x00s\x00!\x00", "J'attendais que ça !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「待ってました！」
    (0x3B2104, b'\x0c0\x85_c0f0~0W0_0\x01\xff\r0', 'Enfin !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fiiniishiing!
    (0x3B2118, b'F\x00i\x00i\x00n\x00i\x00i\x00s\x00h\x00i\x00i\x00n\x00g\x00!\x00', 'Finition !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ひっさーーーつっ！」
    (0x3B2134, b'\x0c0r0c0U0\xfc0\xfc0\xfc0d0c0\x01\xff\r0', 'Finition !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Oraoraaaa!
    (0x3B214C, b'O\x00r\x00a\x00o\x00r\x00a\x00a\x00a\x00a\x00!\x00', 'Oraoraaaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おらおらああぁーーっ！」
    (0x3B2164, b'\x0c0J0\x890J0\x890B0B0A0\xfc0\xfc0c0\x01\xff\r0', 'Oraoraaaa !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Uoriiaaaaaaaaa!!
    (0x3B2180, b'U\x00o\x00r\x00i\x00i\x00a\x00a\x00a\x00a\x00a\x00a\x00a\x00a\x00a\x00!\x00!\x00', 'Uoriiaaaaaaaaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うおりゃあああぁぁぁーーっ！！」
    (0x3B21A4, b'\x0c0F0J0\x8a0\x830B0B0B0A0A0A0\xfc0\xfc0c0\x01\xff\x01\xff\r0', 'Uoriiaaaaaaaaa !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Naive! How many years have you been batting!?
    (0x3B21C8, b'N\x00a\x00i\x00v\x00e\x00!\x00 \x00H\x00o\x00w\x00 \x00m\x00a\x00n\x00y\x00 \x00y\x00e\x00a\x00r\x00s\x00 \x00h\x00a\x00v\x00e\x00 \x00y\x00o\x00u\x00 \x00b\x00e\x00e\x00n\x00 \x00b\x00a\x00t\x00t\x00i\x00n\x00g\x00!\x00?\x00', "Naïf! Ça fait combien d'années que tu bats!?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「甘いぜ！　何年バッターやってんだよっ！」
    (0x3B2224, b'\x0c0\x18uD0\\0\x01\xff\x000UOt^\xd00\xc30\xbf0\xfc0\x840c0f0\x930`0\x880c0\x01\xff\r0', 'Mou ! Tu débutes ?!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That can't be all you've got, can it!?
    (0x3B2250, b"T\x00h\x00a\x00t\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00b\x00e\x00 \x00a\x00l\x00l\x00 \x00y\x00o\x00u\x00'\x00v\x00e\x00 \x00g\x00o\x00t\x00,\x00 \x00c\x00a\x00n\x00 \x00i\x00t\x00!\x00?\x00", "C'est pas tout ce que t'as !?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「まだまだこんなもんじゃなかったはずだぜ！？」
    (0x3B22A0, b'\x0c0~0`0~0`0S0\x930j0\x820\x930X0\x830j0K0c0_0o0Z0`0\\0\x01\xff\x1f\xff\r0', "T'as fait mieux, non ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Return to your former glory!
    (0x3B22D0, b'R\x00e\x00t\x00u\x00r\x00n\x00 \x00t\x00o\x00 \x00y\x00o\x00u\x00r\x00 \x00f\x00o\x00r\x00m\x00e\x00r\x00 \x00g\x00l\x00o\x00r\x00y\x00!\x00', 'Retrouve ta gloire passée !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あの頃のおまえを取り戻せよ！！」
    (0x3B230C, b'\x0c0B0n0\x03\x98n0J0~0H0\x920\xd6S\x8a0;b[0\x880\x01\xff\x01\xff\r0', 'Redeviens toi !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I always thought you were a lot better than that!
    (0x3B2330, b'I\x00 \x00a\x00l\x00w\x00a\x00y\x00s\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00t\x00 \x00y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00a\x00 \x00l\x00o\x00t\x00 \x00b\x00e\x00t\x00t\x00e\x00r\x00 \x00t\x00h\x00a\x00n\x00 \x00t\x00h\x00a\x00t\x00!\x00', "Je t'ai toujours cru bien meilleur que ça !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もっとすごかったはずだぜ、おまえは！！」
    (0x3B2394, b'\x0c0\x820c0h0Y0T0K0c0_0o0Z0`0\\0\x010J0~0H0o0\x01\xff\x01\xff\r0', 'Tu valais mieux !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This is no time to be sitting around!
    (0x3B23C0, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00n\x00o\x00 \x00t\x00i\x00m\x00e\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00s\x00i\x00t\x00t\x00i\x00n\x00g\x00 \x00a\x00r\x00o\x00u\x00n\x00d\x00!\x00', "C'est pas le moment de glander !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こんなところでくすぶってんじゃねぇよ！！」
    (0x3B240C, b'\x0c0S0\x930j0h0S0\x8d0g0O0Y0v0c0f0\x930X0\x830m0G0\x880\x01\xff\x01\xff\r0', 'Laisse pas tout gâcher !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Didn't we make a promise! Though I forgot what it was already!
    (0x3B2440, b"D\x00i\x00d\x00n\x00'\x00t\x00 \x00w\x00e\x00 \x00m\x00a\x00k\x00e\x00 \x00a\x00 \x00p\x00r\x00o\x00m\x00i\x00s\x00e\x00!\x00 \x00T\x00h\x00o\x00u\x00g\x00h\x00 \x00I\x00 \x00f\x00o\x00r\x00g\x00o\x00t\x00 \x00w\x00h\x00a\x00t\x00 \x00i\x00t\x00 \x00w\x00a\x00s\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00!\x00", "On s'était pas fait une promesse ? J'ai déjà oublié laquelle !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おまえ誓ったろ、忘れたけどさ！」
    (0x3B24C0, b'\x0c0J0~0H0\x93\x8ac0_0\x8d0\x010\xd8_\x8c0_0Q0i0U0\x01\xff\r0', 'Ta promesse… Euh…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It was supposed to be a promise between just the two of us, though I already told everyone!
    (0x3B24E8, b'I\x00t\x00 \x00w\x00a\x00s\x00 \x00s\x00u\x00p\x00p\x00o\x00s\x00e\x00d\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00a\x00 \x00p\x00r\x00o\x00m\x00i\x00s\x00e\x00 \x00b\x00e\x00t\x00w\x00e\x00e\x00n\x00 \x00j\x00u\x00s\x00t\x00 \x00t\x00h\x00e\x00 \x00t\x00w\x00o\x00 \x00o\x00f\x00 \x00u\x00s\x00,\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00 \x00I\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00 \x00t\x00o\x00l\x00d\x00 \x00e\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00!\x00', "C'était censé rester entre nous deux, mais je l'ai déjà dit à tout le monde !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふたりだけの約束だったはずだろ、みんなに言って回ったけどさ」
    (0x3B25A0, b'\x0c0u0_0\x8a0`0Q0n0\x04}_g`0c0_0o0Z0`0\x8d0\x010\x7f0\x930j0k0\x00\x8ac0f0\xdeVc0_0Q0i0U0\r0', "Notre secret… que j'ai répété !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You were hungry back then. You were kinda fat though.
    (0x3B25E0, b'Y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00h\x00u\x00n\x00g\x00r\x00y\x00 \x00b\x00a\x00c\x00k\x00 \x00t\x00h\x00e\x00n\x00.\x00 \x00Y\x00o\x00u\x00 \x00w\x00e\x00r\x00e\x00 \x00k\x00i\x00n\x00d\x00a\x00 \x00f\x00a\x00t\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00.\x00', "T'avais faim à l'époque, même si t'étais un peu gros.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あの頃のおまえはハングリーだったぜっ、若干肥えてたけどさ」
    (0x3B264C, b'\x0c0B0n0\x03\x98n0J0~0H0o0\xcf0\xf30\xb00\xea0\xfc0`0c0_0\\0c0\x010\xe5\x82r^\xa5\x80H0f0_0Q0i0U0\r0', "T'avais faim… malgré tes kilos !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You should starve some more, starve s-o-m-e more...
    (0x3B2690, b'Y\x00o\x00u\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00s\x00t\x00a\x00r\x00v\x00e\x00 \x00s\x00o\x00m\x00e\x00 \x00m\x00o\x00r\x00e\x00,\x00 \x00s\x00t\x00a\x00r\x00v\x00e\x00 \x00s\x00-\x00o\x00-\x00m\x00-\x00e\x00 \x00m\x00o\x00r\x00e\x00.\x00.\x00.\x00', 'Il te faut plus faim, p-l-u-s faim…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もっと飢えるんだ、飢える゛ん゛だあ゛ぁ゛ぁ゛…」
    (0x3B26F8, b'\x0c0\x820c0h0\xe2\x98H0\x8b0\x930`0\x010\xe2\x98H0\x8b0\x9b0\x930\x9b0`0B0\x9b0A0\x9b0A0\x9b0& \r0', 'Aie faim ! Encore faim !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You want to come back home as a hero, don't you?
    (0x3B2730, b"Y\x00o\x00u\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00c\x00o\x00m\x00e\x00 \x00b\x00a\x00c\x00k\x00 \x00h\x00o\x00m\x00e\x00 \x00a\x00s\x00 \x00a\x00 \x00h\x00e\x00r\x00o\x00,\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00?\x00", 'Tu veux revenir chez toi en héros, pas vrai ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「故郷に錦飾りたいんだろ、おまえはっ」
    (0x3B2794, b'\x0c0Ee\xf7\x90k0&\x93\xfe\x98\x8a0_0D0\x930`0\x8d0\x010J0~0H0o0c0\r0', 'Rends les tiens fiers', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You can't stop here... You must move forward!
    (0x3B27C0, b"Y\x00o\x00u\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00s\x00t\x00o\x00p\x00 \x00h\x00e\x00r\x00e\x00.\x00.\x00.\x00 \x00Y\x00o\x00u\x00 \x00m\x00u\x00s\x00t\x00 \x00m\x00o\x00v\x00e\x00 \x00f\x00o\x00r\x00w\x00a\x00r\x00d\x00!\x00", "Tu dois pas t'arrêter là… Va de l'avant !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こんなところで立ち止まってんじゃねぇ…おまえは進めよ！」
    (0x3B281C, b'\x0c0S0\x930j0h0S0\x8d0g0\xcbza0bk~0c0f0\x930X0\x830m0G0& J0~0H0o02\x90\x810\x880\x01\xff\r0', "Ne t'arrête pas là, avance !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hmph.
    (0x3B2858, b'H\x00m\x00p\x00h\x00.\x00', 'Hmpf.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Guhu...
    (0x3B2864, b'G\x00u\x00h\x00u\x00.\x00.\x00.\x00', 'Guhu…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ぐふっ…」
    (0x3B2874, b'\x0c0P0u0c0& \r0', 'Guhu…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Goho!
    (0x3B2884, b'G\x00o\x00h\x00o\x00!\x00', 'Goho!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ごぼっ！！」
    (0x3B2890, b'\x0c0T0|0c0\x01\xff\x01\xff\r0', 'Goho!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「うっ！」
    (0x3B28A0, b'\x0c0F0c0\x01\xff\r0', 'Ouh !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Uoogh...
    (0x3B28AC, b'U\x00o\x00o\x00g\x00h\x00.\x00.\x00.\x00', 'Ouarg…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うおぅっ…！」
    (0x3B28C0, b'\x0c0F0J0E0c0& \x01\xff\r0', 'Ouarg…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Uooooryaaa!
    (0x3B28D4, b'U\x00o\x00o\x00o\x00o\x00r\x00y\x00a\x00a\x00a\x00!\x00', 'Ouuoryaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Uraaaa!
    (0x3B28EC, b'U\x00r\x00a\x00a\x00a\x00a\x00!\x00', 'Uraaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うらああああぁぁぁーーっ！！」
    (0x3B28FC, b'\x0c0F0\x890B0B0B0B0A0A0A0\xfc0\xfc0c0\x01\xff\x01\xff\r0', 'Uraaa !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ora ora ora!
    (0x3B2920, b'O\x00r\x00a\x00 \x00o\x00r\x00a\x00 \x00o\x00r\x00a\x00!\x00', 'Ora ora ora !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # Soryaa!
    (0x3B293C, b'S\x00o\x00r\x00y\x00a\x00a\x00!\x00', 'Soryaa!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そりゃあぁーーーーっ！！」
    (0x3B294C, b'\x0c0]0\x8a0\x830B0A0\xfc0\xfc0\xfc0\xfc0c0\x01\xff\x01\xff\r0', 'Soryaa!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haa!
    (0x3B296C, b'H\x00a\x00a\x00!\x00', 'Haa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はぁっ！」
    (0x3B2978, b'\x0c0o0A0c0\x01\xff\r0', 'Haa !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「ふっ！」
    (0x3B2988, b'\x0c0u0c0\x01\xff\r0', 'Ha !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Sei!
    (0x3B2994, b'S\x00e\x00i\x00!\x00', 'Sei !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「せいっ！」
    (0x3B29A0, b'\x0c0[0D0c0\x01\xff\r0', 'Sei !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I can see it!
    (0x3B29B0, b'I\x00 \x00c\x00a\x00n\x00 \x00s\x00e\x00e\x00 \x00i\x00t\x00!\x00', 'Je la vois !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「見えたっ！」
    (0x3B29CC, b'\x0c0\x8b\x89H0_0c0\x01\xff\r0', 'Vu !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Meeen!
    (0x3B29DC, b'M\x00e\x00e\x00e\x00n\x00!\x00', 'Meeen !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「めーん！」
    (0x3B29EC, b'\x0c0\x810\xfc0\x930\x01\xff\r0', 'Meeen !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Maaan!
    (0x3B29FC, b'M\x00a\x00a\x00a\x00n\x00!\x00', 'Maaan !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「まーん！」
    (0x3B2A0C, b'\x0c0~0\xfc0\x930\x01\xff\r0', 'Maaan !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Piece of cake.
    (0x3B2A1C, b'P\x00i\x00e\x00c\x00e\x00 \x00o\x00f\x00 \x00c\x00a\x00k\x00e\x00.\x00', 'Trop facile.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「なんてことない」
    (0x3B2A3C, b'\x0c0j0\x930f0S0h0j0D0\r0', 'Facile !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hahaha, you're getting better too, aren't you?
    (0x3B2A50, b"H\x00a\x00h\x00a\x00h\x00a\x00,\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00b\x00e\x00t\x00t\x00e\x00r\x00 \x00t\x00o\x00o\x00,\x00 \x00a\x00r\x00e\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00?\x00", "Ha ha ha, toi aussi, tu t'améliores, hein ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はっはっは、おまえも腕を上げたじゃないか」
    (0x3B2AB0, b'\x0c0o0c0o0c0o0\x010J0~0H0\x820U\x81\x920\nNR0_0X0\x830j0D0K0\r0', 'Haha, tu progresses !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Uh-huh.
    (0x3B2AE0, b'U\x00h\x00-\x00h\x00u\x00h\x00.\x00', 'Mmh.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # All right.
    (0x3B2AF0, b'A\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00.\x00', "D'accord.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「よし」
    (0x3B2B08, b'\x0c0\x880W0\r0', 'Bien', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # How about that?
    (0x3B2B14, b'H\x00o\x00w\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00t\x00h\x00a\x00t\x00?\x00', 'Alors, ça te va', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「どうだ」
    (0x3B2B34, b'\x0c0i0F0`0\r0', 'Hein…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fine by me.
    (0x3B2B40, b'F\x00i\x00n\x00e\x00 \x00b\x00y\x00 \x00m\x00e\x00.\x00', 'Ça me va.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いいだろう」
    (0x3B2B58, b'\x0c0D0D0`0\x8d0F0\r0', 'Bien.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # All right, keep it up!
    (0x3B2B68, b'A\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00,\x00 \x00k\x00e\x00e\x00p\x00 \x00i\x00t\x00 \x00u\x00p\x00!\x00', 'Bien! Continue ainsi!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「よし、いいぞ！」
    (0x3B2B98, b'\x0c0\x880W0\x010D0D0^0\x01\xff\r0', 'Bien !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # All right, it's here!
    (0x3B2BAC, b"A\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00,\x00 \x00i\x00t\x00'\x00s\x00 \x00h\x00e\x00r\x00e\x00!\x00", 'Bien, elle arrive !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「よしきた！」
    (0x3B2BD8, b'\x0c0\x880W0M0_0\x01\xff\r0', 'À moi !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「オーケー！」
    (0x3B2BE8, b'\x0c0\xaa0\xfc0\xb10\xfc0\x01\xff\r0', 'OK !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Not bad.
    (0x3B2BF8, b'N\x00o\x00t\x00 \x00b\x00a\x00d\x00.\x00', 'Pas mal.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いい感じだ」
    (0x3B2C0C, b'\x0c0D0D0\x1faX0`0\r0', 'Pas mal', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Isn't it fine?
    (0x3B2C1C, b"I\x00s\x00n\x00'\x00t\x00 \x00i\x00t\x00 \x00f\x00i\x00n\x00e\x00?\x00", 'Ça va, non ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いいんじゃないか？」
    (0x3B2C3C, b'\x0c0D0D0\x930X0\x830j0D0K0\x1f\xff\r0', 'Pas mal ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # There we go.
    (0x3B2C54, b'T\x00h\x00e\x00r\x00e\x00 \x00w\x00e\x00 \x00g\x00o\x00.\x00', 'Voilà !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あらよっと」
    (0x3B2C70, b'\x0c0B0\x890\x880c0h0\r0', 'Voilà !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That was simple.
    (0x3B2C80, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00s\x00i\x00m\x00p\x00l\x00e\x00.\x00', "C'était facile.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おやすいご用だ」
    (0x3B2CA4, b'\x0c0J0\x840Y0D0T0(u`0\r0', 'Facile !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Why don't you hit harder?
    (0x3B2CB8, b"W\x00h\x00y\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00h\x00i\x00t\x00 \x00h\x00a\x00r\x00d\x00e\x00r\x00?\x00", 'Frappe plus fort, allez!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もっと強いの打っていいんだぜ？」
    (0x3B2CEC, b'\x0c0\x820c0h07_D0n0Sbc0f0D0D0\x930`0\\0\x1f\xff\r0', 'Plus fort, allez', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That's no good, no one'll get fired up from that.
    (0x3B2D10, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00n\x00o\x00 \x00g\x00o\x00o\x00d\x00,\x00 \x00n\x00o\x00 \x00o\x00n\x00e\x00'\x00l\x00l\x00 \x00g\x00e\x00t\x00 \x00f\x00i\x00r\x00e\x00d\x00 \x00u\x00p\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00a\x00t\x00.\x00", 'Ça va pas, ça va motiver personne, ça.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「まだまだこんなんじゃ燃えねーな」
    (0x3B2D74, b'\x0c0~0`0~0`0S0\x930j0\x930X0\x830\xc3qH0m0\xfc0j0\r0', 'Je reste froid…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You need to heat up more.
    (0x3B2D98, b'Y\x00o\x00u\x00 \x00n\x00e\x00e\x00d\x00 \x00t\x00o\x00 \x00h\x00e\x00a\x00t\x00 \x00u\x00p\x00 \x00m\x00o\x00r\x00e\x00.\x00', 'Faut te chauffer plus !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もっと熱くなろうぜ」
    (0x3B2DCC, b'\x0c0\x820c0h0\xb1qO0j0\x8d0F0\\0\r0', 'Du feu !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Yahooo!
    (0x3B2DE4, b'Y\x00a\x00h\x00o\x00o\x00o\x00!\x00', 'Youhou!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いやっほーぅ！」
    (0x3B2DF4, b'\x0c0D0\x840c0{0\xfc0E0\x01\xff\r0', 'Youhou!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'll have that for breakfast.
    (0x3B2E08, b"I\x00'\x00l\x00l\x00 \x00h\x00a\x00v\x00e\x00 \x00t\x00h\x00a\x00t\x00 \x00f\x00o\x00r\x00 \x00b\x00r\x00e\x00a\x00k\x00f\x00a\x00s\x00t\x00.\x00", "Je prends ça au petit-déj'.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「朝飯前だ」
    (0x3B2E44, b'\x0c0\x1dg\xef\x98MR`0\r0', 'Fastoche', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Weren't you allergic to pollen, Riki?
    (0x3B2E58, b"W\x00e\x00r\x00e\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00a\x00l\x00l\x00e\x00r\x00g\x00i\x00c\x00 \x00t\x00o\x00 \x00p\x00o\x00l\x00l\x00e\x00n\x00,\x00 \x00R\x00i\x00k\x00i\x00?\x00", "T'es pas allergique au pollen, Riki ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹は花粉症じゃなかったかい」
    (0x3B2EA4, b'\x0c0\x06t9jo0\xb1\x82\x89|\xc7uX0\x830j0K0c0_0K0D0\r0', 'Le pollen, Riki ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # A weak ball comes from a weak heart.
    (0x3B2EC8, b'A\x00 \x00w\x00e\x00a\x00k\x00 \x00b\x00a\x00l\x00l\x00 \x00c\x00o\x00m\x00e\x00s\x00 \x00f\x00r\x00o\x00m\x00 \x00a\x00 \x00w\x00e\x00a\x00k\x00 \x00h\x00e\x00a\x00r\x00t\x00.\x00', 'Balle molle, cœur mou.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「か弱いおまえの心のような球だな」
    (0x3B2F14, b'\x0c0K01_D0J0~0H0n0\xc3_n0\x880F0j0\x03t`0j0\r0', 'Fragile comme toi', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Are you getting used to it yet?
    (0x3B2F38, b'A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00u\x00s\x00e\x00d\x00 \x00t\x00o\x00 \x00i\x00t\x00 \x00y\x00e\x00t\x00?\x00', "Tu commences à t'y faire ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そろそろ慣れてきたかい」
    (0x3B2F78, b'\x0c0]0\x8d0]0\x8d0ca\x8c0f0M0_0K0D0\r0', 'Ça vient ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hit a better one.
    (0x3B2F94, b'H\x00i\x00t\x00 \x00a\x00 \x00b\x00e\x00t\x00t\x00e\x00r\x00 \x00o\x00n\x00e\x00.\x00', 'Frappe mieux.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もっとすごいのくれよ」
    (0x3B2FB8, b'\x0c0\x820c0h0Y0T0D0n0O0\x8c0\x880\r0', 'Frappe mieux.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # What are you anxious about? It's clear from the way you bat.
    (0x3B2FD8, b"W\x00h\x00a\x00t\x00 \x00a\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00a\x00n\x00x\x00i\x00o\x00u\x00s\x00 \x00a\x00b\x00o\x00u\x00t\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "Qu'est-ce qui te tracasse ? Ça se voit à ta frappe.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「なにを憂いでいる。球筋に出てるぜ？」
    (0x3B3054, b'\x0c0j0k0\x920\x82aD0g0D0\x8b0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', "T'as un souci ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Good!
    (0x3B307C, b'G\x00o\x00o\x00d\x00!\x00', 'Bien!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いいな！」
    (0x3B3088, b'\x0c0D0D0j0\x01\xff\r0', 'Bien!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I won't let this one go.
    (0x3B3098, b"I\x00 \x00w\x00o\x00n\x00'\x00t\x00 \x00l\x00e\x00t\x00 \x00t\x00h\x00i\x00s\x00 \x00o\x00n\x00e\x00 \x00g\x00o\x00.\x00", 'Celle-là, je la lâche pas', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こいつは抜けさせないぜっ」
    (0x3B30CC, b'\x0c0S0D0d0o0\x9cbQ0U0[0j0D0\\0c0\r0', 'Ça passera pas', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「おてのものよっ」
    (0x3B30EC, b'\x0c0J0f0n0\x820n0\x880c0\r0', 'Facile !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Not so easy!
    (0x3B3100, b'N\x00o\x00t\x00 \x00s\x00o\x00 \x00e\x00a\x00s\x00y\x00!\x00', 'Pas si vite !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そうは簡単にいくかいっ」
    (0x3B311C, b'\x0c0]0F0o0!|XSk0D0O0K0D0c0\r0', 'Pas si vite !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「いいじゃねーか」
    (0x3B3138, b'\x0c0D0D0X0\x830m0\xfc0K0\r0', 'Pas mal !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This is not bad at all.
    (0x3B314C, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00n\x00o\x00t\x00 \x00b\x00a\x00d\x00 \x00a\x00t\x00 \x00a\x00l\x00l\x00.\x00', "C'est vraiment pas mal.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いいとこついてくるじゃねーか」
    (0x3B317C, b'\x0c0D0D0h0S0d0D0f0O0\x8b0X0\x830m0\xfc0K0\r0', 'Bien placé, ça !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That was no sweat at all.
    (0x3B31A0, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00n\x00o\x00 \x00s\x00w\x00e\x00a\x00t\x00 \x00a\x00t\x00 \x00a\x00l\x00l\x00.\x00', "J'ai même pas transpiré.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ぜんぜん楽勝だぜ」
    (0x3B31D4, b'\x0c0\\0\x930\\0\x930}i\xddR`0\\0\r0', 'Trop facile !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That was like the buzz of a mosquito.
    (0x3B31F0, b'T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00 \x00l\x00i\x00k\x00e\x00 \x00t\x00h\x00e\x00 \x00b\x00u\x00z\x00z\x00 \x00o\x00f\x00 \x00a\x00 \x00m\x00o\x00s\x00q\x00u\x00i\x00t\x00o\x00.\x00', 'On aurait dit un moustique.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「蚊がとまって見えるぜ」
    (0x3B323C, b'\x0c0\x8a\x86L0h0~0c0f0\x8b\x89H0\x8b0\\0\r0', 'Une mouche…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This catch is proof of our bonds!
    (0x3B3258, b'T\x00h\x00i\x00s\x00 \x00c\x00a\x00t\x00c\x00h\x00 \x00i\x00s\x00 \x00p\x00r\x00o\x00o\x00f\x00 \x00o\x00f\x00 \x00o\x00u\x00r\x00 \x00b\x00o\x00n\x00d\x00s\x00!\x00', 'Cette prise prouve notre union !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「このキャッチが俺たちの絆だ」
    (0x3B329C, b'\x0c0S0n0\xad0\xe30\xc30\xc10L0\xfaO_0a0n0F}`0\r0', 'Notre lien, là !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # What's wrong? Run out of steam already, huh?
    (0x3B32C0, b"W\x00h\x00a\x00t\x00'\x00s\x00 \x00w\x00r\x00o\x00n\x00g\x00?\x00 \x00R\x00u\x00n\x00 \x00o\x00u\x00t\x00 \x00o\x00f\x00 \x00s\x00t\x00e\x00a\x00m\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00,\x00 \x00h\x00u\x00h\x00?\x00", "Quoi ? T'as déjà plus de jus ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「どうした、ちょっとキレがなくなってきたぜ？」
    (0x3B331C, b'\x0c0i0F0W0_0\x010a0\x870c0h0\xad0\xec0L0j0O0j0c0f0M0_0\\0\x1f\xff\r0', 'Tu faiblis un peu, non ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Did you start worrying about hair loss? It's clear from the way you bat.
    (0x3B3350, b"D\x00i\x00d\x00 \x00y\x00o\x00u\x00 \x00s\x00t\x00a\x00r\x00t\x00 \x00w\x00o\x00r\x00r\x00y\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00h\x00a\x00i\x00r\x00 \x00l\x00o\x00s\x00s\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "Tu commences à t'inquiéter de ta calvitie ? Ta frappe te trahit.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「抜け毛が気になり始めたか？　球筋に出てるぜ？」
    (0x3B33E4, b'\x0c0\x9cbQ0\xdbkL0\x17lk0j0\x8a0\xcbY\x810_0K0\x1f\xff\x000\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Tu perds tes cheveux ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Are you worried about the millennium bug now, of all times? It's clear from the way you bat.
    (0x3B3418, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00w\x00o\x00r\x00r\x00i\x00e\x00d\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00t\x00h\x00e\x00 \x00m\x00i\x00l\x00l\x00e\x00n\x00n\x00i\x00u\x00m\x00 \x00b\x00u\x00g\x00 \x00n\x00o\x00w\x00,\x00 \x00o\x00f\x00 \x00a\x00l\x00l\x00 \x00t\x00i\x00m\x00e\x00s\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "C'est maintenant que tu t'inquiètes du bug de l'an 2000 ? Ta frappe te trahit.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「今更２０００年問題を気にしてるのかよ。球筋に出てるぜ？」
    (0x3B34D4, b'\x0c0\xcaN\xf4f\x12\xff\x10\xff\x10\xff\x10\xfft^OUL\x98\x920\x17lk0W0f0\x8b0n0K0\x880\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', "Encore le bug de l'an 2000 ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Are you that hungry? It's clear from the way you bat.
    (0x3B3510, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00t\x00h\x00a\x00t\x00 \x00h\x00u\x00n\x00g\x00r\x00y\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "T'as si faim que ça ? Ta frappe te trahit.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなに腹が減ったか。球筋に出てるぜ？」
    (0x3B357C, b'\x0c0]0\x930j0k0y\x81L0\x1bnc0_0K0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', "T'as faim, ça se voit", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Are you that thirsty? It's clear from the way you bat.
    (0x3B35A8, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00t\x00h\x00a\x00t\x00 \x00t\x00h\x00i\x00r\x00s\x00t\x00y\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "T'as si soif que ça ? Ta frappe te trahit.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そんなに喉が渇いたか。球筋に出てるぜ？」
    (0x3B3618, b'\x0c0]0\x930j0k0\x89UL0\x07nD0_0K0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', "T'as soif, on dirait", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Kengo!
    (0x3B3644, b'K\x00e\x00n\x00g\x00o\x00!\x00', 'Kengo !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「謙吾！」
    (0x3B3654, b'\x0c0\x19\x8b>T\x01\xff\r0', 'Kengo', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # First base, Kengo!
    (0x3B3660, b'F\x00i\x00r\x00s\x00t\x00 \x00b\x00a\x00s\x00e\x00,\x00 \x00K\x00e\x00n\x00g\x00o\x00!\x00', 'En première, Kengo!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ファースト、謙吾！」
    (0x3B3688, b'\x0c0\xd50\xa10\xfc0\xb90\xc80\x010\x19\x8b>T\x01\xff\r0', 'En 1, Kengo', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Go, Kengo!
    (0x3B36A0, b'G\x00o\x00,\x00 \x00K\x00e\x00n\x00g\x00o\x00!\x00', 'Allez Kengo', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いくぜ、謙吾っ」
    (0x3B36B8, b'\x0c0D0O0\\0\x010\x19\x8b>Tc0\r0', 'Go, Kengo', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # All right, Kengo!
    (0x3B36CC, b'A\x00l\x00l\x00 \x00r\x00i\x00g\x00h\x00t\x00,\x00 \x00K\x00e\x00n\x00g\x00o\x00!\x00', 'Bien, Kengo !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「よしっ、謙吾っ」
    (0x3B36F0, b'\x0c0\x880W0c0\x010\x19\x8b>Tc0\r0', 'Oui Kengo', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # An easy out.
    (0x3B3704, b'A\x00n\x00 \x00e\x00a\x00s\x00y\x00 \x00o\x00u\x00t\x00.\x00', 'Retrait aisé.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「余裕でアウトだぜ」
    (0x3B3720, b'\x0c0YO\xd5\x88g0\xa20\xa60\xc80`0\\0\r0', 'Éliminé !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # There!
    (0x3B3738, b'T\x00h\x00e\x00r\x00e\x00!\x00', 'Là !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ほらよっと」
    (0x3B3748, b'\x0c0{0\x890\x880c0h0\r0', 'Là !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # One outs!
    (0x3B3758, b'O\x00n\x00e\x00 \x00o\x00u\x00t\x00s\x00!\x00', 'Retrait!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ワンナウツ！」
    (0x3B376C, b'\x0c0\xef0\xf30\xca0\xa60\xc40\x01\xff\r0', 'Retrait!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「ほっ！」
    (0x3B3780, b'\x0c0{0c0\x01\xff\r0', 'Hop !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Not so fast!
    (0x3B378C, b'N\x00o\x00t\x00 \x00s\x00o\x00 \x00f\x00a\x00s\x00t\x00!\x00', 'Pas si vite !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そうはさせるかっ」
    (0x3B37A8, b'\x0c0]0F0o0U0[0\x8b0K0c0\r0', 'Rêve pas !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'm taking this.
    (0x3B37C0, b"I\x00'\x00m\x00 \x00t\x00a\x00k\x00i\x00n\x00g\x00 \x00t\x00h\x00i\x00s\x00.\x00", 'Je la prends.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こいつはもらったっ」
    (0x3B37E4, b'\x0c0S0D0d0o0\x820\x890c0_0c0\r0', 'À moi !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I caught that all too easy.
    (0x3B37FC, b'I\x00 \x00c\x00a\x00u\x00g\x00h\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00l\x00l\x00 \x00t\x00o\x00o\x00 \x00e\x00a\x00s\x00y\x00.\x00', "Je l'ai prise sans effort.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ぜんぜん追いつけるぜっ」
    (0x3B3834, b'\x0c0\\0\x930\\0\x930\xfd\x8fD0d0Q0\x8b0\\0c0\r0', "Je l'aurai !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Come on, put some spirit into it...
    (0x3B3850, b'C\x00o\x00m\x00e\x00 \x00o\x00n\x00,\x00 \x00p\x00u\x00t\x00 \x00s\x00o\x00m\x00e\x00 \x00s\x00p\x00i\x00r\x00i\x00t\x00 \x00i\x00n\x00t\x00o\x00 \x00i\x00t\x00.\x00.\x00.\x00', 'Allez, mets-y du cœur…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もっとこいよ、もっとホットなのをぶつけてこいよ…」
    (0x3B3898, b'\x0c0\x820c0h0S0D0\x880\x010\x820c0h0\xdb0\xc30\xc80j0n0\x920v0d0Q0f0S0D0\x880& \r0', 'Allez, mets-y du cœur…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haha, not bad at all. Keep at it.
    (0x3B38D0, b'H\x00a\x00h\x00a\x00,\x00 \x00n\x00o\x00t\x00 \x00b\x00a\x00d\x00 \x00a\x00t\x00 \x00a\x00l\x00l\x00.\x00 \x00K\x00e\x00e\x00p\x00 \x00a\x00t\x00 \x00i\x00t\x00.\x00', 'Ha ha, pas mal. Continue.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ははっ、なかなかいいぜ。その調子だ」
    (0x3B3914, b'\x0c0o0o0c0\x010j0K0j0K0D0D0\\0\x020]0n0\xbf\x8aP[`0\r0', 'Haha, continue !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That's just too easy.
    (0x3B393C, b"T\x00h\x00a\x00t\x00'\x00s\x00 \x00j\x00u\x00s\x00t\x00 \x00t\x00o\x00o\x00 \x00e\x00a\x00s\x00y\x00.\x00", "C'est trop facile.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もう、ぜーんぜん余裕だ」
    (0x3B3968, b'\x0c0\x820F0\x010\\0\xfc0\x930\\0\x930YO\xd5\x88`0\r0', 'Trop facile !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Did coming here launch your rebellious period? It's clear from the way you bat.
    (0x3B3988, b"D\x00i\x00d\x00 \x00c\x00o\x00m\x00i\x00n\x00g\x00 \x00h\x00e\x00r\x00e\x00 \x00l\x00a\x00u\x00n\x00c\x00h\x00 \x00y\x00o\x00u\x00r\x00 \x00r\x00e\x00b\x00e\x00l\x00l\x00i\x00o\x00u\x00s\x00 \x00p\x00e\x00r\x00i\x00o\x00d\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "Venir ici t'a mis en pleine crise d'ado ? Ça se voit à ta frappe.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ここに来て反抗期かい。球筋に出てるぜ？」
    (0x3B3A28, b'\x0c0S0S0k0egf0\xcdS\x97b\x1fgK0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'En pleine rébellion ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Have you fallen in love? It's clear from the way you bat.
    (0x3B3A58, b"H\x00a\x00v\x00e\x00 \x00y\x00o\x00u\x00 \x00f\x00a\x00l\x00l\x00e\x00n\x00 \x00i\x00n\x00 \x00l\x00o\x00v\x00e\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "T'es tombé amoureux ? Ça se voit à ta frappe.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「好きな子でもできたのかい。球筋に出てるぜ？」
    (0x3B3ACC, b'\x0c0}YM0j0P[g0\x820g0M0_0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Une amoureuse, hein ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You sure are a handful.
    (0x3B3AFC, b'Y\x00o\x00u\x00 \x00s\x00u\x00r\x00e\x00 \x00a\x00r\x00e\x00 \x00a\x00 \x00h\x00a\x00n\x00d\x00f\x00u\x00l\x00.\x00', "T'es pas facile à gérer", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「とんだじゃじゃ馬だな」
    (0x3B3B2C, b'\x0c0h0\x930`0X0\x830X0\x830\xac\x99`0j0\r0', 'Indomptable !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You need to exercise diligence daily.
    (0x3B3B48, b'Y\x00o\x00u\x00 \x00n\x00e\x00e\x00d\x00 \x00t\x00o\x00 \x00e\x00x\x00e\x00r\x00c\x00i\x00s\x00e\x00 \x00d\x00i\x00l\x00i\x00g\x00e\x00n\x00c\x00e\x00 \x00d\x00a\x00i\x00l\x00y\x00.\x00', "Il faut t'appliquer tous les jours.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「日々精進の心がけが大切だぜ！」
    (0x3B3B94, b"\x0c0\xe5e\x050\xbe|2\x90n0\xc3_L0Q0L0'Y\x07R`0\\0\x01\xff\r0", 'Chaque jour mieux', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Good, hit another one, hit another one with all your might!
    (0x3B3BB8, b'G\x00o\x00o\x00d\x00,\x00 \x00h\x00i\x00t\x00 \x00a\x00n\x00o\x00t\x00h\x00e\x00r\x00 \x00o\x00n\x00e\x00,\x00 \x00h\x00i\x00t\x00 \x00a\x00n\x00o\x00t\x00h\x00e\x00r\x00 \x00o\x00n\x00e\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00l\x00l\x00 \x00y\x00o\x00u\x00r\x00 \x00m\x00i\x00g\x00h\x00t\x00!\x00', 'Bien, frappe encore ! Une autre, de toutes tes forces !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いいぞ、打って打って打ちまくれ！」
    (0x3B3C30, b'\x0c0D0D0^0\x010Sbc0f0Sbc0f0Sba0~0O0\x8c0\x01\xff\r0', 'Vas-y, frappe fort', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Oops, did I catch that naivety of yours?
    (0x3B3C58, b'O\x00o\x00p\x00s\x00,\x00 \x00d\x00i\x00d\x00 \x00I\x00 \x00c\x00a\x00t\x00c\x00h\x00 \x00t\x00h\x00a\x00t\x00 \x00n\x00a\x00i\x00v\x00e\x00t\x00y\x00 \x00o\x00f\x00 \x00y\x00o\x00u\x00r\x00s\x00?\x00', "Oups, j'aurais attrapé ta naïveté ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おっと、おまえのナイーブな部分をキャッチしちまったかな」
    (0x3B3CAC, b'\x0c0J0c0h0\x010J0~0H0n0\xca0\xa40\xfc0\xd60j0\xe8\x90\x06R\x920\xad0\xe30\xc30\xc10W0a0~0c0_0K0j0\r0', "J'ai capté ta sensibilité ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Are you at that age already? It's clear from the way you bat.
    (0x3B3CE8, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00a\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00g\x00e\x00 \x00a\x00l\x00r\x00e\x00a\x00d\x00y\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "T'en es déjà à cet âge-là ? Ta frappe te trahit.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「その歳で生えてきたのかい。球筋に出てるぜ？」
    (0x3B3D64, b'\x0c0]0n0skg0\x1fuH0f0M0_0n0K0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Ça pousse enfin, hein ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「よっと！」
    (0x3B3D94, b'\x0c0\x880c0h0\x01\xff\r0', 'Hop !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「ほっと！」
    (0x3B3DA4, b'\x0c0{0c0h0\x01\xff\r0', 'Hop là !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Are you mad about something? It's clear from the way you bat.
    (0x3B3DB8, b"A\x00r\x00e\x00 \x00y\x00o\x00u\x00 \x00m\x00a\x00d\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00?\x00 \x00I\x00t\x00'\x00s\x00 \x00c\x00l\x00e\x00a\x00r\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00w\x00a\x00y\x00 \x00y\x00o\x00u\x00 \x00b\x00a\x00t\x00.\x00", "Y a un truc qui t'énerve ? Ça se voit à ta frappe.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ちょっと心が荒れ模様かい。球筋に出てるぜ？」
    (0x3B3E34, b'\x0c0a0\x870c0h0\xc3_L0R\x83\x8c0!j\xd8iK0D0\x020\x03tK{k0\xfaQf0\x8b0\\0\x1f\xff\r0', 'Ça bouillonne, hein ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Oh, you sure are hard to handle.
    (0x3B3E68, b'O\x00h\x00,\x00 \x00y\x00o\x00u\x00 \x00s\x00u\x00r\x00e\x00 \x00a\x00r\x00e\x00 \x00h\x00a\x00r\x00d\x00 \x00t\x00o\x00 \x00h\x00a\x00n\x00d\x00l\x00e\x00.\x00', "Oh, t'es vraiment pas simple.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おっと、とんだじゃじゃ馬だな」
    (0x3B3EAC, b'\x0c0J0c0h0\x010h0\x930`0X0\x830X0\x830\xac\x99`0j0\r0', 'Quelle sauvage !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It's exactly as you say. You stand correct.
    (0x3B3ED0, b"I\x00t\x00'\x00s\x00 \x00e\x00x\x00a\x00c\x00t\x00l\x00y\x00 \x00a\x00s\x00 \x00y\x00o\x00u\x00 \x00s\x00a\x00y\x00.\x00 \x00Y\x00o\x00u\x00 \x00s\x00t\x00a\x00n\x00d\x00 \x00c\x00o\x00r\x00r\x00e\x00c\x00t\x00.\x00", "C'est exactement ça. Tu as raison.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「確かにおまえの言う通りだ。おまえは正しい」
    (0x3B3F28, b'\x0c0\xbaxK0k0J0~0H0n0\x00\x8aF0\x1a\x90\x8a0`0\x020J0~0H0o0ckW0D0\r0', "T'as tout à fait raison", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I see. That's how it is. That's only natural.
    (0x3B3F58, b"I\x00 \x00s\x00e\x00e\x00.\x00 \x00T\x00h\x00a\x00t\x00'\x00s\x00 \x00h\x00o\x00w\x00 \x00i\x00t\x00 \x00i\x00s\x00.\x00 \x00T\x00h\x00a\x00t\x00'\x00s\x00 \x00o\x00n\x00l\x00y\x00 \x00n\x00a\x00t\x00u\x00r\x00a\x00l\x00.\x00", "Je vois. C'est donc ça. C'est bien naturel.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「なるほど。そうなるな。当然だわな」
    (0x3B3FB4, b'\x0c0j0\x8b0{0i0\x020]0F0j0\x8b0j0\x020S_6q`0\x8f0j0\r0', 'Logique, en effet…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Howaa!
    (0x3B3FDC, b'H\x00o\x00w\x00a\x00a\x00!\x00', 'Ouah !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ほわぁっ」
    (0x3B3FEC, b'\x0c0{0\x8f0A0c0\r0', 'Ouah !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fuuee!
    (0x3B3FFC, b'F\x00u\x00u\x00e\x00e\x00!\x00', 'Fuii !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふえぇぇーんっ」
    (0x3B400C, b'\x0c0u0H0G0G0\xfc0\x930c0\r0', 'Fuii !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hyaa!?
    (0x3B4020, b'H\x00y\x00a\x00a\x00!\x00?\x00', 'Hyaa !?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ひゃぁっ！？」
    (0x3B4030, b'\x0c0r0\x830A0c0\x01\xff\x1f\xff\r0', 'Hyaa !?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Something came flying at me!?
    (0x3B4044, b'S\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00c\x00a\x00m\x00e\x00 \x00f\x00l\x00y\x00i\x00n\x00g\x00 \x00a\x00t\x00 \x00m\x00e\x00!\x00?\x00', "Un truc m'a foncé dessus !?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「なにかとんできたです！？」
    (0x3B4080, b'\x0c0j0k0K0h0\x930g0M0_0g0Y0\x01\xff\x1f\xff\r0', 'Un truc vole !?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Isn't that dangerous?
    (0x3B40A0, b"I\x00s\x00n\x00'\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00d\x00a\x00n\x00g\x00e\x00r\x00o\x00u\x00s\x00?\x00", "C'est dangereux, non?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # I'm getting angry.
    (0x3B40CC, b"I\x00'\x00m\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00a\x00n\x00g\x00r\x00y\x00.\x00", "Je vais m'énerver.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「怒りますよ」
    (0x3B40F4, b'\x0c0\x12`\x8a0~0Y0\x880\r0', 'Ça va !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Bring it!
    (0x3B4104, b'B\x00r\x00i\x00n\x00g\x00 \x00i\x00t\x00!\x00', 'Allez !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「さあ来なさいっ！」
    (0x3B4118, b'\x0c0U0B0egj0U0D0c0\x01\xff\r0', 'Allez !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Toh!
    (0x3B4130, b'T\x00o\x00h\x00!\x00', 'Toh !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「とぅっ」
    (0x3B413C, b'\x0c0h0E0c0\r0', 'Toh !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Teei!
    (0x3B4148, b'T\x00e\x00e\x00i\x00!\x00', 'Tei !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「てぃっ！」
    (0x3B4154, b'\x0c0f0C0c0\x01\xff\r0', 'Tei !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hit this if you think you can...
    (0x3B4168, b'H\x00i\x00t\x00 \x00t\x00h\x00i\x00s\x00 \x00i\x00f\x00 \x00y\x00o\x00u\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00y\x00o\x00u\x00 \x00c\x00a\x00n\x00.\x00.\x00.\x00', "Frappe ça si t'en es capable…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「打てるもんならっ」
    (0x3B41AC, b'\x0c0Sbf0\x8b0\x820\x930j0\x890c0\r0', 'Essaie !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Unyaa!
    (0x3B41C4, b'U\x00n\x00y\x00a\x00a\x00!\x00', 'Nyaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うにゃっ！」
    (0x3B41D4, b'\x0c0F0k0\x830c0\x01\xff\r0', 'Nyaa !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Funyaa!
    (0x3B41E4, b'F\x00u\x00n\x00y\x00a\x00a\x00!\x00', 'Fnyaa !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふにゃっ！」
    (0x3B41F4, b'\x0c0u0k0\x830c0\x01\xff\r0', 'Fnyaa !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Nnnyaa!
    (0x3B4204, b'N\x00n\x00n\x00y\x00a\x00a\x00!\x00', 'Nnnyaa!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「んにゃっ！」
    (0x3B4214, b'\x0c0\x930k0\x830c0\x01\xff\r0', 'Nnnyaa!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Why you...
    (0x3B4224, b'W\x00h\x00y\x00 \x00y\x00o\x00u\x00.\x00.\x00.\x00', 'Espèce de…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「このやろっ」
    (0x3B423C, b'\x0c0S0n0\x840\x8d0c0\r0', 'Salaud !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Mon Petit for everyone, once this is over.
    (0x3B4250, b'M\x00o\x00n\x00 \x00P\x00e\x00t\x00i\x00t\x00 \x00f\x00o\x00r\x00 \x00e\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00,\x00 \x00o\x00n\x00c\x00e\x00 \x00t\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00o\x00v\x00e\x00r\x00.\x00', 'Du Mon Petit pour tous quand ce sera fini.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「これ終わったらみんなでもんぺちだっ」
    (0x3B42A8, b'\x0c0S0\x8c0B}\x8f0c0_0\x890\x7f0\x930j0g0\x820\x930z0a0`0c0\r0', 'Après, Mon Petit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I wonder if there's any Mon Petit left...
    (0x3B42D0, b"I\x00 \x00w\x00o\x00n\x00d\x00e\x00r\x00 \x00i\x00f\x00 \x00t\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00a\x00n\x00y\x00 \x00M\x00o\x00n\x00 \x00P\x00e\x00t\x00i\x00t\x00 \x00l\x00e\x00f\x00t\x00.\x00.\x00.\x00", 'Il reste du Mon Petit, je me demande…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もんぺち、残ってたかな…」
    (0x3B4324, b'\x0c0\x820\x930z0a0\x010\x8bkc0f0_0K0j0& \r0', 'Reste du pâté ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Cats are marching, nyan nyan.
    (0x3B4344, b'C\x00a\x00t\x00s\x00 \x00a\x00r\x00e\x00 \x00m\x00a\x00r\x00c\x00h\x00i\x00n\x00g\x00,\x00 \x00n\x00y\x00a\x00n\x00 \x00n\x00y\x00a\x00n\x00.\x00', 'Les chats défilent, miaou !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ねこの行進、にゃんにゃん」
    (0x3B4380, b'\x0c0m0S0n0L\x882\x90\x010k0\x830\x930k0\x830\x930\r0', 'Miaou, en avant', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Nnyau.
    (0x3B43A0, b'N\x00n\x00y\x00a\x00u\x00.\x00', 'Miaou.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「んにゃうーっ」
    (0x3B43B0, b'\x0c0\x930k0\x830F0\xfc0c0\r0', 'Miaou.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I can't wait for a new flavor Mon Petit to come out.
    (0x3B43C8, b"I\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00w\x00a\x00i\x00t\x00 \x00f\x00o\x00r\x00 \x00a\x00 \x00n\x00e\x00w\x00 \x00f\x00l\x00a\x00v\x00o\x00r\x00 \x00M\x00o\x00n\x00 \x00P\x00e\x00t\x00i\x00t\x00 \x00t\x00o\x00 \x00c\x00o\x00m\x00e\x00 \x00o\x00u\x00t\x00.\x00", 'Vivement un nouveau goût de Mon Petit !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「モンペチの新しい味が楽しみだ」
    (0x3B4434, b'\x0c0\xe20\xf30\xda0\xc10n0\xb0eW0D0sTL0}iW0\x7f0`0\r0', 'Hâte de goûter !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # How can you guys be so cute?
    (0x3B4458, b'H\x00o\x00w\x00 \x00c\x00a\x00n\x00 \x00y\x00o\x00u\x00 \x00g\x00u\x00y\x00s\x00 \x00b\x00e\x00 \x00s\x00o\x00 \x00c\x00u\x00t\x00e\x00?\x00', 'Comment vous êtes si mignons?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おまえら、どうしてそんな可愛いんだ？」
    (0x3B4494, b'\x0c0J0~0H0\x890\x010i0F0W0f0]0\x930j0\xefS\x1baD0\x930`0\x1f\xff\r0', 'Trop mignons, vous !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Cats are great, nyaa～nyaa～.
    (0x3B44C0, b'C\x00a\x00t\x00s\x00 \x00a\x00r\x00e\x00 \x00g\x00r\x00e\x00a\x00t\x00,\x00 \x00n\x00y\x00a\x00a\x00^\xffn\x00y\x00a\x00a\x00^\xff.\x00', "Les chats, c'est génial !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「猫はいいなー、にゃ～にゃ～」
    (0x3B44F8, b'\x0c0+so0D0D0j0\xfc0\x010k0\x830^\xffk0\x830^\xff\r0', 'Vive les chats', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I wanna be a cat just once.
    (0x3B4518, b'I\x00 \x00w\x00a\x00n\x00n\x00a\x00 \x00b\x00e\x00 \x00a\x00 \x00c\x00a\x00t\x00 \x00j\x00u\x00s\x00t\x00 \x00o\x00n\x00c\x00e\x00.\x00', "J'aimerais être un chat.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「一度猫になりたいな」
    (0x3B4550, b'\x0c0\x00N\xa6^+sk0j0\x8a0_0D0j0\r0', 'Être chat…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Riki, why don't you turn into a cat sometime too?
    (0x3B4568, b"R\x00i\x00k\x00i\x00,\x00 \x00w\x00h\x00y\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00t\x00u\x00r\x00n\x00 \x00i\x00n\x00t\x00o\x00 \x00a\x00 \x00c\x00a\x00t\x00 \x00s\x00o\x00m\x00e\x00t\x00i\x00m\x00e\x00 \x00t\x00o\x00o\x00?\x00", 'Riki, tu voudrais être un chat, toi aussi?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹も一回猫になってみたらどうだ」
    (0x3B45CC, b'\x0c0\x06t9j\x820\x00N\xdeV+sk0j0c0f0\x7f0_0\x890i0F0`0\r0', 'Essaie, chat Riki !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Riki is so hyper today.
    (0x3B45F4, b'R\x00i\x00k\x00i\x00 \x00i\x00s\x00 \x00s\x00o\x00 \x00h\x00y\x00p\x00e\x00r\x00 \x00t\x00o\x00d\x00a\x00y\x00.\x00', 'Riki est surexcité.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「今日の理樹ははりきってるな」
    (0x3B4624, b'\x0c0\xcaN\xe5en0\x06t9jo0o0\x8a0M0c0f0\x8b0j0\r0', 'Riki est à fond !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Riki, did something good happen to you?
    (0x3B4648, b'R\x00i\x00k\x00i\x00,\x00 \x00d\x00i\x00d\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00g\x00o\x00o\x00d\x00 \x00h\x00a\x00p\x00p\x00e\x00n\x00 \x00t\x00o\x00 \x00y\x00o\x00u\x00?\x00', "Riki, il t'est arrivé un truc bien ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹、いいことでもあったのか？」
    (0x3B4698, b'\x0c0\x06t9j\x010D0D0S0h0g0\x820B0c0_0n0K0\x1f\xff\r0', 'Heureux, Riki ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Riki looks so gloomy today.
    (0x3B46BC, b'R\x00i\x00k\x00i\x00 \x00l\x00o\x00o\x00k\x00s\x00 \x00s\x00o\x00 \x00g\x00l\x00o\x00o\x00m\x00y\x00 \x00t\x00o\x00d\x00a\x00y\x00.\x00', 'Riki broie du noir.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「今日の理樹は暗いな」
    (0x3B46F4, b'\x0c0\xcaN\xe5en0\x06t9jo0\x97fD0j0\r0', 'Riki déprime…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Riki, did something bad happen to you?
    (0x3B4710, b'R\x00i\x00k\x00i\x00,\x00 \x00d\x00i\x00d\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00b\x00a\x00d\x00 \x00h\x00a\x00p\x00p\x00e\x00n\x00 \x00t\x00o\x00 \x00y\x00o\x00u\x00?\x00', "Riki, il t'est arrivé un truc moche ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹、よくないことでもあったのか？」
    (0x3B4760, b'\x0c0\x06t9j\x010\x880O0j0D0S0h0g0\x820B0c0_0n0K0\x1f\xff\r0', 'Un souci, Riki ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Get away!
    (0x3B4788, b'G\x00e\x00t\x00 \x00a\x00w\x00a\x00y\x00!\x00', 'Dégage !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「どっかいけっ」
    (0x3B479C, b'\x0c0i0c0K0D0Q0c0\r0', 'Dégage !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Die!
    (0x3B47B0, b'D\x00i\x00e\x00!\x00', 'Crève', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「しねっ」
    (0x3B47BC, b'\x0c0W0m0c0\r0', 'Crève', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Zuzu～ Howa～...
    (0x3B47C8, b'Z\x00u\x00z\x00u\x00^\xff \x00H\x00o\x00w\x00a\x00^\xff.\x00.\x00.\x00', 'Slurp… Aah…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ずず～…ほわ～」
    (0x3B47E8, b'\x0c0Z0Z0^\xff& {0\x8f0^\xff\r0', 'Slurp… Ah', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # There's good weather today～.
    (0x3B47FC, b"T\x00h\x00e\x00r\x00e\x00'\x00s\x00 \x00g\x00o\x00o\x00d\x00 \x00w\x00e\x00a\x00t\x00h\x00e\x00r\x00 \x00t\x00o\x00d\x00a\x00y\x00^\xff.\x00", "Il fait beau aujourd'hui…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「今日もいいお天気ですね～」
    (0x3B4838, b'\x0c0\xcaN\xe5e\x820D0D0J0)Y\x17lg0Y0m0^\xff\r0', 'Quel beau temps', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haru urara～ uraura～♪
    (0x3B4858, b'H\x00a\x00r\x00u\x00 \x00u\x00r\x00a\x00r\x00a\x00^\xff \x00u\x00r\x00a\x00u\x00r\x00a\x00^\xffj&', 'Doux printemps ♪', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はるうらら～うらうら～♪」
    (0x3B4884, b'\x0c0o0\x8b0F0\x890\x890^\xffF0\x890F0\x890^\xffj&\r0', 'Le printemps ♪', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # The training is harsh～.
    (0x3B48A4, b'T\x00h\x00e\x00 \x00t\x00r\x00a\x00i\x00n\x00i\x00n\x00g\x00 \x00i\x00s\x00 \x00h\x00a\x00r\x00s\x00h\x00^\xff.\x00', "Dur, l'entraînement…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「特訓は大変だ～」
    (0x3B48D4, b"\x0c0yr\x13\x8ao0'Y\tY`0^\xff\r0", "C'est dur", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Too fast～...
    (0x3B48E8, b'T\x00o\x00o\x00 \x00f\x00a\x00s\x00t\x00^\xff.\x00.\x00.\x00', 'Trop vite…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はやすぎるよ～」
    (0x3B4904, b'\x0c0o0\x840Y0N0\x8b0\x880^\xff\r0', 'Trop vite', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Aauuu～...
    (0x3B4918, b'A\x00a\x00u\x00u\x00u\x00^\xff.\x00.\x00.\x00', 'Aaaah…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あぁうぅぅ～」
    (0x3B492C, b'\x0c0B0A0F0E0E0^\xff\r0', 'Aaaah…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # When a doggie barks, Komari runs away...
    (0x3B4940, b'W\x00h\x00e\x00n\x00 \x00a\x00 \x00d\x00o\x00g\x00g\x00i\x00e\x00 \x00b\x00a\x00r\x00k\x00s\x00,\x00 \x00K\x00o\x00m\x00a\x00r\x00i\x00 \x00r\x00u\x00n\x00s\x00 \x00a\x00w\x00a\x00y\x00.\x00.\x00.\x00', 'Quand un chien aboie, Komari se sauve…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「わんちゃんはほえるがこまりは逃げる…」
    (0x3B4994, b'\x0c0\x8f0\x930a0\x830\x930o0{0H0\x8b0L0S0~0\x8a0o0\x03\x90R0\x8b0& \r0', 'Ça aboie, je fuis…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Riki-kun, do your best～.
    (0x3B49C0, b'R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00,\x00 \x00d\x00o\x00 \x00y\x00o\x00u\x00r\x00 \x00b\x00e\x00s\x00t\x00^\xff.\x00', 'Courage, Riki-kun !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹君がんばって～」
    (0x3B49F4, b'\x0c0\x06t9j\x1bTL0\x930p0c0f0^\xff\r0', 'Allez Riki', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Wasse, wasse!
    (0x3B4A0C, b'W\x00a\x00s\x00s\x00e\x00,\x00 \x00w\x00a\x00s\x00s\x00e\x00!\x00', 'Hop, hop !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「わっせっわっせっ」
    (0x3B4A28, b'\x0c0\x8f0c0[0c0\x8f0c0[0c0\r0', 'Hop, hop !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'm trying my best～.
    (0x3B4A40, b"I\x00'\x00m\x00 \x00t\x00r\x00y\x00i\x00n\x00g\x00 \x00m\x00y\x00 \x00b\x00e\x00s\x00t\x00^\xff.\x00", 'Je fais de mon mieux…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「がんばってるよー」
    (0x3B4A6C, b'\x0c0L0\x930p0c0f0\x8b0\x880\xfc0\r0', 'À fond !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Oh, a butterfly～.
    (0x3B4A84, b'O\x00h\x00,\x00 \x00a\x00 \x00b\x00u\x00t\x00t\x00e\x00r\x00f\x00l\x00y\x00^\xff.\x00', 'Oh, un papillon !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ちょうちょがいるよー」
    (0x3B4AA8, b'\x0c0a0\x870F0a0\x870L0D0\x8b0\x880\xfc0\r0', 'Un papillon !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Neko-san, nyan nyan.
    (0x3B4AC4, b'N\x00e\x00k\x00o\x00-\x00s\x00a\x00n\x00,\x00 \x00n\x00y\x00a\x00n\x00 \x00n\x00y\x00a\x00n\x00.\x00', 'Petit chat, miaou.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ねこさんにゃーにゃー」
    (0x3B4AF0, b'\x0c0m0S0U0\x930k0\x830\xfc0k0\x830\xfc0\r0', 'Miaou, minou', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This is fuun.
    (0x3B4B0C, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00f\x00u\x00u\x00n\x00.\x00', "C'est drôle !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「たのしいよー」
    (0x3B4B28, b'\x0c0_0n0W0D0\x880\xfc0\r0', 'Marrant !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Everyone, do your best.
    (0x3B4B3C, b'E\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00,\x00 \x00d\x00o\x00 \x00y\x00o\x00u\x00r\x00 \x00b\x00e\x00s\x00t\x00.\x00', 'Allez, tout le monde !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「みんながんばってー」
    (0x3B4B6C, b'\x0c0\x7f0\x930j0L0\x930p0c0f0\xfc0\r0', 'Allez tous', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Rin-chan, fight-o!
    (0x3B4B84, b'R\x00i\x00n\x00-\x00c\x00h\x00a\x00n\x00,\x00 \x00f\x00i\x00g\x00h\x00t\x00-\x00o\x00!\x00', 'Allez, Rin-chan !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「りんちゃーん、ふぁいとですよー」
    (0x3B4BAC, b'\x0c0\x8a0\x930a0\x830\xfc0\x930\x010u0A0D0h0g0Y0\x880\xfc0\r0', 'Allez, Rin-chan !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I wonder if I should go on a diet...
    (0x3B4BD0, b'I\x00 \x00w\x00o\x00n\x00d\x00e\x00r\x00 \x00i\x00f\x00 \x00I\x00 \x00s\x00h\x00o\x00u\x00l\x00d\x00 \x00g\x00o\x00 \x00o\x00n\x00 \x00a\x00 \x00d\x00i\x00e\x00t\x00.\x00.\x00.\x00', 'Je devrais me mettre au régime…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ダイエットしたほうがいいのかなぁ…」
    (0x3B4C1C, b'\x0c0\xc00\xa40\xa80\xc30\xc80W0_0{0F0L0D0D0n0K0j0A0& \r0', 'Un petit régime ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # If you're energetic, that makes me energetic as well, fight♪
    (0x3B4C48, b"I\x00f\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00e\x00n\x00e\x00r\x00g\x00e\x00t\x00i\x00c\x00,\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00a\x00k\x00e\x00s\x00 \x00m\x00e\x00 \x00e\x00n\x00e\x00r\x00g\x00e\x00t\x00i\x00c\x00 \x00a\x00s\x00 \x00w\x00e\x00l\x00l\x00,\x00 \x00f\x00i\x00g\x00h\x00t\x00j&", 'Ton énergie me donne la pêche, courage ♪', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あなたの元気～は私の元気～さ、ふぁいっ♪」
    (0x3B4CC4, b'\x0c0B0j0_0n0CQ\x17l^\xffo0\xc1yn0CQ\x17l^\xffU0\x010u0A0D0c0j&\r0', 'Ton énergie me porte ♪', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ha Ka Ta salt!
    (0x3B4CF4, b'H\x00a\x00 \x00K\x00a\x00 \x00T\x00a\x00 \x00s\x00a\x00l\x00t\x00!\x00', 'Sel Ha-ka-ta !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「は・か・たのしおっ♪」
    (0x3B4D14, b'\x0c0o0\xfb0K0\xfb0_0n0W0J0c0j&\r0', 'Sel Hakata ♪', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # The wind is talking to me... Tasty, too tasty...
    (0x3B4D30, b'T\x00h\x00e\x00 \x00w\x00i\x00n\x00d\x00 \x00i\x00s\x00 \x00t\x00a\x00l\x00k\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00m\x00e\x00.\x00.\x00.\x00 \x00T\x00a\x00s\x00t\x00y\x00,\x00 \x00t\x00o\x00o\x00 \x00t\x00a\x00s\x00t\x00y\x00.\x00.\x00.\x00', 'Le vent me parle… Délicieux, trop délicieux…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「風が語りかけます…うまい、うますぎる…」
    (0x3B4D94, b'\x0c0\xa8\x98L0\x9e\x8a\x8a0K0Q0~0Y0& F0~0D0\x010F0~0Y0N0\x8b0& \r0', 'Le vent dit… Miam…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'm getting bored.
    (0x3B4DC0, b"I\x00'\x00m\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00b\x00o\x00r\x00e\x00d\x00.\x00", "Je m'ennuie.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あくびが出る」
    (0x3B4DE8, b'\x0c0B0O0s0L0\xfaQ\x8b0\r0', 'Je bâille', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Come on, keep at it.
    (0x3B4DFC, b'C\x00o\x00m\x00e\x00 \x00o\x00n\x00,\x00 \x00k\x00e\x00e\x00p\x00 \x00a\x00t\x00 \x00i\x00t\x00.\x00', 'Allez, continue.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ほらほら頑張れ」
    (0x3B4E28, b'\x0c0{0\x890{0\x890\x11\x985_\x8c0\r0', 'Allez !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Watch it closer.
    (0x3B4E3C, b'W\x00a\x00t\x00c\x00h\x00 \x00i\x00t\x00 \x00c\x00l\x00o\x00s\x00e\x00r\x00.\x00', 'Regarde bien.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ちゃんと良く見て当てろ」
    (0x3B4E60, b'\x0c0a0\x830\x930h0o\x82O0\x8b\x89f0S_f0\x8d0\r0', 'Regarde bien.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # ...Can't you do something about the cats?
    (0x3B4E80, b".\x00.\x00.\x00C\x00a\x00n\x00'\x00t\x00 \x00y\x00o\x00u\x00 \x00d\x00o\x00 \x00s\x00o\x00m\x00e\x00t\x00h\x00i\x00n\x00g\x00 \x00a\x00b\x00o\x00u\x00t\x00 \x00t\x00h\x00e\x00 \x00c\x00a\x00t\x00s\x00?\x00", "… Tu peux pas t'occuper des chats ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「…猫はどうにかならんのか」
    (0x3B4ED4, b'\x0c0& +so0i0F0k0K0j0\x890\x930n0K0\r0', 'Et ces chats ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Stay away from me.
    (0x3B4EF4, b'S\x00t\x00a\x00y\x00 \x00a\x00w\x00a\x00y\x00 \x00f\x00r\x00o\x00m\x00 \x00m\x00e\x00.\x00', 'Reste loin de moi.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こっちくるな」
    (0x3B4F1C, b'\x0c0S0c0a0O0\x8b0j0\r0', 'Pas ici !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I want to poke a cat's paw pad, but... Gumuu...
    (0x3B4F30, b"I\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00p\x00o\x00k\x00e\x00 \x00a\x00 \x00c\x00a\x00t\x00'\x00s\x00 \x00p\x00a\x00w\x00 \x00p\x00a\x00d\x00,\x00 \x00b\x00u\x00t\x00.\x00.\x00.\x00 \x00G\x00u\x00m\x00u\x00u\x00.\x00.\x00.\x00", "Je veux toucher les coussinets d'un chat… Grr…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「猫の肉球をふにふにしてみたいが…ぐむぅ…」
    (0x3B4F90, b'\x0c0+sn0\x89\x80\x03t\x920u0k0u0k0W0f0\x7f0_0D0L0& P0\x800E0& \r0', 'Ces petits coussinets…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'm doing my best!
    (0x3B4FC0, b"I\x00'\x00m\x00 \x00d\x00o\x00i\x00n\x00g\x00 \x00m\x00y\x00 \x00b\x00e\x00s\x00t\x00!\x00", 'Je fais au mieux !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「がんばるのですっ」
    (0x3B4FE8, b'\x0c0L0\x930p0\x8b0n0g0Y0c0\r0', 'Courage !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Phew... Still no good～.
    (0x3B5000, b'P\x00h\x00e\x00w\x00.\x00.\x00.\x00 \x00S\x00t\x00i\x00l\x00l\x00 \x00n\x00o\x00 \x00g\x00o\x00o\x00d\x00^\xff.\x00', 'Fiou… Toujours raté…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふう…まだまだですー」
    (0x3B5030, b'\x0c0u0F0& ~0`0~0`0g0Y0\xfc0\r0', 'Pff… Encore…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I want to drink hot tea～.
    (0x3B504C, b'I\x00 \x00w\x00a\x00n\x00t\x00 \x00t\x00o\x00 \x00d\x00r\x00i\x00n\x00k\x00 \x00h\x00o\x00t\x00 \x00t\x00e\x00a\x00^\xff.\x00', 'Je veux du thé chaud…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「熱いお茶が飲みたいですー」
    (0x3B5080, b'\x0c0\xb1qD0J06\x83L0\xf2\x98\x7f0_0D0g0Y0\xfc0\r0', 'Du thé chaud…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Gattsun gattsun gattsun!
    (0x3B50A0, b'G\x00a\x00t\x00t\x00s\x00u\x00n\x00 \x00g\x00a\x00t\x00t\x00s\x00u\x00n\x00 \x00g\x00a\x00t\x00t\x00s\x00u\x00n\x00!\x00', 'Boum, boum, boum !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「がっつでがっつんがっつんですっ」
    (0x3B50D4, b'\x0c0L0c0d0g0L0c0d0\x930L0c0d0\x930g0Y0c0\r0', 'De la volonté !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Come on, show me what you're made of～.
    (0x3B50F8, b"C\x00o\x00m\x00e\x00 \x00o\x00n\x00,\x00 \x00s\x00h\x00o\x00w\x00 \x00m\x00e\x00 \x00w\x00h\x00a\x00t\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00m\x00a\x00d\x00e\x00 \x00o\x00f\x00^\xff.\x00", "Allez, montre de quoi t'es capable…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「バッチこいこい～」
    (0x3B5148, b'\x0c0\xd00\xc30\xc10S0D0S0D0^\xff\r0', 'Par ici !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hit one ball here too!
    (0x3B5160, b'H\x00i\x00t\x00 \x00o\x00n\x00e\x00 \x00b\x00a\x00l\x00l\x00 \x00h\x00e\x00r\x00e\x00 \x00t\x00o\x00o\x00!\x00', 'Envoie une balle ici !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こっちにも打ってこーい！」
    (0x3B5190, b'\x0c0S0c0a0k0\x820Sbc0f0S0\xfc0D0\x01\xff\r0', 'Frappe vers moi', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'm brimming with enthusiasm!
    (0x3B51B0, b"I\x00'\x00m\x00 \x00b\x00r\x00i\x00m\x00m\x00i\x00n\x00g\x00 \x00w\x00i\x00t\x00h\x00 \x00e\x00n\x00t\x00h\x00u\x00s\x00i\x00a\x00s\x00m\x00!\x00", "Je déborde d'enthousiasme !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「やる気まんマンですヨ！」
    (0x3B51EC, b'\x0c0\x840\x8b0\x17l~0\x930\xde0\xf30g0Y0\xe80\x01\xff\r0', 'Motivée !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # To be honest, I'm not getting to move all that much!
    (0x3B5208, b"T\x00o\x00 \x00b\x00e\x00 \x00h\x00o\x00n\x00e\x00s\x00t\x00,\x00 \x00I\x00'\x00m\x00 \x00n\x00o\x00t\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00m\x00o\x00v\x00e\x00 \x00a\x00l\x00l\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00u\x00c\x00h\x00!\x00", "À vrai dire, j'ai pas tellement l'occasion de bouger!", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「実はあんまり動いてないですヨ！」
    (0x3B5274, b'\x0c0\x9f[o0B0\x930~0\x8a0\xd5RD0f0j0D0g0Y0\xe80\x01\xff\r0', 'Je bouge à peine', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Riki-kun, fight!
    (0x3B5298, b'R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00,\x00 \x00f\x00i\x00g\x00h\x00t\x00!\x00', 'Allez, Riki !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹君ふぁいとぉーっ」
    (0x3B52BC, b'\x0c0\x06t9j\x1bTu0A0D0h0I0\xfc0c0\r0', 'Allez, Riki !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Rin-chan, fight!
    (0x3B52D8, b'R\x00i\x00n\x00-\x00c\x00h\x00a\x00n\x00,\x00 \x00f\x00i\x00g\x00h\x00t\x00!\x00', 'Allez, Rin !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「鈴ちゃんふぁいとぉーっ」
    (0x3B52FC, b'\x0c04\x92a0\x830\x930u0A0D0h0I0\xfc0c0\r0', 'Allez, Rin !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Today is truly a perfect Haruchin weather. Whatever that means!
    (0x3B5318, b'T\x00o\x00d\x00a\x00y\x00 \x00i\x00s\x00 \x00t\x00r\x00u\x00l\x00y\x00 \x00a\x00 \x00p\x00e\x00r\x00f\x00e\x00c\x00t\x00 \x00H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00w\x00e\x00a\x00t\x00h\x00e\x00r\x00.\x00 \x00W\x00h\x00a\x00t\x00e\x00v\x00e\x00r\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00e\x00a\x00n\x00s\x00!\x00', "Quel temps de Haruchin aujourd'hui ! Quoi que ça veuille dire !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「本日は絶好のはるちん日和ですナ。意味わかんないけど！」
    (0x3B5398, b'\x0c0,g\xe5eo0v}}Yn0o0\x8b0a0\x930\xe5e\x8cTg0Y0\xca0\x020\x0fasT\x8f0K0\x930j0D0Q0i0\x01\xff\r0', 'Temps idéal pour Haru… Hein ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It's going to be sunny across the nation tomorrow, with a hint of Haruchin in some areas.
    (0x3B53D8, b"I\x00t\x00'\x00s\x00 \x00g\x00o\x00i\x00n\x00g\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00s\x00u\x00n\x00n\x00y\x00 \x00a\x00c\x00r\x00o\x00s\x00s\x00 \x00t\x00h\x00e\x00 \x00n\x00a\x00t\x00i\x00o\x00n\x00 \x00t\x00o\x00m\x00o\x00r\x00r\x00o\x00w\x00,\x00 \x00w\x00i\x00t\x00h\x00 \x00a\x00 \x00h\x00i\x00n\x00t\x00 \x00o\x00f\x00 \x00H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00i\x00n\x00 \x00s\x00o\x00m\x00e\x00 \x00a\x00r\x00e\x00a\x00s\x00.\x00", 'Demain, du soleil sur tout le pays, avec quelques pointes de Haruchin par endroits.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「明日は全国的に晴れ。ところによりはるちんです」
    (0x3B548C, b'\x0c0\x0ef\xe5eo0hQ\xfdV\x84vk0tf\x8c0\x020h0S0\x8d0k0\x880\x8a0o0\x8b0a0\x930g0Y0\r0', 'Soleil et averses de Haru', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This was Haruchin. Thank you for watching Countdown TV.
    (0x3B54C0, b'T\x00h\x00i\x00s\x00 \x00w\x00a\x00s\x00 \x00H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00.\x00 \x00T\x00h\x00a\x00n\x00k\x00 \x00y\x00o\x00u\x00 \x00f\x00o\x00r\x00 \x00w\x00a\x00t\x00c\x00h\x00i\x00n\x00g\x00 \x00C\x00o\x00u\x00n\x00t\x00d\x00o\x00w\x00n\x00 \x00T\x00V\x00.\x00', "C'était Haruchin. Merci d'avoir regardé Countdown TV.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「かうんとだうんてぃーびーをご覧の皆様。はるちんです」
    (0x3B5530, b'\x0c0K0F0\x930h0`0F0\x930f0C0\xfc0s0\xfc0\x920T0\xa7\x89n0\x86v\xd8i\x020o0\x8b0a0\x930g0Y0\r0', 'Ici Haru sur Countdown TV !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Good evening. The time is 19:55, it's Haruchin in the night.
    (0x3B5568, b"G\x00o\x00o\x00d\x00 \x00e\x00v\x00e\x00n\x00i\x00n\x00g\x00.\x00 \x00T\x00h\x00e\x00 \x00t\x00i\x00m\x00e\x00 \x00i\x00s\x00 \x001\x009\x00:\x005\x005\x00,\x00 \x00i\x00t\x00'\x00s\x00 \x00H\x00a\x00r\x00u\x00c\x00h\x00i\x00n\x00 \x00i\x00n\x00 \x00t\x00h\x00e\x00 \x00n\x00i\x00g\x00h\x00t\x00.\x00", "Bonsoir. Il est 19 h 55, c'est Haruchin dans la nuit.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こんばんは。１９時５５分、夜のはるちんです」
    (0x3B55E4, b'\x0c0S0\x930p0\x930o0\x020\x11\xff\x19\xffBf\x15\xff\x15\xff\x06R\x010\x1cYn0o0\x8b0a0\x930g0Y0\r0', '19 h 55, Haru du soir !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Everyone, please do your best.
    (0x3B5614, b'E\x00v\x00e\x00r\x00y\x00o\x00n\x00e\x00,\x00 \x00p\x00l\x00e\x00a\x00s\x00e\x00 \x00d\x00o\x00 \x00y\x00o\x00u\x00r\x00 \x00b\x00e\x00s\x00t\x00.\x00', 'Faites tous de votre mieux.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「みなさん、頑張ってください」
    (0x3B5654, b'\x0c0\x7f0j0U0\x930\x010\x11\x985_c0f0O0`0U0D0\r0', 'Courage à tous', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Aim for the Budokan.
    (0x3B5674, b'A\x00i\x00m\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00e\x00 \x00B\x00u\x00d\x00o\x00k\x00a\x00n\x00.\x00', 'Visons le Budokan.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「目指せ、武道館」
    (0x3B56A0, b'\x0c0\xeev\x07c[0\x010fkS\x90(\x99\r0', 'Budokan !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Aim for the Tokyo Dome.
    (0x3B56B4, b'A\x00i\x00m\x00 \x00f\x00o\x00r\x00 \x00t\x00h\x00e\x00 \x00T\x00o\x00k\x00y\x00o\x00 \x00D\x00o\x00m\x00e\x00.\x00', 'Visons le Tokyo Dome.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「目指せ、東京ドーム」
    (0x3B56E4, b'\x0c0\xeev\x07c[0\x010qg\xacN\xc90\xfc0\xe00\r0', 'Tokyo Dome', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fight.
    (0x3B56FC, b'F\x00i\x00g\x00h\x00t\x00.\x00', 'Allez.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ファイトです」
    (0x3B570C, b'\x0c0\xd50\xa10\xa40\xc80g0Y0\r0', 'Allez.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Please let me know right away if you get hurt.
    (0x3B5720, b'P\x00l\x00e\x00a\x00s\x00e\x00 \x00l\x00e\x00t\x00 \x00m\x00e\x00 \x00k\x00n\x00o\x00w\x00 \x00r\x00i\x00g\x00h\x00t\x00 \x00a\x00w\x00a\x00y\x00 \x00i\x00f\x00 \x00y\x00o\x00u\x00 \x00g\x00e\x00t\x00 \x00h\x00u\x00r\x00t\x00.\x00', 'Prévenez-moi aussitôt si vous vous blessez.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「怪我をしたらいつでもおっしゃってください」
    (0x3B5780, b'\x0c0*`\x11b\x920W0_0\x890D0d0g0\x820J0c0W0\x830c0f0O0`0U0D0\r0', 'Blessé ? Prévenez-moi.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # If I suddenly say Japan, will that make people laugh?
    (0x3B57B0, b'I\x00f\x00 \x00I\x00 \x00s\x00u\x00d\x00d\x00e\x00n\x00l\x00y\x00 \x00s\x00a\x00y\x00 \x00J\x00a\x00p\x00a\x00n\x00,\x00 \x00w\x00i\x00l\x00l\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00a\x00k\x00e\x00 \x00p\x00e\x00o\x00p\x00l\x00e\x00 \x00l\x00a\x00u\x00g\x00h\x00?\x00', 'Si je dis « Japon » tout à coup, ça fera rire ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「唐突にジャパーンとか言ったら受けるでしょうか」
    (0x3B581C, b'\x0c0\x10U\x81zk0\xb80\xe30\xd10\xfc0\xf30h0K0\x00\x8ac0_0\x890\xd7SQ0\x8b0g0W0\x870F0K0\r0', '« Japaaan », ça amuse ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # If I suddenly say I used to be a total motorcycle rider, will that make people laugh?
    (0x3B5850, b'I\x00f\x00 \x00I\x00 \x00s\x00u\x00d\x00d\x00e\x00n\x00l\x00y\x00 \x00s\x00a\x00y\x00 \x00I\x00 \x00u\x00s\x00e\x00d\x00 \x00t\x00o\x00 \x00b\x00e\x00 \x00a\x00 \x00t\x00o\x00t\x00a\x00l\x00 \x00m\x00o\x00t\x00o\x00r\x00c\x00y\x00c\x00l\x00e\x00 \x00r\x00i\x00d\x00e\x00r\x00,\x00 \x00w\x00i\x00l\x00l\x00 \x00t\x00h\x00a\x00t\x00 \x00m\x00a\x00k\x00e\x00 \x00p\x00e\x00o\x00p\x00l\x00e\x00 \x00l\x00a\x00u\x00g\x00h\x00?\x00', "Si je dis tout à coup que j'étais une vraie motarde, ça fera rire ?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「唐突にバリバリだっゼとか言ったら受けるでしょうか」
    (0x3B58FC, b'\x0c0\x10U\x81zk0\xd00\xea0\xd00\xea0`0c0\xbc0h0K0\x00\x8ac0_0\x890\xd7SQ0\x8b0g0W0\x870F0K0\r0', "« À fooond », c'est drôle ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I seem to have gone unnoticed...
    (0x3B5938, b'I\x00 \x00s\x00e\x00e\x00m\x00 \x00t\x00o\x00 \x00h\x00a\x00v\x00e\x00 \x00g\x00o\x00n\x00e\x00 \x00u\x00n\x00n\x00o\x00t\x00i\x00c\x00e\x00d\x00.\x00.\x00.\x00', "Personne ne m'a remarquée…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「誰にも気づかれていないわ…」
    (0x3B597C, b'\x0c0\xb0\x8ak0\x820\x17le0K0\x8c0f0D0j0D0\x8f0& \r0', 'On me voit pas…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'm perfectly hidden...
    (0x3B599C, b"I\x00'\x00m\x00 \x00p\x00e\x00r\x00f\x00e\x00c\x00t\x00l\x00y\x00 \x00h\x00i\x00d\x00d\x00e\x00n\x00.\x00.\x00.\x00", 'Je suis bien cachée…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「完璧に隠れてるわ…」
    (0x3B59CC, b'\x0c0\x8c[\xa7tk0\xa0\x96\x8c0f0\x8b0\x8f0& \r0', 'Bien cachée', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Haha, just keep playing...
    (0x3B59E4, b'H\x00a\x00h\x00a\x00,\x00 \x00j\x00u\x00s\x00t\x00 \x00k\x00e\x00e\x00p\x00 \x00p\x00l\x00a\x00y\x00i\x00n\x00g\x00.\x00.\x00.\x00', 'Ha ha, continuez à jouer…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ははっ、遊んでなさい…」
    (0x3B5A1C, b'\x0c0o0o0c0\x010J\x90\x930g0j0U0D0& \r0', 'Haha, jouez…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It's so peaceful out there..
    (0x3B5A38, b"I\x00t\x00'\x00s\x00 \x00s\x00o\x00 \x00p\x00e\x00a\x00c\x00e\x00f\x00u\x00l\x00 \x00o\x00u\x00t\x00 \x00t\x00h\x00e\x00r\x00e\x00.\x00.\x00", 'Il fait si calme, ici…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「平和ね…」
    (0x3B5A74, b'\x0c0s^\x8cTm0& \r0', 'Paisible…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # They sure are taking it easy...
    (0x3B5A88, b'T\x00h\x00e\x00y\x00 \x00s\x00u\x00r\x00e\x00 \x00a\x00r\x00e\x00 \x00t\x00a\x00k\x00i\x00n\x00g\x00 \x00i\x00t\x00 \x00e\x00a\x00s\x00y\x00.\x00.\x00.\x00', 'Ils prennent leur temps…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「のんきなものね…」
    (0x3B5AC8, b'\x0c0n0\x930M0j0\x820n0m0& \r0', 'Insouciants', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I wonder if that's fun...
    (0x3B5AE0, b"I\x00 \x00w\x00o\x00n\x00d\x00e\x00r\x00 \x00i\x00f\x00 \x00t\x00h\x00a\x00t\x00'\x00s\x00 \x00f\x00u\x00n\x00.\x00.\x00.\x00", "C'est amusant, au moins…?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「楽しいのかしら…」
    (0x3B5B14, b'\x0c0}iW0D0n0K0W0\x890& \r0', "C'est drôle ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Not that I'm feeling envious or anything...
    (0x3B5B30, b"N\x00o\x00t\x00 \x00t\x00h\x00a\x00t\x00 \x00I\x00'\x00m\x00 \x00f\x00e\x00e\x00l\x00i\x00n\x00g\x00 \x00e\x00n\x00v\x00i\x00o\x00u\x00s\x00 \x00o\x00r\x00 \x00a\x00n\x00y\x00t\x00h\x00i\x00n\x00g\x00.\x00.\x00.\x00", "C'est pas que je sois jalouse ou quoi…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「別にうらやましくなんてないわよ…」
    (0x3B5B88, b'\x0c0%Rk0F0\x890\x840~0W0O0j0\x930f0j0D0\x8f0\x880& \r0', 'Moi, jalouse ? Pff…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Riki-kun, you're more manly than I thought...
    (0x3B5BB0, b"R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00,\x00 \x00y\x00o\x00u\x00'\x00r\x00e\x00 \x00m\x00o\x00r\x00e\x00 \x00m\x00a\x00n\x00l\x00y\x00 \x00t\x00h\x00a\x00n\x00 \x00I\x00 \x00t\x00h\x00o\x00u\x00g\x00h\x00t\x00.\x00.\x00.\x00", 'Riki-kun, tu es plus viril que je ne pensais…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「理樹くん、意外と男らしいのね…」
    (0x3B5C0C, b'\x0c0\x06t9jO0\x930\x010\x0fa\x16Yh07u\x890W0D0n0m0& \r0', 'Viril, ce Riki…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Go for it, Riki-kun.
    (0x3B5C30, b'G\x00o\x00 \x00f\x00o\x00r\x00 \x00i\x00t\x00,\x00 \x00R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00.\x00', 'Vas-y, Riki-kun !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「がんばれ、理樹くん」
    (0x3B5C5C, b'\x0c0L0\x930p0\x8c0\x010\x06t9jO0\x930\r0', 'Allez, Riki !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I'm rooting for you from the back, Riki-kun.
    (0x3B5C78, b"I\x00'\x00m\x00 \x00r\x00o\x00o\x00t\x00i\x00n\x00g\x00 \x00f\x00o\x00r\x00 \x00y\x00o\x00u\x00 \x00f\x00r\x00o\x00m\x00 \x00t\x00h\x00e\x00 \x00b\x00a\x00c\x00k\x00,\x00 \x00R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00.\x00", "Je t'encourage depuis l'arrière, Riki-kun.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「陰から応援してるわよ、理樹くん」
    (0x3B5CD4, b'\x0c0p\x96K0\x890\xdc_\xf4cW0f0\x8b0\x8f0\x880\x010\x06t9jO0\x930\r0', 'En secret, Riki…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Nice swing.
    (0x3B5CF8, b'N\x00i\x00c\x00e\x00 \x00s\x00w\x00i\x00n\x00g\x00.\x00', 'Joli coup.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ナイススイングだわ」
    (0x3B5D10, b'\x0c0\xca0\xa40\xb90\xb90\xa40\xf30\xb00`0\x8f0\r0', 'Joli coup.', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # What's your relationship with that girl!?
    (0x3B5D28, b"W\x00h\x00a\x00t\x00'\x00s\x00 \x00y\x00o\x00u\x00r\x00 \x00r\x00e\x00l\x00a\x00t\x00i\x00o\x00n\x00s\x00h\x00i\x00p\x00 \x00w\x00i\x00t\x00h\x00 \x00t\x00h\x00a\x00t\x00 \x00g\x00i\x00r\x00l\x00!\x00?\x00", "C'est quoi ton lien avec cette fille !?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あの子とどういう関係！？」
    (0x3B5D7C, b'\x0c0B0n0P[h0i0F0D0F0\xa2\x95\xc2O\x01\xff\x1f\xff\r0', "C'est qui, elle ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That girl, I'm suspecting she has her eyes on Riki-kun...
    (0x3B5DA0, b"T\x00h\x00a\x00t\x00 \x00g\x00i\x00r\x00l\x00,\x00 \x00I\x00'\x00m\x00 \x00s\x00u\x00s\x00p\x00e\x00c\x00t\x00i\x00n\x00g\x00 \x00s\x00h\x00e\x00 \x00h\x00a\x00s\x00 \x00h\x00e\x00r\x00 \x00e\x00y\x00e\x00s\x00 \x00o\x00n\x00 \x00R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00.\x00.\x00.\x00", "Cette fille, je crois qu'elle a des vues sur Riki-kun…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あの子、理樹くんを狙ってないかしら…」
    (0x3B5E14, b'\x0c0B0n0P[\x010\x06t9jO0\x930\x920\xd9rc0f0j0D0K0W0\x890& \r0', 'Elle vise Riki, non ?', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That girl, just because she's a little pretty...
    (0x3B5E40, b"T\x00h\x00a\x00t\x00 \x00g\x00i\x00r\x00l\x00,\x00 \x00j\x00u\x00s\x00t\x00 \x00b\x00e\x00c\x00a\x00u\x00s\x00e\x00 \x00s\x00h\x00e\x00'\x00s\x00 \x00a\x00 \x00l\x00i\x00t\x00t\x00l\x00e\x00 \x00p\x00r\x00e\x00t\x00t\x00y\x00.\x00.\x00.\x00", 'Cette fille… Tout ça pour un joli minois…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「あの子、ちょっと可愛いわね…」
    (0x3B5EA4, b'\x0c0B0n0P[\x010a0\x870c0h0\xefS\x1baD0\x8f0m0& \r0', 'Plutôt mignonne…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You're being such a blockhead, Riki-kun...
    (0x3B5EC8, b"Y\x00o\x00u\x00'\x00r\x00e\x00 \x00b\x00e\x00i\x00n\x00g\x00 \x00s\x00u\x00c\x00h\x00 \x00a\x00 \x00b\x00l\x00o\x00c\x00k\x00h\x00e\x00a\x00d\x00,\x00 \x00R\x00i\x00k\x00i\x00-\x00k\x00u\x00n\x00.\x00.\x00.\x00", "T'es vraiment bouché, Riki-kun…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「間抜けな理樹くん…」
    (0x3B5F20, b'\x0c0\x93\x95\x9cbQ0j0\x06t9jO0\x930& \r0', 'Riki, idiot', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Let's get it started!
    (0x3B5F38, b"L\x00e\x00t\x00'\x00s\x00 \x00g\x00e\x00t\x00 \x00i\x00t\x00 \x00s\x00t\x00a\x00r\x00t\x00e\x00d\x00!\x00", "Allez, on s'y met !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「しまっていこー」
    (0x3B5F64, b'\x0c0W0~0c0f0D0S0\xfc0\r0', 'À fond !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I never know where it comes flying from.
    (0x3B5F78, b'I\x00 \x00n\x00e\x00v\x00e\x00r\x00 \x00k\x00n\x00o\x00w\x00 \x00w\x00h\x00e\x00r\x00e\x00 \x00i\x00t\x00 \x00c\x00o\x00m\x00e\x00s\x00 \x00f\x00l\x00y\x00i\x00n\x00g\x00 \x00f\x00r\x00o\x00m\x00.\x00', "Je sais jamais d'où ça va arriver.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「どこにとぶかわかんないからね」
    (0x3B5FCC, b'\x0c0i0S0k0h0v0K0\x8f0K0\x930j0D0K0\x890m0\r0', 'Ça peut dévier !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # That wasn't too bad, right?
    (0x3B5FF0, b"T\x00h\x00a\x00t\x00 \x00w\x00a\x00s\x00n\x00'\x00t\x00 \x00t\x00o\x00o\x00 \x00b\x00a\x00d\x00,\x00 \x00r\x00i\x00g\x00h\x00t\x00?\x00", "C'était pas trop mal, hein?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いい感じだよね？」
    (0x3B6028, b'\x0c0D0D0\x1faX0`0\x880m0\x1f\xff\r0', 'Ça va, non…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Not bad!
    (0x3B6040, b'N\x00o\x00t\x00 \x00b\x00a\x00d\x00!\x00', 'Pas mal !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「悪くないよね」
    (0x3B6054, b'\x0c0\xaa`O0j0D0\x880m0\r0', 'Pas mal !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I think I'm getting the hang of it.
    (0x3B6068, b"I\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00I\x00'\x00m\x00 \x00g\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00h\x00a\x00n\x00g\x00 \x00o\x00f\x00 \x00i\x00t\x00.\x00", 'Je crois que je prends le coup.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ちょっとは慣れてきたかな」
    (0x3B60B0, b'\x0c0a0\x870c0h0o0ca\x8c0f0M0_0K0j0\r0', "Je m'habitue ?", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Still not there...
    (0x3B60D0, b'S\x00t\x00i\x00l\x00l\x00 \x00n\x00o\x00t\x00 \x00t\x00h\x00e\x00r\x00e\x00.\x00.\x00.\x00', 'Pas encore ça…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「まだまだかな…」
    (0x3B60F8, b'\x0c0~0`0~0`0K0j0& \r0', 'Pas prêt…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I don't have any energy...
    (0x3B610C, b"I\x00 \x00d\x00o\x00n\x00'\x00t\x00 \x00h\x00a\x00v\x00e\x00 \x00a\x00n\x00y\x00 \x00e\x00n\x00e\x00r\x00g\x00y\x00.\x00.\x00.\x00", "J'ai plus d'énergie…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「力ないな、僕は…」
    (0x3B6144, b'\x0c0\x9bRj0D0j0\x010\xd5Po0& \r0', 'Je suis nul…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I think I'm only so skilled yet...
    (0x3B6160, b"I\x00 \x00t\x00h\x00i\x00n\x00k\x00 \x00I\x00'\x00m\x00 \x00o\x00n\x00l\x00y\x00 \x00s\x00o\x00 \x00s\x00k\x00i\x00l\x00l\x00e\x00d\x00 \x00y\x00e\x00t\x00.\x00.\x00.\x00", "Je crois que j'arrive à ma limite…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そこそこ器用だとは思うんだけど…」
    (0x3B61A8, b'\x0c0]0S0]0S0hV(u`0h0o0\x1d`F0\x930`0Q0i0& \r0', 'Je me débrouille…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Getting the hang of it, Rin?
    (0x3B61D0, b'G\x00e\x00t\x00t\x00i\x00n\x00g\x00 \x00t\x00h\x00e\x00 \x00h\x00a\x00n\x00g\x00 \x00o\x00f\x00 \x00i\x00t\x00,\x00 \x00R\x00i\x00n\x00?\x00', 'Tu prends le coup, Rin ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「鈴は慣れてきたね」
    (0x3B620C, b'\x0c04\x92o0ca\x8c0f0M0_0m0\r0', 'Rin assure', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Looking good, Rin.
    (0x3B6224, b'L\x00o\x00o\x00k\x00i\x00n\x00g\x00 \x00g\x00o\x00o\x00d\x00,\x00 \x00R\x00i\x00n\x00.\x00', 'Ça va bien, Rin.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「鈴、いい調子だよ」
    (0x3B624C, b'\x0c04\x92\x010D0D0\xbf\x8aP[`0\x880\r0', 'Bien, Rin !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # It's hard to bat trying not to hit the cats...
    (0x3B6268, b"I\x00t\x00'\x00s\x00 \x00h\x00a\x00r\x00d\x00 \x00t\x00o\x00 \x00b\x00a\x00t\x00 \x00t\x00r\x00y\x00i\x00n\x00g\x00 \x00n\x00o\x00t\x00 \x00t\x00o\x00 \x00h\x00i\x00t\x00 \x00t\x00h\x00e\x00 \x00c\x00a\x00t\x00s\x00.\x00.\x00.\x00", 'Dur de frapper sans toucher les chats…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「猫をよけて打つのが難しい…」
    (0x3B62C8, b'\x0c0+s\x920\x880Q0f0Sbd0n0L0\xe3\x96W0D0& \r0', 'Gare aux chats…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # So many cats around...
    (0x3B62E8, b'S\x00o\x00 \x00m\x00a\x00n\x00y\x00 \x00c\x00a\x00t\x00s\x00 \x00a\x00r\x00o\x00u\x00n\x00d\x00.\x00.\x00.\x00', 'Y a tant de chats…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「猫だらけだなぁ…」
    (0x3B6318, b'\x0c0+s`0\x890Q0`0j0A0& \r0', 'Des chats !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I can't guarantee I won't hit them, you know?
    (0x3B6330, b"I\x00 \x00c\x00a\x00n\x00'\x00t\x00 \x00g\x00u\x00a\x00r\x00a\x00n\x00t\x00e\x00e\x00 \x00I\x00 \x00w\x00o\x00n\x00'\x00t\x00 \x00h\x00i\x00t\x00 \x00t\x00h\x00e\x00m\x00,\x00 \x00y\x00o\x00u\x00 \x00k\x00n\x00o\x00w\x00?\x00", 'Je te garantis pas de les éviter, hein ?', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「当たってもしらないよ？」
    (0x3B638C, b'\x0c0S__0c0f0\x820W0\x890j0D0\x880\x1f\xff\r0', 'Tant pis, là…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # I wish I'd played sports before...
    (0x3B63A8, b"I\x00 \x00w\x00i\x00s\x00h\x00 \x00I\x00'\x00d\x00 \x00p\x00l\x00a\x00y\x00e\x00d\x00 \x00s\x00p\x00o\x00r\x00t\x00s\x00 \x00b\x00e\x00f\x00o\x00r\x00e\x00.\x00.\x00.\x00", "J'aurais dû faire du sport avant…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「スポーツやっときゃよかったなあ」
    (0x3B63F0, b'\x0c0\xb90\xdd0\xfc0\xc40\x840c0h0M0\x830\x880K0c0_0j0B0\r0', "Ah, si j'avais su…", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Can I suddenly become good, I wonder...
    (0x3B6418, b'C\x00a\x00n\x00 \x00I\x00 \x00s\x00u\x00d\x00d\x00e\x00n\x00l\x00y\x00 \x00b\x00e\x00c\x00o\x00m\x00e\x00 \x00g\x00o\x00o\x00d\x00,\x00 \x00I\x00 \x00w\x00o\x00n\x00d\x00e\x00r\x00.\x00.\x00.\x00', "Je peux devenir fort d'un coup?", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いきなり上手くならないかなあ」
    (0x3B6468, b'\x0c0D0M0j0\x8a0\nNKbO0j0\x890j0D0K0j0B0\r0', 'Un déclic, pitié…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Muscles are passing by! Bulky muscles are passing by!
    (0x3B6490, b'M\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00 \x00B\x00u\x00l\x00k\x00y\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00', 'Des muscles passent ! De gros muscles passent !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はい、筋肉が通りまーす、逞しい筋肉が通りまーす」
    (0x3B64FC, b'\x0c0o0D0\x010K{\x89\x80L0\x1a\x90\x8a0~0\xfc0Y0\x010\x1e\x90W0D0K{\x89\x80L0\x1a\x90\x8a0~0\xfc0Y0\r0', 'Place aux gros muscles !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Muscles are passing by! Quite some muscles are passing by!
    (0x3B6530, b'M\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00 \x00Q\x00u\x00i\x00t\x00e\x00 \x00s\x00o\x00m\x00e\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00', 'Des muscles passent ! De sacrés muscles passent !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「筋肉が通りまーす。かなりの筋肉が通りまーす」
    (0x3B65A8, b'\x0c0K{\x89\x80L0\x1a\x90\x8a0~0\xfc0Y0\x020K0j0\x8a0n0K{\x89\x80L0\x1a\x90\x8a0~0\xfc0Y0\r0', 'Les muscles passent !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Muscles are passing by! Thank you for your cooperation!
    (0x3B65D8, b'M\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00 \x00T\x00h\x00a\x00n\x00k\x00 \x00y\x00o\x00u\x00 \x00f\x00o\x00r\x00 \x00y\x00o\x00u\x00r\x00 \x00c\x00o\x00o\x00p\x00e\x00r\x00a\x00t\x00i\x00o\x00n\x00!\x00', 'Des muscles passent ! Merci de votre coopération !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「筋肉が通りまーす。ご協力ありがとうございまーす」
    (0x3B6648, b'\x0c0K{\x89\x80L0\x1a\x90\x8a0~0\xfc0Y0\x020T0TS\x9bRB0\x8a0L0h0F0T0V0D0~0\xfc0Y0\r0', 'Place aux muscles, merci !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Muscles are passing by! Enormous muscles are passing by!
    (0x3B6680, b'M\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00 \x00E\x00n\x00o\x00r\x00m\x00o\x00u\x00s\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00!\x00', "Des muscles passent ! D'énormes muscles passent !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「筋肉が通りまーす。相当な筋肉が通りまーす」
    (0x3B66F4, b'\x0c0K{\x89\x80L0\x1a\x90\x8a0~0\xfc0Y0\x020\xf8vS_j0K{\x89\x80L0\x1a\x90\x8a0~0\xfc0Y0\r0', 'Place aux sacrés muscles', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # The Muscle Exchange thanks you for your continued patronage.
    (0x3B6728, b'T\x00h\x00e\x00 \x00M\x00u\x00s\x00c\x00l\x00e\x00 \x00E\x00x\x00c\x00h\x00a\x00n\x00g\x00e\x00 \x00t\x00h\x00a\x00n\x00k\x00s\x00 \x00y\x00o\x00u\x00 \x00f\x00o\x00r\x00 \x00y\x00o\x00u\x00r\x00 \x00c\x00o\x00n\x00t\x00i\x00n\x00u\x00e\x00d\x00 \x00p\x00a\x00t\x00r\x00o\x00n\x00a\x00g\x00e\x00.\x00', 'La Bourse du muscle vous remercie de votre fidélité.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「毎度おなじみの～筋肉交換でございま～す」
    (0x3B67A4, b'\x0c0\xcek\xa6^J0j0X0\x7f0n0^\xffK{\x89\x80\xa4N\xdbcg0T0V0D0~0^\xffY0\r0', 'Échange de muscles !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This is Muscles, heading out to the site now.
    (0x3B67D0, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00M\x00u\x00s\x00c\x00l\x00e\x00s\x00,\x00 \x00h\x00e\x00a\x00d\x00i\x00n\x00g\x00 \x00o\x00u\x00t\x00 \x00t\x00o\x00 \x00t\x00h\x00e\x00 \x00s\x00i\x00t\x00e\x00 \x00n\x00o\x00w\x00.\x00', 'Ici Muscles, je pars sur le terrain.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ジッ…こちら筋肉、ただちに現場に向かいます」
    (0x3B682C, b'\x0c0\xb80\xc30& S0a0\x890K{\x89\x80\x010_0`0a0k0\xfes4Xk0\x11TK0D0~0Y0\r0', 'Bzz… Muscle en route !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This is Quite Some Muscles, heading out to the site now.
    (0x3B6860, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00Q\x00u\x00i\x00t\x00e\x00 \x00S\x00o\x00m\x00e\x00 \x00M\x00u\x00s\x00c\x00l\x00e\x00s\x00,\x00 \x00h\x00e\x00a\x00d\x00i\x00n\x00g\x00 \x00o\x00u\x00t\x00 \x00t\x00o\x00 \x00t\x00h\x00e\x00 \x00s\x00i\x00t\x00e\x00 \x00n\x00o\x00w\x00.\x00', 'Ici Sacrés Muscles, je pars sur le terrain.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ジッ…こちらかなりの筋肉、ただちに現場に向かいます」
    (0x3B68D4, b'\x0c0\xb80\xc30& S0a0\x890K0j0\x8a0n0K{\x89\x80\x010_0`0a0k0\xfes4Xk0\x11TK0D0~0Y0\r0', 'Bzz… Gros Muscle en route !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This is Enormous Muscles, heading out to the site now.
    (0x3B6910, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00E\x00n\x00o\x00r\x00m\x00o\x00u\x00s\x00 \x00M\x00u\x00s\x00c\x00l\x00e\x00s\x00,\x00 \x00h\x00e\x00a\x00d\x00i\x00n\x00g\x00 \x00o\x00u\x00t\x00 \x00t\x00o\x00 \x00t\x00h\x00e\x00 \x00s\x00i\x00t\x00e\x00 \x00n\x00o\x00w\x00.\x00', 'Ici Muscles Énormes, je pars sur le terrain.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ジッ…こちら相当な筋肉、ただちに現場に向かいます」
    (0x3B6980, b'\x0c0\xb80\xc30& S0a0\x890\xf8vS_j0K{\x89\x80\x010_0`0a0k0\xfes4Xk0\x11TK0D0~0Y0\r0', 'Bzz… Super Muscle arrive !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Muscle is taking off, please mind the gap.
    (0x3B69B8, b'M\x00u\x00s\x00c\x00l\x00e\x00 \x00i\x00s\x00 \x00t\x00a\x00k\x00i\x00n\x00g\x00 \x00o\x00f\x00f\x00,\x00 \x00p\x00l\x00e\x00a\x00s\x00e\x00 \x00m\x00i\x00n\x00d\x00 \x00t\x00h\x00e\x00 \x00g\x00a\x00p\x00.\x00', 'Le Muscle part, éloignez-vous du bord.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「筋肉が通過しまーす、白線の内側までお下がりくださ～い」
    (0x3B6A10, b'\x0c0K{\x89\x80L0\x1a\x90N\x90W0~0\xfc0Y0\x010}v\xda}n0\x85QtP~0g0J0\x0bNL0\x8a0O0`0U0^\xffD0\r0', 'Reculez, muscles en transit !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Fuu, fuuu... Muscles, muscles.
    (0x3B6A4C, b'F\x00u\x00u\x00,\x00 \x00f\x00u\x00u\x00u\x00.\x00.\x00.\x00 \x00M\x00u\x00s\x00c\x00l\x00e\x00s\x00,\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00.\x00', 'Fiou… Les muscles, les muscles.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふっ、ふっ…筋肉、筋肉っ」
    (0x3B6A8C, b'\x0c0u0c0\x010u0c0& K{\x89\x80\x010K{\x89\x80c0\r0', 'Ouf… Mes muscles', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hu... hu... my muscles are screaming! They're screaming out!
    (0x3B6AB0, b"H\x00u\x00.\x00.\x00.\x00 \x00h\x00u\x00.\x00.\x00.\x00 \x00m\x00y\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00s\x00c\x00r\x00e\x00a\x00m\x00i\x00n\x00g\x00!\x00 \x00T\x00h\x00e\x00y\x00'\x00r\x00e\x00 \x00s\x00c\x00r\x00e\x00a\x00m\x00i\x00n\x00g\x00 \x00o\x00u\x00t\x00!\x00", 'Hé… Hé… Mes muscles hurlent ! Ils hurlent !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふっ…ふっ…筋肉がうなる！　うなりを上げる！」
    (0x3B6B2C, b'\x0c0u0c0& u0c0& K{\x89\x80L0F0j0\x8b0\x01\xff\x000F0j0\x8a0\x920\nNR0\x8b0\x01\xff\r0', 'Mes muscles rugissent !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Ohh, this is one huge scream!
    (0x3B6B60, b'O\x00h\x00h\x00,\x00 \x00t\x00h\x00i\x00s\x00 \x00i\x00s\x00 \x00o\x00n\x00e\x00 \x00h\x00u\x00g\x00e\x00 \x00s\x00c\x00r\x00e\x00a\x00m\x00!\x00', 'Oh, quel hurlement !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「おおっ、すげぇうなりだ！」
    (0x3B6B9C, b'\x0c0J0J0c0\x010Y0R0G0F0j0\x8a0`0\x01\xff\r0', 'Quel vacarme !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Hu, hu...
    (0x3B6BBC, b'H\x00u\x00,\x00 \x00h\x00u\x00.\x00.\x00.\x00', 'Hé, hé…', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ふっ、ふっ…」
    (0x3B6BD0, b'\x0c0u0c0\x010u0c0& \r0', 'Hé, hé…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Oh my god, this screaming is too much for me to take!
    (0x3B6BE8, b'O\x00h\x00 \x00m\x00y\x00 \x00g\x00o\x00d\x00,\x00 \x00t\x00h\x00i\x00s\x00 \x00s\x00c\x00r\x00e\x00a\x00m\x00i\x00n\x00g\x00 \x00i\x00s\x00 \x00t\x00o\x00o\x00 \x00m\x00u\x00c\x00h\x00 \x00f\x00o\x00r\x00 \x00m\x00e\x00 \x00t\x00o\x00 \x00t\x00a\x00k\x00e\x00!\x00', 'Mon Dieu, ces cris sont insupportables !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「やべぇっ、あまりのうなりにオレ自身がついていけねぇっ」
    (0x3B6C54, b'\x0c0\x840y0G0c0\x010B0~0\x8a0n0F0j0\x8a0k0\xaa0\xec0\xea\x81\xab\x8eL0d0D0f0D0Q0m0G0c0\r0', 'Ça rugit, je ne suis plus !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Uoooo, my muscles are running wild! They're rioting!
    (0x3B6C90, b"U\x00o\x00o\x00o\x00o\x00,\x00 \x00m\x00y\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00r\x00u\x00n\x00n\x00i\x00n\x00g\x00 \x00w\x00i\x00l\x00d\x00!\x00 \x00T\x00h\x00e\x00y\x00'\x00r\x00e\x00 \x00r\x00i\x00o\x00t\x00i\x00n\x00g\x00!\x00", 'Ouaaah, mes muscles se déchaînent! Ils se révoltent!', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「うおおっ、筋肉が暴走だ！　暴徒と化した！」
    (0x3B6CFC, b'\x0c0F0J0J0c0\x010K{\x89\x80L0\xb4fp\x8d`0\x01\xff\x000\xb4f\x92_h0\x16SW0_0\x01\xff\r0', 'Mes muscles se rebellent', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # This is... A muscle REVOLUUUTIOOOON!!
    (0x3B6D30, b'T\x00h\x00i\x00s\x00 \x00i\x00s\x00.\x00.\x00.\x00 \x00A\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00 \x00R\x00E\x00V\x00O\x00L\x00U\x00U\x00U\x00T\x00I\x00O\x00O\x00O\x00O\x00N\x00!\x00!\x00', "C'est… LA RÉVOLUTION MUSCULAAIRE !", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「こいつは…筋肉革命だあぁぁぁーーーーっ！！」
    (0x3B6D7C, b'\x0c0S0D0d0o0& K{\x89\x80i\x97}T`0B0A0A0A0\xfc0\xfc0\xfc0\xfc0c0\x01\xff\x01\xff\r0', 'Révolution musculaire !!!', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Sultry muscles are passing by. Please make way.
    (0x3B6DB0, b'S\x00u\x00l\x00t\x00r\x00y\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00.\x00 \x00P\x00l\x00e\x00a\x00s\x00e\x00 \x00m\x00a\x00k\x00e\x00 \x00w\x00a\x00y\x00.\x00', 'Des muscles sexy passent. Pardon.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「はいはーい、暑苦しい筋肉が通りまーす。道をあけてくださーい」
    (0x3B6E10, b'\x0c0o0D0o0\xfc0D0\x010\x91f\xe6\x82W0D0K{\x89\x80L0\x1a\x90\x8a0~0\xfc0Y0\x020S\x90\x920B0Q0f0O0`0U0\xfc0D0\r0', 'Place aux muscles en sueur !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Please make way, sultry muscles are passing by.
    (0x3B6E50, b'P\x00l\x00e\x00a\x00s\x00e\x00 \x00m\x00a\x00k\x00e\x00 \x00w\x00a\x00y\x00,\x00 \x00s\x00u\x00l\x00t\x00r\x00y\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00a\x00r\x00e\x00 \x00p\x00a\x00s\x00s\x00i\x00n\x00g\x00 \x00b\x00y\x00.\x00', 'Place, je vous prie. Des muscles sexy passent.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「どいてくださーい、暑苦しい筋肉が通りまーす」
    (0x3B6EB0, b'\x0c0i0D0f0O0`0U0\xfc0D0\x010\x91f\xe6\x82W0D0K{\x89\x80L0\x1a\x90\x8a0~0\xfc0Y0\r0', 'Place, muscle en sueur', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Thank you for your cooperation!
    (0x3B6EE0, b'T\x00h\x00a\x00n\x00k\x00 \x00y\x00o\x00u\x00 \x00f\x00o\x00r\x00 \x00y\x00o\x00u\x00r\x00 \x00c\x00o\x00o\x00p\x00e\x00r\x00a\x00t\x00i\x00o\x00n\x00!\x00', 'Merci de votre coopération !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ご協力ありがとうございまーす」
    (0x3B6F20, b'\x0c0T0TS\x9bRB0\x8a0L0h0F0T0V0D0~0\xfc0Y0\r0', 'Merci à vous tous !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Wait up, you muscles over there. You're too sultry, you need to stop.
    (0x3B6F48, b"W\x00a\x00i\x00t\x00 \x00u\x00p\x00,\x00 \x00y\x00o\x00u\x00 \x00m\x00u\x00s\x00c\x00l\x00e\x00s\x00 \x00o\x00v\x00e\x00r\x00 \x00t\x00h\x00e\x00r\x00e\x00.\x00 \x00Y\x00o\x00u\x00'\x00r\x00e\x00 \x00t\x00o\x00o\x00 \x00s\x00u\x00l\x00t\x00r\x00y\x00,\x00 \x00y\x00o\x00u\x00 \x00n\x00e\x00e\x00d\x00 \x00t\x00o\x00 \x00s\x00t\x00o\x00p\x00.\x00", 'Hé, les muscles, attendez. Vous êtes trop sexy, faut vous arrêter.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「その前の筋肉、とまりなさーい。暑苦しいのでとまりなさーい」
    (0x3B6FD4, b'\x0c0]0n0MRn0K{\x89\x80\x010h0~0\x8a0j0U0\xfc0D0\x020\x91f\xe6\x82W0D0n0g0h0~0\x8a0j0U0\xfc0D0\r0', 'Halte aux muscles en sueur !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # 「見えた！」
    (0x3B7014, b'\x0c0\x8b\x89H0_0\x01\xff\r0', 'Je vois', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Nothing is eternal...
    (0x3B7024, b'N\x00o\x00t\x00h\x00i\x00n\x00g\x00 \x00i\x00s\x00 \x00e\x00t\x00e\x00r\x00n\x00a\x00l\x00.\x00.\x00.\x00', "Rien n'est éternel…", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「繰り返される諸行は無常…」
    (0x3B7050, b'\x0c0p~\x8a0\xd4\x8fU0\x8c0\x8b0\xf8\x8aL\x88o0!q8^& \r0', 'Rien ne dure…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # You're still inexperienced.
    (0x3B7070, b"Y\x00o\x00u\x00'\x00r\x00e\x00 \x00s\x00t\x00i\x00l\x00l\x00 \x00i\x00n\x00e\x00x\x00p\x00e\x00r\x00i\x00e\x00n\x00c\x00e\x00d\x00.\x00", "Tu manques d'expérience.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「まだまだひよっこだな」
    (0x3B70A8, b'\x0c0~0`0~0`0r0\x880c0S0`0j0\r0', 'Un vrai poussin', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # The most important thing is team play.
    (0x3B70C8, b'T\x00h\x00e\x00 \x00m\x00o\x00s\x00t\x00 \x00i\x00m\x00p\x00o\x00r\x00t\x00a\x00n\x00t\x00 \x00t\x00h\x00i\x00n\x00g\x00 \x00i\x00s\x00 \x00t\x00e\x00a\x00m\x00 \x00p\x00l\x00a\x00y\x00.\x00', "L'essentiel, c'est le jeu d'équipe.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「大切なのはチームプレイだ」
    (0x3B7118, b"\x0c0'Y\x07Rj0n0o0\xc10\xfc0\xe00\xd70\xec0\xa40`0\r0", "Jeu d'équipe !", 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # We must deepen our bonds!
    (0x3B7138, b'W\x00e\x00 \x00m\x00u\x00s\x00t\x00 \x00d\x00e\x00e\x00p\x00e\x00n\x00 \x00o\x00u\x00r\x00 \x00b\x00o\x00n\x00d\x00s\x00!\x00', 'Renforçons nos liens !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「もっと強く、絆を深めるんだ！」
    (0x3B716C, b'\x0c0\x820c0h07_O0\x010F}\x920\xf1m\x810\x8b0\x930`0\x01\xff\r0', 'Soyez plus unis !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Great. Keep at it. We must deepen our bonds.
    (0x3B7190, b'G\x00r\x00e\x00a\x00t\x00.\x00 \x00K\x00e\x00e\x00p\x00 \x00a\x00t\x00 \x00i\x00t\x00.\x00 \x00W\x00e\x00 \x00m\x00u\x00s\x00t\x00 \x00d\x00e\x00e\x00p\x00e\x00n\x00 \x00o\x00u\x00r\x00 \x00b\x00o\x00n\x00d\x00s\x00.\x00', 'Très bien. Continuez. Resserrons nos liens.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「そーだ。いいぞー。もっと絆を深めていくんだ」
    (0x3B71EC, b'\x0c0]0\xfc0`0\x020D0D0^0\xfc0\x020\x820c0h0F}\x920\xf1m\x810f0D0O0\x930`0\r0', 'Oui ! Serrez les rangs !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Don't be afraid to ruin your clothes, there is value in that also.
    (0x3B7220, b"D\x00o\x00n\x00'\x00t\x00 \x00b\x00e\x00 \x00a\x00f\x00r\x00a\x00i\x00d\x00 \x00t\x00o\x00 \x00r\x00u\x00i\x00n\x00 \x00y\x00o\x00u\x00r\x00 \x00c\x00l\x00o\x00t\x00h\x00e\x00s\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00i\x00s\x00 \x00v\x00a\x00l\x00u\x00e\x00 \x00i\x00n\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00l\x00s\x00o\x00.\x00", "N'aie pas peur de salir tes vêtements, ça a du bon aussi.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「どろどろになってよ、それでも得難い何かがあるのさ」
    (0x3B72A8, b'\x0c0i0\x8d0i0\x8d0k0j0c0f0\x880\x010]0\x8c0g0\x820\x97_\xe3\x96D0UOK0L0B0\x8b0n0U0\r0', 'La boue forge des liens…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Don't be afraid to wear yourself out, there is value in that also.
    (0x3B72E0, b"D\x00o\x00n\x00'\x00t\x00 \x00b\x00e\x00 \x00a\x00f\x00r\x00a\x00i\x00d\x00 \x00t\x00o\x00 \x00w\x00e\x00a\x00r\x00 \x00y\x00o\x00u\x00r\x00s\x00e\x00l\x00f\x00 \x00o\x00u\x00t\x00,\x00 \x00t\x00h\x00e\x00r\x00e\x00 \x00i\x00s\x00 \x00v\x00a\x00l\x00u\x00e\x00 \x00i\x00n\x00 \x00t\x00h\x00a\x00t\x00 \x00a\x00l\x00s\x00o\x00.\x00", "N'aie pas peur de te fatiguer, ça a du bon aussi.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「ぼろぼろになってよ、それでも得難い何かがあるのさ」
    (0x3B7368, b'\x0c0|0\x8d0|0\x8d0k0j0c0f0\x880\x010]0\x8c0g0\x820\x97_\xe3\x96D0UOK0L0B0\x8b0n0U0\r0', 'Les bleus nous unissent…', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Alright, we have an awesome team.
    (0x3B73A0, b'A\x00l\x00r\x00i\x00g\x00h\x00t\x00,\x00 \x00w\x00e\x00 \x00h\x00a\x00v\x00e\x00 \x00a\x00n\x00 \x00a\x00w\x00e\x00s\x00o\x00m\x00e\x00 \x00t\x00e\x00a\x00m\x00.\x00', 'On a vraiment une belle équipe.', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「よーし、いいチームになってきたな」
    (0x3B73E4, b'\x0c0\x880\xfc0W0\x010D0D0\xc10\xfc0\xe00k0j0c0f0M0_0j0\r0', 'Une vraie équipe !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # We are the Little Busters!
    (0x3B740C, b'W\x00e\x00 \x00a\x00r\x00e\x00 \x00t\x00h\x00e\x00 \x00L\x00i\x00t\x00t\x00l\x00e\x00 \x00B\x00u\x00s\x00t\x00e\x00r\x00s\x00!\x00', 'Nous, les Little Busters !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「俺たちリトルバスターズ！」
    (0x3B7444, b'\x0c0\xfaO_0a0\xea0\xc80\xeb0\xd00\xb90\xbf0\xfc0\xba0\x01\xff\r0', 'Little Busters !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # They can do it, I just know they can do it.
    (0x3B7468, b'T\x00h\x00e\x00y\x00 \x00c\x00a\x00n\x00 \x00d\x00o\x00 \x00i\x00t\x00,\x00 \x00I\x00 \x00j\x00u\x00s\x00t\x00 \x00k\x00n\x00o\x00w\x00 \x00t\x00h\x00e\x00y\x00 \x00c\x00a\x00n\x00 \x00d\x00o\x00 \x00i\x00t\x00.\x00', "Ils en sont capables, j'en suis certain.", 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「いけるっ、こいつはいけるぞっ」
    (0x3B74C0, b'\x0c0D0Q0\x8b0c0\x010S0D0d0o0D0Q0\x8b0^0c0\r0', 'On va y arriver !', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Don't forget team play!
    (0x3B74E4, b"D\x00o\x00n\x00'\x00t\x00 \x00f\x00o\x00r\x00g\x00e\x00t\x00 \x00t\x00e\x00a\x00m\x00 \x00p\x00l\x00a\x00y\x00!\x00", 'Jouez en équipe !', 'utf-16-le', 'Baseball - dialogues', 'Steam 2932384'),
    # 「チームプレイを忘れるな！」
    (0x3B7514, b'\x0c0\xc10\xfc0\xe00\xd70\xec0\xa40\x920\xd8_\x8c0\x8b0j0\x01\xff\r0', 'En équipe, hein', 'utf-16-le', 'Baseball JP - terrain', 'Steam 2932384'),
    # Do you want to rewind?
    (0x3B7D18, b'Do you want to rewind?', 'Remonter le temps ?', 'utf-8', 'Saya - reprise', 'Steam 2932384'),
    # $A1REPLAY\nGAME END
    (0x3B8308, b'$A1REPLAY\nGAME END', '$A1REJOUER\nQUITTER', 'utf-8', 'Saya - reprise', 'Steam 2932384'),
]
