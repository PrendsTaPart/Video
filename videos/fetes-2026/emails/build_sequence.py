"""Séquence e-mails « Les fêtes à la Villa Beach » : Noël (mer. 23/12) + Réveillon du Nouvel An (jeu. 31/12).
Contenus repris de FoodEatUp (événements 16 et 17, brouillons 34 et 61) et du texte officiel du Réveillon. Rien d'inventé."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
M = "https://foodeatup.com/assets/media/46/"
IMG = {
    "logo": "https://foodeatup.com/emails/logo/46?signature=3f50ce7b21f5cebb918d8a5d7f1823f0ec032e2620f73e07d2f0a9ff77f8bbb9",
    "noel": M + "101?signature=464ddc56fccb7f9c4d9b0a439b53051e07f438e643bfb920d16ca9e8e5ba2588",
    "menu_noel": M + "171?signature=4d07c16f08c8db243731a38c65206e44a6f8f09b528e2d24123f7d5d73e63b63",
    "nye": M + "170?signature=59020311a6654530908f8580856ccc70bd6fe44789b052bcc81451b2f8bd7bac",
}
NOEL_URL = "https://foodeatup.com/shop/villa-beach/evenements/reveillon-de-noel-le-23-decembre-domaine-villa-beach"
NYE_URL = "https://www.billetweb.fr/le-plus-grand-r-veillon-du-nouvel-an-2027-la-villa-beach-4-salles-4-ambiances"
SANS = "Arial,Helvetica,sans-serif"; SERIF = "Georgia,'Times New Roman',serif"
GOLD, GOLD2, CREAM, MUTED = "#CAA968", "#F3D78A", "#F2EDDF", "#BDB5A2"
BG, CARD = "#0B0906", "#141210"
GREEN, WINE, BLACK = "#0F2418", "#3A0D14", "#0B0906"

def kicker(t, c=GOLD): return f'<div style="font-family:{SANS};font-size:12px;letter-spacing:4px;color:{c};text-transform:uppercase;text-align:center">{t}</div>'
def title(t, c=CREAM, s=30): return f'<div style="font-family:{SERIF};font-size:{s}px;line-height:{int(s*1.27)}px;color:{c};text-align:center">{t}</div>'
def p(t, c=CREAM, s=16, a="center"): return f'<p style="margin:0 0 14px;font-family:{SANS};font-size:{s}px;line-height:{int(s*1.6)}px;color:{c};text-align:{a}">{t}</p>'
def row(inner, bg=CARD, pad="12px 40px"): return f'<tr><td style="background:{bg};padding:{pad}">{inner}</td></tr>'
def img(src, alt, bg=CARD, url=None, pad="0", w=600):
    tag = f'<img src="{src}" width="{w}" alt="{alt}" style="display:block;width:100%;max-width:{w}px;height:auto;border:0;margin:0 auto">'
    if url: tag = f'<a href="{url}" target="_blank">{tag}</a>'
    return f'<tr><td align="center" style="background:{bg};padding:{pad}">{tag}</td></tr>'
def cta(label, url, bg=CARD, color="#0B0906", btn=GOLD):
    return f'<tr><td align="center" style="background:{bg};padding:14px 32px 22px"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td align="center" style="background:{btn};border-radius:40px"><a href="{url}" target="_blank" style="display:inline-block;padding:16px 34px;font-family:{SANS};font-size:15px;font-weight:bold;letter-spacing:2px;color:{color};text-decoration:none;text-transform:uppercase">{label}</a></td></tr></table><div style="font-family:{SANS};font-size:13px;color:{MUTED};padding-top:10px">ou par téléphone au <a href="tel:+33184602046" style="color:{GOLD};font-weight:bold;text-decoration:none">01 84 60 20 46</a></div></td></tr>'
def gold_line(bg=CARD): return f'<tr><td style="background:{bg};padding:0"><div style="height:2px;background:{GOLD};font-size:0;line-height:0">&nbsp;</div></td></tr>'
def two_cards(a, b, bg, ca=GREEN, cb=WINE):
    def card(c, col): return f'<td width="48%" valign="top" align="center" style="width:48%;background:{col};border:1px solid {GOLD};padding:18px 12px"><div style="font-family:{SERIF};font-size:19px;color:{CREAM}">{c[0]}</div><div style="font-family:{SANS};font-size:11px;letter-spacing:2px;font-weight:bold;color:{GOLD};padding-top:4px">{c[1]}</div><div style="font-family:{SERIF};font-size:40px;line-height:48px;color:{GOLD2};padding-top:6px">{c[2]}</div><div style="font-family:{SANS};font-size:12px;color:{MUTED}">par personne · TTC</div><div style="font-family:{SANS};font-size:13px;line-height:20px;color:{CREAM};padding-top:8px">{c[3]}</div></td>'
    return f'<tr><td style="background:{bg};padding:8px 32px 12px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>{card(a, ca)}<td width="4%" style="font-size:0">&nbsp;</td>{card(b, cb)}</tr></table></td></tr>'
def boxed(inner, bg, box="#1C170D", border=GOLD): return f'<tr><td style="background:{bg};padding:8px 32px 12px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{box};border:1px solid {border};border-radius:10px"><tr><td style="padding:16px 20px;font-family:{SANS};font-size:14px;line-height:22px;color:{CREAM}">{inner}</td></tr></table></td></tr>'

# ---------- Blocs Noël ----------
NOEL_PRIX = (("Dîner de fête", "SANS CHAMPAGNE", "79&nbsp;€", "Menu complet de Noël, 1 bouteille de vin pour 2, cotillons, accès aux 2 salles jusqu'à 05h"),
             ("Dîner de fête", "AVEC CHAMPAGNE", "99&nbsp;€", "Tout le menu de Noël + 1 bouteille de champagne supplémentaire pour 2 personnes"))
def noel_infos(bg):
    return boxed(f'<div style="font-size:11px;letter-spacing:3px;color:{GOLD};padding-bottom:6px">INFOS PRATIQUES · NOËL</div><strong>Quand :</strong> mercredi 23 décembre 2026, dîner de fête dès 19h, soirée jusqu\'à 05h<br><strong>Où :</strong> Domaine Villa Beach, 23 rue des Pyrénées, 91090 Lisses<br><strong>Ambiance :</strong> jeux toute la soirée, blind test géant et lots à gagner, DJs invités, 2 dancefloors, 2 univers musicaux<br><strong>Tarifs :</strong> 79 € · avec champagne 99 € · menu enfant 29 € (TTC)', bg, box="#1A1410")
def noel_enfant(bg):
    return boxed(f'<div style="font-family:{SERIF};font-size:19px;color:{CREAM};padding-bottom:4px">La magie de Noël <em style="color:{GOLD}">aussi pour les petits</em></div>Menu enfant à <strong style="color:{GOLD}">29 €</strong> : mini-sapins feuilletés au jambon et au fromage, bavette de bœuf avec pommes de terre rôties ou purée maison, bûche de Noël caramel-vanille ou boule de glace, jus de fruits ou soda.', bg, box="#24120F", border="#5A4A2E")
def noel_menu_txt(bg):
    items = ["Foie gras maison, chutney de figues &amp; brioche toastée", "Noix de Saint-Jacques snackées, émulsion de corail", "Filet de bœuf Wellington, sauce Périgueux à la truffe", "Farandole de bûches gourmandes de Noël"]
    li = "".join(f'<div style="font-family:{SERIF};font-size:16px;line-height:24px;color:{CREAM};padding:4px 0">✦ {i}</div>' for i in items)
    return f'<tr><td style="background:{bg};padding:6px 40px 10px;text-align:center">{li}<div style="font-family:{SANS};font-size:12px;color:{MUTED};padding-top:6px;font-style:italic">Une sélection du menu · entrées et plats au choix</div></td></tr>'

# ---------- Blocs Nouvel An ----------
NYE_PRIX = (("Dîner de fête", "VIN INCLUS", "140&nbsp;€", "Apéritif, menu de fête, 1 bouteille de vin pour 2, cotillons, 4 salles jusqu'à 05h"),
            ("Dîner Champagne", "CHAMPAGNE INCLUS", "180&nbsp;€", "L'intégralité du menu de fête + 1 bouteille de champagne supplémentaire pour 2"))
def nye_early(bg):
    return f'<tr><td style="background:{bg};padding:8px 32px 8px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid #E2B65A;border-radius:14px;background:#000"><tr><td align="center" style="padding:18px 16px"><div style="font-family:{SANS};font-size:12px;letter-spacing:3px;color:#E2B65A;text-transform:uppercase">Offre early bird · 20 places seulement</div><div style="font-family:{SERIF};font-size:42px;line-height:48px;color:{GOLD2}">−20&nbsp;€</div><div style="font-family:{SANS};font-size:14px;line-height:21px;color:#EDE6D6;padding-bottom:12px">sur la Formule Dîner de fête et la Formule Dîner Champagne avec le code</div><table role="presentation" cellpadding="0" cellspacing="0" align="center"><tr><td style="border:2px dashed #E2B65A;border-radius:8px;padding:10px 22px;font-family:\'Courier New\',Courier,monospace;font-size:22px;font-weight:bold;letter-spacing:4px;color:#fff">BONNEANNEE20</td></tr></table><div style="font-family:{SANS};font-size:12px;line-height:19px;color:#B5AA92;padding-top:10px">À saisir au paiement sur la billetterie · hors clubbing et packs bouteilles · dans la limite des 20 premières places</div></td></tr></table></td></tr>'
def nye_menu(bg):
    def sec(t, items):
        return f'<div style="text-align:center;padding:7px 0"><div style="font-family:{SANS};font-size:11px;letter-spacing:2px;color:#9B452A;text-transform:uppercase;padding-bottom:3px">{t}</div>' + '<div style="font-family:Georgia,serif;font-size:13px;color:#9B452A">ou</div>'.join(f'<div style="font-family:{SERIF};font-size:15px;line-height:22px;color:#1E2326">{i}</div>' for i in items) + '</div>'
    body = (sec("🥂 Apéritif de bienvenue", ["Duo d'amuse-bouches festifs, coupe de bulles"]) +
            sec("Entrées au choix", ["Foie gras maison, chutney de figues et brioche toastée", "Noix de Saint-Jacques snackées, fondue de poireaux et émulsion de corail"]) +
            sec("Plats au choix", ["Filet de bœuf Wellington en croûte dorée, écrasé de pommes de terre, sauce Périgueux au foie gras et à la truffe", "Gambas royales &amp; risotto crémeux au safran, sauce armoricaine à la bisque de homard"]) +
            sec("Dessert", ["Farandole de bûches gourmandes du Nouvel An"]) + sec("Boissons", ["1 bouteille de vin rouge ou blanc pour 2 personnes"]))
    return f'<tr><td style="background:{bg};padding:10px 32px 12px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F6EFE2;border-radius:10px"><tr><td style="padding:22px 24px"><div style="font-family:{SANS};font-size:12px;letter-spacing:3px;color:#9B452A;text-transform:uppercase;text-align:center">Le menu du 31 · ouverture à 19h</div>{body}<div style="font-family:{SANS};font-size:13px;color:#1E2326;text-align:center;padding-top:6px">🎊 Cotillons et accès aux 4 salles jusqu\'à 05h inclus</div></td></tr></table></td></tr>'
def nye_salles(bg):
    def c(n, t, s): return f'<td width="50%" valign="top" style="padding:5px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#17130B;border-radius:10px"><tr><td style="padding:11px 12px;font-family:{SANS};font-size:13px;line-height:19px;color:#EDE6D6;text-align:center"><strong style="color:{GOLD2}">{n}</strong><br><em style="color:#E2B65A">{t}</em><br>{s}</td></tr></table></td>'
    return f'<tr><td style="background:{bg};padding:4px 32px 8px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>{c("🔥 Généraliste","Let\'s party !","Hits, pop, RnB, house, dance")}{c("🪩 80/90/2000","Back to the dancefloor !","Disco, funk, eurodance")}</tr><tr>{c("🌴 Caribbean Vibes","Sous le soleil des Caraïbes !","Kompa, zouk, dancehall, shatta")}{c("💃 Reggaeton / Latino","Noche caliente !","Reggaeton, salsa, bachata")}</tr></table></td></tr>'
def nye_clubbing(bg):
    return boxed('<div style="font-size:11px;letter-spacing:3px;color:#E2B65A;padding-bottom:6px">CLUBBING &amp; PACKS BOUTEILLES</div><strong style="color:#F3D78A">Clubbing par pers. :</strong> 25 € entrée · 35 € + 1 conso · 50 € + 3 consos · 100 € + 8 consos<br><strong style="color:#F3D78A">Packs par table :</strong> Classique 220 € · Premium 300 € · Magnum Premium 550 € · Ultra VIP 1 200 €<br><span style="color:#B5AA92;font-size:12px">🎁 Né(e) en décembre ? 1 bouteille offerte pour 5 entrées (pièce d\'identité requise).</span>', bg, box="#17130B", border="#3A2F16")
NYE_LEGAL = "Événement réservé aux personnes majeures (18+), pièce d'identité exigible. Tenue chic et élégante exigée. La direction se réserve le droit de refuser l'accès pour tout motif légitime. Réservations et offres dans la limite des places disponibles. Tarifs en euros TTC. Allergènes disponibles auprès de l'établissement. Conditions d'annulation consultables sur la billetterie."

# ---------- Mise en page ----------
def page(preheader, blocks):
    body = "\n".join(blocks)
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="x-apple-disable-message-reformatting"><meta name="color-scheme" content="dark"><title>Les fêtes à la Villa Beach</title></head>
<body style="margin:0;padding:0;background:{BG}">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:{BG}">{preheader}&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{BG}"><tr><td align="center" style="padding:20px 8px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:{CARD};border:1px solid #3A3222">
<tr><td align="center" style="background:{CARD};padding:24px 24px 6px"><img src="{IMG['logo']}" height="44" alt="Villa Beach" style="display:block;height:44px;width:auto;border:0;margin:0 auto"><div style="font-family:{SANS};font-size:11px;letter-spacing:4px;color:{GOLD};text-transform:uppercase;padding-top:10px">Domaine Villa Beach · Lisses</div></td></tr>
{body}
<tr><td style="background:{CARD};padding:20px 40px 6px">{p("À très vite à la Villa ✨<br><strong>Toute l'équipe de la Villa Beach</strong>")}</td></tr>
<tr><td style="background:{CARD};padding:0 40px 20px"><div style="font-family:{SANS};font-size:11px;line-height:16px;color:#8A8070;text-align:center">{NYE_LEGAL} L'abus d'alcool est dangereux pour la santé, à consommer avec modération. Si vous conduisez, ne buvez pas.</div></td></tr>
</table>
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;margin:0 auto"><tr><td style="padding:24px;font-family:{SANS};font-size:12px;line-height:18px;text-align:center;color:{MUTED}"><strong>Villa beach</strong><br>23 rue des Pyrénées, 91090 Lisses<br><a href="tel:+33184602046" style="color:{MUTED};text-decoration:none">01 84 60 20 46</a> · Ouvert 6 jours sur 7<br>Villa beach · SIRET 89858886800015<br><a href="https://foodeatup.com/shop/villa-beach" style="color:{MUTED}">Site web</a> · <a href="{{{{liens.desinscription}}}}" style="color:{MUTED}">Se désinscrire</a></td></tr></table>
</td></tr></table>
</body></html>
'''
HELLO = "Bonjour {{client.prenom}},"

def noel_section(bg=WINE, full=True, cta_label="Je réserve pour Noël", hero=True):
    b = [gold_line()] + ([img(IMG["noel"], "Et si Noël commençait le 23 décembre ? Mercredi 23 décembre 2026, Domaine Villa Beach", bg=bg, url=NOEL_URL, pad="24px 60px 6px", w=480)] if hero else []) + [
         row(kicker("Mercredi 23 décembre · dès 19h") + title("Le Réveillon de Noël", s=28), bg, "14px 40px 4px"),
         row(p("Vous ne pouvez pas réunir vos proches le 24 ? Invitez-les <strong style='color:#CAA968'>le 23</strong> : dîner de fête préparé par notre Chef, puis soirée jusqu'à 05h avec jeux, blind test et DJs."), bg, "8px 40px 4px"),
         two_cards(*NOEL_PRIX, bg=bg)]
    if full: b += [noel_menu_txt(bg), noel_enfant(bg)]
    b += [cta(cta_label, NOEL_URL, bg=bg)]
    return b
def noel_banner(bg=WINE):
    return [gold_line(), row(kicker("Et aussi · Noël le mercredi 23 décembre") + title("Dîner de fête dès 79 €", s=24) , bg, "22px 40px 6px"),
            row(p("Menu de Noël du Chef, 1 bouteille de vin pour 2, soirée jusqu'à 05h · avec champagne 99 € · menu enfant 29 €.", s=15), bg, "4px 40px 0"),
            cta("Réserver Noël", NOEL_URL, bg=bg)]
def nye_section(bg=BLACK, full=True, early=True, cta_label="Je réserve mon dîner"):
    b = [gold_line(), img(IMG["nye"], "Le plus grand Réveillon du Nouvel An 2027 à la Villa Beach · 31.12.2026 · 4 salles, 4 ambiances", bg="#000", url=NYE_URL),
         row(kicker("Jeudi 31 décembre 2026 · 19h – 05h", "#E2B65A") + title("Le plus grand Réveillon du Nouvel An 2027", c=GOLD2, s=28), bg, "22px 40px 4px"),
         row(p("4 salles, 4 ambiances, une nuit inoubliable dans un ancien corps de ferme entièrement rénové : dîner de fête, compte à rebours géant à minuit et clubbing jusqu'à l'aube. 🥂", c="#EDE6D6"), bg, "8px 40px 4px")]
    if early: b.append(nye_early(bg))
    b.append(two_cards(*NYE_PRIX, bg=bg, ca="#17130B", cb="#2A2112"))
    if full: b += [nye_menu(bg), row(kicker("🎧 4 salles, 4 univers musicaux", "#E2B65A"), bg, "14px 40px 2px"), nye_salles(bg), nye_clubbing(bg)]
    b += [row(p("👗 Dress code chic &amp; élégant · grand parking sécurisé · 3 bars géants", c="#B5AA92", s=13), bg, "6px 40px 0"), cta(cta_label, NYE_URL, bg=bg, color="#070B1F", btn="#E2B65A")]
    return b
def nye_banner(bg=BLACK, early=False):
    b = [gold_line(), img(IMG["nye"], "Le plus grand Réveillon du Nouvel An 2027 · 31.12.2026", bg="#000", url=NYE_URL),
         row(kicker("Et pour le 31 décembre", "#E2B65A") + title("Le plus grand Réveillon 2027", c=GOLD2, s=24), bg, "18px 40px 4px"),
         row(p("Dîner de fête 140 € · Dîner Champagne 180 € · clubbing dès 25 € · 4 salles, 4 ambiances jusqu'à 05h.", c="#EDE6D6", s=15), bg, "6px 40px 0")]
    if early: b.append(nye_early(bg))
    b.append(cta("Réserver le Nouvel An", NYE_URL, bg=bg, color="#070B1F", btn="#E2B65A"))
    return b
def intro(kick, ttl, paras, bg=CARD):
    return [row(kicker(kick) + title(ttl), bg, "16px 40px 6px"), row(p(HELLO, a="left") + "".join(p(x, a="left") for x in paras), bg, "10px 40px 4px")]

EMAILS = [
 dict(slug="01-les-fetes", envoi="Sam. 5 déc. 10h00", nom="Fêtes 2026 · 1 · Noël + Nouvel An (lancement)",
      objet="{{client.prenom}}, vos fêtes à la Villa Beach : Noël le 23 et Nouvel An le 31",
      pre="Dîner de Noël dès 79 € · Réveillon 2027 : −20 € avec BONNEANNEE20, 20 places seulement",
      blocks=intro("Les fêtes de fin d'année", "Deux soirées pour finir 2026 en beauté",
                   ["Cette année, la Villa Beach vous reçoit <strong>deux fois</strong> : pour un Noël en famille le <strong>mercredi 23 décembre</strong>, et pour le plus grand Réveillon du Nouvel An le <strong>jeudi 31 décembre</strong>.",
                    "Les réservations sont ouvertes pour les deux soirées. Voici tout ce qu'il faut savoir."]) + noel_section(full=False) + nye_section(full=False)),
 dict(slug="02-menu-noel", envoi="Mer. 9 déc. 18h30", nom="Fêtes 2026 · 2 · Le menu de Noël",
      objet="🎄 Le menu de votre Noël du 23 décembre est dévoilé",
      pre="Foie gras maison, Saint-Jacques, bœuf Wellington · dîner de fête dès 79 €",
      blocks=intro("Réveillon de Noël · mercredi 23 décembre", "Le menu de Noël est dévoilé",
                   ["Notre Chef a imaginé un vrai dîner de Noël pour réunir toute la famille <strong>le 23 décembre</strong>, la veille du 24.",
                    "Entrées et plats au choix, bûches gourmandes, vin ou champagne : il ne manque plus que vous."]) +
             [img(IMG["menu_noel"], "Un dîner de Noël d’exception : le Père Noël trinque avec une famille. Menu : foie gras maison, Saint-Jacques snackées, filet de bœuf Wellington, farandole de bûches", bg=WINE, url=NOEL_URL, pad="20px 60px 6px", w=480)] +
             noel_section(full=True, hero=False) + [noel_infos(WINE)] + nye_banner()),
 dict(slug="03-nouvel-an", envoi="Sam. 12 déc. 10h00", nom="Fêtes 2026 · 3 · Le Réveillon du Nouvel An",
      objet="{{client.prenom}}, le plus grand Réveillon 2027 : 4 salles, 4 ambiances",
      pre="Menu de fête, minuit magique, clubbing jusqu'à 05h · −20 € avec BONNEANNEE20 (20 places)",
      blocks=intro("Jeudi 31 décembre · 19h – 05h", "Votre plus belle nuit de l'année",
                   ["Le 31 décembre, le Domaine Villa Beach se transforme : dîner de fête, 4 dancefloors, blind test, DJs invités et compte à rebours géant pour passer en 2027.",
                    "Les 20 places early bird partent vite : profitez de <strong>−20 €</strong> sur les formules dîner avec le code <strong>BONNEANNEE20</strong>."]) +
             nye_section(full=True, early=True) + noel_banner()),
 dict(slug="04-noel-j7", envoi="Mer. 16 déc. 18h30", nom="Fêtes 2026 · 4 · Noël J-7",
      objet="⏳ Plus qu'une semaine avant Noël à la Villa Beach",
      pre="Mercredi 23 décembre · dîner de fête dès 79 € · menu enfant 29 €",
      blocks=intro("Noël · J-7", "Les tables du 23 décembre se remplissent",
                   ["Dans une semaine, la Villa Beach fête Noël. Les familles réservent leur table pour le <strong>mercredi 23 décembre</strong> : pensez à garder la vôtre.",
                    "Menu de fête, menu enfant, jeux et blind test : une soirée pour petits et grands."]) +
             noel_section(full=True, cta_label="Je garde ma table") + [noel_infos(WINE)] + nye_banner()),
 dict(slug="05-noel-j3", envoi="Dim. 20 déc. 11h00", nom="Fêtes 2026 · 5 · Noël J-3 (dernière chance)",
      objet="🎄 Dernières places pour Noël mercredi",
      pre="Mercredi 23 décembre, dîner de fête 79 € ou 99 € avec champagne · réservez avant qu'il ne soit trop tard",
      blocks=intro("Noël · dernière chance", "Il reste encore quelques tables pour mercredi",
                   ["Noël, c'est <strong>ce mercredi 23 décembre</strong> à la Villa Beach. C'est le moment de réserver si ce n'est pas déjà fait.",
                    "Et pour finir l'année en beauté, le Réveillon du 31 vous attend aussi."]) +
             noel_section(full=False, cta_label="Je réserve pour mercredi") + nye_banner()),
 dict(slug="06-nouvel-an-j3", envoi="Lun. 28 déc. 18h30", nom="Fêtes 2026 · 6 · Nouvel An J-3",
      objet="🥂 Jeudi soir, on passe en 2027 à la Villa Beach",
      pre="Dîner de fête 140 €, clubbing dès 25 €, 4 salles jusqu'à 05h · réservez votre place",
      blocks=intro("Nouvel An · J-3", "Plus que 3 jours avant 2027",
                   ["Le compte à rebours a commencé : <strong>jeudi 31 décembre</strong>, le plus grand Réveillon du Nouvel An se joue à la Villa Beach.",
                    "Dîner de fête, packs bouteilles ou simple entrée clubbing : il reste des places, réservez la vôtre."]) +
             nye_section(full=True, early=False, cta_label="Je réserve mon Réveillon")),
 dict(slug="07-ce-soir", envoi="Jeu. 31 déc. 13h00", nom="Fêtes 2026 · 7 · C'est ce soir",
      objet="✨ C'est ce soir : le plus grand Réveillon 2027",
      pre="Ouverture du restaurant à 19h · 4 salles jusqu'à 05h · dress code chic & élégant",
      blocks=intro("Jeudi 31 décembre · ce soir", "Rendez-vous à 19h pour fêter 2027",
                   ["C'est ce soir ! Le restaurant ouvre à <strong>19h</strong>, les 4 salles vibrent jusqu'à <strong>05h</strong>, et à minuit, compte à rebours géant, cotillons et bulles.",
                    "Dernières places en ligne ou au 01 84 60 20 46. Pensez à votre tenue chic &amp; élégante et à votre pièce d'identité."]) +
             nye_section(full=False, early=False, cta_label="Dernières places")),
]
TEMPLATES = [
 ("VB Fêtes · Modèle Noël (vert, bordeaux & or)", "02-menu-noel"),
 ("VB Fêtes · Modèle Nouvel An (noir & or)", "03-nouvel-an"),
 ("VB Fêtes · Modèle Noël + Nouvel An", "01-les-fetes"),
]
if __name__ == "__main__":
    out = []
    for e in EMAILS:
        html = page(e["pre"], e["blocks"])
        f = HERE / f"fetes-{e['slug']}.html"; f.write_text(html, encoding="utf-8")
        out.append(dict(nom=e["nom"], objet=e["objet"], preheader=e["pre"], envoi=e["envoi"], fichier=f.name, ko=round(len(html.encode())/1024, 1)))
    (HERE / "sequence.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for o in out: print(o["fichier"], o["ko"], "Ko ·", o["envoi"], "·", o["objet"])
