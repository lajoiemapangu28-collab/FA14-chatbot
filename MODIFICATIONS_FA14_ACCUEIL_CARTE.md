# FA14 — accueil en trois écrans et carte intégrée

1. Écran de veille : logo animé, sélection FR/EN au centre.
2. Écran suivant : accueil traduit, emplacement, mode automatique et démarrage.
3. Conversation existante préservée.
4. Carte du campus : conserve le rendu 3D schématique et les itinéraires internes; les deux liens Google Earth/Street View ont été retirés du composant campus. Une carte 3D Google native intégrée nécessiterait des API et licences distinctes.

**Limite :** l'interface complète en 100 langues n'est pas implémentée. Les contenus généraux restent bilingues FR/EN et le choix de langue parlée utilise le moteur existant. Ne pas présenter cette version comme une traduction universelle.

**Tests à faire :** démarrage FR et EN, caméra auto, changement de langue, retour en veille, QR/récapitulatif, carte et itinéraire, portrait/paysage.
