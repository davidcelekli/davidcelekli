"""Draw the profile README's SVGs. Text becomes outlines, so it looks the same on every machine.

python3 tools/make_assets.py --fonts <folder with the two woff2 files>
Fonts: Bricolage Grotesque and Figtree (both SIL Open Font License 1.1). Needs fonttools and brotli.
"""
import argparse
import re
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ap = argparse.ArgumentParser()
ap.add_argument("--fonts", required=True)
FONTS = Path(ap.parse_args().fonts)
OUT = Path(__file__).resolve().parent.parent / "assets"
FILES = {"display": "bricolage-grotesque", "text": "figtree"}
cache = {}
glyph_ids = {}  # outline -> id, so each letter is stored once per file


def font(family, weight):
    if (family, weight) not in cache:
        f = TTFont(FONTS / f"{FILES[family]}-latin-normal-400-600.woff2")
        for table in ("GPOS", "GSUB", "GDEF"):  # layout tables aren't used here
            if table in f:
                del f[table]
        f = instantiateVariableFont(f, {"wght": weight})
        cache[family, weight] = (f, f.getGlyphSet(), f.getBestCmap(), f["hmtx"])
    return cache[family, weight]


def text(x, y, s, size, fill, family="text", weight=400, anchor="start", track=0.0):
    """One line of text as a single path, and its width."""
    pen_x, parts = 0.0, []
    for ch in s:
        fam = family if ord(ch) in font(family, weight)[2] else "display"
        _, glyphs, cmap, hmtx = font(fam, weight)
        name = cmap[ord(ch)]
        pen = SVGPathPen(glyphs)
        glyphs[name].draw(pen)
        if pen.getCommands():
            d = re.sub(r"-?\d+\.\d+", lambda m: str(round(float(m[0]))), pen.getCommands())
            parts.append((pen_x, glyph_ids.setdefault(d, f"g{len(glyph_ids)}")))
        pen_x += hmtx[name][0] + track * 1000
    k = size / 1000
    width = pen_x * k
    x0 = x - (width if anchor == "end" else width / 2 if anchor == "middle" else 0)
    body = "".join(f'<use href="#{g}" x="{px:.0f}"/>' for px, g in parts)
    return f'<g fill="{fill}" transform="translate({x0:.1f} {y}) scale({k:.4f} {-k:.4f})">{body}</g>', width


def svg(name, w, h, label, parts):
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><title>{label}</title>'
    body = "".join(parts)
    used = set(re.findall(r'href="#(g\d+)"', body))
    defs = "".join(f'<path id="{g}" d="{d}"/>' for d, g in glyph_ids.items() if g in used)
    (OUT / name).write_text(f"{head}<defs>{defs}</defs>{body}</svg>\n")


GREEN, CREAM, SOFT, RULE, OCHRE = "#14432b", "#fbfaf7", "#c9d6cc", "#3d6b52", "#e2b54a"
RESULTS = [("$30M+", "revenue growth driven"), ("14+ years", "in revenue and business operations"),
           ("3 companies", "scaled from Series B to Series D"), ("10 to 5 days", "to close the books at $100M+ ARR")]
HERO = "David M. Celekli. I build the systems underneath revenue. " + "; ".join(f"{a} {b}" for a, b in RESULTS) + "."


def hero_wide():
    w, h = 1280, 400
    p = [f'<rect width="{w}" height="{h}" fill="{GREEN}"/>']
    p.append(text(64, 120, "David M. Celekli", 68, CREAM, "display", 600, track=-0.02)[0])
    p.append(text(64, 190, "I build the systems", 36, CREAM, "display", 400, track=-0.01)[0])
    p.append(text(64, 234, "underneath revenue.", 36, CREAM, "display", 400, track=-0.01)[0])
    p.append(f'<rect x="64" y="276" width="56" height="4" fill="{OCHRE}"/>')
    p.append(text(64, 318, "Revenue operations, finance and AI", 21, SOFT)[0])
    p.append(text(64, 348, "San Francisco", 21, SOFT)[0])
    x0, x1 = 700, 1216
    for i, (big, small) in enumerate(RESULTS):
        y = 56 + i * 76
        p.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="1" fill="{RULE}"/>')
        p.append(text(x0, y + 49, big, 31, CREAM, "display", 600)[0])
        p.append(text(x1, y + 47, small, 19, SOFT, anchor="end")[0])
    p.append(f'<rect x="{x0}" y="{56 + 4 * 76}" width="{x1 - x0}" height="1" fill="{RULE}"/>')
    svg("hero.svg", w, h, HERO, p)


def hero_small():
    w, h = 720, 760
    p = [f'<rect width="{w}" height="{h}" fill="{GREEN}"/>']
    p.append(text(44, 108, "David M. Celekli", 72, CREAM, "display", 600, track=-0.02)[0])
    p.append(text(44, 182, "I build the systems", 44, CREAM, "display", 400, track=-0.01)[0])
    p.append(text(44, 234, "underneath revenue.", 44, CREAM, "display", 400, track=-0.01)[0])
    p.append(f'<rect x="44" y="276" width="64" height="5" fill="{OCHRE}"/>')
    p.append(text(44, 330, "Revenue operations, finance and AI", 30, SOFT)[0])
    for i, (big, small) in enumerate(RESULTS):
        y = 372 + i * 92
        p.append(f'<rect x="44" y="{y}" width="{w - 88}" height="1.5" fill="{RULE}"/>')
        p.append(text(44, y + 41, big, 35, CREAM, "display", 600)[0])
        p.append(text(44, y + 74, small, 26, SOFT)[0])
    svg("hero-mobile.svg", w, h, HERO, p)


STAGES = [("Marketing", "and demand", ["ICP scoring", "Lead lifecycle", "Marketing performance"]),
          ("Sales and", "deal execution", ["Pipeline and forecast", "Stage conversion", "Win/loss", "Call notes to CRM"]),
          ("Contract", "to cash", ["CPQ", "Deal desk", "Contract extract", "Billing, collections"]),
          ("Delivery and", "success", ["Onboarding, support"]),
          ("Renewal and", "expansion", ["Renewals"]),
          ("Operating", "system", ["CRM data audit", "Territories", "Quota and capacity", "Dashboards", "Board deck check"])]
THEMES = {"light": dict(bg="#fbfaf7", head="#1f5a3a", headtext="#fbfaf7", ink="#1d2321", rule="#dcd8ce", soft="#4d5250", base="#e3ece5", baseink="#14432b"),
          "dark": dict(bg="#101614", head="#2a6b47", headtext="#fbfaf7", ink="#eceae3", rule="#2e3935", soft="#b3b8b1", base="#1a2b22", baseink="#d5e4d9")}
MAP = "How the RevOps skills fit together. " + " ".join(f"{a} {b}: {', '.join(s)}." for a, b, s in STAGES) + " The complete audit runs across every stage, and 270 wiki pages with 541 source notes sit underneath."


def map_wide(theme, c):
    w, h, m, gap = 1280, 520, 32, 10
    cw = (w - 2 * m - 5 * gap) / 6
    p = [f'<rect width="{w}" height="{h}" fill="{c["bg"]}"/>']
    for i, (a, b, skills) in enumerate(STAGES):
        x = m + i * (cw + gap)
        tip = 14 if i < 5 else 0
        p.append(f'<path d="M{x:.1f} 32h{cw - tip:.1f}l{tip} 38l{-tip} 38h{-(cw - tip):.1f}z" fill="{c["head"]}"/>')
        p.append(text(x + 14, 64, a, 20, c["headtext"], "display", 600)[0])
        p.append(text(x + 14, 89, b, 20, c["headtext"], "display", 600)[0])
        for j, s in enumerate(skills):
            y = 146 + j * 40
            t, tw = text(x + 2, y, s, 18, c["ink"])
            assert tw < cw - 4, (s, tw, cw)
            p.append(t)
            p.append(f'<rect x="{x:.1f}" y="{y + 13}" width="{cw:.1f}" height="1" fill="{c["rule"]}"/>')
    for k, (a, b) in enumerate([("Complete audit", "runs the skills across every stage and ranks what to fix first"), ("RevOps wiki", "270 pages and 541 source notes the skills are grounded in")]):
        y = 350 + k * 70
        p.append(f'<rect x="{m}" y="{y}" width="{w - 2 * m}" height="58" fill="{c["base"]}"/>')
        p.append(text(m + 20, y + 37, a, 22, c["baseink"], "display", 600)[0])
        p.append(text(m + 240, y + 36, b, 19, c["baseink"])[0])
    svg(f"system-{theme}.svg", w, 350 + 140 + 20, MAP, p)


def map_small(theme, c):
    w, m, y, p = 720, 32, 32, []
    for a, b, skills in STAGES:
        p.append(f'<rect x="{m}" y="{y}" width="{w - 2 * m}" height="54" fill="{c["head"]}"/>')
        p.append(text(m + 18, y + 37, f"{a} {b}", 29, c["headtext"], "display", 600)[0])
        y += 54
        for j in range(0, len(skills), 2):
            y += 46
            for k, s in enumerate(skills[j:j + 2]):
                p.append(text(m + 4 + k * 336, y, s, 28, c["ink"])[0])
        y += 34
    for a, b in [("Complete audit", "across every stage, ranks what to fix first"), ("RevOps wiki", "270 pages, 541 source notes underneath")]:
        p.append(f'<rect x="{m}" y="{y}" width="{w - 2 * m}" height="92" fill="{c["base"]}"/>')
        p.append(text(m + 18, y + 39, a, 29, c["baseink"], "display", 600)[0])
        p.append(text(m + 18, y + 73, b, 25, c["baseink"])[0])
        y += 104
    svg(f"system-{theme}-mobile.svg", w, y + 20, MAP, [f'<rect width="{w}" height="{y + 20}" fill="{c["bg"]}"/>'] + p)


OUT.mkdir(exist_ok=True)
hero_wide()
hero_small()
for name, colours in THEMES.items():
    map_wide(name, colours)
    map_small(name, colours)
