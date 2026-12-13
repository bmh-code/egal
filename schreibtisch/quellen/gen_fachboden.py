#!/usr/bin/env python3
"""Großes Zusatzblatt: Fachboden mit neuem Vorderstück – Dübelpositionen (intern mm)."""
import sys

OUT = sys.argv[1]
INK, DIM, BLUE, GREEN, ORANGE, RED = "#2b2b2b", "#555555", "#1f5f99", "#1e8449", "#c47a1c", "#c0392b"
BOARD, NEW = "#d9b27c", "#f2dfb8"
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


def bar(x, y, w, h, c):
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" stroke="#fff" stroke-width="1.2"/>')


def dh(x1, x2, y, lab, c=BLUE, size=16):
    line(x1, y, x2, y, c, 1.4)
    for x in (x1, x2):
        line(x, y - 6, x, y + 6, c, 1.4)
    text((x1 + x2) / 2, y - 7, lab, size, "middle", c, "bold")


def dv(y1, y2, x, lab, c=BLUE, size=16, left=False):
    line(x, y1, x, y2, c, 1.4)
    for y in (y1, y2):
        line(x - 6, y, x + 6, y, c, 1.4)
    if left:
        text(x - 10, (y1 + y2) / 2 + 6, lab, size, "end", c, "bold")
    else:
        text(x + 10, (y1 + y2) / 2 + 6, lab, size, "start", c, "bold")


def ext(x1, y1, x2, y2, c=BLUE):
    line(x1, y1, x2, y2, c, 0.8, "4,3")


W, H = 1560, 980
add(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
text(40, 46, "Fachboden mit neuem Vorderstück – Dübelplan", 30, "start", INK, "bold")
text(40, 74, "4 Fachböden (3 links, 1 rechts) · Brett 59 × 26,9 × 1,8 cm · Vorderstück 26,9 × 3 × 1,8 cm · alle Maße in cm", 16, "start", DIM)

# ---------- Draufsicht: Vorderkante UNTEN ----------
s = 1.15
bx, by = 220, 140            # links oben
BW, BD = 269, 590
X = lambda v: bx + v * s     # von links
Y = lambda v: by + (BD - v) * s   # v = Abstand von der Vorderkante
text(bx + BW * s / 2, by - 14, "Draufsicht (von oben), Vorderkante unten", 17, "middle", INK, "bold")
rect(X(0), Y(BD), BW * s, (BD - 30) * s, BOARD)          # altes Brett ab 3 cm
rect(X(0), Y(30), BW * s, 30 * s, NEW, INK, 1.8)         # Vorderstück
line(X(-12), Y(30), X(BW + 12), Y(30), RED, 1.8, "6,4")
text(X(BW) + 40, Y(30) - 26, "Schnitt bei 3 cm", 15, "start", RED, "bold")
line(X(BW) + 38, Y(30) - 22, X(BW) + 4, Y(30), RED, 1)
text(X(BW / 2), Y(0) + 104, "unten: neues Vorderstück 26,9 × 3 cm, Faser ↔ quer", 14, "middle", "#7a5a34", "bold")
text(X(BW / 2), Y(320), "altes Brett", 16, "middle", "#5a4020", "bold")
text(X(BW / 2), Y(300), "Faser ↕ vorne–hinten", 14, "middle", "#5a4020")
# Dübel zu den Platten (grün) an linker und rechter Kante
for d in (50, 295, 540):
    bar(X(0), Y(d) - 4, 15 * s * 1.6, 8, GREEN)
    bar(X(BW) - 19 * s * 1.6, Y(d) - 4, 19 * s * 1.6, 8, GREEN)
# Dübel Vorderstück -> Brett (orange)
for xx in (50, 134.5, 219):
    bar(X(xx) - 4, Y(30) - 17 * s, 8, (17 + 15) * s, ORANGE)
# Maße links: grüne Dübel von vorne
xl = X(0) - 30
for d in (50, 295, 540):
    ext(X(0), Y(d), xl - 6, Y(d), GREEN)
dv(Y(0), Y(50), xl, "5", GREEN, 16, True)
dv(Y(0), Y(295), xl - 50, "29,5", GREEN, 16, True)
dv(Y(0), Y(540), xl - 100, "54 cm", GREEN, 16, True)
line(X(0), Y(0), xl - 106, Y(0), GREEN, 0.8, "4,3")
text(xl - 120, Y(0) + 26, "von der Vorderkante", 13, "start", GREEN)
# Maße unten: orange Dübel
for xx in (50, 134.5, 219):
    ext(X(xx), Y(0), X(xx), Y(0) + 72)
dh(X(0), X(50), Y(0) + 34, "5")
dh(X(50), X(134.5), Y(0) + 34, "8,45")
dh(X(134.5), X(219), Y(0) + 34, "8,45")
dh(X(219), X(BW), Y(0) + 34, "5")
dh(X(0), X(BW), Y(0) + 72, "26,9 cm")
dv(Y(0), Y(30), X(BW) + 16, "3", RED, 16)
dv(Y(0), Y(BD), X(BW) + 110, "59 cm", DIM, 16)
text(X(0), Y(BD) - 40, "Kante zur Seitenplatte*", 13, "start", GREEN)
text(X(BW), Y(BD) - 40, "Kante zur Trennplatte*", 13, "end", GREEN)

# ---------- Erklärung rechts ----------
tx = 800
rows = [
    ("Orange: 3 Dübel 6 × 30 mm, Vorderstück → Brett", ORANGE, "bold", 17),
    ("bei 5 / 13,45 / 21,9 cm von links (je 5 cm vom Rand, einer mittig)", ORANGE, "normal", 16),
    ("mittig in der Dicke (0,9 cm)", ORANGE, "normal", 16),
    ("1,5 cm tief ins Vorderstück, 1,7 cm tief in die Stirnseite des Bretts", ORANGE, "normal", 16),
    ("Leim zweimal dünn (Hirnholz), mit Spanngurt der Länge nach pressen", ORANGE, "normal", 16),
    ("", None, "", 8),
    ("Grün: Dübel zu Seiten- und Trennplatte (wie bisher)", GREEN, "bold", 17),
    ("bei 5 / 29,5 / 54 cm von der Vorderkante, mittig in der Dicke", GREEN, "normal", 16),
    ("vorne (5 cm): 6-mm-Loch mit Leim – liegt 2 cm hinter dem Schnitt", GREEN, "normal", 16),
    ("hinten (29,5 und 54 cm): im Brett 8-mm-Loch ohne Leim", GREEN, "normal", 16),
    ("Tiefe im Brett: 1,5 cm zur Seitenplatte, 1,9 cm zur Trennplatte", GREEN, "normal", 16),
    ("", None, "", 8),
    ("Reihenfolge", INK, "bold", 17),
    ("1. Vorne genau 3 cm absägen, Schnitt rechtwinklig prüfen", INK, "normal", 16),
    ("2. Vorderstück 26,9 × 3,2 cm zuschneiden (Rest von Brett D)", INK, "normal", 16),
    ("3. Löcher bohren: erst ins Vorderstück, mit Markierspitzen", INK, "normal", 16),
    ("    auf die Stirnseite des Bretts übertragen", INK, "normal", 16),
    ("4. Verleimen, Ober- und Unterseite bündig, trocknen lassen", INK, "normal", 16),
    ("5. Vorne auf genau 59 cm Gesamttiefe bündig schleifen", INK, "normal", 16),
    ("", None, "", 8),
    ("* Links im Schrank: Seitenplatte links, Trennplatte rechts.", DIM, "normal", 15),
    ("  Rechts im Schrank umgekehrt – die orangen Dübel sind", DIM, "normal", 15),
    ("  symmetrisch, das spielt für sie keine Rolle.", DIM, "normal", 15),
]
ty = 180
for t, c, w, sz in rows:
    if c:
        text(tx, ty, t, sz, "start", c, w)
    ty += 26 if c else 12

# ---------- Stirnansicht Vorderstück (Rückseite = Klebefläche) ----------
k = 2.2
vx, vy = 800, ty + 50
text(vx, vy - 18, "Vorderstück, Klebeseite (zum Brett hin)", 17, "start", INK, "bold")
rect(vx, vy, 269 * k, 18 * k, NEW, INK, 1.8)
for xx in (50, 134.5, 219):
    add(f'<circle cx="{vx + xx * k:.1f}" cy="{vy + 9 * k:.1f}" r="7" fill="{ORANGE}" stroke="#fff" stroke-width="1.5"/>')
dh(vx, vx + 50 * k, vy + 18 * k + 28, "5")
dh(vx + 50 * k, vx + 134.5 * k, vy + 18 * k + 28, "8,45")
dh(vx + 134.5 * k, vx + 219 * k, vy + 18 * k + 28, "8,45")
dh(vx + 219 * k, vx + 269 * k, vy + 18 * k + 28, "5")
dv(vy + 18 * k, vy + 9 * k, vx + 269 * k + 14, "0,9", BLUE, 14)
dv(vy + 18 * k, vy, vx + 269 * k + 70, "1,8", DIM, 14)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">\n'
       + "\n".join(els) + "\n</svg>\n")
open(OUT, "w", encoding="utf-8").write(svg)
print("geschrieben:", OUT, ty)
