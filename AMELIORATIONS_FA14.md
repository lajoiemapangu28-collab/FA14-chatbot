# INNOVA / FA14 — version améliorée

## Intégré dans cette version
- Trois animations GLB originales copiées dans `static/animations/` (gestuelle d’accord, marche, marche lente). Elles contiennent des pistes d’animation **sans maillage 3D**.
- Chargement optionnel du modèle 3D complet `static/models/gee-gees.glb` dans l’interface, avec éclairage et lecture de sa première animation intégrée. Sans modèle complet, la mascotte 2D existante reste affichée. Le chargement 3D nécessite Internet pour Three.js.
- Raffinement esthétique, navigation clavier/focus, adaptations portrait/paysage et préférence de mouvement réduit.
- Écran de veille grenat avec logo blanc mobile.
- Meilleure stabilité du focus lors de l’ouverture du clavier tactile et protection des saisies clavier contre certains événements globaux.
- Fonctionnalités existantes conservées : Gemini, voix navigateur, caméra de présence, thèmes, campus, QR de réponses vérifiées.

## Points à corriger avant d'affirmer que le cahier est satisfait
- **Modèle 3D manquant** : ajouter le véritable fichier maillé Gee-Gees `.glb` et vérifier les correspondances des os avant de retargeter les animations fournies. Les fichiers joints n'ont pas de meshes.
- **QR** : le prototype actuel ne transfère que les éléments vérifiés du catalogue, **pas la conversation complète**. Les jetons de transfert sont enregistrés temporairement en SQLite pour 15 minutes et supprimés lors de la consultation ou à la purge : ce n'est pas « zéro stockage ». Ne pas déployer sans revoir ce choix et les journaux serveur.
- **Multilingue** : la reconnaissance et la voix dépendent des langues supportées par le navigateur et des services disponibles. Plus de 100 langues, tous accents, suppression du bruit, synchronisation labiale ne sont pas validés.
- **Performance** : moins de 5 s est un objectif de mesure, non une garantie.
- **Caméra** : nécessite permission et navigateur compatible; la détection est fondée sur mouvement, pas sur identification.
- **Informations** : vérifier horaires, commerces, photos, liens et couverture du Canada avant la démonstration.
- **Sécurité** : tester modération, confidentialité fournisseur IA et accessibilité avec de vrais utilisateurs.

## Démarrage
Sur Windows, utiliser `Lancer-INNOVA.bat` et lire `README.md`. Pour tester localement : `pip install -r requirements.txt`, puis `python app.py`. Ouvrir l'adresse locale affichée. Pour le modèle 3D, déposer le fichier complet `static/models/gee-gees.glb`.
