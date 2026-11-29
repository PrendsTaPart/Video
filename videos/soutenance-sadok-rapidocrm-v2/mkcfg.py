"""Construit cfg.json / cfg.js (mots horodatés, lignes de sous-titres, débuts de paragraphe).
  python3 mkcfg.py                      → minutage ESTIMÉ (aucune voix)
  python3 mkcfg.py voix/words.json      → minutage RÉEL : liste [{"text","start","end"}] (transcription de voix/voix.mp3)
La voix commence à DEBUT secondes (après le titre)."""
import json, re, sys, unicodedata
DEBUT = 3.6
paras = [p.strip() for p in open('script.txt', encoding='utf-8') if p.strip()]
mots = [(m, i) for i, p in enumerate(paras) for m in p.split()]
norm = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode())
if len(sys.argv) > 1:
    tr = [w for w in json.load(open(sys.argv[1])) if norm(w.get('text', w.get('word', '')))]
    # alignement simple : on avance dans la transcription pour chaque mot du script
    t, j, ends = [], 0, []
    for m, _ in mots:
        k = j
        while k < len(tr) and norm(tr[k].get('text', tr[k].get('word'))) != norm(m) and k < j + 4: k += 1
        if k < len(tr) and norm(tr[k].get('text', tr[k].get('word'))) == norm(m): j = k
        w = tr[min(j, len(tr) - 1)]
        t.append(DEBUT + float(w['start'])); ends.append(DEBUT + float(w.get('end', w['start'] + .3))); j += 1
    fin = max(ends)
else:
    t, x, prev = [], DEBUT + .2, None
    for m, i in mots:
        if prev is not None and i != prev: x += .55
        t.append(round(x, 2)); x += .075 * len(m) + .12 + (.32 if m[-1] in '.:,;!?' else 0); prev = i
    fin = x
words = [[m, round(tt, 2), 0] for (m, _), tt in zip(mots, t)]
# lignes de sous-titres : coupe aux ponctuations fortes ou tous les ~10 mots
lines, cur = [], []
for k, (m, i) in enumerate(mots):
    cur.append(k)
    nxt_para = k + 1 < len(mots) and mots[k + 1][1] != i
    if m[-1] in '.!?' or (m[-1] in ',:;' and len(cur) >= 6) or len(cur) >= 11 or nxt_para or k == len(mots) - 1:
        li = len(lines)
        for q in cur: words[q][2] = li
        lines.append({'t0': words[cur[0]][1], 't1': (words[cur[-1]][1] + .45 + .06 * len(mots[cur[-1]][0])) if k + 1 >= len(mots) else words[k + 1][1] - .05,
                      'txt': ' '.join(mots[q][0] for q in cur), 'p': i})
        cur = []
P = [next(w[1] for w, (m, i) in zip(words, mots) if i == p) for p in range(len(paras))]
dur = round(fin + 6.5, 2)
c = {'dur': dur, 'P': P, 'words': words, 'lines': lines, 'estime': len(sys.argv) == 1}
json.dump(c, open('cfg.json', 'w'), ensure_ascii=False)
open('cfg.js', 'w').write('window.CFG=' + json.dumps(c, ensure_ascii=False) + ';')
print('durée', dur, 'paragraphes', P)
