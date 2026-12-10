"""Erzeugt Instagram-Karussell (4 Folien, 1080x1350) und Story (1080x1920) fuer einen Artikel.

Aufruf (im Repo-Root, nach `npm ci`):
    python3 scripts/social/render.py public/social/<slug>/paket.json

Design (ab 4.12.2026): Foto oben, Firmen-Pillen, Schlagzeile mit hervorgehobenem Wort,
Folie 2 Einordnung, Folie 3 drei Punkte, Folie 4 Zahlen + Hinweis auf greifbar.eu.
Inhalt kommt aus paket.json -> "post" (siehe claude/social-pakete-regeln.md im Projekt).
*Wort* in Texten wird hellblau hervorgehoben.
Fehlt "post", wird er aus den alten Feldern (titel, fakten, warum) abgeleitet.
Wochenrueckblick: zusaetzlich "nr" und "zeitraum" -> Titel und Story mit DACH-Karte.
Ausgabe: 1.jpg-4.jpg und story.jpg im selben Ordner wie paket.json.
"""
import base64, html, io, json, pathlib, re, shutil, sys
from playwright.sync_api import sync_playwright

REPO = pathlib.Path(__file__).resolve().parents[2]
HIER = pathlib.Path(__file__).resolve().parent
FS = REPO / "node_modules/@fontsource"
LOGO = (REPO / "public/logo/greifbar-zeichen-weiss.svg").read_text().replace("#ffffff", "currentColor").replace("#173a63", "var(--bg)")
HL = "#8fc1ff"   # Hervorhebung
BG = "#0f2742"   # Hintergrund

def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode(pathlib.Path(p).read_bytes()).decode()

# Schriften als data:-URL einbetten (file://-URLs laedt Chrome aus set_content nicht)
def ff(fam, file, w):
    return f"@font-face{{font-family:'{fam}';src:url({b64(FS / file, 'font/woff2')}) format('woff2');font-weight:{w}}}"

FONTS = "".join([
    ff("Playfair Display", "playfair-display/files/playfair-display-latin-700-normal.woff2", 700),
    ff("Playfair Display", "playfair-display/files/playfair-display-latin-900-normal.woff2", 900),
    ff("Source Sans 3", "source-sans-3/files/source-sans-3-latin-400-normal.woff2", 400),
    ff("Source Sans 3", "source-sans-3/files/source-sans-3-latin-600-normal.woff2", 600),
    ff("Source Sans 3", "source-sans-3/files/source-sans-3-latin-700-normal.woff2", 700),
])

def foto_url(pfad):
    """Artikelbild (/bilder/...) als JPEG-data-URL, max. 2000 px breit."""
    if not pfad:
        return ""
    p = REPO / "public" / pfad.lstrip("/")
    if not p.exists():
        print("Foto nicht gefunden:", p)
        return ""
    from PIL import Image
    im = Image.open(p).convert("RGB")
    if im.width > 2000:
        im = im.resize((2000, round(im.height * 2000 / im.width)))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=90)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

def t(s):
    """Text escapen, *Wort* hervorheben."""
    s = html.escape(s or "", quote=False)
    s = re.sub(r"\*(.+?)\*", r"<span class='hl'>\1</span>", s)
    s = re.sub(r"\b(St|Nr|Dr|Prof|Mio|Mrd)\. ", r"\1.&nbsp;", s)
    return s.replace("\n", "<br>")

CSS = FONTS + """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;overflow:hidden;background:var(--bg)}
.nacht,.vollbild{--bg:#0f2742;--fg:#fff;--titel:#fff;--mute:#d6e4f3;--mute2:#9fb6d0;--hl:#8fc1ff;--hlfg:#0f2742;--rule:rgba(255,255,255,.18);--box:rgba(255,255,255,.07);--boxb:rgba(255,255,255,.12);--ctabg:#fff;--ctafg:#0f2742;--pbg:#fff;--pfg:#0f2742}
.hell{--bg:#f4f1ec;--fg:#141414;--titel:#0f2742;--mute:#1f2a38;--mute2:#4a5566;--hl:#1d5aa8;--hlfg:#fff;--rule:rgba(23,58,99,.2);--box:#fff;--boxb:rgba(23,58,99,.12);--ctabg:#173a63;--ctafg:#fff;--pbg:#173a63;--pfg:#fff}
.s{width:1080px;position:relative;overflow:hidden;background:var(--bg);color:var(--fg);font-family:'Source Sans 3'}
.foto{position:absolute;inset:0 0 auto 0;background-size:cover;background-repeat:no-repeat}
.verlauf{position:absolute;left:0;right:0;background:linear-gradient(180deg,rgba(15,39,66,0) 0%,rgba(15,39,66,.85) 55%,#0f2742 100%)}
.fotokarte{position:absolute;left:64px;right:64px;border-radius:28px;background-size:cover;background-repeat:no-repeat;box-shadow:0 18px 40px rgba(23,58,99,.18)}
.ohnefoto{position:absolute;inset:0;background:radial-gradient(circle at 85% 10%,rgba(143,193,255,.22) 0%,rgba(143,193,255,0) 55%),var(--bg);color:var(--fg)}
.ohnefoto svg{position:absolute;right:-120px;top:60px;width:760px;height:760px;opacity:.07}
.pille{position:absolute;left:64px;top:60px;right:64px;z-index:3;display:flex;flex-wrap:wrap;gap:12px}
.pille span{background:var(--pbg);color:var(--pfg);font:700 30px/1 'Source Sans 3';padding:16px 24px;border-radius:14px}
.unten{position:absolute;left:64px;right:64px;z-index:3}
.hl{color:var(--hl)}
.vollbild .hl{color:var(--hlfg);background:linear-gradient(180deg,transparent 16%,var(--hl) 16%,var(--hl) 94%,transparent 94%);padding:0 .1em;-webkit-box-decoration-break:clone;box-decoration-break:clone}
h1{font:900 HPXpx/1.02 'Playfair Display';letter-spacing:-1px;margin-top:22px;color:var(--titel)}
.sub{font:600 38px/1.3 'Source Sans 3';color:var(--mute);margin-top:26px}
.leiste{display:flex;justify-content:space-between;align-items:center;margin-top:44px;padding-top:28px;border-top:2px solid var(--rule)}
.marke{display:flex;align-items:center;gap:14px;font:900 44px/1 'Playfair Display';color:var(--titel)}
.marke svg{width:58px;height:58px}
.marke i{font-style:normal;color:var(--hl)}
.wisch{font:700 30px/1 'Source Sans 3';color:var(--hlfg);background:var(--hl);padding:14px 22px;border-radius:40px}
.seite{font:600 28px/1 'Source Sans 3';color:var(--mute2)}
.k{font:700 30px/1.3 'Source Sans 3';letter-spacing:5px;text-transform:uppercase;color:var(--hl)}
.vollbild .k{color:#8fc1ff}
.gross{font:900 84px/1.06 'Playfair Display';letter-spacing:-.5px;margin-top:30px;color:var(--titel)}
.txt{font:400 42px/1.38 'Source Sans 3';color:var(--mute);margin-top:34px}
.oben{position:absolute;left:64px;top:110px;font:700 46px/1.25 'Source Sans 3';color:var(--titel)}
.kreis{position:absolute;right:-60px;top:70px;width:520px;height:520px;border-radius:50%;border:8px solid var(--hl);background-size:cover;background-repeat:no-repeat;z-index:2}
.band{position:absolute;left:0;right:0;top:0;height:560px;background-size:cover;background-repeat:no-repeat}
.band:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,39,66,.1) 40%,#0f2742 100%)}
.schritte{margin-top:70px;display:flex;flex-direction:column;gap:22px}
.schritt{display:flex;gap:28px;align-items:center;min-height:200px;background:var(--box);border:2px solid var(--boxb);border-radius:22px;padding:26px 30px}
.nr{flex:none;width:72px;height:72px;border-radius:50%;background:var(--hl);color:var(--hlfg);font:900 40px/72px 'Playfair Display';text-align:center}
.schritt div{font:600 38px/1.28 'Source Sans 3';color:var(--titel)}
.schritt small{display:block;font:400 30px/1.3 'Source Sans 3';color:var(--mute);margin-top:4px}
.zahl{font:900 ZPXpx/0.9 'Playfair Display';color:var(--hl);letter-spacing:-4px;margin:40px 0 34px}
.zahl2{font:900 96px/1 'Playfair Display';color:var(--titel)}
.zahl2 small{font-size:60px}
.trenn{height:2px;background:var(--rule);margin:48px 0}
.cta{margin-top:36px;background:var(--ctabg);color:var(--ctafg);border-radius:22px;padding:30px 34px;font:700 40px/1.2 'Source Sans 3'}
.cta small{display:block;font:600 30px/1.3 'Source Sans 3';opacity:.7;margin-top:6px}
.fuss{position:absolute;left:64px;right:64px;bottom:56px}
.quelle{position:absolute;right:24px;z-index:4;font:600 20px/1 'Source Sans 3';color:rgba(255,255,255,.8);text-shadow:0 1px 3px rgba(0,0,0,.6)}
.hell .quelle{color:#4a5566;text-shadow:none;font-size:22px}
"""

VARIANTEN = ["nacht", "hell", "vollbild"]

def page(body, h, hpx=92, zpx=230, var="nacht"):
    css = CSS.replace("HPXpx", f"{hpx}px").replace("ZPXpx", f"{zpx}px")
    return f"<html><head><meta charset='utf-8'><style>{css}</style></head><body class='{var}' style='height:{h}px'>{body}</body></html>"

def leiste(rechts=""):
    return f"<div class='leiste'><div class='marke'>{LOGO}<span>Greifbar<i>.</i></span></div>{rechts}</div>"

def schlagzeilen_groesse(s):
    n = len(re.sub(r"\*", "", s))
    return 92 if n <= 50 else 84 if n <= 64 else 76 if n <= 80 else 68

# ---------- Inhalt ----------

def post_aus_alt(a):
    """Fuer alte paket.json ohne 'post'."""
    f = a.get("fakten", [])
    w = a.get("warum", [])
    return {
        "pillen": [], "schlagzeile": a["titel"], "unterzeile": f[0] if f else "",
        "foto": "", "fotoQuelle": "",
        "folie2": {"kicker": "Warum das wichtig ist", "aussage": "", "text": " ".join(w)},
        "folie3": {"kicker": "Die Fakten", "titel": "", "punkte": [{"t": x, "d": ""} for x in f[:3]]},
        "folie4": {},
    }

def folie1(p, a, foto, h, var):
    story = h > 1400
    kicker = " · ".join(x for x in [a.get("rubrik", ""), a.get("land", "")] if x)
    pillen = "".join(f"<span>{t(x)}</span>" for x in p.get("pillen", [])[:3])
    pos = p.get("fotoPos", "center")
    quelle = f"<div class='quelle' style='top:22px'>Foto: {t(p['fotoQuelle'])}</div>" if (foto and p.get("fotoQuelle")) else ""
    if not foto:
        hinter = f"<div class='ohnefoto'>{LOGO}</div>"
    elif var == "hell":
        top, kh = (190, 640) if story else (150, 520)
        hinter = f"<div class='fotokarte' style=\"top:{top}px;height:{kh}px;background-image:url('{foto}');background-position:{pos}\"></div>"
    elif var == "vollbild":
        hinter = (f"<div class='foto' style=\"height:{h}px;background-image:url('{foto}');background-position:{pos}\"></div>"
                  f"<div class='verlauf' style='top:{round(h*0.3)}px;height:{round(h*0.7)}px;background:linear-gradient(180deg,rgba(15,39,66,0) 0%,rgba(15,39,66,.75) 40%,rgba(15,39,66,.95) 100%)'></div>")
    else:
        fh = 1100 if story else 820
        hinter = (f"<div class='foto' style=\"height:{fh}px;background-image:url('{foto}');background-position:{pos}\"></div>"
                  f"<div class='verlauf' style='top:{fh-420}px;height:420px'></div>")
    unten = "bottom:430px" if story else "bottom:56px"
    rechts = "" if story else "<span class='wisch'>Wischen →</span>"
    return f"""<div class='s' style='height:{h}px'>{hinter}{quelle}
      <div class='pille'>{pillen}</div>
      <div class='unten' style='{unten}'>
        <div class='k'>{t(kicker)}</div>
        <h1>{t(p['schlagzeile'])}</h1>
        <div class='sub'>{t(p.get('unterzeile',''))}</div>
        {leiste(rechts)}
      </div></div>"""

def folie2(p, foto, var="nacht"):
    f = p.get("folie2", {})
    kreis = ""
    if foto and var == "vollbild":
        kreis = f"<div class='band' style=\"background-image:url('{foto}');background-position:{p.get('fotoPos','center')}\"></div>"
        if f.get("oben"):
            kreis += f"<div class='oben' style='top:auto;bottom:{1350-540}px;width:950px;color:#fff;z-index:2'>{t(f['oben'])}</div>"
            f = {**f, "oben": ""}
    elif foto:
        kreis = f"<div class='kreis' style=\"background-image:url('{foto}');background-position:{f.get('kreisPos', p.get('fotoPos','center'))};background-size:{f.get('kreisZoom','cover')}\"></div>"
    oben = f"<div class='oben' style='width:{500 if foto else 950}px'>{t(f['oben'])}</div>" if f.get("oben") else ""
    aussage = f"<div class='gross'>{t(f['aussage'])}</div>" if f.get("aussage") else ""
    top = 640 if (foto or f.get("oben")) else 300
    return f"""<div class='s' style='height:1350px'>{kreis}{oben}
      <div style='position:absolute;left:64px;right:64px;top:{top}px'>
        <div class='k'>{t(f.get('kicker','Warum das wichtig ist'))}</div>
        {aussage}
        <div class='txt'>{t(f.get('text',''))}</div>
      </div>
      <div class='fuss'>{leiste("<span class='seite'>2/4</span>")}</div></div>"""

def folie3(p):
    f = p.get("folie3", {})
    titel = f"<div class='gross' style='font-size:76px'>{t(f['titel'])}</div>" if f.get("titel") else ""
    punkte = "".join(
        f"<div class='schritt'><span class='nr'>{i+1}</span><div>{t(x.get('t',''))}"
        + (f"<small>{t(x['d'])}</small>" if x.get("d") else "") + "</div></div>"
        for i, x in enumerate(f.get("punkte", [])[:3]))
    return f"""<div class='s' style='height:1350px;padding:84px 64px'>
      <div class='k'>{t(f.get('kicker','Die Fakten'))}</div>{titel}
      <div class='schritte'>{punkte}</div>
      <div class='fuss'>{leiste("<span class='seite'>3/4</span>")}</div></div>"""

def folie4(p):
    f = p.get("folie4", {}) or {}
    teile = []
    if f.get("zahl"):
        teile.append(f"<div class='zahl'>{t(f['zahl'])}</div><div class='gross' style='margin-top:0;font-size:66px'>{t(f.get('zahlText',''))}</div>")
    if f.get("zahl2"):
        if teile:
            teile.append("<div class='trenn'></div>")
        einheit = f" <small>{t(f['zahl2Einheit'])}</small>" if f.get("zahl2Einheit") else ""
        teile.append(f"<div class='zahl2'>{t(f['zahl2'])}{einheit}</div><div class='txt' style='margin-top:14px'>{t(f.get('zahl2Text',''))}</div>")
    if not teile:
        teile.append("<div class='gross' style='margin-top:120px'>Mehr Robotik aus Deutschland, Österreich und der <span class='hl'>Schweiz</span>.</div>")
    zpx = 230 if len(f.get("zahl", "")) <= 4 else 150
    return f"""<div class='s' style='height:1350px;padding:84px 64px'>
      <div class='k'>{t(f.get('kicker','Mehr lesen'))}</div>
      {''.join(teile)}
      <div class='cta'>Ganzer Artikel auf greifbar.eu<small>Link in der Bio</small></div>
      <div class='fuss'>{leiste("<span class='seite'>4/4</span>")}</div></div>""", zpx

# ---------- Wochenrueckblick (Karte) ----------

KARTE = b64(HIER / "assets/dach-karte.jpg", "image/jpeg")
WR_CSS = f"""
.wr{{background:rgb(1,31,78);color:#fff;overflow:hidden}}
.wr .karte{{position:absolute;left:50%;transform:translateX(-50%);background:url('{KARTE}') center/contain no-repeat}}
.wr .kopfzeile{{position:relative;z-index:2}}
.wr .wt{{font:700 112px/1 'Playfair Display';letter-spacing:-1px}}
.wr .wn{{font:600 40px/1.2 'Source Sans 3';color:#b8cde4;margin-top:22px;letter-spacing:.5px}}
.wr .wn b{{color:#fff;font-weight:700}}
.wr .ecke{{position:absolute;right:64px;bottom:56px;z-index:2;display:flex;align-items:center;gap:14px}}
.wr .ecke svg{{width:72px;height:72px}}
.wr .ecke .m{{font:900 50px/1 'Playfair Display';color:#fff}}
.wr .ecke .m i{{font-style:normal;color:#7fa9dc}}
"""

def wr_titel(a, h):
    oben = 120 if h > 1400 else 84
    karte_top, karte_h = (480, 1150) if h > 1400 else (300, 940)
    return f"""<style>{WR_CSS}</style><div class='s wr' style='height:{h}px;padding:{oben}px 72px'>
      <div class='karte' style='top:{karte_top}px;height:{karte_h}px;width:{round(karte_h*1122/1402)}px'></div>
      <div class='kopfzeile'><div class='wt'>Wochenrückblick</div>
      <div class='wn'><b>Nr. {a['nr']}</b> · {a['zeitraum']}</div></div>
      <div class='ecke'>{LOGO}<div class='m'>Greifbar<i>.</i></div></div></div>"""

# ---------- Ablauf ----------

def variante_waehlen(a, paket_pfad):
    """Reihum: die Variante nach der des zuletzt erstellten Pakets (Wochenrueckblicke zaehlen nicht).
    Eine Variante im Paket gilt nur mit post.varianteFest = true (wenn Filip eine bestimmte will).
    Bereits zugeteilte Pakete behalten ihre Variante (post.varianteZugeteilt)."""
    p = a.setdefault("post", a.get("post") or post_aus_alt(a))
    if p.get("variante") in VARIANTEN and (p.get("varianteFest") or p.get("varianteZugeteilt")):
        return p["variante"]
    ordner = paket_pfad.parent.parent
    juengste = None
    for d in (ordner.iterdir() if ordner.exists() else []):
        f = d / "paket.json"
        if d == paket_pfad.parent or not f.exists():
            continue
        try:
            b = json.loads(f.read_text())
        except Exception:
            continue
        v = (b.get("post") or {}).get("variante")
        if b.get("nr") or v not in VARIANTEN:
            continue
        zeit = (b.get("post") or {}).get("erstellt") or ""
        if not zeit:
            import subprocess
            ct = subprocess.run(["git", "log", "-1", "--format=%cI", "--", str(d)], cwd=REPO,
                                capture_output=True, text=True).stdout.strip()
            zeit = ct
        if juengste is None or zeit > juengste[0]:
            juengste = (zeit, v)
    if juengste is None:
        p["variante"] = VARIANTEN[0]
    else:
        p["variante"] = VARIANTEN[(VARIANTEN.index(juengste[1]) + 1) % 3]
    import datetime
    p["varianteZugeteilt"] = True
    p["erstellt"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    return p["variante"]

def slides(a, var="nacht"):
    p = a.get("post") or post_aus_alt(a)
    foto = foto_url(p.get("foto", ""))
    hpx = p.get("schlagzeilenGroesse") or schlagzeilen_groesse(p["schlagzeile"])
    s4, zpx = folie4(p)
    if a.get("nr"):
        var = "nacht"
        erste, story = page(wr_titel(a, 1350), 1350), page(wr_titel(a, 1920), 1920)
    else:
        erste, story = page(folie1(p, a, foto, 1350, var), 1350, hpx, var=var), page(folie1(p, a, foto, 1920, var), 1920, hpx, var=var)
    return [(erste, 1350), (page(folie2(p, foto, var), 1350, var=var), 1350), (page(folie3(p), 1350, var=var), 1350),
            (page(s4, 1350, zpx=zpx, var=var), 1350), (story, 1920)]

def browser(p):
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    return p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()

if __name__ == "__main__":
    paket_pfad = pathlib.Path(sys.argv[1]).resolve()
    a = json.loads(paket_pfad.read_text())
    out = paket_pfad.parent
    erzwungen = sys.argv[2] if len(sys.argv) > 2 else None   # optional: Variante fuer Tests
    if erzwungen:
        var = erzwungen
    else:
        vorher = json.dumps(a.get("post") or {}, sort_keys=True)
        var = variante_waehlen(a, paket_pfad)
        if json.dumps(a["post"], sort_keys=True) != vorher:
            paket_pfad.write_text(json.dumps(a, ensure_ascii=False, indent=2) + "\n")
    print("Variante:", var)
    with sync_playwright() as pw:
        b = browser(pw)
        for i, (doc, h) in enumerate(slides(a, var)):
            pg = b.new_page(viewport={"width": 1080, "height": h})
            pg.set_content(doc)
            pg.evaluate("document.fonts.ready")
            ok = pg.evaluate("[...document.fonts].every(f => f.status === 'loaded' || f.status === 'unloaded')")
            if not ok:
                print("WARNUNG: Schrift nicht geladen")
            pg.wait_for_timeout(200)
            name = f"{i+1}.jpg" if i < 4 else "story.jpg"
            pg.screenshot(path=str(out / name), type="jpeg", quality=92)
            pg.close()
        b.close()
    print("ok:", out)
