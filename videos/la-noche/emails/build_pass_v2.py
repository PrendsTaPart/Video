"""E-mail « Pass fidélité v2 » : pass entrée libre + LĀ NOCHE (ven. 4/12) + Réveillon 2027 early bird.
Contenus repris des brouillons FoodEatUp n°31 (pass) et n°44 (Réveillon, early bird). Rien d'inventé."""
import pathlib
OUT = pathlib.Path(__file__).parent / "pass-fidelite-v2-la-noche-reveillon.html"
M = "https://foodeatup.com/assets/media/46/"
IMG = {
    "lanoche": M + "163?signature=a32f4c4281ded79b6d706b71d187aa2c06436482d7e48a77f077ee058c4b0751",
    "jeudi": M + "59?signature=d011369986c291c222ccf8500c3c19a426bfce61fab497a0e26ee01452441d87",
    "samedi": M + "57?signature=855297498a8624dbaadaed862d74ba0f2f515c36004bbd8bd17b9195efc69ffc",
    "reveillon": M + "170?signature=59020311a6654530908f8580856ccc70bd6fe44789b052bcc81451b2f8bd7bac",
}
LOGO = "https://foodeatup.com/emails/logo/46?signature=3f50ce7b21f5cebb918d8a5d7f1823f0ec032e2620f73e07d2f0a9ff77f8bbb9"
REV = "https://www.billetweb.fr/le-plus-grand-r-veillon-du-nouvel-an-2027-la-villa-beach-4-salles-4-ambiances"
SANS = "Arial,Helvetica,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"
BG, CARD, CREAM, MUTED = "#141012", "#1D1719", "#F4ECE2", "#B9ACA3"
TERRA, RED, GOLD, GOLD2 = "#C9673F", "#E10600", "#E2B65A", "#F3D78A"


NAVY = "#0B0906"
def cta(label): return f'<tr><td align="center" style="background:{NAVY};padding:16px 32px 10px"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td align="center" style="background:{GOLD};border-radius:40px"><a href="{REV}" style="display:inline-block;padding:16px 34px;font-family:{SANS};font-size:16px;font-weight:bold;letter-spacing:2px;color:#070B1F;text-decoration:none;text-transform:uppercase">{label}</a></td></tr></table></td></tr>'
def menu(title, items):
    li = '<div style="font-family:' + SERIF + ';font-size:13px;line-height:18px;color:#9B452A;padding:2px 0">ou</div>'
    body = li.join(f'<div style="font-family:{SERIF};font-size:15px;line-height:22px;color:#1E2326">{i}</div>' for i in items)
    return f'<div style="text-align:center;padding:8px 0"><div style="font-family:{SANS};font-size:11px;letter-spacing:2px;color:#9B452A;text-transform:uppercase;padding-bottom:4px">{title}</div>{body}</div>'
def salle(name, tag, styles): return f'<td width="50%" valign="top" style="padding:6px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#17130B;border-radius:10px"><tr><td style="padding:12px 14px;font-family:{SANS};font-size:13px;line-height:19px;color:#EDE6D6;text-align:center"><strong style="color:{GOLD2};font-size:14px">{name}</strong><br><em style="color:{GOLD}">{tag}</em><br>{styles}</td></tr></table></td>'

def kicker(t, c): return f'<div style="font-family:{SANS};font-size:12px;letter-spacing:4px;color:{c};text-transform:uppercase;text-align:center">{t}</div>'
def p(t, c=CREAM, a="center", s=16): return f'<p style="margin:0 0 14px;font-family:{SANS};font-size:{s}px;line-height:{int(s*1.6)}px;color:{c};text-align:{a}">{t}</p>'
def sep(): return f'<tr><td style="padding:10px 40px"><div style="height:1px;background:#3A2E2A;font-size:0;line-height:0">&nbsp;</div></td></tr>'

html = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="x-apple-disable-message-reformatting"><meta name="color-scheme" content="dark"><title>Votre pass entrée libre · LĀ NOCHE · Réveillon 2027</title></head>
<body style="margin:0;padding:0;background:{BG}">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:{BG}">Entrée libre jeudi, vendredi et samedi en décembre · LĀ NOCHE ce vendredi 4/12 · Réveillon : −20 € sur les formules dîner avec BONNEANNEE20, 20 places seulement.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{BG}"><tr><td align="center" style="padding:20px 10px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:{CARD};border-radius:6px;overflow:hidden">

<tr><td align="center" style="padding:24px 24px 8px"><img src="{LOGO}" height="44" alt="Villa Beach" style="display:block;height:44px;width:auto;border:0;margin:0 auto"></td></tr>
<tr><td style="padding:18px 40px 4px">{kicker("Merci pour votre fidélité", TERRA)}</td></tr>
<tr><td style="padding:6px 40px 8px"><div style="font-family:{SERIF};font-size:30px;line-height:38px;color:{CREAM};text-align:center">{{{{client.prenom}}}}, votre pass entrée libre est actif tout le mois de décembre</div></td></tr>
<tr><td style="padding:8px 40px 4px">{p("Votre pass vous ouvre gratuitement les portes de la Villa Beach les <strong>jeudis, vendredis et samedis soir</strong> jusqu'à fin décembre. Et ce vendredi, il vous donne accès à une soirée spéciale.")}</td></tr>

<tr><td style="padding:8px 32px 18px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:2px dashed {TERRA};border-radius:8px;background:#241B1A"><tr><td align="center" style="padding:20px 16px">
<div style="font-family:{SANS};font-size:12px;letter-spacing:3px;color:{MUTED};text-transform:uppercase">Pass fidélité · au nom de {{{{client.prenom}}}}</div>
<div style="font-family:{SERIF};font-size:28px;line-height:34px;color:{TERRA};letter-spacing:3px;padding:8px 0">ENTRÉE LIBRE ET GRATUITE</div>
<div style="font-family:{SANS};font-size:14px;line-height:21px;color:{CREAM}">Jeudi La Parenthèse · Vendredi soirée du jour · Samedi La Favorite<br><span style="color:{MUTED}">Montrez cet e-mail (ou une capture) à l'entrée · hors soirée du Réveillon</span></div>
</td></tr></table></td></tr>

<tr><td style="background:#2A0000;padding:0"><img src="{IMG['lanoche']}" width="600" alt="LĀ NOCHE · vendredi 04.12.2026 · 22:00 – 02:00 · Villa Beach, Lisses" style="display:block;width:100%;max-width:600px;height:auto;border:0"></td></tr>
<tr><td style="background:#2A0000;padding:24px 40px 6px">{kicker("Ce vendredi · 04.12.2026", "#FFB4AC")}</td></tr>
<tr><td style="background:#2A0000;padding:6px 40px 4px"><div style="font-family:{SANS};font-size:34px;line-height:40px;letter-spacing:6px;color:#FFFFFF;text-align:center">LĀ NOCHE</div></td></tr>
<tr><td style="background:#2A0000;padding:10px 40px 6px">{p("Latino vibes, reggaeton et brazilian de <strong>22:00 à 02:00</strong> : la Villa Beach passe au rouge pour une nuit latino. Votre pass fonctionne : l'entrée est pour vous.", "#F7E4E2")}</td></tr>
<tr><td style="background:#2A0000;padding:0 40px 26px">{p('Une table pour la soirée ? <a href="tel:+33184602046" style="color:#FFFFFF;font-weight:bold">01 84 60 20 46</a>', "#FFB4AC", s=15)}</td></tr>

<tr><td style="padding:26px 24px 6px">{kicker("Et aussi en décembre, avec votre pass", TERRA)}</td></tr>
<tr><td style="padding:12px 24px 8px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
<td width="50%" valign="top" style="padding-right:6px"><img src="{IMG['jeudi']}" width="270" alt="Jeudi La Parenthèse" style="display:block;width:100%;height:auto;border:0;border-radius:8px">
<div style="font-family:{SANS};font-size:14px;line-height:20px;color:{CREAM};text-align:center;padding-top:8px"><strong style="color:{TERRA}">Jeudi · La Parenthèse</strong><br>Afterwork, karaoké, DJ set<br><span style="color:{MUTED}">jusqu'à 21h : 1 mojito acheté = 1 offert</span></div></td>
<td width="50%" valign="top" style="padding-left:6px"><img src="{IMG['samedi']}" width="270" alt="Samedi La Favorite" style="display:block;width:100%;height:auto;border:0;border-radius:8px">
<div style="font-family:{SANS};font-size:14px;line-height:20px;color:{CREAM};text-align:center;padding-top:8px"><strong style="color:{TERRA}">Samedi · La Favorite</strong><br>Happy hour dès 19h<br><span style="color:{MUTED}">DJ set et clubbing de 21h à 2h</span></div></td>
</tr></table></td></tr>

<tr><td style="padding:22px 0 0;background:{CARD}"><div style="height:2px;background:{GOLD};font-size:0;line-height:0">&nbsp;</div></td></tr>
<tr><td style="padding:0;background:#000000"><img src="{IMG['reveillon']}" width="600" alt="Le plus grand Réveillon du Nouvel An 2027 à la Villa Beach · 31.12.2026 · 4 salles, 4 ambiances" style="display:block;width:100%;max-width:600px;height:auto;border:0"></td></tr>
<tr><td style="background:{NAVY};padding:26px 40px 4px">{kicker("Jeudi 31 décembre 2026 · 19h – 05h", GOLD)}</td></tr>
<tr><td style="background:{NAVY};padding:6px 40px 6px"><div style="font-family:{SERIF};font-size:30px;line-height:38px;color:{GOLD2};text-align:center">Le plus grand Réveillon du Nouvel An 2027 au Domaine Villa Beach</div></td></tr>
<tr><td style="background:{NAVY};padding:10px 40px 4px">{p("4 salles, 4 ambiances, une nuit inoubliable ! Célébrez la fin de 2026 et le début de 2027 dans un ancien corps de ferme entièrement rénové, et dansez jusqu'à l'aube dans une ambiance clubbing unique. 🥂", "#EDE6D6")}</td></tr>

<tr><td style="background:{NAVY};padding:6px 32px 8px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid {GOLD};border-radius:14px;background:#000000"><tr><td align="center" style="padding:18px 16px">
<div style="font-family:{SANS};font-size:12px;letter-spacing:3px;color:{GOLD};text-transform:uppercase">Offre early bird · 20 places seulement</div>
<div style="font-family:{SERIF};font-size:44px;line-height:50px;color:{GOLD2}">−20&nbsp;€</div>
<div style="font-family:{SANS};font-size:14px;line-height:21px;color:#EDE6D6;padding-bottom:12px">sur la <strong>Formule Dîner de fête</strong> et la <strong>Formule Dîner Champagne</strong> avec le code promo</div>
<table role="presentation" cellpadding="0" cellspacing="0" align="center"><tr><td style="border:2px dashed {GOLD};border-radius:8px;padding:10px 22px;font-family:'Courier New',Courier,monospace;font-size:24px;font-weight:bold;letter-spacing:4px;color:#FFFFFF">BONNEANNEE20</td></tr></table>
<div style="font-family:{SANS};font-size:13px;line-height:20px;color:{GOLD2};padding-top:12px">Seules les <strong>20 premières places</strong> profitent de l'early bird : réservez dès maintenant.<br><span style="color:#B5AA92">Code valable uniquement sur les deux formules dîner (hors clubbing et packs bouteilles).</span></div>
</td></tr></table></td></tr>
{cta("Je réserve mon dîner")}

<tr><td style="background:{NAVY};padding:22px 32px 6px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F6EFE2;border-radius:10px"><tr><td style="padding:26px 28px">
<div style="font-family:{SANS};font-size:12px;letter-spacing:3px;color:#9B452A;text-transform:uppercase;text-align:center">Ouverture du restaurant à 19h</div>
<div style="font-family:{SERIF};font-size:24px;line-height:30px;color:#1E2326;text-align:center;padding:6px 0 4px">🍽️ Formule Dîner de fête · 140&nbsp;€/pers.</div>
<div style="font-family:{SANS};font-size:13px;line-height:19px;color:#6B655C;text-align:center;padding-bottom:12px">Un menu de fête gourmand et raffiné, imaginé par notre Chef pour la nouvelle année</div>
{menu("🥂 Apéritif de bienvenue", ["Duo d'amuse-bouches festifs accompagné d'une coupe de bulles"])}
{menu("Entrées au choix", ["Foie gras maison, chutney de figues et brioche toastée", "Noix de Saint-Jacques snackées, fondue de poireaux et émulsion de corail"])}
{menu("Plats au choix", ["Filet de bœuf Wellington en croûte dorée, écrasé de pommes de terre, sauce Périgueux au foie gras et à la truffe", "Gambas royales &amp; risotto crémeux au safran, sauce armoricaine à la bisque de homard"])}
{menu("Dessert", ["Farandole de bûches gourmandes du Nouvel An"])}
{menu("Boissons", ["1 bouteille de vin rouge ou blanc pour 2 personnes"])}
<div style="font-family:{SANS};font-size:13px;line-height:19px;color:#1E2326;text-align:center;padding-top:6px">🎊 Inclus : cotillons et accès aux 4 salles jusqu'à 05h du matin</div>
<div style="height:1px;background:#D9CBB4;margin:18px 0;font-size:0;line-height:0">&nbsp;</div>
<div style="font-family:{SERIF};font-size:22px;line-height:28px;color:#1E2326;text-align:center">🍾 Formule Dîner Champagne · 180&nbsp;€/pers.</div>
<div style="font-family:{SANS};font-size:14px;line-height:21px;color:#6B655C;text-align:center;padding-top:6px">L'intégralité du menu de fête accompagnée d'une bouteille de Champagne supplémentaire pour 2 personnes.</div>
</td></tr></table></td></tr>

<tr><td style="background:{NAVY};padding:26px 40px 6px">{kicker("🎧 4 salles, 4 univers musicaux", GOLD)}</td></tr>
<tr><td style="background:{NAVY};padding:4px 40px 6px">{p("Passez d'un dancefloor à l'autre et changez d'univers au gré de vos envies.", "#EDE6D6", s=15)}</td></tr>
<tr><td style="background:{NAVY};padding:0 32px 6px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
{salle("🔥 Généraliste", "Let's party !", "Hits du moment, pop, RnB, house, dance")}
{salle("🪩 80/90/2000", "Back to the dancefloor !", "Disco, funk, pop, eurodance, tubes mythiques")}
</tr><tr>
{salle("🌴 Caribbean Vibes", "Sous le soleil des Caraïbes !", "Kompa, gouyad, zouk, dancehall, shatta, ragga")}
{salle("💃 Reggaeton / Latino", "Noche caliente !", "Reggaeton, dembow, salsa, bachata, merengue")}
</tr></table></td></tr>

<tr><td style="background:{NAVY};padding:18px 40px 4px">{kicker("🎉 Animations &amp; minuit", GOLD)}</td></tr>
<tr><td style="background:{NAVY};padding:6px 40px 4px">{p("Jeux toute la soirée et <strong>blind test géant</strong>, lots à gagner, DJs invités toute la nuit.<br>🎆 À minuit : <strong>compte à rebours géant</strong>, explosion de cotillons, effets spéciaux et bulles pour passer en 2027.", "#EDE6D6", s=15)}</td></tr>

<tr><td style="background:{NAVY};padding:14px 32px 6px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
<td width="50%" valign="top" style="padding:0 6px 0 0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid #3A2F16;border-radius:10px"><tr><td style="padding:14px 16px;font-family:{SANS};font-size:13px;line-height:21px;color:#EDE6D6">
<div style="font-family:{SANS};font-size:12px;letter-spacing:2px;color:{GOLD};text-transform:uppercase;padding-bottom:6px">🎟️ Clubbing · par pers.</div>
<strong style="color:{GOLD2}">25 €</strong> entrée simple<br><strong style="color:{GOLD2}">35 €</strong> entrée + 1 conso<br><strong style="color:{GOLD2}">50 €</strong> entrée + 3 consos<br><strong style="color:{GOLD2}">100 €</strong> entrée + 8 consos<br><span style="color:#B5AA92;font-size:12px">Alcools de marque et softs</span></td></tr></table></td>
<td width="50%" valign="top" style="padding:0 0 0 6px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid #3A2F16;border-radius:10px"><tr><td style="padding:14px 16px;font-family:{SANS};font-size:13px;line-height:21px;color:#EDE6D6">
<div style="font-family:{SANS};font-size:12px;letter-spacing:2px;color:{GOLD};text-transform:uppercase;padding-bottom:6px">🥂 Packs bouteilles · par table</div>
<strong style="color:{GOLD2}">220 €</strong> Classique : 4 entrées + 1 bouteille<br><strong style="color:{GOLD2}">300 €</strong> Premium : 4 entrées + 1 bouteille Premium<br><strong style="color:{GOLD2}">550 €</strong> Magnum Premium : 8 entrées<br><strong style="color:{GOLD2}">1 200 €</strong> Ultra VIP : 16 entrées + réhoboam 4,5 L</td></tr></table></td>
</tr></table></td></tr>
<tr><td style="background:{NAVY};padding:6px 40px 4px">{p("Bouteilles Premium : Grey Goose, Jack Daniel's, Rhum Clément. Magnum : Grey Goose ou Jack Daniel's. Réhoboam : Grey Goose.", "#B5AA92", s=12)}</td></tr>

<tr><td style="background:{NAVY};padding:10px 32px 6px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#1C170D;border-radius:10px"><tr><td style="padding:14px 18px;font-family:{SANS};font-size:14px;line-height:21px;color:#EDE6D6;text-align:center">🎁 <strong style="color:{GOLD2}">Offre anniversaire</strong> : vous êtes né(e) en décembre ? 1 bouteille offerte pour 5 entrées (pièce d'identité requise).</td></tr></table></td></tr>

<tr><td style="background:{NAVY};padding:20px 40px 4px">{kicker("📍 Le Domaine Villa Beach", GOLD)}</td></tr>
<tr><td style="background:{NAVY};padding:6px 40px 4px">{p("1 000 m² intérieurs · 3 000 m² de terrasses · 3 bars géants · espaces VIP &amp; tables bouteilles · grand parking sécurisé · décor spécial Nouvel An 2027", "#EDE6D6", s=14)}</td></tr>
<tr><td style="background:{NAVY};padding:2px 40px 4px">{p("👗 <strong>Dress code : chic &amp; élégant</strong> · 🕖 Arrivée conseillée tôt pour profiter du dîner, des animations et des jeux.", "#EDE6D6", s=14)}</td></tr>

<tr><td style="background:{NAVY};padding:14px 40px 4px">{kicker("🎟️ Préventes · accès prioritaire conseillé", GOLD)}</td></tr>
<tr><td style="background:{NAVY};padding:6px 40px 0">{p('💻 En ligne, paiement CB sécurisé : billetterie ci-dessous<br>📞 Par téléphone : <a href="tel:+33184602046" style="color:#FFFFFF;font-weight:bold">01 84 60 20 46</a><br>📍 Sur place : Villa Beach, 23 rue des Pyrénées, 91090 Lisses', "#EDE6D6", s=14)}</td></tr>
{cta("Je réserve dès maintenant")}
<tr><td style="background:{NAVY};padding:6px 40px 22px">{p("Code <strong style='color:#F3D78A'>BONNEANNEE20</strong> à saisir au paiement, sur les formules Dîner de fête et Dîner Champagne. Le pass fidélité ne s'applique pas au Réveillon.", "#B5AA92", s=13)}</td></tr>
<tr><td style="background:{NAVY};padding:0 40px 24px"><div style="font-family:{SANS};font-size:11px;line-height:16px;color:#8A8070;text-align:left">
<strong>Mentions légales &amp; conditions d'accès</strong> · Événement strictement réservé aux personnes majeures de 18 ans et plus ; une pièce d'identité pourra être exigée à l'entrée. La vente et l'offre de boissons alcoolisées aux mineurs sont interdites. Tenue chic et élégante exigée. La direction se réserve le droit de refuser l'accès pour tout motif légitime, notamment en cas d'état d'ébriété manifeste, de comportement agressif ou de non-respect des consignes de sécurité. Réservations et offres dans la limite des places disponibles. Tarifs exprimés en euros TTC. Informations relatives aux allergènes disponibles auprès de l'établissement. Conditions de réservation, d'annulation et de remboursement consultables sur la billetterie. Adresse : 23 rue des Pyrénées, 91090 Lisses. L'abus d'alcool est dangereux pour la santé, à consommer avec modération. Si vous conduisez, ne buvez pas.</div></td></tr>

<tr><td style="padding:22px 40px 6px">{p("À très vite à la Villa ✨<br><strong>Toute l'équipe de la Villa Beach</strong>")}</td></tr>
<tr><td style="padding:0 40px 18px"><div style="font-family:{SANS};font-size:11px;line-height:16px;color:#8E827B;text-align:center">Événements réservés aux personnes majeures (18+). L'abus d'alcool est dangereux pour la santé, à consommer avec modération.</div></td></tr>
</table>
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;margin:0 auto"><tr><td style="padding:24px;font-family:{SANS};font-size:12px;line-height:18px;text-align:center;color:#B9ACA3"><strong>Villa beach</strong><br>23 rue des Pyrénées, 91090 Lisses<br><a href="tel:+33184602046" style="color:#B9ACA3;text-decoration:none">01 84 60 20 46</a> · Ouvert 6 jours sur 7<br>Villa beach · SIRET 89858886800015<br><a href="https://foodeatup.com/shop/villa-beach" style="color:#B9ACA3">Site web</a> · <a href="{{{{liens.desinscription}}}}" style="color:#B9ACA3">Se désinscrire</a></td></tr></table>
</td></tr></table>
</body></html>
"""
OUT.write_text(html, encoding="utf-8")
print(OUT, len(html.encode()))
