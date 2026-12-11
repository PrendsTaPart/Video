"""Montage de l'épisode 62 : PIL -> images, ffmpeg -> mp4. Aucune génération IA ici."""
import json, math, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
O = 0.4                      # la voix démarre à 0,4 s
DUR = 25.1 + O + 3.0
F = "/usr/share/fonts/opentype/inter/Inter-"
def f(st, s): return ImageFont.truetype(F + st + ".otf", s)
NAVY, NUIT, ORANGE, CREME = (0, 52, 107), (10, 17, 35), (255, 165, 0), (252, 249, 230)
words = json.load(open(f"{D}/voix/words.json"))
img = lambda n: Image.open(f"{D}/img/{n}").convert("RGBA")
CAP = {k: img(k + ".png") for k in ["01-bienvenue", "05-chercher", "06-resultats-recherche", "03-pipeline", "08-conversation", "04-fiche", "11-devis", "10-automatismes", "09-resultats"]}
CHEF, ICONE = img("chef-claude-assistant.png"), img("icone.png")
def arrondi(im, r=40):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, *im.size], r, fill=255); o = im.copy(); o.putalpha(m); return o
LOGO = img("foodeatup-logo-mascot.png")
# (début, fin, capture, titre) — temps de la voix (sans le décalage)
SC = [(8.9, 9.85, "01-bienvenue", "CE MATIN : ELLE EST LÀ"),
      (9.85, 11.0, "05-chercher", "CHERCHER DES ENTREPRISES"),
      (11.0, 12.2, "06-resultats-recherche", "AUTOUR DE TON RESTO"),
      (12.2, 14.7, "03-pipeline", "TON PIPELINE"),
      (14.7, 15.95, "08-conversation", "UN WHATSAPP"),
      (15.95, 17.0, "04-fiche", "UNE PROPOSITION"),
      (17.0, 19.25, "11-devis", "ACOMPTE · SIGNÉ"),
      (19.25, 21.2, "10-automatismes", "RIEN SANS TON ACCORD")]
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def phone(cap, w):
    h = int(cap.height * w / cap.width)
    s = cap.resize((w, h), Image.LANCZOS)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w, h], 46, fill=255)
    out = Image.new("RGBA", (w + 28, h + 28), (0, 0, 0, 0))
    ImageDraw.Draw(out).rounded_rectangle([0, 0, w + 27, h + 27], 58, fill=(20, 24, 33, 255))
    out.paste(s, (14, 14), m); return out
PH = {k: phone(v, 640) for k, v in CAP.items()}
def ombre(im, r=30):
    a = im.split()[3].filter(ImageFilter.GaussianBlur(r)); sh = Image.new("RGBA", im.size, (0, 0, 0, 150)); sh.putalpha(a.point(lambda p: p * 0.55)); return sh
SH = {k: ombre(v) for k, v in PH.items()}
def centre(d, y, txt, font, fill, stroke=0, sc=None):
    w = d.textlength(txt, font=font); d.text(((W - w) / 2, y), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=sc)
def fond(t, nuit):
    im = Image.new("RGBA", (W, H), NUIT if nuit else NAVY); d = ImageDraw.Draw(im)
    if nuit:
        for i in range(70):
            x, y = (i * 397) % W, (i * 613) % 1300
            a = int(120 + 120 * math.sin(t * 2 + i)); d.ellipse([x, y, x + 4, y + 4], fill=(255, 255, 255, max(0, a)))
        d.ellipse([760, 180, 920, 340], fill=(255, 236, 170)); d.ellipse([720, 160, 880, 320], fill=NUIT)
    return im, d
def soustitre(im, d, t):
    v = t - O; act = [w for w in words if w[1] <= v + 0.05]
    if not act or v > words[-1][2] + 0.6: return
    i = len(act) - 1; g = i - i % 3; grp = words[g:g + 3]
    font = f("Black", 66); txt = " ".join(w[0] for w in grp)
    tw = d.textlength(txt, font=font); x = (W - tw) / 2; y = 1610
    d.rounded_rectangle([x - 34, y - 22, x + tw + 34, y + 96], 30, fill=(0, 0, 0, 170))
    for k, w in enumerate(grp):
        col = ORANGE if (g + k) == i else (255, 255, 255)
        d.text((x, y), w[0], font=font, fill=col); x += d.textlength(w[0] + " ", font=font)
def frame(t):
    v = t - O
    if v < 8.9:
        im, d = fond(t, True)
        if v < 3.0:
            centre(d, 470, "JE FAIS TRAVAILLER", f("Black", 86), CREME)
            centre(d, 580, "CLAUDE", f("Black", 150), ORANGE)
            centre(d, 760, "QUAND JE DORS", f("Black", 86), CREME)
            z = "z  z  Z"; d.text((180, 900 - 20 * math.sin(t * 3)), z, font=f("Black", 90), fill=(180, 200, 255))
        else:
            k = ease((v - 3.0) / 0.6)
            c = arrondi(CHEF.resize((420, 630))); im.alpha_composite(c, (330, int(1900 - 960 * k)))
            centre(d, 330, "HIER SOIR · 1 MISSION", f("Black", 70), CREME)
            if v > 5.3:
                k2 = ease((v - 5.3) / 0.5); ic = ICONE.resize((int(300 * k2) or 1, int(300 * k2) or 1))
                im.alpha_composite(ic, ((W - ic.width) // 2, 470 + (300 - ic.height) // 2))
                centre(d, 820, "L'APP PROSPECTION", f("Black", 80), ORANGE)
            d = ImageDraw.Draw(im)
    elif v < 21.2:
        im, d = fond(t, False)
        for s0, s1, k, tit in SC:
            if s0 <= v < s1:
                p = (v - s0) / (s1 - s0); e = ease((v - s0) / 0.35)
                ph = PH[k]; sc = 0.94 + 0.06 * e + 0.02 * p
                ph2 = ph.resize((int(ph.width * sc), int(ph.height * sc))); sh = SH[k].resize(ph2.size)
                x = (W - ph2.width) // 2; y = 300 + int(60 * (1 - e))
                im.alpha_composite(sh, (x + 10, y + 24)); im.alpha_composite(ph2, (x, y))
                d = ImageDraw.Draw(im)
                font = f("Black", 64); tw = d.textlength(tit, font=font)
                d.rounded_rectangle([(W - tw) / 2 - 30, 120, (W + tw) / 2 + 30, 230], 28, fill=ORANGE)
                centre(d, 135, tit, font, (17, 17, 17))
        if v > 19.25:
            k = ease((v - 19.25) / 0.4)
            d.rounded_rectangle([90, 1380 - 40 * k, 990, 1500 - 40 * k], 30, fill=(62, 240, 138))
            centre(d, 1395 - 40 * k, "✓ TU VALIDES, ÇA PART", f("Black", 62), (10, 40, 20))
    else:
        im, d = fond(t, True)
        if v < 23.2:
            c = arrondi(CHEF.resize((520, 780))); im.alpha_composite(c, (280, 640))
            d = ImageDraw.Draw(im)
            centre(d, 360, "MOI, JE DORMAIS", f("Black", 92), CREME)
            d.text((640, 560 - 20 * math.sin(t * 3)), "z Z", font=f("Black", 100), fill=(180, 200, 255))
        else:
            im.alpha_composite(ICONE.resize((260, 260)), (410, 300))
            centre(d, 610, "Écris en commentaire", f("Bold", 52), CREME)
            k = 1 + 0.04 * math.sin(t * 6)
            font = f("Black", int(108 * k)); tw = d.textlength("PROSPECTION", font=font)
            d.rounded_rectangle([(W - tw) / 2 - 40, 700, (W + tw) / 2 + 40, 860], 36, fill=ORANGE)
            centre(d, 720, "PROSPECTION", font, (17, 17, 17))
            centre(d, 930, "je t'envoie l'appli", f("Bold", 56), CREME)
            lg = LOGO.resize((LOGO.width * 2, LOGO.height * 2)); im.alpha_composite(lg, ((W - lg.width) // 2, 1250))
            d = ImageDraw.Draw(im)
    soustitre(im, d, t)
    return im.convert("RGB")
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else f"{D}/episode62-claude-quand-je-dors-28s.mp4"
    if len(sys.argv) > 2:   # aperçu d'une image
        frame(float(sys.argv[2])).save(out); sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", f"{D}/voix/vo.mp3", "-filter_complex", f"[1:a]adelay={int(O*1000)}|{int(O*1000)},apad[a]", "-map", "0:v", "-map", "[a]",
        "-t", str(DUR), "-c:v", "libx264", "-crf", "23", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)): p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close(); p.wait()
