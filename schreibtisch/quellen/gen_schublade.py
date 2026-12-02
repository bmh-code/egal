#!/usr/bin/env python3
"""Großes Zusatzblatt: Dübelpositionen der Schubladenteile (Maße intern in mm)."""
import sys

OUT = sys.argv[1]
INK, DIM, BLUE, GREEN, RED = "#2b2b2b", "#555555", "#1f5f99", "#1e8449", "#c0392b"
WOOD = "#ecd2a7"
els = []
add = els.append


def f(v):
    return f"{v:g}".replace(".", ",")


def text(x, y, s, size=16, anchor="middle", fill=INK, weight="normal", rot=None):
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{r}>{s}</text>')


def rect(x, y, w, h, fill="none", stroke=INK, sw=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def line(x1, y1, x2, y2, c=INK, w=1.2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}/>')


def dot(x, y, r=9):
    add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{GREEN}" stroke="#fff" stroke-width="2"/>')


def bar_h(x, y, length, h=12):
    add(f'<rect x="{x:.1f}" y="{y - h / 2:.1f}" width="{length:.1f}" height="{h}" fill="{GREEN}" stroke="#fff" stroke-width="1.2"/>')


def dh(x1, x2, y, lab, c=BLUE, size=16):
    line(x1, y, x2, y, c, 1.4)
    for x in (x1, x2):
        line(x, y - 6, x, y + 6, c, 1.4)
    text((x1 + x2) / 2, y - 7, lab, size, "middle", c, "bold")


def dv(y1, y2, x, lab, c=BLUE, size=16):
    line(x, y1, x, y2, c, 1.4)
    for y in (y1, y2):
        line(x - 6, y, x + 6, y, c, 1.4)
    text(x + 20, (y1 + y2) / 2 + 6, lab, size, "start", c, "bold")


def ext(x1, y1, x2, y2):
    line(x1, y1, x2, y2, BLUE, 0.8, "4,3")


W, H = 1560, 1560
add(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
text(40, 46, "Schublade – Dübelpositionen (groß)", 30, "start", INK, "bold")
text(40, 74, "Je Schublade 8 Dübel 6 × 30 mm · alle Maße in cm · Höhen immer ab Unterkante des Teils · 5 Schubladen gleich", 16, "start", DIM)

# ================= FRONT =================
s = 2.0
fx, fy = 120, 240
text(fx, fy - 115, "1  Front 26,7 × 14,6 cm – Rückseite (Innenseite)", 21, "start", INK, "bold")
rect(fx, fy, 267 * s, 146 * s, WOOD)
for xl in (11.5, 237.5):            # wo die Seiten sitzen
    rect(fx + xl * s, fy + (146 - 136) * s, 18 * s, 130 * s, "none", "#8a8a8a", 1.2, "6,4")
text(fx + 267 * s / 2, fy + 146 * s / 2 + 6, "gestrichelt: hier sitzen die Seiten", 14, "middle", "#777")
holes_f = [(20.5, 36), (20.5, 106), (246.5, 36), (246.5, 106)]
for (xc, zc) in holes_f:
    dot(fx + xc * s, fy + (146 - zc) * s)
# Maße oben (von links)
for xc in (20.5, 246.5):
    ext(fx + xc * s, fy - 30, fx + xc * s, fy + (146 - 106) * s)
dh(fx, fx + 20.5 * s, fy - 30, "2,05")
dh(fx, fx + 246.5 * s, fy - 62, "24,65 cm von links")
dh(fx, fx + 267 * s, fy + 146 * s + 40, "26,7 cm")
# Höhen rechts (ab Unterkante)
xr = fx + 267 * s + 40
for zc in (36, 106):
    ext(fx + 246.5 * s, fy + (146 - zc) * s, xr + 8, fy + (146 - zc) * s)
dv(fy + 146 * s, fy + (146 - 36) * s, xr, "3,6 cm")
dv(fy + 146 * s, fy + (146 - 106) * s, xr + 90, "10,6 cm")
line(fx + 267 * s, fy + 146 * s, xr + 100, fy + 146 * s, BLUE, 0.8, "4,3")
text(xr + 20, fy + 146 * s + 30, "Höhe ab Unterkante", 14, "start", BLUE)
tx = fx + 267 * s + 290
for i, (t, c, w) in enumerate([
    ("4 Löcher in die Fläche,", GREEN, "bold"),
    ("1,2 cm tief", GREEN, "bold"),
    ("", None, ""),
    ("Die Seiten beginnen", INK, "normal"),
    ("1,15 cm vom Rand und", INK, "normal"),
    ("0,6 cm über der Unterkante", INK, "normal"),
    ("(darunter kommt der Boden).", INK, "normal"),
    ("Lochmitte = Mitte der Seite:", INK, "normal"),
    ("1,15 + 0,9 = 2,05 cm", INK, "bold"),
]):
    if c:
        text(tx, fy + 20 + i * 24, t, 16, "start", c, w)

# ================= SEITE =================
k = 1.35
sx, sy = 120, 790
text(sx, sy - 50, "2  Seite 50 × 13 cm (2 je Schublade) – Innenseite, vorne links", 21, "start", INK, "bold")
rect(sx, sy, 500 * k, 130 * k, WOOD)
line(sx, sy - 10, sx, sy + 130 * k + 10, RED, 4)
text(sx, sy + 130 * k + 60, "vorne", 15, "middle", RED, "bold")
for zc in (30, 100):
    bar_h(sx, sy + (130 - zc) * k, 19 * k * 1.6)       # Dübel in der Stirnseite
    dot(sx + 491 * k, sy + (130 - zc) * k)              # Dübel in der Fläche hinten
ext(sx + 491 * k, sy + 130 * k, sx + 491 * k, sy + 130 * k + 38)
dh(sx, sx + 491 * k, sy + 130 * k + 30, "49,1 cm von vorne (Mitte Rückstück)")
dh(sx, sx + 500 * k, sy - 22, "50 cm")
xr = sx + 500 * k + 30
for zc in (30, 100):
    ext(sx + 491 * k, sy + (130 - zc) * k, xr + 8, sy + (130 - zc) * k)
dv(sy + 130 * k, sy + (130 - 30) * k, xr, "3 cm")
dv(sy + 130 * k, sy + (130 - 100) * k, xr + 80, "10 cm")
line(sx + 500 * k, sy + 130 * k, xr + 90, sy + 130 * k, BLUE, 0.8, "4,3")
# Stirnansicht vorne
ex, ey, e = xr + 200, sy - 10, 1.35
text(ex + 9 * e, ey - 18, "Stirnseite vorne", 15, "middle", INK, "bold")
rect(ex, ey, 18 * e, 130 * e, WOOD)
for zc in (30, 100):
    add(f'<circle cx="{ex + 9 * e:.1f}" cy="{ey + (130 - zc) * e:.1f}" r="7" fill="{GREEN}" stroke="#fff" stroke-width="1.5"/>')
dh(ex, ex + 9 * e, ey + 130 * e + 26, "0,9", BLUE, 14)
text(ex + 9 * e, ey + 130 * e + 50, "mittig", 14, "middle", BLUE)
tx = ex + 60
for i, (t, c, w) in enumerate([
    ("Vorne: 2 Löcher in die", GREEN, "bold"),
    ("Stirnseite, 1,9 cm tief,", GREEN, "bold"),
    ("mittig in der Dicke (0,9 cm)", GREEN, "normal"),
    ("Hinten: 2 Löcher in die", GREEN, "bold"),
    ("Innenfläche, 1,2 cm tief", GREEN, "bold"),
    ("Höhe jeweils 3 und 10 cm", INK, "normal"),
]):
    text(tx, ey + 14 + i * 24, t, 16, "start", c, w)

# ================= RÜCKSTÜCK =================
r = 2.0
rx, ry = 120, 1170
text(rx, ry - 50, "3  Rückstück 20,8 × 13 cm", 21, "start", INK, "bold")
rect(rx, ry, 208 * r, 130 * r, WOOD)
for zc in (30, 100):
    bar_h(rx, ry + (130 - zc) * r, 19 * r * 1.2)
    bar_h(rx + 208 * r - 19 * r * 1.2, ry + (130 - zc) * r, 19 * r * 1.2)
dh(rx, rx + 208 * r, ry + 130 * r + 34, "20,8 cm")
xr = rx + 208 * r + 30
for zc in (30, 100):
    ext(rx + 208 * r, ry + (130 - zc) * r, xr + 8, ry + (130 - zc) * r)
dv(ry + 130 * r, ry + (130 - 30) * r, xr, "3 cm")
dv(ry + 130 * r, ry + (130 - 100) * r, xr + 80, "10 cm")
line(rx + 208 * r, ry + 130 * r, xr + 90, ry + 130 * r, BLUE, 0.8, "4,3")
ex, ey, e = xr + 200, ry, 2.0
text(ex + 9 * e, ey - 18, "Stirnseite", 15, "middle", INK, "bold")
rect(ex, ey, 18 * e, 130 * e, WOOD)
for zc in (30, 100):
    add(f'<circle cx="{ex + 9 * e:.1f}" cy="{ey + (130 - zc) * e:.1f}" r="8" fill="{GREEN}" stroke="#fff" stroke-width="1.5"/>')
dh(ex, ex + 9 * e, ey + 130 * e + 26, "0,9", BLUE, 14)
text(ex + 9 * e, ey + 130 * e + 50, "mittig", 14, "middle", BLUE)
tx = ex + 80
for i, (t, c, w) in enumerate([
    ("Beide Stirnseiten je 2 Löcher,", GREEN, "bold"),
    ("1,9 cm tief,", GREEN, "bold"),
    ("mittig in der Dicke (0,9 cm),", GREEN, "normal"),
    ("Höhe 3 und 10 cm", INK, "normal"),
    ("", None, ""),
    ("Tipp: erst Seiten und Rückstück", DIM, "normal"),
    ("bohren, dann mit den Markier-", DIM, "normal"),
    ("spitzen auf die Front übertragen.", DIM, "normal"),
]):
    if c:
        text(tx, ey + 14 + i * 24, t, 16, "start", c, w)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">\n'
       + "\n".join(els) + "\n</svg>\n")
open(OUT, "w", encoding="utf-8").write(svg)
print("geschrieben:", OUT)
