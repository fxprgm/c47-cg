#!/usr/bin/env python3
"""Build the c47-cg website (site/) into build/site: static HTML for GitHub Pages.

    pip install -r site/requirements.txt
    python3 tools/build_site.py            # -> build/site/index.html, ...

Pages are Markdown files in site/pages, listed (in sections) in NAV below. Additions:

  Keys, written by their R47 meaning and shown as the CG50 key to press (with the R47 name):
    [[ENTER]]        an R47 key by its legend            -> EXE  (ENTER)
    [[f]] [[g]]      the shift keys                       -> SHIFT (f), ALPHA (g)
    [[f x!]]         an f-shifted function by its legend  -> SHIFT ln  (x!)
    [[g CPX]]        a g-shifted function                 -> ALPHA EXE (CPX)
    [[F1]]..[[F6]]   a softkey
    [[s CLSTK]]      a softkey label, as the screen shows it
    [[cg MENU]]      a CG50 key by its own label (MENU, AC/ON, ◀, ▶)
  Screens, from site/shots/png (made by tools/site_shots.py from site/shots/scripts):
    ![Caption](screen:NAME)          the whole 396x224 screen
    ![Caption](screen:NAME@stack)    cropped: status, stack, menu, top (status + stack),
                                     x (register X and a 3-row menu below it),
                                     or x0,y0,x1,y1 in pixels
  {{keyboard}} on a line of its own: the CG50 keyboard with the R47 legends.
  ::: tip ... ::: (each on its own line) around a box of Markdown; indented in a list item, one
  paragraph.
"""
import html
import json
import os
import re
import shutil
import sys

import markdown
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
OUT = os.path.join(ROOT, "build", "site")

# The navigation: sections of (page file in site/pages, title in the menu), in reading order.
NAV = [
    ("Getting started", [
        ("index.md", "Home"),
        ("keyboard.md", "The keyboard"),
        ("first-steps.md", "First steps"),
    ]),
    ("How to", [
        ("howto-decimals.md", "Choose the decimals"),
        ("howto-store.md", "Store and recall values"),
        ("howto-units.md", "Convert units"),
        ("howto-graph.md", "Graph a function"),
    ]),
]
PAGES = [p for _, pages in NAV for p in pages]

# The CG50 key for each R47 key position (1..37, row by row; src/plat_gint.c's keymap).
CG_OF_POSITION = {
    1: "X,θ,T", 2: "log", 3: "ln", 4: "sin", 5: "cos", 6: "tan",
    7: "a b/c", 8: "S⇔D", 9: "(", 10: ")", 11: "SHIFT", 12: "ALPHA",
    13: "EXE", 14: "x²", 15: "(−)", 16: "×10ˣ", 17: "DEL",
    18: "OPTN", 19: "7", 20: "8", 21: "9", 22: "÷",
    23: "▲", 24: "4", 25: "5", 26: "6", 27: "×",
    28: "▼", 29: "1", 30: "2", 31: "3", 32: "−",
    33: "EXIT", 34: "0", 35: ".", 36: "VARS", 37: "+",
}

# R47 legends in C47's own glyphs (RefDB47) that ordinary fonts lack, as plain Unicode.
GLYPH = {"√Ϳ": "√x", "ⅈ": "𝑖", "ⅈ⊚": "𝑖∠", "ⅇˣ": "eˣ", "∜Ȳ": "ˣ√y", "⇌⭡": "⇄↑", "⇌⭣": "⇄↓",
         "⎌": "UNDO", "-": "−"}

# Crop presets, in pixels of the 396x224 screen (C47's layout on the CG50: status bar 0-19,
# stack lines 20-155, three softkey rows 155-223).
CROPS = {"status": (0, 0, 396, 20), "stack": (0, 20, 396, 155), "menu": (0, 155, 396, 224),
         "top": (0, 0, 396, 155), "x": (0, 117, 396, 224)}


def legend(s):
    return GLYPH.get(s, s)


def load_keys():
    """position -> {key, f, g, cg}, and legend -> (position, layer)."""
    data = json.load(open(os.path.join(SITE, "data", "keyboard-r47.json"), encoding="utf-8"))
    keys, index = {}, {}
    pos = 0
    for row in data["rows"]:
        for k in row:
            pos += 1
            entry = {"key": legend(k["key"]), "f": legend(k.get("f", "")), "g": legend(k.get("g", "")),
                     "cg": CG_OF_POSITION[pos]}
            keys[pos] = entry
            for layer in ("key", "f", "g"):
                if entry[layer]:
                    index.setdefault((layer, entry[layer]), pos)
    return keys, index


KEYS, INDEX = load_keys()

# C47's letters in alpha mode, by R47 key position (upstream assign.c, primaryAim): A-J on the
# first two rows, K-M on x<>y CHS EEX, then N-Z on the digit rows (+ is the space)
LETTER_POS = dict(zip("ABCDEFGHIJ", range(1, 11)))
LETTER_POS.update(K=14, L=15, M=16, N=19, O=20, P=21, Q=22, R=24, S=25, T=26, U=27, V=29, W=30,
                  X=31, Y=32, Z=34)


def kbd(label, cls=""):
    return f'<kbd class="cg{(" " + cls) if cls else ""}">{html.escape(label)}</kbd>'


def r47(label, cls=""):
    return f'<span class="r47{(" " + cls) if cls else ""}">{html.escape(label)}</span>'


def render_key(spec):
    spec = spec.strip()
    if spec in ("f", "g"):
        return f'<span class="press">{kbd("SHIFT" if spec == "f" else "ALPHA", "shift-" + spec)}{r47(spec, spec)}</span>'
    if re.fullmatch(r"F[1-6]", spec):
        return f'<span class="press">{kbd(spec, "fn")}</span>'
    m = re.fullmatch(r"(f|g)\s+(F[1-6])", spec)
    if m:                            # a shifted softkey: SHIFT F2
        shift = kbd("SHIFT" if m.group(1) == "f" else "ALPHA", "shift-" + m.group(1))
        return f'<span class="press">{shift}{kbd(m.group(2), "fn")}</span>'
    m = re.fullmatch(r"a\s+([A-Za-z])", spec)
    if m:                            # a letter in alpha mode (C47's layout, not the CG50's red letters)
        return f'<span class="press">{kbd(KEYS[LETTER_POS[m.group(1).upper()]]["cg"])}{r47(m.group(1), "letter")}</span>'
    m = re.fullmatch(r"(f|g|s|cg)\s+(.+)", spec)
    if m:
        kind, name = m.group(1), m.group(2)
        if kind == "s":
            return f'<span class="softkey">{html.escape(name)}</span>'
        if kind == "cg":
            cls = {"SHIFT": "shift-f", "ALPHA": "shift-g"}.get(name, "")
            return f'<span class="press">{kbd(name, cls)}</span>'
        pos = INDEX.get((kind, legend(name)))
        if pos is None:
            sys.exit(f"unknown {kind}-shifted function: {name}")
        shift = kbd("SHIFT" if kind == "f" else "ALPHA", "shift-" + kind)
        return f'<span class="press">{shift}{kbd(KEYS[pos]["cg"])}{r47(legend(name), kind)}</span>'
    pos = INDEX.get(("key", legend(spec)))
    if pos is None:
        sys.exit(f"unknown key: {spec}")
    cg = KEYS[pos]["cg"]
    same = cg.replace("−", "-") == KEYS[pos]["key"].replace("−", "-")
    return f'<span class="press">{kbd(cg)}{"" if same else r47(KEYS[pos]["key"])}</span>'


def screen(name, crop, caption, out_img):
    src = os.path.join(SITE, "shots", "png", name + ".png")
    if not os.path.isfile(src):
        sys.exit(f"no screen {name} (site/shots/png): run tools/site_shots.py")
    box = CROPS.get(crop) if crop else (0, 0, 396, 224)
    if box is None:
        box = tuple(int(v) for v in crop.split(","))
    fname = name + (("-" + crop.replace(",", "_")) if crop else "") + ".png"
    Image.open(src).crop(box).save(os.path.join(out_img, fname))
    w, h = box[2] - box[0], box[3] - box[1]
    # at their own size (scaling by 1.5 made the pixels uneven); inline elements (styled as blocks), so a screen stays inside its list item's paragraph
    cap = f'<span class="screen-cap">{html.escape(caption)}</span>' if caption else ""
    return (f'<span class="screen"><img src="img/{fname}" width="{w}" height="{h}" '
            f'alt="{html.escape(caption or name)}">{cap}</span>')


def keyboard_html():
    """The CG50 keyboard, each key with the R47 key it is (primary, f, g)."""
    by_cg = {}
    for pos, k in KEYS.items():
        by_cg.setdefault(k["cg"], k)
    extra = {"^": "the same as sin: yˣ", "AC/ON": "the same as EXIT", ",": "f, as SHIFT",
             "→": "g, as ALPHA", "MENU": "Casio menu", "◀": "", "▶": ""}
    # the CG50's keys, in its own rows
    layout = [
        ["F1", "F2", "F3", "F4", "F5", "F6"],
        ["SHIFT", "OPTN", "VARS", "MENU", "◀", "▲"],
        ["ALPHA", "x²", "^", "EXIT", "▼", "▶"],
        ["X,θ,T", "log", "ln", "sin", "cos", "tan"],
        ["a b/c", "S⇔D", "(", ")", ",", "→"],
        ["7", "8", "9", "DEL", "AC/ON"],
        ["4", "5", "6", "×", "÷"],
        ["1", "2", "3", "+", "−"],
        ["0", ".", "×10ˣ", "(−)", "EXE"],
    ]
    out = ['<div class="keyboard">']
    for row in layout:
        out.append(f'<div class="kb-row kb-{len(row)}">')
        for cg in row:
            if cg.startswith("F") and len(cg) == 2:
                out.append(f'<div class="kb-key softkeys"><span class="kb-cg">{cg}</span>'
                           f'<span class="kb-r47">softkey</span></div>')
                continue
            k = by_cg.get(cg)
            if k is None and cg == "^":
                k = KEYS[4]
            if k is None and cg == "AC/ON":
                k = KEYS[33]
            if k is None and cg == ",":
                k = KEYS[11]
            if k is None and cg == "→":
                k = KEYS[12]
            if k is None:
                note = extra.get(cg, "")
                out.append(f'<div class="kb-key unused"><span class="kb-cg">{html.escape(cg)}</span>'
                           f'<span class="kb-note">{html.escape(note)}</span></div>')
                continue
            shift = "kb-shift-f" if k["key"] == "f" else "kb-shift-g" if k["key"] == "g" else ""
            same = cg.replace("−", "-") == k["key"].replace("−", "-")
            out.append(
                f'<div class="kb-key {shift}">'
                f'<span class="kb-fg"><span class="f">{html.escape(k["f"])}</span>'
                f'<span class="g">{html.escape(k["g"])}</span></span>'
                f'<span class="kb-cg">{html.escape(cg)}</span>'
                f'<span class="kb-r47">{"" if same else html.escape(k["key"])}</span></div>')
        out.append("</div>")
    out.append("</div>")
    return "\n".join(out)


def page(md_text, out_img):
    md_text = re.sub(r"\[\[([^\]]+)\]\]", lambda m: render_key(m.group(1)), md_text)
    md_text = re.sub(r"!\[([^\]]*)\]\(screen:([\w-]+)(?:@([\w,]+))?\)",
                     lambda m: screen(m.group(2), m.group(3), m.group(1), out_img), md_text)
    md_text = re.sub(r"^\{\{keyboard\}\}$", lambda m: keyboard_html(), md_text, flags=re.M)
    # ::: tip ... ::: boxes; indented (inside a list item), one paragraph in an inline span, so
    # the list goes on around it
    md_text = re.sub(r"^( +)::: *(\w+)\s*\n(.*?)^ +:::\s*$",
                     lambda m: f'{m.group(1)}<span class="{m.group(2)}">'
                               f'{" ".join(m.group(3).split())}</span>\n',
                     md_text, flags=re.M | re.S)
    md_text = re.sub(r"^::: *(\w+)\s*\n(.*?)^:::\s*$",
                     lambda m: f'<div class="{m.group(1)}" markdown="1">\n{m.group(2)}\n</div>',
                     md_text, flags=re.M | re.S)
    # tab_length 3: a list item's paragraphs and screens are indented by three spaces
    return markdown.markdown(md_text, extensions=["tables", "fenced_code", "attr_list", "md_in_html"],
                             tab_length=3)


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    out_img = os.path.join(OUT, "img")
    os.makedirs(out_img)
    shutil.copyfile(os.path.join(SITE, "assets", "style.css"), os.path.join(OUT, "style.css"))
    template = open(os.path.join(SITE, "assets", "template.html"), encoding="utf-8").read()
    for fname, title in PAGES:
        text = open(os.path.join(SITE, "pages", fname), encoding="utf-8").read()
        body = page(text, out_img)
        nav = []
        for section, pages in NAV:
            if not pages:
                continue
            nav.append(f'<p class="nav-section">{html.escape(section)}</p><ul>')
            for f, t in pages:
                cur = ' class="current" aria-current="page"' if f == fname else ""
                nav.append(f'<li><a href="{f[:-3]}.html"{cur}>{html.escape(t)}</a></li>')
            nav.append("</ul>")
        h1 = re.search(r"^# (.+)$", text, re.M)
        doc = (template.replace("{{title}}", html.escape(h1.group(1) if h1 else title))
               .replace("{{nav}}", "".join(nav)).replace("{{current}}", html.escape(title))
               .replace("{{body}}", body))
        with open(os.path.join(OUT, fname[:-3] + ".html"), "w", encoding="utf-8") as f:
            f.write(doc)
    # the R47 and CG50 keyboards side by side (tools/keymap_figure.py), for the keyboard page
    import subprocess
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "keymap_figure.py"),
                    os.path.join(out_img, "keymap.svg")], check=True, stdout=subprocess.DEVNULL)
    print(f"built {len(PAGES)} pages in {OUT}")


if __name__ == "__main__":
    main()
