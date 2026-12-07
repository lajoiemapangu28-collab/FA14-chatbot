# Mascotte FA14 articulée

Le fichier `static/models/gee-gees-gestes.glb` reprend les formes, les couleurs et les détails de la mascotte fournie. Les gants et le maillot ont été séparés puis refermés aux points de contact. Le squelette de 23 articulations commande le corps, la tête, la mâchoire, les yeux, les oreilles, la queue, les bras et les jambes. Chaque paupière peut se fermer indépendamment.

Sept clips animent le corps. `Idle`, `Greet`, `Listen` et `Talk` suivent la conversation. `Doze`, `Sleep` et `Dream` se succèdent en veille. Pendant le salut et la réponse, `Mouth` anime la mâchoire en parallèle du mouvement des bras.

Pour régénérer la mascotte à partir du modèle d’origine, installe les dépendances de génération puis lance la commande suivante.

```bash
python -m pip install numpy Pillow mapbox-earcut
python tools/rig_gee_gees.py static/models/gee-gees.glb static/models/gee-gees-gestes.glb
```
