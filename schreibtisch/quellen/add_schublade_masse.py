#!/usr/bin/env python3
"""Ergänzt in duebelplan.svg (Bereich 5) die genauen Dübelpositionen der Schubladenteile."""
import sys

P = sys.argv[1]
BLUE, DIM = "#2471a3", "#555555"
els = []
add = els.append


def text(x, y, s, size=9.5, anchor="middle", fill=BLUE, weight="normal", rot=None):
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{r}>{s}</text>')


def line(x1, y1, x2, y2, c=BLUE, w=0.9, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}/>')


def dh(x1, x2, y, lab):
    line(x1, y, x2, y)
    for x in (x1, x2):
        line(x, y - 3, x, y + 3)
    text((x1 + x2) / 2, y - 3, lab)


def dv(y1, y2, x, lab):
    line(x, y1, x, y2)
    for y in (y1, y2):
        line(x - 3, y, x + 3, y)
    text(x - 4, (y1 + y2) / 2, lab, rot=-90)


# ---- Front: fx0=90, fy0=1190, Maßstab 1 px/mm, 267 x 146
fx0, fy0 = 90, 1190
for xc in (20.5, 246.5):
    line(fx0 + xc, fy0 - 9, fx0 + xc, fy0 + 146 - 36, BLUE, 0.5, "2,2")
dh(fx0, fx0 + 20.5, fy0 - 9, "2,05")
dh(fx0 + 20.5, fx0 + 246.5, fy0 - 9, "22,6 cm")
dh(fx0 + 246.5, fx0 + 267, fy0 - 9, "2,05")
dv(fy0 + 146, fy0 + 146 - 36, fx0 - 30, "3,6")
dv(fy0 + 146 - 36, fy0 + 146 - 106, fx0 - 30, "7")
line(fx0 - 33, fy0 + 146 - 106, fx0 + 20.5, fy0 + 146 - 106, BLUE, 0.5, "2,2")
line(fx0 - 33, fy0 + 146 - 36, fx0 + 20.5, fy0 + 146 - 36, BLUE, 0.5, "2,2")
text(fx0 - 46, fy0 + 146 - 60, "Höhe ab Unterkante Front: 3,6 / 10,6 cm", 9.5, "middle", BLUE, "bold", rot=-90)

# ---- Seite: sx0=400, sy0=1200, Maßstab 0,72, 500 x 130
sx0, sy0, sb = 400, 1200, 0.72
xr = sx0 + 500 * sb + 12
dv(sy0 + 130 * sb, sy0 + 100 * sb + (130 - 130) * sb - 0 + (130 - 100 - 30) * sb, xr, "")  # Platzhalter, überschrieben unten
els.pop(); els.pop(); els.pop(); els.pop()  # Platzhalter entfernen
dv(sy0 + 130 * sb, sy0 + (130 - 30) * sb, xr, "3")
dv(sy0 + (130 - 30) * sb, sy0 + (130 - 100) * sb, xr, "7")
text(xr + 14, sy0 + 130 * sb / 2, "cm ab Unterkante", 9, "middle", BLUE, rot=-90)

# ---- Rückstück: rx0=400, ry0=1440, Maßstab 1, 208 x 130
rx0, ry0 = 400, 1440
xr2 = rx0 + 208 + 12
dv(ry0 + 130, ry0 + 130 - 30, xr2, "3")
dv(ry0 + 130 - 30, ry0 + 130 - 100, xr2, "7")
text(xr2 + 14, ry0 + 65, "cm ab Unterkante", 9, "middle", BLUE, rot=-90)

# ---- Zusammenfassung (links unter der Front)
ty = 1440
for i, (t, w) in enumerate([
    ("Genaue Dübelmitten je Schublade:", "bold"),
    ("Front (Rückseite):", "bold"),
    ("  2,05 / 24,65 cm von links,", "normal"),
    ("  Höhe 3,6 / 10,6 cm, 1,2 cm tief", "normal"),
    ("Seite vorne (Stirnseite):", "bold"),
    ("  mittig in der Dicke (0,9 cm),", "normal"),
    ("  Höhe 3 / 10 cm, 1,9 cm tief", "normal"),
    ("Seite hinten (Innenfläche):", "bold"),
    ("  49,1 cm von vorne,", "normal"),
    ("  Höhe 3 / 10 cm, 1,2 cm tief", "normal"),
    ("Rückstück (beide Stirnseiten):", "bold"),
    ("  mittig in der Dicke (0,9 cm),", "normal"),
    ("  Höhe 3 / 10 cm, 1,9 cm tief", "normal"),
]):
    text(40, ty + i * 16, t, 11.5, "start", "#2b2b2b" if i == 0 else BLUE, w)

s = open(P, encoding="utf-8").read()
assert "Genaue Dübelmitten Schublade" not in s
s = s.replace("</svg>", "\n".join(els) + "\n</svg>")
open(P, "w", encoding="utf-8").write(s)
print("ok")
