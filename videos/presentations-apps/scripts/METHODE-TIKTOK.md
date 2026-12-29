# Méthode des 17 pubs de 60 secondes

Aucun skill « TikTok » n'existe dans les dépôts ni sur le compte Claude au 28 décembre 2026. Cette méthode réunit les skills Braindcode qui en parlent (`video-presentation`, `communication-jeux`, `assets-communication-muse` de la Game Factory) et une recherche web du 28 décembre 2026.

## Structure de chaque pub

1. **0 à 3 s, hook** : une situation en suspens, avec l'écran du jeu dès la première image. Pas de logo d'introduction.
2. **3 à 10 s, histoire** : qui, quel problème, quel but.
3. **10 à 35 s, règles** : deux ou trois gestes, un par plan, avec le vrai gameplay.
4. **35 à 45 s, retournement** : la réponse au hook.
5. **45 à 55 s, boutique** : icône, prix, Google Play, Braindcode.
6. **55 à 60 s, punchline** : une phrase drôle, propre au jeu, qui répond au hook.

## Règles

- Vertical 1080x1920, sous-titres incrustés, zones du haut et du bas laissées libres.
- Vrai gameplay seulement. Aucun faux jeu, chiffre, avis ou promesse d'apprentissage.
- Voix Simon, une seule prise par texte.

## Ce que disent les sources, et leurs limites

| Constat | Source |
|---|---|
| Le message principal dans les 3 premières secondes, le hook avant la 6e ; pas de logo d'ouverture | [mbadv](https://www.mbadv.agency/tiktok-ads/creative-best-practices), [Soku](https://soku.ai/blog/ai-creative-guide-tiktok-ads) |
| Les accroches à suspense marchent plus souvent que les accroches « comment faire » | [Virlo, semaine du 7 décembre 2026](https://virlo.ai/trending-on-tiktok-this-week/2026-12-07) |
| Pour le jeu vidéo : montrer la récompense dès les premières secondes | [Volume, décembre 2026](https://tryvolume.app/working) |

Ce sont des analyses de sociétés tierces, pas des chiffres officiels de TikTok. Les pubs d'installation courantes durent plutôt 15 à 25 secondes : à 60 secondes, le suspense doit tenir jusqu'au retournement.

## Lot 2 : trois formats avec une seule voix

Ajouté le 29 décembre 2026, pour les 17 nouveaux jeux.

**Fichiers rendus par jeu** : vidéo du fil (9:16, environ 45 s), Story (9:16, environ 15 s), YouTube (16:9), couverture TikTok, miniature YouTube, deux fichiers de sous-titres.

1. Écrire le jeu dans `moteur/lot2.py` : `APPS2` (clips, couleurs, police, mascottes) et `PUBS2` (scènes, étiquettes).
2. Faire **une seule** voix ElevenLabs par jeu, une prise, avec le texte entier. La Story et la version YouTube reprennent cette prise : 0 crédit de plus.
3. Relire la voix mot à mot avant de monter : `voix/<slug>-pub.json` donne le temps de chaque mot.
4. Préparer : `python3 moteur/prep.py <travail> pub:<slug> story:<slug>`.
5. Regarder les planches de chaque scène, en vertical et en horizontal, **avant** de rendre.
6. Rendre : `W=<travail> O=<sorties> PREP=0 bash moteur/rendre-lot2.sh <slug>`.
7. Ranger : `python3 moteur/paquet2.py journal|depot|json …`, puis `python3 moteur/prompt_muse.py …`.

**Erreurs rencontrées, à ne pas refaire**

| Erreur | Règle |
|---|---|
| Le prix dit par la voix change ensuite | Ne jamais dire le prix. L'écrire sur la carte de fin. |
| Le dépôt a un vrai plan 16:9, mais la version YouTube montre un plan vertical | Remplir aussi la source horizontale du clip (`h`). |
| Un clip finit dans le noir ou sur un autre écran | Mettre la durée **utile** du clip, pas sa durée totale, puis ralentir. |
| L'image contredit la phrase (« le phare s'est éteint » avec le phare allumé) | Regarder l'image au mot précis, pas seulement au début de la scène. |
| Un titre du jeu est coupé en haut du cadre | Recadrer sous la barre du jeu, ou prendre l'écran entier. |
| Les images 16:9 sont refaites à la main | Filmer le jeu une fois en vertical et une fois en horizontal, avec le même scénario. |
| Une police bien plus large déborde sur la miniature | Le moteur réduit seul le titre : vérifier quand même la miniature. |
| Tout préparer ou rendre à la fois ralentit tout | Au plus trois préparations et deux rendus en même temps sur quatre cœurs. |
