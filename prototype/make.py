"""PROTOTYPE, throwaway. Three profile README variants: python3 prototype/make.py

Writes SVGs and prototype/index.html (flip with the bottom bar or arrow keys).
SVGs are self-contained (GitHub blocks fonts and scripts), so text is drawn as pixels.
"""

import base64
import random
import urllib.request
from pathlib import Path

OUT = Path(__file__).parent

FONT = dict(
    zip(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .,'-+%/:>$[]!Á",
        """
01110 10001 10001 11111 10001 10001 10001|11110 10001 11110 10001 10001 10001 11110
01111 10000 10000 10000 10000 10000 01111|11110 10001 10001 10001 10001 10001 11110
11111 10000 11110 10000 10000 10000 11111|11111 10000 11110 10000 10000 10000 10000
01111 10000 10000 10111 10001 10001 01111|10001 10001 11111 10001 10001 10001 10001
11111 00100 00100 00100 00100 00100 11111|00111 00010 00010 00010 00010 10010 01100
10001 10010 10100 11000 10100 10010 10001|10000 10000 10000 10000 10000 10000 11111
10001 11011 10101 10101 10001 10001 10001|10001 11001 10101 10011 10001 10001 10001
01110 10001 10001 10001 10001 10001 01110|11110 10001 10001 11110 10000 10000 10000
01110 10001 10001 10001 10101 10010 01101|11110 10001 10001 11110 10100 10010 10001
01111 10000 10000 01110 00001 00001 11110|11111 00100 00100 00100 00100 00100 00100
10001 10001 10001 10001 10001 10001 01110|10001 10001 10001 10001 10001 01010 00100
10001 10001 10001 10101 10101 10101 01010|10001 10001 01010 00100 01010 10001 10001
10001 10001 01010 00100 00100 00100 00100|11111 00001 00010 00100 01000 10000 11111
01110 10001 10011 10101 11001 10001 01110|00100 01100 00100 00100 00100 00100 01110
01110 10001 00001 00110 01000 10000 11111|11110 00001 00001 01110 00001 00001 11110
00010 00110 01010 10010 11111 00010 00010|11111 10000 11110 00001 00001 10001 01110
00110 01000 10000 11110 10001 10001 01110|11111 00001 00010 00100 01000 01000 01000
01110 10001 10001 01110 10001 10001 01110|01110 10001 10001 01111 00001 00010 01100
00000 00000 00000 00000 00000 00000 00000|00000 00000 00000 00000 00000 01100 01100
00000 00000 00000 00000 01100 00100 01000|00100 00100 01000 00000 00000 00000 00000
00000 00000 00000 11111 00000 00000 00000|00000 00100 00100 11111 00100 00100 00000
11001 11010 00010 00100 01000 01011 10011|00001 00010 00010 00100 01000 01000 10000
00000 01100 01100 00000 01100 01100 00000|10000 01000 00100 00010 00100 01000 10000
00100 01111 10100 01110 00101 11110 00100|01110 01000 01000 01000 01000 01000 01110
01110 00010 00010 00010 00010 00010 01110|00100 00100 00100 00100 00100 00000 00100
00010 00100 01110 10001 11111 10001 10001
""".replace("\n", "|").strip("|").split("|"),
    )
)


FONT["?"] = "01110 10001 00001 00010 00100 00000 00100"


def text(s, x, y, px, fill, extra=""):
    d = ""
    for i, ch in enumerate(s.upper()):
        for r, row in enumerate(FONT[ch].split()):
            for c, bit in enumerate(row):
                if bit == "1":
                    d += f"M{x + (i * 6 + c) * px} {y + r * px}h{px}v{px}h-{px}z"
    return f'<path d="{d}" fill="{fill}" {extra}/>'


def width(s, px):
    return (len(s) * 6 - 1) * px


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'


CSS = """<style>
.blink{animation:blink 2s steps(1) infinite}@keyframes blink{50%{opacity:0}}
.glow{animation:glow 3s ease-in-out infinite}@keyframes glow{50%{opacity:.45}}
.code{animation:code 4s steps(16) infinite}@keyframes code{from{transform:translateY(0)}to{transform:translateY(-64px)}}
.type{animation:type .45s steps(1) infinite}@keyframes type{50%{transform:translateY(-4px)}}
.grow{transform-box:fill-box;transform-origin:center;animation:grow 1.2s ease-out both}
@keyframes grow{from{transform:scaleX(0)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""


def svg(name, w, h, body, label):
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
        f'role="img" aria-label="{label}" shape-rendering="crispEdges">{CSS}'
        f'<clipPath id="c"><rect width="{w}" height="{h}" rx="14"/></clipPath>'
        f'<g clip-path="url(#c)">{body}</g></svg>'
    )


def window(x, y, w, h):
    """London after dark, as seen from the room on fabio.org.uk."""
    r = random.Random(23)
    out = rect(x - 8, y - 8, w + 16, h + 16, "#494a86")
    out += '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#0a1136"/><stop offset="1" stop-color="#5b3270"/></linearGradient>'
    out += rect(x, y, w, h, "url(#sky)")
    for i in range(30):
        out += rect(x + r.randrange(w - 3), y + r.randrange(h // 2), 2, 2, "#aeb9ee", f'class="glow" style="animation-delay:-{i % 7}s"')
    bx = x
    while bx < x + w:
        bw, bh = min(r.randrange(20, 38), x + w - bx), r.randrange(h // 6, h // 2)
        out += rect(bx, y + h - bh, bw, bh, "#0e0f24")
        for wy in range(y + h - bh + 7, y + h - 6, 11):
            for wx in range(bx + 5, bx + bw - 6, 9):
                if r.random() < 0.3:
                    out += rect(wx, wy, 3, 6, "#ffc97a" if r.random() < 0.75 else "#8de8ff")
        bx += bw + 2
    tx = x + int(w * 0.64)  # Canary Wharf
    out += rect(tx, y + h * 2 // 5, 34, h * 3 // 5, "#171a3c")
    for i in range(5):
        out += rect(tx + 14 - i * 3.5, y + h * 2 // 5 - 20 + i * 4, 6 + i * 7, 4, "#171a3c")
    out += rect(tx + 14, y + h * 2 // 5 - 26, 6, 6, "#ff4f6d", 'class="blink"')
    out += rect(x + w // 2 - 3, y, 6, h, "#494a86")
    return out


def developer(x, y):
    """Desk, monitor, pixel Fabio from behind, and Sonic the mini PC."""
    out = rect(x, y + 70, 270, 10, "#7a4f35") + rect(x + 14, y + 80, 8, 74, "#4a2f22") + rect(x + 248, y + 80, 8, 74, "#4a2f22")
    out += rect(x + 146, y - 10, 108, 70, "#05060f") + rect(x + 192, y + 60, 16, 10, "#05060f")
    out += f'<clipPath id="m"><rect x="{x + 152}" y="{y - 4}" width="96" height="58"/></clipPath><g clip-path="url(#m)">'
    out += rect(x + 152, y - 4, 96, 58, "#0b1030") + '<g class="code">'
    for i in range(32):
        j = i % 16
        out += rect(x + 158 + (j * 5 % 3) * 8, y + i * 4, 16 + j * 37 % 56, 2, ["#8e90ff", "#3fe0d0", "#fcae33"][j % 3])
    out += "</g></g>"
    # chair, body, curls, glasses
    out += rect(x + 52, y + 96, 80, 12, "#1c1848") + rect(x + 86, y + 108, 12, 46, "#1c1848")
    out += rect(x + 62, y + 40, 60, 58, "#2b3870") + rect(x + 70, y + 32, 44, 10, "#3c4d92")
    out += rect(x + 118, y + 56, 34, 12, "#4558a4") + rect(x + 150, y + 62, 14, 8, "#e0a784", 'class="type"')
    out += rect(x + 82, y + 22, 20, 12, "#c58a6a") + rect(x + 78, y - 8, 36, 32, "#dca27f")
    out += rect(x + 72, y - 18, 40, 22, "#2b1d17") + rect(x + 68, y - 10, 26, 32, "#2b1d17") + rect(x + 80, y - 24, 26, 8, "#2b1d17")
    out += rect(x + 100, y + 8, 18, 4, "#9a6a34") + rect(x + 114, y + 8, 4, 10, "#9a6a34")
    out += rect(x + 24, y + 50, 40, 20, "#171a2b") + rect(x + 30, y + 58, 6, 6, "#4a5cff", 'class="glow"')
    out += text("SONIC", x + 25, y + 38, 1.5, "#8e90ff")
    return out


LOGO_URL = "https://raw.githubusercontent.com/ablift/ablift/main/docs/logo.svg"
logo_src = urllib.request.urlopen(LOGO_URL).read().decode()
LOGO = logo_src[logo_src.index("<rect") : logo_src.rindex("</svg>")]


def logo(x, y, size):
    return f'<g transform="translate({x} {y}) scale({size / 64})">{LOGO}</g>'


# Real output of ablift 0.10.0: analyze examples/checkout_test.csv --method sequential
RESULTS = [("new_checkout", 17.5, 3.6, 33.5, "SIGNIFICANT", "#fcae33"), ("express_pay", 4.2, -8.6, 18.8, "NOT YET", "#d24f72")]


def forest(x, y, w, row=62):
    def at(v):
        return round(x + (v + 12) / 50 * w, 1)

    out = "".join(rect(at(0), y + i * row + 18, 2, 26, "#8e90ff") for i in range(2)) + text("0%", at(0) - 10, y + row * 2 + 2, 2, "#8e90ff")
    for i, (name, lift, lo, hi, verdict, colour) in enumerate(RESULTS):
        yy = y + i * row
        out += text(name.replace("_", " "), x, yy, 2, "#e8e9ff")
        label = f"{lift:+.1f}% {verdict}" if w > 400 else f"{lift:+.1f}%"
        out += text(label, x + w - width(label, 2), yy, 2, colour)
        out += f'<g class="grow">{rect(at(lo), yy + 28, at(hi) - at(lo), 6, colour)}{rect(at(lo), yy + 22, 4, 18, colour)}{rect(at(hi) - 4, yy + 22, 4, 18, colour)}</g>'
        out += rect(at(lift) - 7, yy + 24, 14, 14, "#fff")
    return out


def button(x, y, label, fill="#3d3fd8"):
    w = width(label, 3) + 32
    return rect(x, y, w, 45, fill) + rect(x, y + 45, w, 5, "#0a0820") + text(label, x + 16, y + 12, 3, "#fff")


NAVY = "#12102e"
SITE_ALT = "Fábio's pixel-art room at night. Walk in at fabio.org.uk"
AB_ALT = "ablift: A/B test statistics in one CLI. new_checkout +17.5% significant, express_pay +4.2% not yet"

# A: the room is the page.
svg("a-room", 840, 360,
    rect(0, 0, 840, 360, NAVY) + rect(0, 300, 840, 60, "#2a1d2c") + window(500, 40, 300, 180)
    + developer(520, 150) + text("HI, I'M FÁBIO", 40, 52, 5, "#4a5cff", 'transform="translate(4 4)"')
    + text("HI, I'M FÁBIO", 40, 52, 5, "#e8e9ff") + text("DATA SCIENTIST AT VERIFORCE", 40, 116, 2.5, "#b9bbe0")
    + button(40, 200, "ENTER MY ROOM >") + text("FABIO.ORG.UK", 40, 266, 3, "#8e90ff"), SITE_ALT)
svg("a-ablift", 840, 220,
    rect(0, 0, 840, 220, "#0b1020") + logo(32, 32, 72) + text("ABLIFT", 124, 40, 5, "#fff")
    + text("A/B TEST STATS IN ONE CLI", 32, 128, 2, "#b9bbe0") + text("FOR AGENTS AND PIPELINES", 32, 150, 2, "#b9bbe0")
    + text("$ UV TOOL INSTALL ABLIFT", 32, 184, 2, "#fcae33") + forest(390, 46, 420), AB_ALT)

# B: ablift is the headline, the site is a signpost.
svg("b-hero", 840, 440,
    rect(0, 0, 840, 440, "#0b1020") + logo(40, 36, 120) + text("ABLIFT", 188, 44, 11, "#fff")
    + text("SHOULD YOU SHIP IT? ASK THE MATHS.", 190, 138, 3, "#fcae33")
    + text("$ ABLIFT ANALYZE CHECKOUT.CSV", 40, 202, 2.5, "#8e90ff")
    + rect(40 + width("$ ABLIFT ANALYZE CHECKOUT.CSV", 2.5) + 8, 202, 11, 18, "#fff", 'class="blink"')
    + forest(40, 252, 760, 70), AB_ALT)
svg("b-site", 840, 90,
    rect(0, 0, 840, 90, NAVY) + text("BUILT BY FÁBIO", 32, 36, 3, "#e8e9ff") + button(494, 20, "FABIO.ORG.UK >"),
    "Built by Fábio. fabio.org.uk")

# C: an A/B test between the two things to click.
svg("c-title", 840, 110,
    rect(0, 0, 840, 110, NAVY) + text("HI, I'M FÁBIO. PICK AN ARM.", (840 - width("HI, I'M FÁBIO. PICK AN ARM.", 4)) / 2, 41, 4, "#e8e9ff"),
    "Hi, I'm Fábio. Pick an arm.")
svg("c-a", 410, 520,
    rect(0, 0, 410, 520, "#0b1020") + text("[A]", 28, 28, 4, "#fcae33") + logo(125, 80, 160)
    + text("ABLIFT", (410 - width("ABLIFT", 7)) / 2, 268, 7, "#fff") + forest(28, 348, 354, 54)
    + text("TEST THINGS PROPERLY >", 28, 484, 2.5, "#fcae33"), AB_ALT)
svg("c-b", 410, 520,
    rect(0, 0, 410, 520, NAVY) + text("[B]", 28, 28, 4, "#8e90ff") + window(55, 85, 300, 180)
    + rect(0, 430, 410, 90, "#2a1d2c") + developer(70, 290) + text("FABIO.ORG.UK >", 28, 484, 2.5, "#8e90ff"), SITE_ALT)


def img(name, href, w="100%"):
    data = base64.b64encode((OUT / f"{name}.svg").read_bytes()).decode()
    return f'<a href="{href}" target="_blank" style="width:{w}"><img src="data:image/svg+xml;base64,{data}" alt="{name}"></a>'


SITE, AB = "https://fabio.org.uk", "https://github.com/ablift/ablift"
links = '<p><a href="https://www.linkedin.com/in/fabio-ribeiro-brady/">LinkedIn</a> · <a href="https://finstats.fabio.org.uk">FinStats</a> · <a href="https://sonic.fabio.org.uk">Blog</a></p>'
variants = {
    "A · The room": img("a-room", SITE) + img("a-ablift", AB) + links,
    "B · The experiment": img("b-hero", AB) + "<pre>uv tool install ablift</pre>" + img("b-site", SITE) + links,
    "C · Pick an arm": img("c-title", SITE) + f'<div class="row">{img("c-a", AB, "49%")}{img("c-b", SITE, "49%")}</div>' + links,
}
sections = "".join(f'<section data-name="{n}" hidden>{h}</section>' for n, h in variants.items())
(OUT / "index.html").write_text(f"""<!doctype html><meta charset="utf-8"><title>PROTOTYPE profile README</title>
<style>body{{background:#0d1117;color:#e6edf3;font:14px system-ui;margin:0;padding:16px 16px 80px}}
section{{max-width:840px;margin:auto;text-align:center}}section>a{{display:block;margin-bottom:12px}}img{{width:100%;display:block}}
a{{color:#4493f8}}.row{{display:flex;justify-content:space-between}}pre{{background:#161b22;padding:12px;border-radius:8px;text-align:left}}
nav{{position:fixed;bottom:16px;left:50%;transform:translateX(-50%);background:#fff;color:#000;border-radius:99px;padding:6px;display:flex;gap:10px;align-items:center;white-space:nowrap;box-shadow:0 4px 20px #000a}}
nav button{{border:0;border-radius:99px;width:32px;height:32px;cursor:pointer}}</style>
{sections}<nav><button id="p">←</button><b id="l"></b><button id="n">→</button></nav>
<script>const s=[...document.querySelectorAll("section")];
let i=Math.max(0,"ABC".indexOf(new URLSearchParams(location.search).get("variant")||"A"));
function show(d){{i=(i+d+s.length)%s.length;s.forEach((e,j)=>e.hidden=j!==i);l.textContent=s[i].dataset.name;
try{{history.replaceState(0,"","?variant="+"ABC"[i])}}catch(e){{}}}}
p.onclick=()=>show(-1);n.onclick=()=>show(1);onkeydown=e=>{{if(e.key==="ArrowLeft")show(-1);if(e.key==="ArrowRight")show(1)}};show(0)</script>""")
print(OUT / "index.html")
