"""Erzeugt Instagram-Karussell (4 Folien, 1080x1350) und Story (1080x1920) fuer einen Artikel.

Aufruf (im Repo-Root, nach `npm ci`):
    python3 scripts/social/render.py public/social/<slug>/paket.json

paket.json: {"slug","rubrik","titel","fakten":[3 Saetze],"hinweis":"","warum":[1-2 Absaetze]}
Wochenrueckblick: zusaetzlich "nr" (Ausgabe) und "zeitraum" ("30.11.–6.12.2026") -> Titelbild und Story mit DACH-Karte (assets/dach-karte.jpg).
Ausgabe: 1.jpg-4.jpg und story.jpg im selben Ordner wie paket.json.
"""
import json, sys, pathlib, shutil
from playwright.sync_api import sync_playwright

REPO = pathlib.Path(__file__).resolve().parents[2]
FS = REPO / "node_modules/@fontsource"
LOGO = (REPO / "public/logo/greifbar-zeichen-weiss.svg").read_text()
LOGO_NAVY = LOGO.replace("#ffffff", "#173a63").replace('fill="#173a63" stroke="#173a63"', 'fill="#f4f1ec" stroke="#173a63"')

def ff(fam, file, w, style="normal"):
    return f"@font-face{{font-family:'{fam}';src:url('file://{FS}/{file}');font-weight:{w};font-style:{style}}}"

FONTS = "".join([
    ff("Playfair Display", "playfair-display/files/playfair-display-latin-700-normal.woff2", 700),
    ff("Playfair Display", "playfair-display/files/playfair-display-latin-900-normal.woff2", 900),
    ff("Source Sans 3", "source-sans-3/files/source-sans-3-latin-400-normal.woff2", 400),
    ff("Source Sans 3", "source-sans-3/files/source-sans-3-latin-600-normal.woff2", 600),
    ff("Source Sans 3", "source-sans-3/files/source-sans-3-latin-700-normal.woff2", 700),
    ff("Newsreader", "newsreader/files/newsreader-latin-400-normal.woff2", 400),
])

CSS = FONTS + """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:HPX;overflow:hidden}
.s{width:1080px;height:HPX;padding:84px 88px;display:flex;flex-direction:column;position:relative}
.navy{background:#173a63;color:#fff}
.hell{background:#f4f1ec;color:#141414}
.kopf{display:flex;align-items:center;gap:18px}
.kopf svg{width:84px;height:84px}
.marke{font:900 54px/1 'Playfair Display';letter-spacing:-.5px}
.marke i{font-style:normal;color:#7fa9dc}
.hell .marke i{color:#173a63}
.rubrik{font:700 30px/1 'Source Sans 3';letter-spacing:5px;text-transform:uppercase;color:#7fa9dc;margin-top:auto}
.hell .rubrik{color:#173a63}
.titel{font:700 TSIZEpx/1.12 'Playfair Display';margin-top:28px}
.fuss{margin-top:56px;display:flex;justify-content:space-between;align-items:flex-end;font:600 28px/1.3 'Source Sans 3';color:#b8cde4}
.fuss b{font:700 44px/1 'Source Sans 3';color:#fff}
.h{font:700 30px/1 'Source Sans 3';letter-spacing:5px;text-transform:uppercase;color:#173a63;border-top:6px solid #173a63;padding-top:28px;margin-top:64px}
ul{list-style:none;margin-top:40px}
li{font:400 42px/1.32 'Newsreader';padding-left:56px;position:relative;margin-bottom:34px}
li:before{content:'→';position:absolute;left:0;font:700 40px/1.3 'Source Sans 3';color:#173a63}
p.t{font:400 43px/1.38 'Newsreader';margin-top:40px}
p.t+p.t{margin-top:26px}
.hinweis{margin-top:auto;font:600 26px/1.3 'Source Sans 3';color:#5b6573}
.seite{position:absolute;right:88px;bottom:72px;font:600 26px/1 'Source Sans 3';color:#5b6573}
.navy .seite{color:#b8cde4}
.cta{margin:auto 0;text-align:left}
.cta .k{font:700 30px/1 'Source Sans 3';letter-spacing:5px;text-transform:uppercase;color:#7fa9dc}
.cta .g{font:700 92px/1.08 'Playfair Display';margin-top:30px}
.cta .l{font:600 40px/1.3 'Source Sans 3';color:#b8cde4;margin-top:36px}
.claim{font:400 30px/1.35 'Newsreader';font-style:normal;color:#b8cde4;max-width:760px}
.story{padding:150px 88px 520px}
"""

def kopf(navy=True):
    return f"<div class='kopf'>{LOGO if navy else LOGO_NAVY}<div class='marke'>Greifbar<i>.</i></div></div>"

def page(body, h=1350, tsize=88):
    return f"<html><head><meta charset='utf-8'><style>{CSS.replace('HPX', str(h)+'px').replace('TSIZE', str(tsize))}</style></head><body>{body}</body></html>"

import base64
KARTE = "data:image/jpeg;base64," + base64.b64encode((pathlib.Path(__file__).resolve().parent / "assets/dach-karte.jpg").read_bytes()).decode()

WR_CSS = """
.wr{background:rgb(1,31,78);color:#fff;overflow:hidden}
.wr .karte{position:absolute;left:50%;transform:translateX(-50%);background:url('KARTE') center/contain no-repeat;}
.wr .kopfzeile{position:relative;z-index:2}
.wr .wt{font:700 112px/1 'Playfair Display';letter-spacing:-1px}
.wr .wn{font:600 40px/1.2 'Source Sans 3';color:#b8cde4;margin-top:22px;letter-spacing:.5px}
.wr .wn b{color:#fff;font-weight:700}
.wr .ecke{position:absolute;right:64px;bottom:56px;z-index:2;display:flex;align-items:center;gap:14px}
.wr .ecke svg{width:72px;height:72px}
.wr .ecke .marke{font:900 50px/1 'Playfair Display';color:#fff}
.wr .ecke .marke i{font-style:normal;color:#7fa9dc}
""".replace("KARTE", KARTE)

def wr_titel(a, h):
    # Titelbild Wochenrueckblick: Karte DACH, oben Titel + Nummer/Zeitraum, Logo unten rechts
    oben = 120 if h > 1400 else 84
    karte_top, karte_h = (480, 1150) if h > 1400 else (300, 940)
    return f"""<style>{WR_CSS}</style><div class='s wr' style='height:{h}px;padding:{oben}px 72px'>
      <div class='karte' style='top:{karte_top}px;height:{karte_h}px;width:{round(karte_h*1122/1402)}px'></div>
      <div class='kopfzeile'><div class='wt'>Wochenrückblick</div>
      <div class='wn'><b>Nr. {a['nr']}</b> · {a['zeitraum']}</div></div>
      <div class='ecke'>{LOGO}<div class='marke'>Greifbar<i>.</i></div></div></div>"""

def slides(a):
    n = 4
    if a.get('nr'):
        rest = slides({**a, 'nr': None})
        return [(page(wr_titel(a, 1350)), 1350)] + rest[1:4] + [(page(wr_titel(a, 1920), 1920), 1920)]
    s1 = f"""<div class='s navy'>{kopf()}<div class='rubrik'>{a['rubrik']}</div><div class='titel'>{a['titel']}</div>
      <div class='fuss'><span class='claim'>Robotik-Nachrichten aus Deutschland, Österreich und der Schweiz</span><b>→</b></div></div>"""
    s2 = f"""<div class='s hell'>{kopf(False)}<div class='h'>Die Fakten</div><ul>{''.join(f'<li>{x}</li>' for x in a['fakten'])}</ul>
      <div class='hinweis'>{a.get('hinweis','')}</div><div class='seite'>2/{n}</div></div>"""
    s3 = f"""<div class='s hell'>{kopf(False)}<div class='h'>Warum das wichtig ist</div>{''.join(f"<p class='t'>{x}</p>" for x in a['warum'])}
      <div class='hinweis'></div><div class='seite'>3/{n}</div></div>"""
    s4 = f"""<div class='s navy'>{kopf()}<div class='cta'><div class='k'>Ganzer Artikel</div><div class='g'>greifbar.eu</div>
      <div class='l'>Link in der Bio</div></div><div class='claim'>Robotik-Nachrichten aus Deutschland, Österreich und der Schweiz</div><div class='seite'>4/{n}</div></div>"""
    story = f"""<div class='s navy story' style='height:1920px'>{kopf()}<div class='rubrik'>{a['rubrik']}</div><div class='titel'>{a['titel']}</div>
      <div class='fuss'><span class='claim'>Neu auf greifbar.eu</span></div></div>"""
    return [(page(s1, tsize=a.get('tsize', 88)), 1350), (page(s2), 1350), (page(s3), 1350), (page(s4), 1350), (page(story, 1920, a.get('tsize', 88)), 1920)]

def titelgroesse(t):
    n = len(t)
    return 90 if n <= 70 else 82 if n <= 90 else 76 if n <= 110 else 70

def browser(p):
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    return p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()

paket_pfad = pathlib.Path(sys.argv[1]).resolve()
a = json.loads(paket_pfad.read_text())
a.setdefault("tsize", titelgroesse(a["titel"]))
out = paket_pfad.parent
with sync_playwright() as p:
    b = browser(p)
    for i, (html, h) in enumerate(slides(a)):
        pg = b.new_page(viewport={"width": 1080, "height": h})
        pg.set_content(html)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(200)
        name = f"{i+1}.jpg" if i < 4 else "story.jpg"
        pg.screenshot(path=str(out / name), type="jpeg", quality=92)
        pg.close()
    b.close()
print("ok:", out)
