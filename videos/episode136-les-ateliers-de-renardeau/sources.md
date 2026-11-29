# Épisode 136 (Mes projets) — Les Ateliers de Renardeau

Projet du journal : `les-ateliers-de-renardeau` (catégorie réalisations, brouillon).
Voix : Noé - Content Creator, ElevenLabs eleven_v4, 2 prises (prise 1 retenue : « Renardeau » mieux prononcé). Musique : musique-produit (série), ducking, −14 LUFS.
Montage : moteur `videos/_moteur` (render(t)) + timeline GSAP en pause positionnée image par image (gerbes d'étoiles, lueur sur l'appel à l'action).

## Faits vérifiés (site en ligne et code, 29/11/2026)
- Emma, enseignante, Montargis ; « Apprendre avec Emma, mémoriser avec Renardeau » ; « le cours continue à la maison » : accueil du site.
- CP → Terminale : univers Primaire / Collège / Lycée du site.
- Réservation en 2 minutes sans compte, validée par Emma : `/reservation`, `presentation.ts` (« Réserver un cours — En 2 minutes, même sans compte », statut disponible) et `admin_decide_request`.
- Fiche à la maison, revoir la leçon, mini-jeux avec étoiles, espace parents : `/comment-ca-marche` et `/demo`. **Les écrans de démo sont un exemple fictif** (mention à l'écran).
- Collège et lycée : préinscription (« Être rappelé(e) ») sur `/college` et `/lycee`.
- Renardeau à voix haute « bientôt, d'abord en CE1 » : `/suivi-renardeau` (« En avant-première pour les CE1 — Prochainement »).
- Démo gratuite sans compte : `/demo`.

## Écrans
Captures réelles du site en ligne au format téléphone (bannière cookies refusée, badge de l'éditeur masqué), dans `img/`. Mascotte : fichiers officiels `public/renardeau/` uniquement, jamais redessinés. Aucune personne à l'image.
