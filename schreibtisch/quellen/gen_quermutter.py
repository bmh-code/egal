#!/usr/bin/env python3
"""Erklärblatt: Quermutter-Verbindung Verbindungsplatte – Trennplatte (intern mm)."""
import sys

OUT = sys.argv[1]
INK, DIM, BLUE, RED, GREEN = "#2b2b2b", "#555555", "#1f5f99", "#c0392b", "#1e8449"
WOOD, WOOD2, METAL, METAL2 = "#ecd2a7", "#e0bb84", "#a7b0b8", "#7d8891"
els = []
add = els.append


def text(x, y, s, size=16, anchor="middle", fill=INK, weight="normal", rot=None):
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{r}>{s}</text>')


def rect(x, y, w, h, fill="none", stroke=INK, sw=1.6, dash=None, rx=0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def line(x1, y1, x2, y2, c=INK, w=1.2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}/>')


def dv(y1, y2, x, lab, c=BLUE, size=15, left=False):
    line(x, y1, x, y2, c, 1.4)
    for y in (y1, y2):
        line(x - 6, y, x + 6, y, c, 1.4)
    text(x + (-10 if left else 10), (y1 + y2) / 2 + 5, lab, size, "end" if left else "start", c, "bold")


def dh(x1, x2, y, lab, c=BLUE, size=15):
    line(x1, y, x2, y, c, 1.4)
    for x in (x1, x2):
        line(x, y - 6, x, y + 6, c, 1.4)
    text((x1 + x2) / 2, y - 8, lab, size, "middle", c, "bold")


W, H = 1560, 1130
add(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
add('<defs><pattern id="thr" width="5" height="5" patternUnits="userSpaceOnUse"><rect width="5" height="5" fill="#9aa3ab"/><line x1="0" y1="0" x2="5" y2="5" stroke="#5f6a73" stroke-width="1"/></pattern></defs>')
text(40, 46, "Quermutter-Verbindung – so funktioniert sie", 30, "start", INK, "bold")
text(40, 74, "Verbindungsplatte ↔ Trennplatte, lösbar für den Transport · Maße in cm · 5 Stück je Trennplatte", 16, "start", DIM)

# ---------------- 1 Die Teile ----------------
text(40, 130, "1  Die zwei Teile", 21, "start", INK, "bold")
# Quermutter (Zylinder seitlich)
qx, qy, k = 150, 170, 5.0
L, D = 20, 10
rect(qx, qy, L * k, D * k, METAL, INK, 1.6, rx=6)
add(f'<ellipse cx="{qx:.1f}" cy="{qy + D * k / 2:.1f}" rx="7" ry="{D * k / 2:.1f}" fill="{METAL2}" stroke="{INK}" stroke-width="1.4"/>')
line(qx, qy + D * k / 2 - 12, qx, qy + D * k / 2 + 12, INK, 3)          # Schlitz
add(f'<circle cx="{qx + L * k / 2:.1f}" cy="{qy + D * k / 2:.1f}" r="{3 * k:.1f}" fill="url(#thr)" stroke="{INK}" stroke-width="1.4"/>')
text(qx + L * k / 2, qy + D * k + 26, "Quermutter M6, Ø 10 mm, ca. 20 mm lang", 15, "middle", INK, "bold")
text(qx + L * k / 2, qy + D * k + 46, "Gewindeloch quer durch die Mitte,", 14, "middle", DIM)
text(qx + L * k / 2, qy + D * k + 64, "Schlitz am Ende zum Ausrichten", 14, "middle", DIM)
# Schraube
sx, sy = 520, 140
rect(sx - 12, sy, 24, 8, METAL2, INK, 1.4)
add(f'<polygon points="{sx - 12},{sy + 8} {sx + 12},{sy + 8} {sx + 6},{sy + 16} {sx - 6},{sy + 16}" fill="{METAL2}" stroke="{INK}" stroke-width="1.4"/>')
rect(sx - 6, sy + 16, 12, 110, "url(#thr)", INK, 1.4)
text(sx + 26, sy + 40, "Schraube M6 × 70 mm", 15, "start", INK, "bold")
text(sx + 26, sy + 60, "mit Senkkopf (Innensechskant)", 14, "start", DIM)
text(sx + 26, sy + 80, "dreht sich von oben in die", 14, "start", DIM)
text(sx + 26, sy + 98, "Quermutter", 14, "start", DIM)

# ---------------- 2 Schnitt ----------------
text(40, 360, "2  Schnitt durch die linke Trennplatte (Blick von vorne, rechte gespiegelt)", 21, "start", INK, "bold")
s = 6.0
ox, oy = 330, 480              # Oberkante Verbindungsplatte
tl = ox + 50 * s               # linke Kante der Trennplatte (x)
# Verbindungsplatte (Ausschnitt)
rect(ox, oy, 115 * s, 28 * s, WOOD2, INK, 1.6)
text(ox + 12, oy + 28 * s / 2 + 6, "Verbindungsplatte 2,8 cm", 15, "start", INK, "bold")
# Tischplatte angedeutet
rect(ox, oy - 28 * s * 0.45, 115 * s, 28 * s * 0.45, "#d7ad74", "#8a6a44", 1.2, "6,4")
text(ox + 115 * s - 12, oy - 10, "Tischplatte (deckt alles ab)", 13, "end", "#6b5030")
# Trennplatte
th = 66
rect(tl, oy + 28 * s, 28 * s, th * s, WOOD, INK, 1.6)
text(tl + 14 * s, oy + 28 * s + th * s + 26, "Trennplatte 2,8 cm", 15, "middle", INK, "bold")
text(tl - 12, oy + 28 * s + th * s - 16, "Schrankseite", 14, "end", GREEN, "bold")
text(tl + 28 * s + 12, oy + 28 * s + th * s - 16, "Beinraum-Seite", 14, "start", DIM)
# Querloch + Quermutter: Mitte 3,5 cm unter Oberkante Trennplatte, von links (Schrankseite) 2,4 cm tief
cyl = oy + 28 * s + 35 * s
rect(tl, cyl - 5 * s, 24 * s, 10 * s, "#f3e7d2", "#8a6a44", 1, "4,3")       # Bohrloch 10 mm
rect(tl + 4 * s, cyl - 5 * s, 20 * s, 10 * s, METAL, INK, 1.6, rx=8)        # Mutter
line(tl + 4 * s, cyl - 2 * s, tl + 4 * s, cyl + 2 * s, INK, 3)              # Schlitz
# Bohrung senkrecht 7 mm durch VP und in Trennplatte (bis ~4,5 cm)
bx = tl + 14 * s
rect(bx - 3.5 * s, oy, 7 * s, 28 * s + 45 * s, "none", "#8a6a44", 1, "4,3")
# Senkung oben
add(f'<polygon points="{bx - 6 * s},{oy} {bx + 6 * s},{oy} {bx + 3.5 * s},{oy + 3 * s} {bx - 3.5 * s},{oy + 3 * s}" fill="#f3e7d2" stroke="#8a6a44" stroke-width="1"/>')
# Schraube
add(f'<polygon points="{bx - 6 * s},{oy} {bx + 6 * s},{oy} {bx + 3 * s},{oy + 3 * s} {bx - 3 * s},{oy + 3 * s}" fill="{METAL2}" stroke="{INK}" stroke-width="1.4"/>')
rect(bx - 3 * s, oy + 3 * s, 6 * s, 67 * s, "url(#thr)", INK, 1.4)
# Gewinde in der Mutter (Kreuzung)
rect(bx - 3 * s, cyl - 5 * s, 6 * s, 10 * s, "url(#thr)", INK, 2)
# Maße
dv(oy + 28 * s, cyl, tl + 28 * s + 26, "3,5 cm", BLUE)
dh(tl, tl + 24 * s, cyl + 5 * s + 62, "2,4 cm tief", BLUE)
dh(tl, bx, cyl + 5 * s + 100, "1,4 cm (Mitte)", BLUE, 13)
dv(oy, oy + 28 * s + 45 * s, ox - 30, "7,3 cm", BLUE, 15, True)
text(ox - 40, oy + 36.5 * s + 26, "Loch 7 mm", 13, "end", BLUE)
text(ox - 40, oy + 36.5 * s + 44, "(VP + Trennplatte)", 13, "end", BLUE)
text(tl + 28 * s + 50, cyl + 6, "← Quermutter", 16, "start", RED, "bold")
text(bx + 3 * s + 14, oy + 3 * s + 30, "Schraube M6 × 70", 15, "start", RED, "bold")

# ---------------- 3 Schritte ----------------
tx = 1060
text(tx, 360, "3  So machst du es", 21, "start", INK, "bold")
rows = [
    ("Bohren (vor dem Lasieren)", INK, "bold"),
    ("a) Querloch Ø 10 mm von der Schrankseite,", INK, "normal"),
    ("    3,5 cm unter der Oberkante, 2,4 cm tief", INK, "normal"),
    ("b) Verbindungsplatte: Loch 7 mm, oben versenken", INK, "normal"),
    ("c) Probeaufbau: durch dieses Loch die Trennplatte", INK, "normal"),
    ("    senkrecht mit 7 mm ca. 4,5 cm tief anbohren –", INK, "normal"),
    ("    das Loch trifft genau das Querloch", INK, "normal"),
    ("", None, ""),
    ("Zusammenbauen", INK, "bold"),
    ("1. Quermutter ins Querloch stecken", INK, "normal"),
    ("2. Mit dem Schraubendreher am Schlitz drehen,", INK, "normal"),
    ("    bis das Gewindeloch senkrecht steht", INK, "normal"),
    ("    (Schlitz zeigt dann senkrecht)", DIM, "normal"),
    ("3. Schraube von oben einführen und eindrehen", INK, "normal"),
    ("4. Fest anziehen – die Mutter zieht die", INK, "normal"),
    ("    Platten zusammen", INK, "normal"),
    ("", None, ""),
    ("Zerlegen", INK, "bold"),
    ("Schrauben heraus – die Quermuttern bleiben", INK, "normal"),
    ("in der Trennplatte (fallen nicht heraus).", INK, "normal"),
    ("", None, ""),
    ("Warum so? Im Hirnholz der Trennplatte halten", DIM, "normal"),
    ("Schrauben und Muffen schlecht. Die Quermutter", DIM, "normal"),
    ("liegt quer im Längsholz und hält sehr fest.", DIM, "normal"),
]
ty = 396
for t, c, w in rows:
    if c:
        text(tx, ty, t, 15.5, "start", c, w)
    ty += 23 if c else 10

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">\n'
       + "\n".join(els) + "\n</svg>\n")
open(OUT, "w", encoding="utf-8").write(svg)
print("geschrieben:", OUT)
