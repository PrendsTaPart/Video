"""Remplit le prompt Muse : python3 prompt_muse.py <modele> [prs.json]"""
import sys,json,journal
prs=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
L=["| Jour | Jeu | Dépôt GitHub | Prix | Fiche Google Play | État au 28/12/2026 |","|---|---|---|---|---|---|"]
for i,s in enumerate(journal.ORDRE):
    A=journal.APPS[s]; d="app-flutter-renardo" if s=="riko" else s
    n=A["nom"]+(" **(18+)**" if s in("vegefruite","pronoclip") else "")
    L.append(f"| {i+1} | {n} | https://github.com/braindcode1/{d}"+(f" ([PR]({prs[s]}))" if s in prs else "")+f" | {A['prix']} | https://play.google.com/store/apps/details?id={A['paquet']} | {'en ligne' if journal.public(A['paquet']) else 'pas encore publique'} |")
open("../PROMPT-MUSE.md","w").write(open(sys.argv[1]).read().replace("{TABLE}","\n".join(L)))
