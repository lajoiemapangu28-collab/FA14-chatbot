# INNOVA FA14 — mise à jour de l’interface et du QR

- Interface unique, adaptative portrait/paysage : mascotte et bulle d’accueil en haut, réponses/cartes sous cette zone, clavier en bas.
- Carte, boutons et logique de trajet d’origine préservés.
- Palette grenat/ivoire, contrastes clair/sombre rééquilibrés.
- Mascotte `gee-gees-gestes.glb` avec les 8 clips internes : Idle, Greet, Listen, Talk, Doze, Sleep, Dream, Mouth. Les trois fichiers `static/animations/{agree,slow_walk,walking}.glb` restent fournis, mais leurs animations `retarget_clip` ne peuvent pas être appliquées automatiquement au squelette du modèle sans retargeting Blender : ils ne sont pas annoncés comme intégrés.
- QR : page de conversation directement accessible par GET, pas de deuxième validation ; durée portée à 1 h ; lien direct ajouté sous le QR.

## Limite réseau importante

Le QR pointe vers le serveur du PC (ou vers `INNOVA_PUBLIC_ORIGIN` si un hébergement HTTPS public est configuré). Un iPhone ne peut scanner et ouvrir ce lien que s’il peut atteindre le serveur. Le Wi-Fi eduroam peut isoler les appareils ; le pare-feu Windows ou un changement de port peut également empêcher l’accès. Pour un QR accessible depuis n’importe quel téléphone, déployer un serveur HTTPS public persistant et définir `INNOVA_PUBLIC_ORIGIN`. Cette archive ne peut pas garantir une connexion réseau externe.

## Test rapide

1. Extraire entièrement le ZIP ; lancer `Lancer-INNOVA.bat`.
2. Poser une question et attendre la réponse, puis « Terminer ».
3. Scanner le QR depuis un téléphone sur le même réseau local qui autorise les communications entre appareils.
4. Vérifier que le lien sous le QR s’ouvre sur le PC. Si oui mais pas sur le téléphone, diagnostiquer le réseau, et non le dessin du QR.
