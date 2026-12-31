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
# A slim banner: who and what. The evidence is in the README's own text, where it can be read, searched and updated.
ROLE = ("AI-native revenue operations.", "Run by AI agents, checked with evals.")
CONTEXT = ("14+ years in revenue operations", "San Francisco")
HERO = f"David M. Celekli. {ROLE[0]} {ROLE[1]} {CONTEXT[0]}, {CONTEXT[1]}."


def fits(width, room, what):
    if width > room:
        raise SystemExit(f"{what} is {width:.0f}px wide, {room}px available")


def hero_wide():
    w, h = 1280, 260
    p = [f'<rect width="{w}" height="{h}" fill="{GREEN}"/>']
    p.append(text(64, 108, "David M. Celekli", 64, CREAM, "display", 600, track=-0.02)[0])
    for i, line in enumerate(ROLE):
        part, width = text(64, 164 + i * 40, line, 30, CREAM, "display", 400, track=-0.01)
        fits(width, 820, line)
        p.append(part)
    p.append(f'<rect x="64" y="226" width="56" height="4" fill="{OCHRE}"/>')
    for i, line in enumerate(CONTEXT):
        part, width = text(1216, 164 + i * 32, line, 21, SOFT, anchor="end")
        fits(width, 330, line)
        p.append(part)
    svg("hero.svg", w, h, HERO, p)


def hero_small():
    w, h = 720, 420
    p = [f'<rect width="{w}" height="{h}" fill="{GREEN}"/>']
    p.append(text(44, 104, "David M. Celekli", 72, CREAM, "display", 600, track=-0.02)[0])
    lines = ["AI-native revenue operations.", "Run by AI agents,", "checked with evals."]
    for i, line in enumerate(lines):
        part, width = text(44, 170 + i * 48, line, 38, CREAM, "display", 400, track=-0.01)
        fits(width, w - 88, line)
        p.append(part)
    p.append(f'<rect x="44" y="306" width="64" height="5" fill="{OCHRE}"/>')
    part, width = text(44, 362, f"{CONTEXT[0]} \u00b7 {CONTEXT[1]}", 26, SOFT)
    fits(width, w - 88, "mobile context line")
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
MAP = "How the RevOps skills fit together. " + " ".join(f"{a} {b}: {', '.join(s)}." for a, b, s in STAGES) + " The complete audit runs across every stage, and 359 wiki pages with 761 source notes sit underneath."


# The link boxes under the hero. Each image is an equal share of the width; the gaps are drawn inside it, so the row's
# outer edges line up with the hero. (file, words on a computer, words on a phone, has a count)
BOXES = [("call", "Book a call", "Book call", False), ("website", "davidcelekli.com", "Website", False), ("linkedin", "LinkedIn", "LinkedIn", False),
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
        n = len(BOXES)
        box = (n * slot - (n - 1) * gap) / n
        for i, (name, wide_words, small_words, count) in enumerate(BOXES):
            file, words = f"box-{name}{'-mobile' if small else ''}.svg", small_words if small else wide_words
            x = i * (box + gap - slot)
            call = name == "call"  # the booking box stands out in the banner's ochre
            p = [f'<rect x="{x:.1f}" width="{box:.1f}" height="{h}" fill="{OCHRE if call else LEAF}"/>']
            if not count:
                part, width = text(x + box / 2, 41 if small else 28, words, 19 if small else 17, GREEN if call else CREAM, weight=600, anchor="middle")
                fits(width, box - 8, f"{file} words")
                p.append(part)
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
    for k, (a, b) in enumerate([("Complete audit", "runs the skills across every stage and ranks what to fix first"), ("RevOps wiki", "359 pages and 761 source notes the skills are grounded in")]):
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
    for a, b in [("Complete audit", "across every stage, ranks what to fix first"), ("RevOps wiki", "359 pages, 761 source notes underneath")]:
        p.append(f'<rect x="{m}" y="{y}" width="{w - 2 * m}" height="92" fill="{c["base"]}"/>')
        p.append(text(m + 18, y + 39, a, 29, c["baseink"], "display", 600)[0])
        p.append(text(m + 18, y + 73, b, 25, c["baseink"])[0])
        y += 104
    svg(f"system-{theme}-mobile.svg", w, y + 20, MAP, [f'<rect width="{w}" height="{y + 20}" fill="{c["bg"]}"/>'] + p)


# The four project cards, in light and dark, wide and narrow. One accent rule draws in once when the image loads;
# with reduced motion it is simply there. Text is outlines, so the alt text carries the words for screen readers and crawlers.
CARDS = [("skills", "Agent skills", ["23 agent skills and a complete audit", "Read your exports, show the evidence"], "MIT", "#b5542f"),
         ("wiki", "RevOps wiki", ["359 wiki pages, 761 source notes", "Definitions an agent can be held to"], "Sourced", "#1f5a3a"),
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


# Three pictures that replace paragraphs: how the work is built, what the held-out test found, and where fixes merged.
PIC = {"light": dict(bg="#fbfaf7", ink="#1d2321", soft="#4d5250", rule="#dcd8ce", box="#eef3ef", accent="#b5542f", band="#e9e6de", grey="#9aa09c"),
       "dark": dict(bg="#151b19", ink="#eceae3", soft="#b3b8b1", rule="#2e3935", box="#1c2723", accent="#e08a5e", band="#26302c", grey="#6f7772")}
FLOW = [("Knowledge", "Wiki", ["Sourced meaning", "of each metric", "and its failures"]),
        ("Procedure", "Skills", ["Steps an agent", "follows, chosen", "for the case"]),
        ("Arithmetic", "Scripts", ["Deterministic", "code computes", "every number"]),
        ("Proof", "Evals", ["Blind grading,", "run twice, misses", "published"])]
FLOW_LABEL = "How the work is built: " + " ".join(f"{a}, {b}: {' '.join(c)}." for a, b, c in FLOW)


def flow_wide(theme, c):
    w, h, m, gap = 960, 256, 2, 34
    bw = (w - 2 * m - 3 * gap) / 4
    p = [f'<rect width="{w}" height="{h}" fill="{c["bg"]}"/>']
    for i, (step, name, lines) in enumerate(FLOW):
        x = m + i * (bw + gap)
        p.append(f'<rect x="{x:.1f}" y="2" width="{bw:.1f}" height="{h - 4}" rx="6" fill="{c["box"]}" stroke="{c["rule"]}" stroke-width="2"/>')
        p.append(text(x + 20, 42, step.upper(), 15, c["accent"], weight=600, track=0.08)[0])
        p.append(text(x + 20, 92, name, 38, c["ink"], "display", 600, track=-0.015)[0])
        for j, line in enumerate(lines):
            t, lw = text(x + 20, 146 + j * 30, line, 21, c["soft"])
            fits(lw, bw - 32, line)
            p.append(t)
        if i < 3:
            ax = x + bw + 10
            p.append(f'<path d="M{ax:.1f} {h / 2 - 11}l12 11l-12 11" fill="none" stroke="{c["accent"]}" stroke-width="4"/>')
    svg(f"flow-{theme}.svg", w, h, FLOW_LABEL, p)


def flow_small(theme, c):
    w, m, rh, gap = 720, 2, 150, 46
    h = 4 * rh + 3 * gap + 4
    p = [f'<rect width="{w}" height="{h}" fill="{c["bg"]}"/>']
    for i, (step, name, lines) in enumerate(FLOW):
        y = 2 + i * (rh + gap)
        p.append(f'<rect x="{m}" y="{y}" width="{w - 2 * m}" height="{rh}" rx="6" fill="{c["box"]}" stroke="{c["rule"]}" stroke-width="2"/>')
        p.append(text(28, y + 44, step.upper(), 20, c["accent"], weight=600, track=0.08)[0])
        p.append(text(28, y + 110, name, 52, c["ink"], "display", 600, track=-0.015)[0])
        for j, line in enumerate(lines):
            t, lw = text(w - 28, y + 46 + j * 34, line, 26, c["soft"], anchor="end")
            fits(lw, 430, line)
            p.append(t)
        if i < 3:
            ay = y + rh + 12
            p.append(f'<path d="M{w / 2 - 14} {ay}l14 14l14 -14" fill="none" stroke="{c["accent"]}" stroke-width="4"/>')
    svg(f"flow-{theme}-mobile.svg", w, h, FLOW_LABEL, p)


# Held-out test, 50 scenarios: gain over the same reports without skills, average of two blind gradings, and the noise
# (most verdicts that changed between the two gradings on one side). Source: davidc-revops bench/skills-ab/heldout-opus.
GAINS = [("These skills", 10.5, 4), ("Public pack A", 5.0, 5), ("Public pack B", 3.5, 5), ("Public pack C", -2.0, 3)]
GAINS_LABEL = ("Gain over no skills on 50 held-out scenarios, checks passed of 300: " +
               "; ".join(f"{n} {g:+.1f}, noise {k}" for n, g, k in GAINS) + ". Only these skills clear the noise.")


def gains(theme, c, small):
    w = 720 if small else 960
    left, right = (232, 120) if small else (180, 190)
    lo, hi = -6, 14
    x0, x1 = left, w - right
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    rh, top = (78, 20) if small else (62, 20)
    fs = 27 if small else 21
    h = top + len(GAINS) * rh + (112 if small else 70)
    p = [f'<rect width="{w}" height="{h}" fill="{c["bg"]}"/>']
    for i, (name, g, k) in enumerate(GAINS):
        y = top + i * rh
        mid = y + rh / 2
        ours = i == 0
        p.append(f'<rect x="{sx(-k):.1f}" y="{y + 8}" width="{sx(k) - sx(-k):.1f}" height="{rh - 16}" fill="{c["band"]}"/>')
        a, b = sorted((sx(0), sx(g)))
        p.append(f'<rect x="{a:.1f}" y="{mid - 13}" width="{b - a:.1f}" height="26" fill="{c["accent"] if ours else c["grey"]}"/>')
        t, lw = text(0, mid + fs * 0.35, name, fs, c["ink"], weight=600 if ours else 400)
        fits(lw, left - 16, name)
        p.append(t)
        vx = sx(max(g, 0)) + 10
        p.append(text(vx, mid + fs * 0.35, f"{g:+.1f}".replace("-", "\u2212"), fs, c["ink"], weight=600 if ours else 400)[0])
        if not small:
            verdict = "clears the noise" if g > k else "within the noise"
            p.append(text(w, mid + fs * 0.35, verdict, 19, c["accent"] if g > k else c["soft"], weight=600 if g > k else 400, anchor="end")[0])
    base = top + len(GAINS) * rh
    p.append(f'<rect x="{sx(0) - 1:.1f}" y="{top}" width="2" height="{base - top}" fill="{c["ink"]}"/>')
    for v in (-5, 0, 5, 10):
        p.append(text(sx(v), base + (32 if small else 26), f"{v:+d}".replace("+0", "0").replace("-", "\u2212"), fs - 4, c["soft"], anchor="middle")[0])
    note = "Shaded: noise between two blind gradings" if small else "Checks gained, of 300  \u00b7  shaded: noise between two gradings"
    t, lw = text(0 if small else sx(lo), base + (86 if small else 60), note, fs - 4, c["soft"])
    fits(lw, w - (0 if small else sx(lo)), "gains note")
    p.append(t)
    svg(f"gains-{theme}{'-mobile' if small else ''}.svg", w, h, GAINS_LABEL, p)


ORGS = ["Google DeepMind", "NVIDIA", "Microsoft", "Hugging Face", "AWS Labs", "Tencent", "LangChain", "Comet"]
POPULAR = ["claude-mem", "OmniRoute", "last30days", "ruflo", "AnythingLLM", "CowAgent"]
NAMES_LABEL = ("Merged into projects from " + ", ".join(ORGS) + ", and into projects with over 40,000 stars each: "
               + ", ".join(POPULAR) + ".")


def row_of(names, x, y, size, room, c, family="display", weight=600, gap=34):
    parts, widths = [], []
    for n in names:
        widths.append(text(0, 0, n, size, c["ink"], family, weight)[1])
    total = sum(widths) + gap * (len(names) - 1)
    fits(total, room, " ".join(names))
    for n, wd in zip(names, widths):
        parts.append(text(x, y, n, size, c["ink"], family, weight)[0])
        x += wd + gap
    return parts


def names(theme, c, small):
    if small:
        w = 720
        rows = [ORGS[:3], ORGS[3:6], ORGS[6:], POPULAR[:3], POPULAR[3:]]
        p = [f'<rect width="{w}" height="10" fill="{c["bg"]}"/>']
        y = 40
        p.append(text(0, y, "MERGED INTO", 20, c["accent"], weight=600, track=0.08)[0])
        for i, r in enumerate(rows):
            if i == 3:
                y += 34
                p.append(text(0, y + 20, "AND PROJECTS WITH 40,000+ STARS", 20, c["accent"], weight=600, track=0.08)[0])
                y += 20
            y += 56
            p += row_of(r, 0, y, 34, w, c, gap=30)
        h = y + 24
        p[0] = f'<rect width="{w}" height="{h}" fill="{c["bg"]}"/>'
        svg(f"names-{theme}-mobile.svg", w, h, NAMES_LABEL, p)
        return
    w = 960
    p = [None, f'<rect width="{w}" height="2" fill="{c["rule"]}"/>']
    p.append(text(0, 40, "MERGED INTO", 16, c["accent"], weight=600, track=0.08)[0])
    p += row_of(ORGS[:4], 0, 84, 30, w, c, gap=30)
    p += row_of(ORGS[4:], 0, 128, 30, w, c, gap=30)
    p.append(text(0, 178, "AND PROJECTS WITH OVER 40,000 STARS EACH", 16, c["accent"], weight=600, track=0.08)[0])
    p += row_of(POPULAR, 0, 218, 23, w, c, "text", 600, gap=26)
    h = 242
    p[0] = f'<rect width="{w}" height="{h}" fill="{c["bg"]}"/>'
    p.append(f'<rect y="{h - 2}" width="{w}" height="2" fill="{c["rule"]}"/>')
    svg(f"names-{theme}.svg", w, h, NAMES_LABEL, p)


OUT.mkdir(exist_ok=True)
hero_wide()
hero_small()
boxes()
for name, colours in THEMES.items():
    map_wide(name, colours)
    map_small(name, colours)
cards()
for name, colours in PIC.items():
    flow_wide(name, colours)
    flow_small(name, colours)
    for small in (False, True):
        gains(name, colours, small)
        names(name, colours, small)
