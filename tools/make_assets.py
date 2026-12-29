"""Draw the profile README's SVGs. Text becomes outlines, so it looks the same on every machine.

python3 tools/make_assets.py --fonts <folder with the two woff2 files>
Fonts: Bricolage Grotesque and Figtree (both SIL Open Font License 1.1). Needs fonttools and brotli.
"""
import argparse
import json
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


def drawing(w, h, label, parts):
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><title>{label}</title>'
    body = "".join(parts)
    used = set(re.findall(r'href="#(g\d+)"', body))
    defs = "".join(f'<path id="{g}" d="{d}"/>' for d, g in glyph_ids.items() if g in used)
    return f"{head}<defs>{defs}</defs>{body}</svg>\n"


def svg(name, w, h, label, parts):
    (OUT / name).write_text(drawing(w, h, label, parts))


GREEN, CREAM, SOFT, RULE, OCHRE = "#14432b", "#fbfaf7", "#c9d6cc", "#3d6b52", "#e2b54a"
# Evidence, not counts that change daily: each figure is a published result or a size that the update check tracks.
RESULTS = [("+10.5 of 300", "held-out gain, 95% CI 5.5–16.5"), ("90.9%", "judge self-agreement, order swapped"),
           ("23 agent skills", "grounded in a sourced wiki"), ("147 questions", "in an open metrics benchmark")]
ROLE = ("AI-native revenue operations", "and systems professional.")
METHOD = "Pre-registered evals, held-out tests, blind judges"
HERO = (f"David M. Celekli. {ROLE[0]} {ROLE[1]} {METHOD}. "
        + "; ".join(f"{a} {b}" for a, b in RESULTS) + ".")


def fits(width, room, what):
    if width > room:
        raise SystemExit(f"{what} is {width:.0f}px wide, {room}px available")


def hero_wide():
    w, h = 1280, 400
    p = [f'<rect width="{w}" height="{h}" fill="{GREEN}"/>']
    p.append(text(64, 120, "David M. Celekli", 68, CREAM, "display", 600, track=-0.02)[0])
    for i, line in enumerate(ROLE):
        part, width = text(64, 186 + i * 42, line, 33, CREAM, "display", 400, track=-0.01)
        fits(width, 600, line)
        p.append(part)
    p.append(f'<rect x="64" y="272" width="56" height="4" fill="{OCHRE}"/>')
    part, width = text(64, 314, METHOD, 21, SOFT)
    fits(width, 600, METHOD)
    p.append(part)
    p.append(text(64, 344, "San Francisco", 21, SOFT)[0])
    x0, x1 = 700, 1216
    for i, (big, small) in enumerate(RESULTS):
        y = 56 + i * 76
        p.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="1" fill="{RULE}"/>')
        b, bw = text(x0, y + 49, big, 31, CREAM, "display", 600)
        sm, sw = text(x1, y + 47, small, 19, SOFT, anchor="end")
        fits(bw + sw + 24, x1 - x0, big)
        p += [b, sm]
    p.append(f'<rect x="{x0}" y="{56 + 4 * 76}" width="{x1 - x0}" height="1" fill="{RULE}"/>')
    svg("hero.svg", w, h, HERO, p)


def hero_small():
    w, h = 720, 760
    p = [f'<rect width="{w}" height="{h}" fill="{GREEN}"/>']
    p.append(text(44, 108, "David M. Celekli", 72, CREAM, "display", 600, track=-0.02)[0])
    for i, line in enumerate(ROLE):
        part, width = text(44, 178 + i * 50, line, 40, CREAM, "display", 400, track=-0.01)
        fits(width, w - 88, line)
        p.append(part)
    p.append(f'<rect x="44" y="268" width="64" height="5" fill="{OCHRE}"/>')
    part, width = text(44, 322, "Pre-registered evals, blind judges", 30, SOFT)
    fits(width, w - 88, "mobile method line")
    p.append(part)
    for i, (big, small) in enumerate(RESULTS):
        y = 372 + i * 92
        p.append(f'<rect x="44" y="{y}" width="{w - 88}" height="1.5" fill="{RULE}"/>')
        p.append(text(44, y + 41, big, 35, CREAM, "display", 600)[0])
        part, width = text(44, y + 74, small, 26, SOFT)
        fits(width, w - 88, small)
        p.append(part)
    svg("hero-mobile.svg", w, h, HERO, p)


STAGES = [("Marketing", "and demand", ["ICP scoring", "Lead lifecycle", "Marketing performance", "Outbound compliance"]),
          ("Sales and", "deal execution", ["Pipeline and forecast", "Stage conversion", "Deal inspection", "Win/loss", "Partner deals", "Call notes to CRM"]),
          ("Contract", "to cash", ["CPQ", "Deal desk", "Contract extract", "Billing, collections"]),
          ("Delivery and", "success", ["Onboarding, support", "Feedback themes"]),
          ("Renewal and", "expansion", ["Renewals", "Account plays"]),
          ("Operating", "system", ["CRM data audit", "Territories", "Quota and capacity", "Dashboards", "Board deck check"])]
THEMES = {"light": dict(bg="#fbfaf7", head="#1f5a3a", headtext="#fbfaf7", ink="#1d2321", rule="#dcd8ce", soft="#4d5250", base="#e3ece5", baseink="#14432b"),
          "dark": dict(bg="#101614", head="#2a6b47", headtext="#fbfaf7", ink="#eceae3", rule="#2e3935", soft="#b3b8b1", base="#1a2b22", baseink="#d5e4d9")}
MAP = "How the RevOps skills fit together. " + " ".join(f"{a} {b}: {', '.join(s)}." for a, b, s in STAGES) + " The complete audit runs across every stage, and 359 wiki pages with 758 source notes sit underneath."


# The five link boxes under the hero. Each image is a fifth of the width; the gaps are drawn inside it, so the row's
# outer edges line up with the hero. (file, words on a computer, words on a phone, has a count)
BOXES = [("website", "davidcelekli.com", "Website", False), ("linkedin", "LinkedIn", "LinkedIn", False),
         ("wiki", "RevOps wiki", "Wiki", False), ("merged", "Merged upstream", "Merged", True),
         ("open", "Open upstream", "Open", True)]
RUST, LEAF = "#b5542f", "#1f5a3a"


def digits():
    """Outlines and widths of 0-9, so the daily job can write a count without any fonts."""
    _, glyphs, cmap, hmtx = font("text", 600)
    out = {}
    for ch in "0123456789":
        pen = SVGPathPen(glyphs)
        glyphs[cmap[ord(ch)]].draw(pen)
        out[ch] = [re.sub(r"-?\d+\.\d+", lambda m: str(round(float(m[0]))), pen.getCommands()), hmtx[cmap[ord(ch)]][0]]
    return out


def boxes():
    """Link boxes go to assets/. The two with counts go to tools/count_boxes.json, which update_contributions.py fills in."""
    counted = {"digits": digits(), "boxes": {}}
    for small in (False, True):
        slot, h, gap = (100, 70, 5) if small else (210, 44, 8)
        box = (5 * slot - 4 * gap) / 5
        for i, (name, wide_words, small_words, count) in enumerate(BOXES):
            file, words = f"box-{name}{'-mobile' if small else ''}.svg", small_words if small else wide_words
            x = i * (box + gap - slot)
            p = [f'<rect x="{x:.1f}" width="{box:.1f}" height="{h}" fill="{LEAF}"/>']
            if not count:
                p.append(text(x + box / 2, 41 if small else 28, words, 19 if small else 17, CREAM, weight=600, anchor="middle")[0])
                svg(file, slot, h, words, p)
                continue
            fill = RUST if name == "merged" else GREEN
            if small:
                p.append(f'<rect x="{x:.1f}" width="{box:.1f}" height="38" fill="{fill}"/>')
                p.append(text(x + box / 2, 59, words, 17, CREAM, weight=600, anchor="middle")[0])
                at = [x + box / 2, 27, 23]
            else:
                side = 50
                p.append(f'<rect x="{x + box - side:.1f}" width="{side}" height="{h}" fill="{fill}"/>')
                p.append(text(x + (box - side) / 2, 28, words, 17, CREAM, weight=600, anchor="middle")[0])
                at = [x + box - side / 2, 28, 18]
            counted["boxes"][file] = {"count": name, "x": round(at[0], 1), "y": at[1], "size": at[2], "fill": CREAM,
                                      "svg": drawing(slot, h, f"{words}: NUMBER", [*p, "<!-- count -->"])}
    (OUT.parent / "tools" / "count_boxes.json").write_text(json.dumps(counted, indent=1) + "\n")


def map_wide(theme, c):
    below = 150 + 40 * max(len(skills) for *_, skills in STAGES)  # the bands start under the longest column
    w, h, m, gap = 1280, below + 160, 32, 10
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
    for k, (a, b) in enumerate([("Complete audit", "runs the skills across every stage and ranks what to fix first"), ("RevOps wiki", "359 pages and 758 source notes the skills are grounded in")]):
        y = below + k * 70
        p.append(f'<rect x="{m}" y="{y}" width="{w - 2 * m}" height="58" fill="{c["base"]}"/>')
        p.append(text(m + 20, y + 37, a, 22, c["baseink"], "display", 600)[0])
        p.append(text(m + 240, y + 36, b, 19, c["baseink"])[0])
    svg(f"system-{theme}.svg", w, h, MAP, p)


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
    for a, b in [("Complete audit", "across every stage, ranks what to fix first"), ("RevOps wiki", "359 pages, 758 source notes underneath")]:
        p.append(f'<rect x="{m}" y="{y}" width="{w - 2 * m}" height="92" fill="{c["base"]}"/>')
        p.append(text(m + 18, y + 39, a, 29, c["baseink"], "display", 600)[0])
        p.append(text(m + 18, y + 73, b, 25, c["baseink"])[0])
        y += 104
    svg(f"system-{theme}-mobile.svg", w, y + 20, MAP, [f'<rect width="{w}" height="{y + 20}" fill="{c["bg"]}"/>'] + p)


# The four project cards, in light and dark, wide and narrow. One accent rule draws in once when the image loads;
# with reduced motion it is simply there. Text is outlines, so the alt text carries the words for screen readers and crawlers.
CARDS = [("skills", "Agent skills", ["23 agent skills and a complete audit", "Read your exports, show the evidence"], "MIT", "#b5542f"),
         ("wiki", "RevOps wiki", ["359 wiki pages, 758 source notes", "Definitions an agent can be held to"], "Sourced", "#1f5a3a"),
         ("tools", "Live tools", ["3 MCP servers with 42 read-only tools", "Calculators, demos, an Ask box"], "Live", "#2f6f9f"),
         ("evals", "Evals", ["147 questions in a metrics benchmark", "Plans committed before any result"], "Open", "#8a6d1f")]
CARD_THEMES = {"light": dict(bg="#fbfaf7", ink="#1d2321", soft="#4d5250", rule="#dcd8ce"),
               "dark": dict(bg="#151b19", ink="#eceae3", soft="#b3b8b1", rule="#2e3935")}
CARD_STYLE = ("<style>.draw{transform-box:fill-box;transform-origin:left;animation:draw .9s cubic-bezier(.23,1,.32,1) .15s both}"
              "@keyframes draw{from{transform:scaleX(0)}}"
              "@media (prefers-reduced-motion:reduce){.draw{animation:none}}</style>")


def card(key, title, lines, tag, accent, theme, c, small):
    w, h = (600, 300)
    p = [CARD_STYLE, f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="6" fill="{c["bg"]}" stroke="{c["rule"]}" stroke-width="2"/>']
    p.append(f'<rect class="draw" x="36" y="40" width="{w - 72}" height="5" fill="{accent}"/>')
    if small:
        p.append(text(36, 150, title, 66, c["ink"], "display", 600, track=-0.02)[0])
        p.append(text(36, 230, lines[0].split(",")[0].split(" and ")[0].split(" with ")[0], 36, c["soft"])[0])
    else:
        p.append(text(36, 120, title, 46, c["ink"], "display", 600, track=-0.015)[0])
        t, tw = text(w - 36, 118, tag, 20, accent if theme == "light" else c["ink"], weight=600, anchor="end")
        p.append(t)
        for i, line in enumerate(lines):
            t, lw = text(36, 196 + i * 44, line, 25, c["ink"] if i == 0 else c["soft"])
            assert lw < w - 72, (line, lw)
            p.append(t)
    label = f"{title}: {lines[0]}. {lines[1]}."
    svg(f"card-{key}-{theme}{'-mobile' if small else ''}.svg", w, h, label, p)


def cards():
    for key, title, lines, tag, accent in CARDS:
        for theme, c in CARD_THEMES.items():
            for small in (False, True):
                card(key, title, lines, tag, accent, theme, c, small)


OUT.mkdir(exist_ok=True)
hero_wide()
hero_small()
boxes()
for name, colours in THEMES.items():
    map_wide(name, colours)
    map_small(name, colours)
cards()
