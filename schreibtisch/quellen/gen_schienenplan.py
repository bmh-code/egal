#!/usr/bin/env python3
"""Zusatzblatt: Lage der Kugelauszüge (Korpusschienen) – Maße in mm intern, Beschriftung in cm."""
import sys

OUT = sys.argv[1]
INK, DIM, GREY = "#2b2b2b", "#555555", "#8a8a8a"
RED, BLUE, GREEN = "#c0392b", "#2471a3", "#1e8449"
WOOD, WOOD2, BOARD, RAIL = "#ecd2a7", "#e0bb84", "#d9b27c", "#9aa3ab"
els = []
add = els.append


def f(v):
    return f"{v:g}".replace(".", ",")


def text(x, y, s, size=12, anchor="start", fill=INK, weight="normal", italic=False, rot=None):
    st = ' font-style="italic"' if italic else ""
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{st}{r}>{s}</text>')


def rect(x, y, w, h, fill="none", stroke=INK, sw=1.2, dash=None, op=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' fill-opacity="{op}"' if op is not None else ""
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"{o} stroke="{stroke}" stroke-width="{sw}"{d}/>')


def line(x1, y1, x2, y2, stroke=INK, sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def dim_v(y1, y2, x, label, size=10, color=DIM):
    line(x, y1, x, y2, color, 1)
    for y in (y1, y2):
        line(x - 3, y, x + 3, y, color, 1)
    text(x - 5, (y1 + y2) / 2, label, size, "middle", color, rot=-90)


def dim_h(x1, x2, y, label, size=10, color=DIM):
    line(x1, y, x2, y, color, 1)
    for x in (x1, x2):
        line(x, y - 3, x, y + 3, color, 1)
    text((x1 + x2) / 2, y - 4, label, size, "middle", color)


W, H = 1560, 1000
add(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
text(40, 44, "Zusatzblatt – Kugelauszüge: Lage der Schienen", 26, weight="bold")
text(40, 68, "Ergänzung zum Dübelplan · Maße in cm, ab Unterkante der Platte · Schiene 50 × 4,55 × 1,25 cm · Stand 23.11.2026", 14, fill="#555")
text(40, 90, "Jede Fläche so gezeichnet, wie du sie aus dem jeweiligen Schrank siehst. Die rote Linie markiert immer die Vorderkante.", 13, weight="bold")

s = 0.55
D = 590
RAIL_H, RAIL_L, SETBACK = 45.5, 500, 18
BOTTOMS = [89, 257, 425, 593]            # Unterkante der Schienen (mm)
BASE = 610                               # y der Unterkante (Fußboden)


def Y(h):
    return BASE - h * s


def panel(x0, title, plate_h, front_right, rails, boards, top_strip):
    text(x0 + D * s / 2, Y(plate_h) - 34, title, 13, "middle", INK, "bold")
    rect(x0, Y(plate_h), D * s, plate_h * s, WOOD, INK, 1.3)
    if top_strip:
        rect(x0, Y(720), D * s, 28 * s, WOOD2, GREY, 0.8, "4,2", 0.7)

    def X(from_front, length=0):
        if front_right:
            return x0 + (D - from_front - length) * s
        return x0 + from_front * s

    for (a, b, depth_from) in boards:
        rect(X(depth_from, D - depth_from), Y(b), (D - depth_from) * s, (b - a) * s, BOARD, GREY, 0.8, "4,2", 0.6)
    for b in rails:
        rect(X(SETBACK, RAIL_L), Y(b + RAIL_H), RAIL_L * s, RAIL_H * s, RAIL, "#4d5862", 1.2)
        text(X(SETBACK, RAIL_L) + RAIL_L * s / 2, Y(b + RAIL_H / 2) + 4, f"UK {f(b / 10)} cm", 10, "middle", "#1d2a36", "bold")
    fx = x0 + D * s if front_right else x0
    line(fx, Y(plate_h), fx, BASE, RED, 3)
    text(fx + (8 if front_right else -8), BASE + 16, "vorne", 10.5, "start" if front_right else "end", RED, "bold")
    # 1,8 cm Rücksprung markieren (an der obersten Schiene)
    b = rails[-1]
    xs = X(SETBACK, 0) if not front_right else x0 + (D - SETBACK) * s
    dim_h(min(fx, xs), max(fx, xs), Y(b + RAIL_H) - 8, "1,8", 9, BLUE)


FB_L = [(189, 207, 0), (357, 375, 0), (525, 543, 0)]
FB_R = [(525, 543, 0), (21, 39, 24)]
x_positions = [75, 425, 835, 1185]
panel(x_positions[0], "Linke Seitenplatte, innen", 720, False, BOTTOMS, FB_L, True)
panel(x_positions[1], "Linke Trennplatte, linke Seite", 692, True, BOTTOMS, FB_L, False)
panel(x_positions[2], "Rechte Trennplatte, rechte Seite", 692, False, [593], FB_R, False)
panel(x_positions[3], "Rechte Seitenplatte, innen", 720, True, [593], FB_R, True)

# Höhenmaße links (Unterkanten)
xd = x_positions[0] - 16
for i, b in enumerate(BOTTOMS):
    dim_v(Y(0), Y(b), xd - i * 14, f"{f(b / 10)}", 9.5, BLUE)
text(x_positions[0] - 60, Y(0) + 34, "Maße ab Unterkante (cm)", 10, "start", BLUE)

# Trennlinie Links/Rechts
line(795, 140, 795, BASE + 20, GREY, 1, "6,4")
text(410, 128, "LINKS: 4 Schubladen", 15, "middle", INK, "bold")
text(1175, 128, "RECHTS: 1 Schublade oben", 15, "middle", INK, "bold")

# Legende / Erklärung unten
ty = BASE + 50
items = [
    ("Grau: Korpusschiene 50 × 4,55 cm. „UK“ = Unterkante ab Unterkante der Platte: 8,9 / 25,7 / 42,5 / 59,3 cm.", INK, "bold"),
    ("Trick: Die Unterkante liegt immer 5 cm über dem Boden des Fachs (3,9 / 20,7 / 37,5 / 54,3 cm) – ein 5-cm-Abstandsklotz reicht für alle Schienen.", INK, "normal"),
    ("Vorne beginnt jede Schiene 1,8 cm hinter der Vorderkante (Frontdicke). Erst in die Langlöcher schrauben, nach dem Probelauf die festen Löcher.", INK, "normal"),
    ("Gestrichelt: Fachböden bzw. Bodenbrett (nur zur Orientierung).", DIM, "normal"),
]
for t, c, w in items:
    text(40, ty, t, 12.5, "start", c, w)
    ty += 20

# Detail Schubladenseite
text(40, ty + 20, "An der Schublade (Seite 50 × 13 cm, Außenseite):", 14, "start", INK, "bold")
k = 0.9
sx0, sy0 = 60, ty + 45
rect(sx0, sy0, 500 * k, 130 * k, WOOD, INK, 1.3)
rect(sx0, sy0 + (130 - 42.25 - 45.5) * k, 500 * k, 45.5 * k, RAIL, "#4d5862", 1.2)
text(sx0 + 250 * k, sy0 + (130 - 42.25 - 22.75) * k + 4, "Schublade-Schiene 50 cm, vorne bündig mit der Innenseite der Front", 10.5, "middle", "#1d2a36", "bold")
line(sx0, sy0 - 6, sx0, sy0 + 130 * k + 6, RED, 3)
text(sx0 - 6, sy0 + 130 * k + 18, "vorne (Front)", 10.5, "start", RED, "bold")
dim_v(sy0 + 130 * k, sy0 + (130 - 42.25) * k, sx0 + 500 * k + 16, "4,2", 9.5, BLUE)
dim_v(sy0 + (130 - 42.25) * k, sy0 + (130 - 42.25 - 45.5) * k, sx0 + 500 * k + 16, "4,55", 9.5, BLUE)
dim_v(sy0, sy0 + 130 * k, sx0 + 500 * k + 40, "13 cm", 9.5, DIM)
tx = sx0 + 500 * k + 70
for i, (t, c, w) in enumerate([
    ("Schiene mittig auf der Seite: Unterkante 4,2 cm über der", INK, "normal"),
    ("Unterkante der Seite (oben bleiben ebenfalls ca. 4,2 cm).", INK, "normal"),
    ("Dann sitzt die Schublade-Schiene genau auf Höhe der", INK, "normal"),
    ("Korpusschiene: Seitenunterkante liegt 0,8 cm über dem", INK, "normal"),
    ("Fachboden (0,2 Luft + 0,6 Boden) → 0,8 + 4,2 = 5 cm.", INK, "bold"),
    ("Platz je Seite: (27 − 24,4) / 2 = 1,3 cm für die 1,25 cm breite Schiene.", DIM, "normal"),
]):
    text(tx, sy0 + 14 + i * 18, t, 12, "start", c, w)

H2 = int(sy0 + 130 * k + 40)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H2}" viewBox="0 0 {W} {H2}" font-family="DejaVu Sans, Arial, sans-serif">\n'
       + "\n".join(els).replace(f'<rect width="{W}" height="{H}" fill="#ffffff"/>', f'<rect width="{W}" height="{H2}" fill="#ffffff"/>', 1) + "\n</svg>\n")
open(OUT, "w", encoding="utf-8").write(svg)
print("geschrieben:", OUT, H2)
