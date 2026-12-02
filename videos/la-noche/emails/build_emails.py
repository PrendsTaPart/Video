"""Génère les 3 e-mails HTML de la campagne LĀ NOCHE (600 px, styles en ligne)."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
IMG = {
    "header": "https://foodeatup.com/assets/media/46/163?signature=a32f4c4281ded79b6d706b71d187aa2c06436482d7e48a77f077ee058c4b0751",
    "couple": "https://foodeatup.com/assets/media/46/164?signature=e45b4b381b5b1cf36922c8489ec4fec000a62d893501094c551d3e539b9bb551",
    "horaires": "https://foodeatup.com/assets/media/46/165?signature=a0e36a73b84e11c80614a6a017cef209a41e9338e9739c65b3a5d1362acd104d",
}
FONT = "'Montserrat',Arial,Helvetica,sans-serif"
RED, DARK, PINK = "#E10600", "#120000", "#FFB4AC"
TEL = "tel:+33184602046"

def page(preheader, kicker, title, paras, image_key, cta, ps):
    p_html = "".join(
        f'<p style="margin:0 0 16px;font-family:{FONT};font-size:16px;line-height:26px;color:#F4E6E4">{p}</p>' for p in paras)
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark"><title>LĀ NOCHE · Villa Beach</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
</head>
<body style="margin:0;padding:0;background:{DARK}">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:{DARK}">{preheader}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{DARK}">
<tr><td align="center" style="padding:24px 12px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#1E0000;border:1px solid #4A0A06">
<tr><td><img src="{IMG['header']}" width="600" alt="LĀ NOCHE · 04.12.2026 · 22:00 – 02:00 · Villa Beach, Lisses" style="display:block;width:100%;max-width:600px;height:auto;border:0"></td></tr>
<tr><td style="padding:36px 40px 8px;text-align:center">
<p style="margin:0 0 10px;font-family:{FONT};font-size:13px;letter-spacing:4px;color:{PINK};text-transform:uppercase">{kicker}</p>
<h1 style="margin:0 0 24px;font-family:{FONT};font-weight:500;font-size:34px;line-height:42px;letter-spacing:2px;color:#FFFFFF">{title}</h1>
</td></tr>
<tr><td style="padding:0 40px 8px;text-align:left">
<p style="margin:0 0 16px;font-family:{FONT};font-size:16px;line-height:26px;color:#F4E6E4">Bonjour {{{{client.prenom}}}},</p>
{p_html}
</td></tr>
<tr><td style="padding:8px 40px 28px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-top:1px solid #5A120C;border-bottom:1px solid #5A120C">
<tr><td style="padding:18px 0;font-family:{FONT};font-size:14px;line-height:24px;color:#FFFFFF;letter-spacing:1px;text-align:center">
<strong style="font-weight:600">VENDREDI 04.12.2026 · 22:00 – 02:00</strong><br>
LATINO VIBES – REGGAETON – BRAZILIAN<br>
<span style="color:{PINK}">VILLA BEACH · 23 RUE DES PYRÉNÉES, 91090 LISSES</span>
</td></tr></table>
</td></tr>
<tr><td align="center" style="padding:0 40px 36px">
<table role="presentation" cellpadding="0" cellspacing="0"><tr>
<td style="background:{RED};border-radius:12px;border:2px solid #FF5A50">
<a href="{TEL}" style="display:inline-block;padding:16px 34px;font-family:{FONT};font-size:16px;font-weight:600;letter-spacing:2px;color:#FFFFFF;text-decoration:none">{cta}</a>
</td></tr></table>
<p style="margin:14px 0 0;font-family:{FONT};font-size:13px;color:{PINK}">ou par téléphone au 01 84 60 20 46</p>
</td></tr>
<tr><td><img src="{IMG[image_key]}" width="600" alt="Ambiance LĀ NOCHE à la Villa Beach" style="display:block;width:100%;max-width:600px;height:auto;border:0"></td></tr>
<tr><td style="padding:28px 40px;text-align:center;font-family:{FONT};font-size:14px;line-height:22px;color:#F4E6E4">{ps}</td></tr>
</table>
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;margin:0 auto"><tr><td style="padding:24px;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:18px;text-align:center;color:#C9A9A5"><strong>Villa beach</strong><br>23 rue des Pyrénées, 91090 Lisses<br>01 84 60 20 46 · Ouvert 6 jours sur 7<br>Villa beach · SIRET 89858886800015<br><a href="https://foodeatup.com/shop/villa-beach" style="color:#C9A9A5">Notre site</a> · <a href="{{{{liens.desinscription}}}}" style="color:#C9A9A5">Se désinscrire</a></td></tr></table>
</td></tr></table>
</body></html>
"""

EMAILS = [
    dict(slug="01-annonce", nom="LĀ NOCHE · 1 · Annonce",
         objet="LĀ NOCHE · vendredi 4 décembre à la Villa Beach",
         preheader="Latino vibes, reggaeton, brazilian · de 22:00 à 02:00 à Lisses",
         kicker="Vendredi 04.12.2026", title="LĀ NOCHE",
         paras=["Ce vendredi 4 décembre, la Villa Beach passe au rouge : <strong>LĀ NOCHE</strong>, une nuit latino de 22:00 à 02:00.",
                "Au programme : latino vibes, reggaeton et sons brésiliens, pour danser jusqu'au bout de la nuit.",
                "Réservez votre table dès maintenant au <strong>01 84 60 20 46</strong>."],
         image="couple", cta="RÉSERVER MA TABLE",
         ps="On vous attend au 23 rue des Pyrénées, à Lisses."),
    dict(slug="02-rappel-veille", nom="LĀ NOCHE · 2 · Rappel J-1",
         objet="Demain soir, c'est LĀ NOCHE",
         preheader="Vendredi 4 décembre · 22:00 – 02:00 · Villa Beach, Lisses",
         kicker="C'est demain", title="LĀ NOCHE<br>DEMAIN SOIR",
         paras=["Plus qu'une nuit avant <strong>LĀ NOCHE</strong> à la Villa Beach.",
                "Demain, vendredi 4 décembre, de 22:00 à 02:00 : latino vibes, reggaeton et brazilian.",
                "Pas encore de table ? Appelez-nous au <strong>01 84 60 20 46</strong>."],
         image="horaires", cta="J'APPELLE POUR RÉSERVER",
         ps="Venez à plusieurs : la piste vous attend."),
    dict(slug="03-ce-soir", nom="LĀ NOCHE · 3 · Jour J",
         objet="Ce soir 22:00 · LĀ NOCHE à la Villa Beach",
         preheader="Latino vibes, reggaeton, brazilian jusqu'à 02:00",
         kicker="C'est ce soir", title="CE SOIR<br>LĀ NOCHE",
         paras=["C'est ce soir ! <strong>LĀ NOCHE</strong> commence à 22:00 à la Villa Beach.",
                "Latino vibes, reggaeton et brazilian jusqu'à 02:00.",
                "Un dernier coup de fil pour réserver : <strong>01 84 60 20 46</strong>."],
         image="couple", cta="APPELER LA VILLA BEACH",
         ps="23 rue des Pyrénées, 91090 Lisses · à ce soir."),
]

if __name__ == "__main__":
    manifest = []
    for e in EMAILS:
        html = page(e["preheader"], e["kicker"], e["title"], e["paras"], e["image"], e["cta"], e["ps"])
        out = HERE / f"la-noche-{e['slug']}.html"
        out.write_text(html, encoding="utf-8")
        manifest.append({"nom": e["nom"], "objet": e["objet"], "preheader": e["preheader"], "fichier": out.name, "octets": len(html.encode())})
    (HERE / "emails.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=1))
