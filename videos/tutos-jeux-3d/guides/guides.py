import sys,re,html,os,base64,subprocess
from contenu import *
im,ht,out=map(os.path.abspath,sys.argv[1:4]); ici=os.path.dirname(os.path.abspath(__file__)); os.makedirs(ht,exist_ok=True); os.makedirs(out,exist_ok=True)
D=os.path.dirname(ici); e=html.escape
F=''.join(f"@font-face{{font-family:B;font-weight:{w};src:url(file://{D}/polices/{n})}}" for w,n in [(400,'Baloo2-600.ttf'),(700,'Baloo2-700.ttf'),(800,'Baloo2-800.ttf')])
YP=dict(bouge=0,ville=38,style=45,chef=45,equipe=40,monde=35,libre=22)
img={'bouge':('bouge-27','bouge-27'),'ville':('ville-38','ville-2'),'style':('style-38','style-38'),'chef':('chef-24','chef-24'),'equipe':('equipe-33','equipe-20'),'monde':('monde-44','monde-44'),'libre':('libre-36','libre-12')}
logo=f'file://{D}/moteur/logo-braindcode.png'
def hl(s,c): return re.sub(r'\*(.+?)\*',rf'<b style="color:{c}">\1</b>',e(s))
for k,g in G.items():
    c=g['col']; a,b=[f'file://{im}/{x}.jpg' for x in img[k]]
    css=F+f"""*{{box-sizing:border-box}}body{{margin:0;font:400 11.4pt/1.42 B;color:#1c2030}}.p{{padding:0 16mm}}
.c{{height:262mm;padding:0 16mm;page-break-after:always;display:flex;flex-direction:column;gap:7mm}}.c img.v{{width:100%;height:140mm;object-fit:cover;object-position:50% {YP[k]}%;border-radius:6mm}}
h1{{font:800 33pt/1.05 B;margin:0;text-wrap:balance}}.s{{font-size:15pt;color:#444a5e}}h2{{font:800 19pt/1.1 B;margin:0 0 1.5mm}}h3{{font:800 15pt/1.2 B;margin:0}}
.e{{margin:0 0 5mm;break-inside:avoid}}.e.l{{break-inside:auto}}.h{{display:flex;gap:4mm;align-items:center;break-after:avoid}}.n{{background:{c};color:#fff;font:800 14pt/10mm B;width:10mm;height:10mm;border-radius:50%;text-align:center;flex:none}}
pre{{font:400 9.3pt/1.42 'DejaVu Sans Mono',monospace;white-space:pre-wrap;background:#f3f4f8;border-radius:3mm;padding:4mm 5mm;margin:2.5mm 0;overflow-wrap:anywhere}}.o{{margin:0}}.o b{{color:{c}}}
table{{border-collapse:collapse;width:100%;margin:1mm 0 5mm}}td{{padding:2.6mm 3mm 2.6mm 0;border-bottom:1px solid #dfe1ea;vertical-align:top}}a{{color:#1b56c4}}.x{{break-inside:avoid;margin-top:5mm}}"""
    def pre(p):
        if p[0]=='@': p=open(f'{ici}/fiches/{p[1:]}.md').read().strip()
        return f'<pre>{e(p)}</pre>'
    H=f'<!doctype html><meta charset=utf8><title>{e(g["titre"])}</title><style>{css}</style><div class=c><img src="{logo}" style="width:52mm"><h1>{e(g["titre"])}</h1><div class=s>{e(g["sous"])}</div><img class=v src="{a}"><div>{e(g["intro"])}</div><div><b style="color:{c}">Ton premier pas.</b> Fais seulement l’étape 1 aujourd’hui. Garde une image avant et une image après : tu verras tes progrès.</div></div><div class=p>'
    if 'outils' in g: H+='<h2>Les huit outils</h2><table>'+''.join(f'<tr><td><b>{e(n)}</b><td>{e(u)}<td><a href="{l}">{l[8:]}</a><td>{e(q)}' for n,u,l,q in g['outils'])+'</table><h2>Ta première semaine</h2>'
    else: H+=f'<div class=e><h2>Pour commencer</h2><p style="margin:0">Il te faut un dossier de projet et Claude, idéalement Claude Code. Colle d’abord ce texte, puis les étapes une par une.</p>{pre(BASE)}</div>'
    for i,(t,s,p,ok) in enumerate(g['et'],1): H+=f'<div class=e><div class=h><div class=n>{i}</div><h3>{e(t)}</h3></div><div>{e(s)}</div>{pre(p)}<p class=o><b>À vérifier.</b> {e(ok)}</p></div>'
    H+='<div class=x><h2>Si ça coince</h2><table>'+''.join(f'<tr><td style="width:38%"><b>{e(x)}</b><td>{e(y)}' for x,y in g['err'])+'</table></div>'
    if 'liens' in g:
        H+='<div class=x><h2>Liens utiles</h2>'
        for n,l in g['liens']: H+=''.join(f'<p style="margin:0 0 1mm"><a href="{RAW+f}">{f}</a>' for f in ['regles-du-jeu.md','decor-3d.md','chasse-aux-bugs.md']) if l=='FICHES' else f'<p style="margin:0 0 2mm">{e(n)}<br><a href="{l}">{l[8:]}</a>'
        H+='</div>'
    H+='</div>'
    open(f'{ht}/{k}.html','w').write(H)
    open(f'{ht}/{k}-mini.html','w').write(f"""<!doctype html><meta charset=utf8><style>{F}*{{box-sizing:border-box}}body{{margin:0;width:1280px;height:720px;overflow:hidden;position:relative;background:#fbf8f1;font-family:B;color:#1c2030}}
.v{{position:absolute;top:0;height:720px;object-fit:cover;object-position:50% 38%}}</style><img class=v src="{b}" style="left:664px;width:616px;object-position:50% {YP[k]}%">
<img src="{logo}" style="position:absolute;left:52px;top:46px;width:270px"><div style="position:absolute;left:52px;top:138px;width:580px;font-weight:800;font-size:76px;line-height:.98;text-wrap:balance">{hl(g['hook'],c)}</div>
<div style="position:absolute;left:270px;bottom:64px;width:372px;font-weight:700;font-size:31px;line-height:1.12">{e(g['punch'])}</div>
<img src="file://{im}/../michael.png" style="position:absolute;left:52px;bottom:42px;width:190px;height:190px;border-radius:50%;border:8px solid #1a9fdc">""")
subprocess.run(['node',ici+'/guides.cjs',ht,out],check=True)
