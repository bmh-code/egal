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
text(40, 74, "Alle Maße in cm · Griffblech 8,7 × 4,0 cm · rot: Eckpunkte des Blechs", 16, "start", DIM)

# ================= 1 FRONT (Außenseite) =================
s = 2.0
fx, fy = 120, 200
text(fx, fy - 70, "1  Schubladenfront 26,7 × 14,6 cm – Außenseite (Ansicht von vorne)", 21, "start", INK, "bold")
rect(fx, fy, 267 * s, 146 * s, WOOD)
GW, GH = 87, 40                      # Griffblech (mm)
x1, x2 = 133.5 - GW / 2, 133.5 + GW / 2   # 90 .. 177
z1, z2 = 73 - GH / 2, 73 + GH / 2         # 53 .. 93
X = lambda v: fx + v * s
Z = lambda v: fy + (146 - v) * s
rect(X(x1), Z(z2), GW * s, GH * s, BRASS, "#7a5f22", 1.8)
text(X(133.5), Z(73) + 6, "Griffblech 8,7 × 4,0", 15, "middle", "#4a3a12", "bold")
for (xx, zz) in ((x1, z1), (x2, z1), (x1, z2), (x2, z2)):
    add(f'<circle cx="{X(xx):.1f}" cy="{Z(zz):.1f}" r="5" fill="{RED}"/>')
# Maße waagerecht (unten)
ext(X(x1), Z(z1), X(x1), fy + 146 * s + 40)
ext(X(x2), Z(z1), X(x2), fy + 146 * s + 72)
dh(fx, X(x1), fy + 146 * s + 40, "9,0 cm")
dh(fx, X(x2), fy + 146 * s + 72, "17,7 cm von links")
dh(fx, fx + 267 * s, fy - 24, "26,7 cm")
# Maße senkrecht (rechts)
xr = fx + 267 * s + 28
ext(X(x2), Z(z1), xr + 6, Z(z1))
ext(X(x2), Z(z2), xr + 96, Z(z2))
dv(fy + 146 * s, Z(z1), xr, "5,3")
dv(fy + 146 * s, Z(z2), xr + 90, "9,3 cm")
line(fx + 267 * s, fy + 146 * s, xr + 100, fy + 146 * s, BLUE, 0.8, "4,3")
text(xr, fy + 146 * s + 26, "von unten", 14, "start", BLUE)
tx = xr + 210
for i, (t, c, w) in enumerate([
    ("Eckpunkte des Blechs (rot):", INK, "bold"),
    ("unten links   9,0 / 5,3 cm", RED, "bold"),
    ("unten rechts  17,7 / 5,3 cm", RED, "bold"),
    ("oben links    9,0 / 9,3 cm", RED, "bold"),
    ("oben rechts   17,7 / 9,3 cm", RED, "bold"),
    ("(von links / von unten)", DIM, "normal"),
    ("", None, ""),
    ("Rundum gleich: links/rechts 9,0 cm,", INK, "normal"),
    ("oben/unten 5,3 cm bis zum Rand", INK, "normal"),
    ("", None, ""),
    ("Rechteck anzeichnen, Griff hineinlegen,", DIM, "normal"),
    ("Bohrpunkte durch die Löcher markieren.", DIM, "normal"),
]):
    if c:
        text(tx, fy + 4 + i * 23, t, 15.5, "start", c, w)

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
dx0, dy0 = 1262, 150
text(dx0 - 30, dy0 - 20, "3  Tür (von vorne)", 21, "start", INK, "bold")
rect(dx0, dy0, 267 * d, 482 * d, "#f3e2c1")
for (x0, z0, w, h) in ((0, 0, 46, 482), (221, 0, 46, 482), (46, 436, 175, 46), (46, 0, 175, 46)):
    rect(dx0 + x0 * d, dy0 + (482 - z0 - h) * d, w * d, h * d, WOOD, INK, 1.2)
gx, gy = dx0 + 23 * d, dy0 + (482 - 241) * d
rect(gx - 20 * d, gy - 43.5 * d, 40 * d, 87 * d, BRASS, "#7a5f22", 1.4)
for (xx, yy) in ((gx - 20 * d, gy - 43.5 * d), (gx + 20 * d, gy - 43.5 * d), (gx - 20 * d, gy + 43.5 * d), (gx + 20 * d, gy + 43.5 * d)):
    add(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="3" fill="{RED}"/>')
dv(dy0 + 482 * d, gy + 43.5 * d, dx0 + 267 * d + 16, "19,75", BLUE, 13)
dv(dy0 + 482 * d, gy - 43.5 * d, dx0 + 267 * d + 56, "28,45", BLUE, 13)
line(gx + 20 * d, gy + 43.5 * d, dx0 + 267 * d + 22, gy + 43.5 * d, BLUE, 0.8, "4,3")
line(gx + 20 * d, gy - 43.5 * d, dx0 + 267 * d + 62, gy - 43.5 * d, BLUE, 0.8, "4,3")
for i, (t, c, w) in enumerate([
    ("Griff senkrecht auf der linken", INK, "bold"),
    ("Leiste (4,6 cm breit), mittig:", INK, "normal"),
    ("Ecken 0,3 / 19,75 · 4,3 / 19,75", RED, "bold"),
    ("      0,3 / 28,45 · 4,3 / 28,45 cm", RED, "bold"),
    ("(vom linken Türrand / von unten)", DIM, "normal"),
    ("Nur 0,3 cm Rand je Seite – vorher", DIM, "normal"),
    ("auflegen und ansehen.", DIM, "normal"),
    ("Schrauben ca. M4 × 35 mm", RED, "bold"),
]):
    text(dx0 - 30, dy0 + 482 * d + 70 + i * 21, t, 13.5, "start", c, w)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">\n'
       + "\n".join(els) + "\n</svg>\n")
open(OUT, "w", encoding="utf-8").write(svg)
print("geschrieben:", OUT)
