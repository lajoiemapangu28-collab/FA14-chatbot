# Correctifs FA14 — QR, accueil, liens externes

## QR code
- Le QR n’utilise plus automatiquement 127.0.0.1 lorsque le serveur est ouvert sur le PC. Il utilise l’adresse IP locale du PC.
- **Obligatoire** : lancer `Lancer-INNOVA-Tablette.bat` et connecter le téléphone au même Wi-Fi que le PC.
- Autoriser le pare-feu Windows sur **réseau privé seulement**.
- Si le PC possède plusieurs cartes réseau, définir `INNOVA_LAN_IP` à l’adresse IPv4 Wi-Fi (ex. `set INNOVA_LAN_IP=192.168.2.17` dans le lanceur).
- Le QR expire après 15 minutes et n’est utilisable qu’une seule fois. Scanner à nouveau après le premier accès affichera une expiration normale.
- Le lien de transfert est visible sous le QR pour faciliter le diagnostic.
- Pour un accès à distance / autre Wi-Fi, il faut une URL HTTPS accessible et définir `INNOVA_PUBLIC_ORIGIN`; ne pas exposer le serveur de développement directement à Internet.

## Accueil
- Le deuxième écran présente une photographie du pavillon Tabaret provenant du site de l’Université d’Ottawa. **La photo nécessite une connexion Internet**.
- L’écran de sélection FR/EN et l’écran de conversation sont conservés.

## Google Earth et Street View
- Les liens sont conservés. Google Earth est un site externe dont le temps de chargement ne peut être garanti par le prototype.
- Street View dépend de la couverture de Google et peut ne pas proposer d’image pour chaque pavillon.

## Vérifications
- Tester avec un téléphone connecté au même Wi-Fi et une conversation de deux questions.
- Tester Google Earth et Street View sur deux bâtiments.
- Ne pas exposer les QR contenant une conversation personnelle en public.
