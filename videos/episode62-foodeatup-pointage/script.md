# Épisode 62 : FoodEatUp Pointage

Format : 9:16, 35 s. Voix : Adam, ElevenLabs `eleven_v4`, une prise (555 crédits).
Montage : moteur `videos/_moteur` (scènes en HTML, rendu Playwright, musique produit à 0,16 avec baisse sous la voix).

## Narration

Le matin : qui est arrivé ? Qui est en pause ? Personne ne sait vraiment.
Alors j'ai créé FoodEatUp Pointage.
Sur son téléphone, l'employé pointe en un geste, seulement au restaurant.
L'heure vient du serveur, pas du téléphone.
À l'entrée, une tablette devient la borne de l'équipe.
Je demande à mon assistant IA : crée un code pour la borne. Et c'est prêt.
Chacun touche son prénom, tape son code, c'est noté.
Dans la poche : tâches, mise en place, planning, congés.
Et moi, je vois qui est là, qui est en retard.
Écris POINTAGE en commentaire.

## Storyboard

| Temps | Image | Texte à l'écran |
|---|---|---|
| 0-4,6 s | Mascotte pointage sur fond nuit | QUI EST ARRIVÉ ? / QUI EST EN PAUSE ? / PERSONNE NE SAIT |
| 4,6-7,2 s | Icône de l'appli sur fond bleu | FoodEatUp Pointage |
| 7,2-13,8 s | Téléphone : aujourd'hui, arrivée validée, hors zone | EN UN GESTE / SEULEMENT SUR PLACE / HEURE DU SERVEUR |
| 13,8-20,8 s | Tablette : l'équipe ; conversation avec l'assistant IA ; code à 6 caractères | LA BORNE DE L'ÉQUIPE / PRÊT |
| 20,8-23,9 s | Tablette : code personnel, en service | PRÉNOM · CODE · C'EST NOTÉ |
| 23,9-27,6 s | Quatre téléphones : tâches, mise en place, planning, congés | DANS LA POCHE |
| 27,6-30,3 s | Téléphone du responsable : maintenant | QUI EST LÀ / EN RETARD |
| 30,3-35 s | Logo, appel à commenter | POINTAGE · ÉPISODE 62/365 |

## Points de vérité (tout est vérifié dans le code)

- Pointer seulement au restaurant : zone de pointage (`pointage_geofence_mode`) et option « connexion sur place ».
- L'heure vient du serveur : `PointageService::punch` date le pointage ; hors ligne, `il_y_a_ms` est soustrait par le serveur.
- Borne : code créé par l'outil MCP `create_pointage_kiosk_code` (6 caractères, 7 jours, usage unique).
- Tâches, mise en place, planning, congés : écrans de l'espace employé (API `/api/pointage/v1`).
- Le responsable voit présents, en pause, en retard : écran `responsable/maintenant`.
- Écrans montrés : vraies captures de l'application, données de démonstration (« Le Bistrot du Marché »).
