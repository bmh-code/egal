#!/usr/bin/env python3
"""Zusatzblatt: Griffe an Fronten/Tür und Schienen an der Schublade (Maße intern in mm)."""
import sys

OUT = sys.argv[1]
INK, DIM, BLUE, GREEN, RED = "#2b2b2b", "#555555", "#1f5f99", "#1e8449", "#c0392b"
WOOD, RAIL, BRASS = "#ecd2a7", "#9aa3ab", "#c9a043"
els = []
add = els.append


def text(x, y, s, size=16, anchor="middle", fill=INK, weight="normal", rot=None):
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{r}>{s}</text>')


def rect(x, y, w, h, fill="none", stroke=INK, sw=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def line(x1, y1, x2, y2, c=INK, w=1.2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}/>')


def hole(x, y, r=6):
    add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{RED}" stroke-width="2.4"/>')
    line(x - r - 4, y, x + r + 4, y, RED, 1)
    line(x, y - r - 4, x, y + r + 4, RED, 1)


def dh(x1, x2, y, lab, c=BLUE, size=16):
    line(x1, y, x2, y, c, 1.4)
    for x in (x1, x2):
        line(x, y - 6, x, y + 6, c, 1.4)
    text((x1 + x2) / 2, y - 7, lab, size, "middle", c, "bold")


def dv(y1, y2, x, lab, c=BLUE, size=16):
    line(x, y1, x, y2, c, 1.4)
    for y in (y1, y2):
        line(x - 6, y, x + 6, y, c, 1.4)
    text(x + 12, (y1 + y2) / 2 + 6, lab, size, "start", c, "bold")


def ext(x1, y1, x2, y2):
    line(x1, y1, x2, y2, BLUE, 0.8, "4,3")


W, H = 1560, 990
add(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
text(40, 46, "Griffe und Schubladenschienen – wo genau?", 30, "start", INK, "bold")
text(40, 74, "Alle Maße in cm · Griffblech 9,6 × 3,3 cm · Lochabstand der Griffschrauben am eigenen Griff messen (Beispiel unten: 6,4 cm)", 16, "start", DIM)

# ================= 1 FRONT (Außenseite) =================
s = 2.0
fx, fy = 120, 200
text(fx, fy - 70, "1  Schubladenfront 26,7 × 14,6 cm – Außenseite (Ansicht von vorne)", 21, "start", INK, "bold")
rect(fx, fy, 267 * s, 146 * s, WOOD)
cx, cy = fx + 133.5 * s, fy + (146 - 73) * s
# Griffblech
rect(cx - 48 * s, cy - 16.5 * s, 96 * s, 33 * s, BRASS, "#7a5f22", 1.6)
text(cx, cy - 16.5 * s - 8, "Griffblech 9,6 × 3,3", 13, "middle", "#7a5f22")
# Mittellinien
line(cx, fy - 10, cx, fy + 146 * s + 10, "#888", 1, "8,4")
line(fx - 10, cy, fx + 267 * s + 10, cy, "#888", 1, "8,4")
# Bohrlöcher (Beispiel 6,4 cm)
for dxm in (-32, 32):
    hole(cx + dxm * s, cy)
# Maße
dh(fx, cx, fy - 30, "13,35 cm (Mitte)")
dh(fx, cx - 32 * s, fy + 146 * s + 34, "10,15")
dh(fx, cx + 32 * s, fy + 146 * s + 66, "16,55 cm von links (bei 6,4 cm Lochabstand)")
for xx in (cx - 32 * s, cx + 32 * s):
    ext(xx, cy, xx, fy + 146 * s + 66)
xr = fx + 267 * s + 30
ext(cx, cy, xr + 6, cy)
dv(fy + 146 * s, cy, xr, "7,3 cm (Mitte)")
line(fx + 267 * s, fy + 146 * s, xr + 10, fy + 146 * s, BLUE, 0.8, "4,3")
tx = xr + 190
for i, (t, c, w) in enumerate([
    ("Griff mittig auf die Front:", INK, "bold"),
    ("13,35 cm von links, 7,3 cm hoch", INK, "normal"),
    ("", None, ""),
    ("Bohrlöcher (rot) = Mitte ± halber", RED, "bold"),
    ("Lochabstand, auf 7,3 cm Höhe", RED, "normal"),
    ("Beispiel 6,4 cm → 10,15 und 16,55 cm", RED, "normal"),
    ("Beispiel 9,6 cm → 8,55 und 18,15 cm", RED, "normal"),
    ("", None, ""),
    ("Von vorne durchbohren (meist 4,5 mm),", DIM, "normal"),
    ("hinten ein Reststück gegenhalten,", DIM, "normal"),
    ("Griff von innen festschrauben.", DIM, "normal"),
    ("Pappschablone → alle 5 Griffe gleich.", DIM, "bold"),
]):
    if c:
        text(tx, fy + 10 + i * 24, t, 16, "start", c, w)

# ================= 2 SEITE mit Schiene =================
k = 1.3
sx, sy = 120, 720
text(sx, sy - 60, "2  Schubladenseite 50 × 13 cm – Außenseite, Schiene (inneres Profil)", 21, "start", INK, "bold")
rect(sx, sy, 500 * k, 130 * k, WOOD)
rect(sx, sy + (130 - 52 - 25) * k, 500 * k, 25 * k, RAIL, "#4d5862", 1.6)
text(sx + 250 * k, sy + (130 - 52 - 12.5) * k + 6, "inneres Profil 50 cm, 2,5 cm hoch", 15, "middle", "#1d2a36", "bold")
line(sx, sy - 14, sx, sy + 130 * k + 14, RED, 4)
text(sx, sy + 130 * k + 40, "vorne (hier sitzt die Front)", 15, "start", RED, "bold")
xr = sx + 500 * k + 24
dv(sy + 130 * k, sy + (130 - 52) * k, xr, "5,2 cm")
dv(sy + 130 * k, sy, xr + 110, "13 cm")
line(sx + 500 * k, sy + 130 * k, xr + 120, sy + 130 * k, BLUE, 0.8, "4,3")
dh(sx, sx + 500 * k, sy - 20, "50 cm – Schiene vorne bündig, hinten bündig")
tx = sx + 500 * k + 250
for i, (t, c, w) in enumerate([
    ("Beide Seiten gleich:", INK, "bold"),
    ("Unterkante inneres Profil 5,2 cm", INK, "normal"),
    ("über der Unterkante der Seite", INK, "normal"),
    ("Vorne bündig an der Front", INK, "normal"),
    ("Erst nur Langlöcher schrauben", GREEN, "bold"),
    ("(2-mm-Bohrer vorbohren)", GREEN, "normal"),
]):
    text(tx, sy + 14 + i * 24, t, 16, "start", c, w)

# ================= 3 TÜR =================
d = 0.62
dx0, dy0 = 1290, 150
text(dx0 - 30, dy0 - 20, "3  Tür (von vorne)", 21, "start", INK, "bold")
rect(dx0, dy0, 267 * d, 482 * d, "#f3e2c1")
for (x0, z0, w, h) in ((0, 0, 46, 482), (221, 0, 46, 482), (46, 436, 175, 46), (46, 0, 175, 46)):
    rect(dx0 + x0 * d, dy0 + (482 - z0 - h) * d, w * d, h * d, WOOD, INK, 1.2)
gx, gy = dx0 + 23 * d, dy0 + (482 - 241) * d
rect(gx - 16.5 * d, gy - 48 * d, 33 * d, 96 * d, BRASS, "#7a5f22", 1.4)
for dzm in (-32, 32):
    hole(gx, gy + dzm * d, 4)
dh(dx0, gx, dy0 + 482 * d + 30, "2,3", BLUE, 14)
dv(dy0 + 482 * d, gy, dx0 + 267 * d + 16, "24,1 cm", BLUE, 14)
line(dx0 + 23 * d, gy, dx0 + 267 * d + 22, gy, BLUE, 0.8, "4,3")
for i, (t, c, w) in enumerate([
    ("Griff senkrecht auf der", INK, "bold"),
    ("linken Leiste: 2,3 cm vom", INK, "normal"),
    ("linken Rand, Mitte 24,1 cm", INK, "normal"),
    ("über der Unterkante der Tür.", INK, "normal"),
    ("Schrauben ca. M4 × 35 mm", RED, "bold"),
    ("(Tür + Leiste = 2,8 cm)", RED, "normal"),
]):
    text(dx0 - 30, dy0 + 482 * d + 70 + i * 21, t, 13.5, "start", c, w)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">\n'
       + "\n".join(els) + "\n</svg>\n")
open(OUT, "w", encoding="utf-8").write(svg)
print("geschrieben:", OUT)
