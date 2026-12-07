# FA14 — correctifs ciblés

- Récapitulatif : toute la conversation (questions ET réponses), même sans réponse « vérifiée ». Export TXT et QR.
- QR : conversation conservée en mémoire vive du serveur jusqu’à 15 minutes ou au premier scan, puis supprimée. Pas d’écriture de ce transfert dans SQLite. Les fournisseurs externes peuvent conserver les requêtes selon leurs politiques.
- Important : pour scanner sur tablette, utiliser l’adresse IP locale du PC dans le navigateur de la tablette, sur le même Wi-Fi. Une URL 127.0.0.1 dans le QR ne fonctionne pas depuis la tablette. Configurer INNOVA_PUBLIC_ORIGIN=http://IP_DU_PC:PORT avant lancement.
- Mascotte : même GLB fourni, cadrage réduit, mouvement subtil programmé du personnage entier; les fichiers de gestes squelettiques ne sont pas retargetés.
- Mode automatique : évite le retour à l’accueil pour absence de présence pendant saisie ou attente de réponse. Nécessite encore un test physique avec caméra.
- Réponses : timeout Gemini réduit à 4,5 s pour éviter certaines attentes longues, mais cela peut produire des réponses de secours si le service est lent; **moins de 5 s n’est pas garanti**, en particulier pour voix et recherche.
- Tests automatiques : compilation Python et vérification syntaxe JS; validation réelle sur Windows/tablette encore nécessaire.
