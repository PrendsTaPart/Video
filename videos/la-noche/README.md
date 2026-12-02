# Campagne « LĀ NOCHE » · Villa Beach · vendredi 04.12.2026, 22:00 – 02:00

Latino vibes – Reggaeton – Brazilian · 23 rue des Pyrénées, 91090 Lisses · Réservations 01 84 60 20 46
Rien n'est publié ni envoyé : tout est en brouillon.

## Assets
- `assets/affiche-reference-la-noche.jpg` : affiche de référence (style à reproduire)
- `visuels/` : visuels composés dans le style de l'affiche (photo en monochrome rouge, Montserrat blanche espacée, pastille horaire)
  - `la-noche-story.png` 1080×1920 · `la-noche-post.png` 1080×1350 · `la-noche-carre.png` 1080×1080
  - `la-noche-banniere.png` 1920×1080 · `la-noche-email-header.png` 1200×600
  - fonds : banque Noche Reggaeton générée par Lovable (projet de0164a2…), passée en rouge par `scripts/duotone.py`
- `assets/voix-la-noche.mp3` : voix off ElevenLabs (voix « Tony – Punchy Ad & Social », eleven_v4, 15,6 s)
- `assets/musique-la-noche.mp3` : musique ElevenLabs Music (reggaeton 95 BPM, 20 s)

## Vidéos (`reel/`)
- `la-noche-reel-1080x1920.mp4` : Reel / Story / TikTok, 18 s
- `la-noche-post-1080x1080.mp4` : post carré, 18 s
Plans calés sur la voix : VENDREDI 04.12.2026 → LA VILLA BEACH S'ENFLAMME → LĀ NOCHE → 22:00 – 02:00 → VILLA BEACH LISSES → visuel final.

## E-mails (`emails/`, brouillons FoodEatUp, établissement 46)
| # | Brouillon FoodEatUp | Objet | Envoi conseillé |
|---|---|---|---|
| 1 | [58 · Annonce](https://foodeatup.com/establishment/46/emails/documents/58/editer) | LĀ NOCHE · vendredi 4 décembre à la Villa Beach | mer. 2/12 18:30 ou jeu. 3/12 matin |
| 2 | [59 · Rappel J-1](https://foodeatup.com/establishment/46/emails/documents/59/editer) | Demain soir, c'est LĀ NOCHE | jeu. 3/12 17:30 |
| 3 | [60 · Jour J](https://foodeatup.com/establishment/46/emails/documents/60/editer) | Ce soir 22:00 · LĀ NOCHE à la Villa Beach | ven. 4/12 15:00 |

Bouton unique : appel direct (tel:+33184602046). Images hébergées dans la bibliothèque FoodEatUp (assets 163, 164, 165).
Avant toute programmation : `send_test_email` vers votre adresse, puis `schedule_email_campaign` (aperçu, puis confirmation).
Régénérer le HTML : `python3 emails/build_emails.py`.

## Lovable
`PROMPT-LOVABLE.md` : prompt pour une page /la-noche (12 images rouges sans texte + 5 visuels composés).
L'envoi direct par l'agent est bloqué par le hook du dépôt : à coller dans le chat Lovable (l'affiche de référence y est à joindre).

## Relance « Pass fidélité » v2 (brouillon FoodEatUp n°61)
- Source : campagne n°31 « Merci — Pass fidélité entrée libre » (envoyée le 26/11 à 7 226 contacts : 5,1 % d'ouvertures nettes, 1,2 % de clics, 0 € sur 7 jours).
- Constats : Gmail = 3 967 envois mais 2,7 % d'ouverture (onglet Promotions ou spam) ; ailleurs 25 à 52 % ; un seul lien vers villa-beach.fr, qui ne vend rien.
- v2 : [brouillon 61](https://foodeatup.com/establishment/46/emails/documents/61/editer), `emails/pass-fidelite-v2-la-noche-reveillon.html` (source : `build_pass_v2.py`)
  1. Pass rappelé (au prénom, entrée libre jeudi/vendredi/samedi en décembre, hors Réveillon)
  2. LĀ NOCHE ce vendredi 4/12, 22:00 – 02:00 (pass valable), table au 01 84 60 20 46
  3. Jeudi La Parenthèse et samedi La Favorite
  4. Réveillon 2027 : early bird −20 € avec le code BONNEANNEE20 sur les formules Dîner de fête (140 €) et Dîner Champagne (180 €) uniquement, 20 places seulement ; menu complet, 4 salles, animations et minuit, formules clubbing, packs bouteilles, offre anniversaire, infos du domaine, dress code, préventes et mentions légales, « réservez dès maintenant » (dîner dès 140 €, Dîner Champagne 180 €, clubbing 25 à 100 €) → bouton vers la billetterie Billetweb : https://www.billetweb.fr/le-plus-grand-r-veillon-du-nouvel-an-2027-la-villa-beach-4-salles-4-ambiances
- Tarifs et offre repris du brouillon n°44 « Réveillon 2027 — A — Lancement & early bird ».
