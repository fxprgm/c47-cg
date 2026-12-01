#!/usr/bin/env python3
"""Draw the R47 keyboard and the CG50 keyboard side by side, with an arrow from each R47 key
to the CG50 key that stands for it (src/plat_gint.c's keymap), as an SVG.

    python3 tools/keymap_figure.py [OUT.svg]     # default: site/assets/keymap.svg

The R47's legends are C47's own (site/data/keyboard-r47.json, from RefDB47); both keyboards
are drawn, not photographed.
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_site import KEYS  # noqa: E402  position -> {key, f, g, cg}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "site", "assets", "keymap.svg")

KW, KH, GAP = 70, 46, 10           # key size and gap of a six-key row
ROW_GAP = 26                        # room above each key for the f/g legends
PAD = 22
W6 = 6 * KW + 5 * GAP               # width of a row

# arrow colour per R47 row
ROW_COLOURS = ["#8e8e93", "#e8590c", "#f08c00", "#2f9e44", "#1c7ed6", "#7048e8", "#c2255c", "#0c8599"]


def esc(s):
    return html.escape(s, quote=True)


def r47_layout():
    """[(position or 'F1'.., x, y, w)] for the R47: softkeys, two rows of 6, five rows of 5
    (ENTER twice as wide in the first of them)."""
    keys = []
    y = PAD + ROW_GAP
    for i in range(6):
        keys.append((f"F{i + 1}", PAD + i * (KW + GAP), y, KW))
    pos = 0
    for row in range(2):
        y += KH + ROW_GAP
        for i in range(6):
            pos += 1
            keys.append((pos, PAD + i * (KW + GAP), y, KW))
    w5 = (W6 - 4 * GAP) / 5
    for row in range(5):
        y += KH + ROW_GAP
        if row == 0:                 # ENTER over two of the six columns, then 4 keys
            wE = 2 * KW + GAP
            pos += 1
            keys.append((pos, PAD, y, wE))
            for i in range(4):
                pos += 1
                keys.append((pos, PAD + wE + GAP + i * (KW + GAP), y, KW))
            continue
        for i in range(5):
            pos += 1
            keys.append((pos, PAD + i * (w5 + GAP), y, w5))
    return keys, y + KH + PAD


CG_ROWS = [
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


def cg_layout(x0):
    keys = []
    y = PAD + 8
    for row in CG_ROWS:
        n = len(row)
        w = KW if n == 6 else (W6 - 4 * GAP) / 5
        for i, lab in enumerate(row):
            keys.append((lab, x0 + PAD + i * (w + GAP), y, w))
        y += KH + 18
    return keys, y - 18 + PAD


def cg_target(pos):
    """The CG50 key (label) for an R47 position."""
    return KEYS[pos]["cg"]


def main():
    r47, h_r = r47_layout()
    gap_between = 230
    x_cg = PAD * 2 + W6 + gap_between
    cg, h_c = cg_layout(x_cg)
    width = x_cg + PAD * 2 + W6
    height = max(h_r, h_c) + 40
    cg_at = {lab: (x, y, w) for lab, x, y, w in cg}

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
           f'font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">',
           '<defs>']
    for i, c in enumerate(ROW_COLOURS):
        out.append(f'<marker id="a{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                   f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>')
    out.append('</defs>')
    # bodies
    out.append(f'<rect x="0" y="0" width="{PAD * 2 + W6}" height="{h_r}" rx="22" fill="#1e1f22"/>')
    out.append(f'<rect x="{x_cg}" y="0" width="{PAD * 2 + W6}" height="{h_c}" rx="22" fill="#2a2d33"/>')
    out.append(f'<text x="{(PAD * 2 + W6) / 2}" y="{height - 12}" fill="#888" font-size="15" '
               f'text-anchor="middle" font-weight="600">R47 (C47)</text>')
    out.append(f'<text x="{x_cg + (PAD * 2 + W6) / 2}" y="{height - 12}" fill="#888" font-size="15" '
               f'text-anchor="middle" font-weight="600">fx-CG50</text>')

    # arrows, behind the keys: from each R47 key's right edge to its CG50 key's left edge
    dots, heads = [], []
    row_of = {}
    for item, x, y, w in r47:
        row_of[item] = 0 if isinstance(item, str) else (1 if item <= 6 else 2 if item <= 12 else 3 if item <= 17
                                                         else 4 if item <= 22 else 5 if item <= 27 else 6 if item <= 32 else 7)
    for item, x, y, w in r47:
        target = item if isinstance(item, str) else cg_target(item)
        if target not in cg_at:
            continue
        tx, ty, tw = cg_at[target]
        row = row_of[item]
        c = ROW_COLOURS[row]
        x1, y1 = x + w - 4, y + KH / 2
        x2, y2 = tx - 1, ty + KH / 2
        mid = (PAD * 2 + W6 + x_cg) / 2
        out.append(f'<path d="M{x1},{y1} C{mid},{y1} {mid},{y2} {x2},{y2}" fill="none" stroke="{c}" '
                   f'stroke-width="2" stroke-opacity="0.8" />')
        dots.append(f'<circle cx="{x1}" cy="{y1}" r="3.5" fill="{c}" stroke="#1e1f22" stroke-width="1"/>')
        heads.append(f'<path d="M{x2 - 9},{y2 - 5} L{x2},{y2} L{x2 - 9},{y2 + 5} z" fill="{c}"/>')
    # R47 keys
    for item, x, y, w in r47:
        if isinstance(item, str):
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{KH}" rx="6" fill="#d8d6cf"/>')
            row_of[item] = 0
            continue
        k = KEYS[item]
        row = 1 if item <= 6 else 2 if item <= 12 else 3 if item <= 17 else 4 if item <= 22 else 5 if item <= 27 else 6 if item <= 32 else 7
        row_of[item] = row
        fill = "#e2a33b" if k["key"] == "f" else "#3c8fd0" if k["key"] == "g" else "#3b3d42"
        fg = "#1e1f22" if k["key"] in ("f", "g") else "#f2f2f0"
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{KH}" rx="6" fill="{fill}"/>')
        out.append(f'<text x="{x + w / 2}" y="{y + KH / 2 + 6}" fill="{fg}" font-size="17" font-weight="600" '
                   f'text-anchor="middle">{esc(k["key"])}</text>')
        if k["f"]:
            out.append(f'<text x="{x + 3}" y="{y - 6}" fill="#f0a043" font-size="11" font-weight="600">{esc(k["f"])}</text>')
        if k["g"]:
            out.append(f'<text x="{x + w - 3}" y="{y - 6}" fill="#6fb2e6" font-size="11" font-weight="600" '
                       f'text-anchor="end">{esc(k["g"])}</text>')

    # CG50 keys
    for lab, x, y, w in cg:
        fill = {"SHIFT": "#c9a227", "ALPHA": "#c0392b"}.get(lab, "#d8d6cf" if lab.startswith("F") and len(lab) == 2 else "#3f434a")
        fg = "#1e1f22" if lab in ("SHIFT",) or (lab.startswith("F") and len(lab) == 2) else "#f4f4f2"
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{KH}" rx="7" fill="{fill}"/>')
        out.append(f'<text x="{x + w / 2}" y="{y + KH / 2 + 6}" fill="{fg}" font-size="17" font-weight="600" '
                   f'text-anchor="middle">{esc(lab)}</text>')

    out.extend(dots)
    out.extend(heads)
    out.append('</svg>')
    open(OUT, "w", encoding="utf-8").write("\n".join(out))
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
