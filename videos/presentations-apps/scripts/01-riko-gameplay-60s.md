# Script 1 sur 17 : L'école de Riko, pub de 60 secondes

État : **validé par Mika** le 28 décembre 2026, voix générée. Voix : Simon, une seule prise, `eleven_v4`.

## Texte à envoyer à ElevenLabs

> Quatrième sur quatre. Riko est dernier... et pourtant, il va gagner. Regarde bien !
> La princesse Solène est prisonnière. Pour la délivrer, Riko le lapin doit traverser six mondes.
> Tu avances, et tu ramasses les pièces. Chaque pierre cache une leçon. Écoute l'histoire d'une petite graine... et c'est reparti !
> Un vilain ? Saute dessus ! Un géant ? Attrape la fleur de lumière... et lance. Touché !
> Et maintenant, la course ! Troisième. Deuxième. Un objet surprise... et hop : premier !
> Après, dessine ta piste, et construis ton île.
> Sans publicité, sans abonnement.
> L'école de Riko : un enfant, une classe, neuf euros quatre-vingt-dix, sur Google Play.
> Enfin une école... où on a le droit de faire la course !

## Découpage

| Temps | Rôle | Image réelle du jeu | Animation |
|---|---|---|---|
| 0 à 6 s | **Hook** : dernier, mais il va gagner | départ de la course, « 4e » à l'écran | « 4e / 4 » géant, secousse, Riko entre |
| 6 à 13 s | L'histoire : Solène, six mondes | Riko court vers la porte du temple | le nom du jeu apparaît |
| 13 à 22 s | Règle 1 : avancer, pièces, leçons | pierres-leçons, conte de la graine | flèche sur la pierre |
| 22 à 30 s | Règle 2 : sauter, lancer | vilains, géant, « Touché ! » | impact, étoiles |
| 30 à 40 s | Le retournement : 3e, 2e, 1er | la même course, jusqu'à « 1er » | le rang change en géant, confettis |
| 40 à 45 s | Encore plus : créer | atelier de piste, saut du tremplin | cartes qui glissent |
| 45 à 55 s | Prix et boutique | icône, 9,90 €, Google Play, Braindcode | carte de fin |
| 55 à 60 s | **Punchline** : le droit de faire la course | Riko avec son trophée | la phrase s'écrit en grand |

## Vérifié dans le dépôt

- Quatre pilotes en tout : le joueur et trois amis (`jeux-src/aventure-course.js`).
- Le passage de la 4e à la 1re place existe dans la vidéo réelle du jeu, sans montage.
- Princesse Solène, six mondes, un enfant et une classe compris : fiche `play/fr-FR/full-description.txt`.

## Ce qui vient des tendances TikTok

- Le suspense dès la première phrase, résolu seulement à la 38e seconde : il donne une raison de rester.
- L'écran du jeu dès la première image, sans logo d'introduction.
- Une seule idée par phrase, et des textes lisibles sans le son.
