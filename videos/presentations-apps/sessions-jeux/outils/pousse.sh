#!/bin/bash
# range les images vérifiées de chaque jeu donné
for s in "$@"; do cd /home/user/$s && python3 - <<'P'
p='sources/lovable/LISEZMOI.md';t=open(p).read()
t=t.replace("Elles sont dans le projet Lovable, dossier `src/assets/jeu/`. Une fois récupérées, elles vont dans `sources/lovable/images/`.","Originaux récupérés le 28 décembre 2026, rangés dans `sources/lovable/images/`. Ils sont aussi dans le projet Lovable, dossier `src/assets/jeu/`.")
t=t.replace("- Seule la capture du site a été regardée. Les tailles et la transparence sont celles annoncées par Lovable : à vérifier image par image avant usage.","- Tailles et transparence mesurées sur les fichiers. Les 12 images ont été regardées ensemble sur une planche. Contrôle à pleine taille à faire avant usage.")
open(p,'w').write(t)
P
git add sources && git commit -qm "Images originales Lovable : icônes, mascotte, décors et présentation

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LBfFyHa4fMkucwjaxBCTpM" && git push -q origin claude/jeu-complet 2>&1 | grep -iE "error|reject"; git status -sb | head -1; git ls-files sources/lovable/images | wc -l; done
