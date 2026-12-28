#!/usr/bin/env python3
"""paquet.py <sorties> <slug>... : range vidéos, miniatures, sous-titres, textes et manifeste dans communication/ de chaque dépôt.
Ne publie rien. Les fichiers existants du dépôt ne sont pas remplacés (sauf une version précédente de ce même dossier)."""
import sys, os, time, json, shutil, subprocess, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from apps import APPS
from pubs import PUBS
# slug : (ce qu'on fait, le fait vérifié, question TikTok/Instagram, 4 mots-dièse)
T = {
"riko": ("Une école du CP à la sixième : un prof rigolo raconte la leçon, puis on joue, en kart, dans six mondes.", "Un enfant et une classe compris ; les autres classes s'ajoutent par un achat unique. Sans publicité ni abonnement.", "Et si l'école commençait par un lapin à lunettes ? 🐰", "LecoleDeRiko JeuEducatif Famille CP"),
"vegefruite": ("Touche une histoire : tes fruits la jouent en 3D. Change le décor, les personnages et les paroles, puis partage ta vidéo.", "Réservé aux plus de 18 ans.", "Et si tes fruits faisaient leur cinéma ? 🎬", "Vegefruite CreationVideo Humour Animation3D"),
"vegefruite-monde": ("Explore un grand potager en 3D : saute, cours, deviens géant et saute sur le Baron Doryphore.", "Six héros à débloquer, sans publicité, même sans internet.", "Une fraise, une mission : sauver les graines ! 🍓", "VegefruiteMonde JeuMobile JeuDePlateforme JeuAndroid"),
"suspens-legumes": ("Des histoires d'une minute, et c'est toi qui votes pour la suite. Crée aussi ton épisode en trois gestes.", "Sans publicité et sans compte.", "Un secret, un héritage, une trahison… chez les légumes ! 🍆", "SuspensEtLegumes MiniSerie Humour JeuAndroid"),
"clavier-magique": ("Suis la touche dorée : si tu hésites, la musique t'attend.", "40 petites leçons, 52 morceaux et un studio. Un seul achat, sans abonnement.", "Ta première chanson au piano ? 🎹", "ClavierMagique Piano ApprendreLePiano Musique"),
"album-mondial": ("Ouvre des pochettes, collectionne les cartes de 48 pays et joue aux drapeaux.", "Sans publicité et sans compte.", "Qui se cache dans la pochette ? ⚽", "AlbumMondial Collection Drapeaux JeuAndroid"),
"pronoclip": ("Choisis un match, puis ton prono : l'action s'anime en 3D et ta vidéo est prête à partager.", "Réservé aux plus de 18 ans. Aucun pari, aucun argent : juste pour le plaisir. Aide : Joueurs Info Service, 09 74 75 13 13.", "Ton prono de foot, en vidéo ! 🎥", "Pronoclip Football CreationVideo Supporters"),
"nuit-chauve-souris": ("Mange les cerises, évite les fantômes… une cerise, et c'est eux qui ont peur !", "40 missions, sans publicité, même sans internet.", "Chut… la ville noire s'est endormie 🦇", "NuitDeLaChauveSouris JeuMobile Labyrinthe JeuAndroid"),
"cube-jardin": ("Pose tes semis, remplis un rang et compose un bouquet. Plus de place ? Fais tomber la pluie.", "200 niveaux, sans chrono, même sans internet.", "Un rang plein… et tout fleurit ! 🌸", "CubeJardin Puzzle JeuMobile JeuAndroid"),
"atelier-des-merveilles": ("Aligne trois jouets en bois, gagne des étoiles et répare les 12 pièces de l'atelier.", "300 niveaux, sans publicité et sans compte.", "Cet atelier dort depuis 100 ans. Tu le réveilles ? 🦉", "AtelierDesMerveilles Match3 JeuMobile JeuAndroid"),
"cafe-des-marees": ("Glisse deux objets pareils : ils fusionnent. Sers les habitants du port et rénove le café, la terrasse et le phare.", "60 chapitres, sans publicité, même hors ligne.", "Elle hérite d'un café… et d'un chat ☕", "CafeDesMarees JeuDeFusion JeuMobile JeuCosy"),
"course-des-toits": ("Change de voie, saute, roule, file en tyrolienne et traverse quatre quartiers.", "Six livreurs à débloquer, sans compte et hors ligne.", "Cours, Milo ! La pigeonne veut tes croissants ! 🥐", "CourseDesToits Runner JeuMobile JeuAndroid"),
"course-des-quatre-jardins": ("Quatre familles de fruits font la course : un tunnel, un arrosoir, la pluie… attention aux surprises !", "Jusqu'à quatre joueurs sur un seul écran, sans publicité et hors ligne.", "Lance le dé ! Qui rentrera en premier ? 🎲", "CourseDesQuatreJardins JeuDeSociete Famille JeuAndroid"),
"pelotes-et-tricots": ("Range les pelotes par couleur : quatre pareilles, et le panier se ferme. Attention, le chat arrive !", "60 tricots à collectionner, sans chrono, sans publicité, sans internet.", "Touche une pelote… elle rejoint sa couleur ! 🧶", "PelotesEtTricots JeuDeTri JeuMobile Tricot"),
"sortie-des-lucioles": ("Touche une luciole : si son chemin est libre, elle s'envole.", "400 niveaux, un défi chaque jour et un mode zen, même hors ligne.", "Laquelle part en premier ? ✨", "SortieDesLucioles Puzzle JeuMobile JeuAndroid"),
"colonie-soleil": ("Récolte des graines, fais naître tes fourmis et creuse de nouvelles chambres.", "40 mosaïques à révéler, 30 insectes à rencontrer, sans publicité.", "Touche la fleur… et la colonie se réveille ! 🌻", "ColonieSoleil JeuMobile Fourmis JeuAndroid"),
"phare-des-brumes": ("Pose tes lanternes pour chasser la brume et guide les bateaux jusqu'au port.", "8 îles, 120 cartes, sans publicité et hors ligne.", "La brume arrive… elle veut éteindre le phare ! 🌫️", "PhareDesBrumes TowerDefense JeuMobile JeuAndroid"),
}
MUS = {"clavier-magique":"piano instrumental créé avec ElevenLabs, abonnement payant","album-mondial":"boucle originale calculée par `videos/presentations-apps/moteur/prep.py`, dépôt Video","pronoclip":"boucle originale calculée par `videos/presentations-apps/moteur/prep.py`, dépôt Video"}
def lien(p, r): return f"https://play.google.com/store/apps/details?id={p}&referrer=utm_source%3D{r}%26utm_medium%3Dsocial%26utm_campaign%3Dlancement"
def public(p):
    try: return urllib.request.urlopen(f"https://play.google.com/store/apps/details?id={p}&hl=fr", timeout=30).status == 200
    except urllib.error.HTTPError as e:
        if e.code == 404: return False
        raise
def sonde(f):
    j = json.loads(subprocess.run(["ffprobe","-v","error","-show_entries","stream=width,height:format=duration,size","-of","json",f],capture_output=True,text=True,check=True).stdout)
    v = next(s for s in j["streams"] if "width" in s); return f"{v['width']}x{v['height']}", float(j["format"].get("duration",0) or 0)
def faire(O, s):
    A = APPS[s]; phrase, fait, accroche, tags = T[s]; R = "/home/user/"+A.get("depot",s); C = R+"/communication"; nom, prix, paq = A["nom"], A["prix"], A["paquet"]; pub = public(paq)
    for d in ("videos","images"): os.makedirs(f"{C}/{d}", exist_ok=True)
    F = [("presentation-verticale-1080x1920.mp4","videos"),("presentation-youtube-1920x1080.mp4","videos"),("couverture-verticale-1080x1920.jpg","images"),("miniature-youtube-1280x720.jpg","images"),("sous-titres-fr.srt","videos"),("gameplay-vertical-1080x1920.mp4","videos"),("couverture-gameplay-1080x1920.jpg","images"),("sous-titres-gameplay-fr.srt","videos")]
    F = [x for x in F if os.path.exists(f"{O}/{s}/{x[0]}") and not (x[0].endswith("mp4") and time.time()-os.path.getmtime(f"{O}/{s}/{x[0]}")<20)]; jeu = any("gameplay" in f and f.endswith("mp4") for f,_ in F)
    if not jeu: F = [x for x in F if "gameplay" not in x[0]]
    for f, d in F: shutil.copyfile(f"{O}/{s}/{f}", f"{C}/{d}/{f}")
    tg = tags.split(); h = lambda n: " ".join("#"+t for t in tg[:n]); L = {r: lien(paq, r) for r in ("instagram","facebook","tiktok","youtube")}
    ad = "Réservé aux plus de 18 ans. " if s in ("vegefruite","pronoclip") else ""; ph, pf = PUBS[s]["scenes"][0][0], PUBS[s]["scenes"][-1][0]
    titre = f"{nom} · {A['hook']}"; assert len(titre) <= 100
    dispo = f"{prix}, disponible sur Google Play."
    doc = f"""# Textes de la vidéo de présentation : {nom}

**Rien n'est publié.** Chaque texte attend le oui écrit de Mika.{'' if pub else chr(10)+chr(10)+'⚠️ La fiche Google Play n’était pas publique au dernier contrôle. La vidéo et ces textes disent « Disponible sur Google Play » : ne les publier qu’une fois la fiche en ligne.'}

La voix est une voix de synthèse (ElevenLabs, « Simon ») : activer l'étiquette « contenu généré par IA » si le réseau la demande.

## Titre
{titre}

## Description
{phrase}
{fait}
{dispo}

## INSTAGRAM
{accroche}
{nom} : {phrase[0].lower()+phrase[1:] if not phrase.startswith('Une école') else 'une école'+phrase[9:]}
{fait}
{dispo} Lien dans la bio.
{h(4)}

## FACEBOOK
{accroche}
{phrase}
{fait}
{dispo}
{L['facebook']}
{h(2)}

## TIKTOK
{accroche} {nom}, {prix} sur Google Play.{(' '+ad.strip()) if ad else ''}
{h(4)}

## YOUTUBE
Titre : {titre}
Description :
{phrase}
{fait}
Prix : {prix}. Disponible sur Google Play : {L['youtube']}
{h(3)}
Fichier : `videos/presentation-youtube-1920x1080.mp4` · Miniature : `images/miniature-youtube-1280x720.jpg` · Sous-titres : `videos/sous-titres-fr.srt`
Version Short : `videos/presentation-verticale-1080x1920.mp4`

# Pub de gameplay (verticale, une minute au plus)
{"" if jeu else chr(10)+"⏳ Fichier en cours de rendu : il sera ajouté sur cette branche. Ne rien publier de cette partie avant."+chr(10)}
Fichier : `videos/gameplay-vertical-1080x1920.mp4` · Couverture : `images/couverture-gameplay-1080x1920.jpg` · Sous-titres : `videos/sous-titres-gameplay-fr.srt`

## TIKTOK (pub)
{ph}
{pf}
{nom}, {prix} sur Google Play.{(' '+ad.strip()) if ad else ''}
{h(4)}

## INSTAGRAM (pub, Reel)
{ph}
{phrase}
{pf}
{fait}
{dispo} Lien dans la bio.
{h(4)}

## FACEBOOK (pub)
{ph}
{phrase}
{fait}
{pf}
{dispo}
{L['facebook']}
{h(2)}

## YOUTUBE (pub, Short)
Titre : {nom} : comment on joue
Description :
{ph}
{phrase}
{fait}
Prix : {prix}. Disponible sur Google Play : {L['youtube']}
{h(3)}
"""
    open(f"{C}/PRESENTATION-TEXTES.md","w").write(doc)
    mus = MUS.get(s, f"`{A['musique']}`, musique du jeu"); lig = []
    U = {"presentation-verticale-1080x1920.mp4":("vidéo","Instagram, Facebook, TikTok","IG FB TT"),"presentation-youtube-1920x1080.mp4":("vidéo","YouTube","YT"),"couverture-verticale-1080x1920.jpg":("image","Instagram, Facebook, TikTok","IG FB TT"),"miniature-youtube-1280x720.jpg":("image","YouTube","YT"),"sous-titres-fr.srt":("texte","YouTube","YT"),"gameplay-vertical-1080x1920.mp4":("vidéo","TikTok, Instagram, Facebook, YouTube","TT IG FB YT"),"couverture-gameplay-1080x1920.jpg":("image","TikTok, Instagram, Facebook","TT IG FB"),"sous-titres-gameplay-fr.srt":("texte","YouTube","YT")}
    for f, d in F:
        p = f"{C}/{d}/{f}"; ty, res, li = U[f]; dim, du = ("—",0) if f.endswith("srt") else sonde(p); n = os.path.getsize(p)
        src = "asset original" if f.endswith("srt") else ("vrai gameplay" if s != "riko" or f.endswith("mp4") else "capture réelle")
        lig.append(f"| `{d}/{f}` | {ty} | {dim} | {f'{du:.1f} s'.replace('.',',') if f.endswith('mp4') else '—'} | {f'{n/1e6:.1f} Mo'.replace('.',',') if n>1e6 else f'{max(1,round(n/1e3))} Ko'} | {src} | vérifiés : voir « Droits » | {res} | `PRESENTATION-TEXTES.md` | {'après le oui de Mika' if pub else 'après mise en ligne de la fiche'} | {li} | {'à valider' if pub else 'bloqué'} |")
    etat = "publique, contrôlée le 28 décembre 2026" if pub else "**non publique** au contrôle du 28 décembre 2026 (erreur 404)"
    man = f"""# Manifeste de la vidéo de présentation : {nom}

| Point | Valeur |
|---|---|
| Package | `{paq}` |
| Prix dans la vidéo | {prix} (donné par Mika) |
| Fiche Google Play | {etat} |
| Pub de gameplay | {"présente" if jeu else "en cours de rendu, à venir sur cette branche"} |
| Publication | aucune ; oui écrit de Mika nécessaire |

## Fichiers

| Chemin | Type | Dimensions | Durée | Taille | Source | Droits | Réseaux | Texte | Date proposée | Lien | État |
|---|---|---|---|---|---|---|---|---|---|---|---|
{chr(10).join(lig)}
{'' if pub else chr(10)+'Blocage : la vidéo dit « Disponible sur Google Play ». Mika le lève en mettant la fiche en ligne, puis en donnant son oui.'+chr(10)}
## Liens Google Play suivis

| Réseau | Lien |
|---|---|
| Instagram | `{L['instagram']}` |
| Facebook | `{L['facebook']}` |
| TikTok | `{L['tiktok']}` |
| YouTube | `{L['youtube']}` |

## Droits

| Élément | Origine | Droits | Usage commercial |
|---|---|---|---|
| Écrans et gameplay | vraies captures et vidéos de l'application{' (dépôts `App-flutter-renardo` et `l-cole-de-riko`)' if s=='riko' else ', déjà dans ce dépôt'} | Braindcode | oui |
| Icône, personnages, décors | fichiers officiels de l'application, non redessinés | inventaire des droits du dépôt | selon cet inventaire |
| Voix | ElevenLabs, voix « Simon », modèle `eleven_v4`, une prise par vidéo | licence de l'abonnement payant ElevenLabs | oui |
| Musique | {mus} | inventaire des droits du dépôt | oui |
| Bruitages | calculés par le moteur, sans son externe | Braindcode | oui |
| Logo Braindcode | `logo-braindcode.png` officiel, non modifié, sur plaque blanche | Braindcode | oui |
| Police | celle de l'application | licence indiquée dans le dépôt | oui |
{chr(10)+'À relire par Mika : les écrans réels montrent des noms de clubs et des affiches de matchs (Lens, PSG…). Aucun logo officiel ni visage de joueur.'+chr(10) if s=='pronoclip' else ''}
Montage : `videos/presentations-apps/` du dépôt `PrendsTaPart/Video`.
"""
    open(f"{C}/PRESENTATION-MANIFEST.md","w").write(man)
    rel = next((p for p in (R+"/RELAIS-MUSE.md", C+"/RELAIS-MUSE.md", R+"/RELAIS.md") if os.path.exists(p)), None) or (f"{R}/RELAIS-MUSE.md" if s in ("colonie-soleil","phare-des-brumes") else None)
    if rel:
        t = open(rel).read() if os.path.exists(rel) else f"# Relais Muse : {nom}\n"; k = "\n## Vidéos de présentation (28 décembre 2026)\n"; t = t.split(k)[0].rstrip()+"\n"
        t += k+f"""
- Fait : présentation verticale et horizontale de 30 s, {'pub de gameplay verticale d’une minute au plus, ' if jeu else ''} miniature, couvertures, sous-titres, textes et manifeste (`communication/PRESENTATION-MANIFEST.md`).
- Reste : {'' if jeu else 'pub de gameplay (rendu en cours), '}relecture et oui écrit de Mika.
- Blocage : {'aucun, la fiche Google Play est publique.' if pub else 'fiche Google Play non publique. Ne pas publier la vidéo avant sa mise en ligne.'}
"""
        open(rel,"w").write(t)
    print(s, "publique" if pub else "404", os.path.relpath(rel,R) if rel else "pas de relais")
if __name__ == "__main__":
    for s in sys.argv[2:]: faire(sys.argv[1], s)
