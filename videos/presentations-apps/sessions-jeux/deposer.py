"""Range fiche, capture et (si présente) archive d'images dans le dépôt de chaque jeu."""
import subprocess,sys,os
from PIL import Image
T="/root/.claude/projects/-home-user-Video/6d0cd65d-da94-58e2-8a39-969e6d156841/tool-results/mcp-Lovable-blob-"
exec(open("generer.py").read().split("for s,j in")[0].replace("os.chdir(os.path.dirname(os.path.abspath(__file__)))",""))
C={"course-des-quais":"1798492263992-rueyxg","cerveau-en-fete":"1798492243271-s7ple8","etincelle-quotidienne":"1798492243262-8e0sza","croix-des-nombres":"1798492243241-gw9pq0","fleches-des-etoiles":"1798492243223-fhuoxg","tri-des-saisons":"1798492283638-btrzk1"}
I={"course-des-quais":"mascotte-course saut joie surprise|decor-1-marche-aux-poissons decor-2-conteneurs decor-3-phare decor-4-port-de-nuit","cerveau-en-fete":"mascotte-bonjour jongle joie reflechit|decor-1-entree-de-la-fete decor-2-stand-memoire decor-3-stand-logique decor-4-grande-roue-la-nuit","etincelle-quotidienne":"mascotte-lanterne reflechit joie surprise|decor-1-maison-au-crepuscule decor-2-bibliotheque decor-3-atelier decor-4-observatoire","croix-des-nombres":"mascotte-sculpte reflechit joie surprise|decor-1-clairiere decor-2-atelier-de-bois decor-3-cabane-perchee decor-4-foret-enneigee","fleches-des-etoiles":"mascotte-flotte montre joie surprise|decor-1-planete-jardin decor-2-anneaux-de-glace decor-3-nebuleuse-corail decor-4-observatoire-lunaire","tri-des-saisons":"mascotte-assis saute joie dort|decor-1-printemps decor-2-ete decor-3-automne decor-4-hiver"}
for s,j in J.items():
    r="/home/user/"+s;d=r+"/sources/lovable";os.makedirs(d,exist_ok=True)
    g=lambda *a:subprocess.run(["git","-C",r,*a],check=True)
    g("checkout","-q","-B","claude/jeu-complet")
    Image.open(T+C[s]+".png").convert("RGB").save(d+"/capture-site.jpg",quality=93)
    m,k=I[s].split("|");m=m.split();m=[m[0]]+["mascotte-"+x for x in m[1:]]
    open(d+"/LISEZMOI.md","w").write(f"""# {j['nom']} : images et site préparés

Préparé le 28 décembre 2026 avec Lovable, à la demande de Mika. Rien n'est publié.

- Workspace gratuit : {j['ws']} (`{j['wsid']}`)
- Projet : `{j['pid']}`, éditeur https://lovable.dev/projects/{j['pid']}
- Pages en aperçu privé : `/` et `/confidentialite`
- `capture-site.jpg` : haut de la page, avec la mascotte et le style

## Les 12 images

Elles sont dans le projet Lovable, dossier `src/assets/jeu/`. Une fois récupérées, elles vont dans `sources/lovable/images/`.

- Icônes (1024 x 1024, trois idées) : `icone-1.png`, `icone-2.png`, `icone-3.png`
- Mascotte (fond transparent) : {', '.join('`'+x+'.png`' for x in m)}
- Décors (1080 x 1920) : {', '.join('`'+x+'.png`' for x in k.split())}
- Présentation (1920 x 1080) : `presentation.png`

## À savoir

- Illustrations générées par IA dans Lovable, sans image de référence. À noter dans `docs/DROITS.csv`. Ce ne sont pas des captures du jeu.
- Seule la capture du site a été regardée. Les tailles et la transparence sont celles annoncées par Lovable : à vérifier image par image avant usage.
- La page de confidentialité décrit un jeu prévu : à comparer au code réel.
- L'icône reste à choisir par Mika.
""")
    g("add","sources/lovable")
    g("commit","-qm","Images et site Lovable : fiche et capture de départ\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01LBfFyHa4fMkucwjaxBCTpM")
    g("push","-q","-u","origin","claude/jeu-complet");print("ok",s)
