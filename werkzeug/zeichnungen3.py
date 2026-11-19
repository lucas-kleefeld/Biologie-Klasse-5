"""Zeichnungen der Reihe 3: Wirbeltiere in ihren Lebensräumen."""
import math
import zeichnungen as Z
from zeichnungen import svg, deko, text, pfeil, linie, blob, funkeln, blatt, _g, fisch, frosch, vogel, eidechse, maus, sonne


# ---------------------------------------------------------------- Fisch
def fisch_gross(x=0, y=0, s=1.0):
    i = '<path class="s f-blau-weich" d="M-150 0 L -220 -60 L -200 0 L -220 60 Z"/>'                       # Schwanzflosse
    i += '<path class="s f-blau-weich" d="M-40 -58 C -20 -110, 50 -104, 60 -62 Z"/>'                         # Rückenflosse
    i += '<path class="s f-blau-weich" d="M-100 44 C -100 70, -70 78, -60 52 Z"/>'                          # Afterflosse
    i += '<path class="s f-blau" d="M-160 0 C -120 -70, 90 -86, 160 -12 C 170 0, 168 6, 160 14 C 90 86, -120 72, -160 0 Z"/>'  # Körper
    i += "".join(f'<path class="s2" fill="none" opacity=".45" d="M{x0} {-40 + abs(x0) * 0.08:.0f} q 10 10 0 20 M {x0 + 8} {-10} q 10 10 0 20 M {x0} {20} q 10 10 0 20"/>' for x0 in range(-120, 60, 26))
    i += '<path class="k-rosa" stroke-width="3" fill="none" stroke-dasharray="6 5" d="M-150 -4 C -80 -14, 20 -14, 96 -10"/>'    # Seitenlinie
    i += '<path class="s f-blau-weich" d="M20 54 C 10 86, 46 92, 50 60 Z"/>'                                 # Bauchflosse
    i += '<path class="s2" fill="none" d="M96 -46 C 80 -20, 80 22, 96 46"/>'                                  # Kiemendeckel
    i += '<path class="s f-blau-weich" d="M86 12 C 60 20, 50 40, 60 48 C 74 44, 86 30, 90 18 Z"/>'          # Brustflosse
    i += '<circle class="s f-weiss" cx="126" cy="-18" r="12"/><circle class="d" cx="128" cy="-18" r="6"/>'
    i += '<path class="s2" fill="none" d="M158 8 l -12 2"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{i}</g>'


def fisch_aufbau():
    i = fisch_gross(330, 170, 1.0)
    lab = [("Rückenflosse", 300, 40, 340, 100), ("Schwanzflosse", 70, 60, 130, 140), ("Seitenlinie", 70, 260, 230, 166),
           ("Afterflosse", 200, 300, 240, 226), ("Bauchflosse", 380, 310, 360, 246), ("Brustflosse", 470, 300, 410, 214),
           ("Kiemendeckel", 560, 70, 424, 140), ("Auge", 580, 130, 470, 152), ("Schuppen", 180, 40, 260, 120)]
    for t, tx, ty, zx, zy in lab:
        i += text(tx, ty, t, "hk") + linie(tx, ty + 6 if ty < 170 else ty - 18, zx, zy)
    return svg("0 0 660 330", i, "Körperbau eines Fisches",
               "Ein Fisch von der Seite mit Rückenflosse, Schwanzflosse, Afterflosse, Bauchflosse und Brustflosse, Kiemendeckel, Auge, Schuppen und der Seitenlinie.")


def kiemenatmung():
    i = '<path class="s f-blau-weich" d="M60 100 L 20 60 L 30 100 L 20 140 Z"/><path class="s f-blau-weich" d="M50 100 C 120 30, 380 10, 470 60 C 500 80, 500 120, 470 140 C 380 190, 120 170, 50 100 Z"/>'
    i += '<path class="s2" fill="none" d="M300 40 C 280 80, 280 120, 300 160"/>'
    for k in range(4):
        x0 = 320 + k * 26
        i += f'<path class="s f-rosa-tief" d="M{x0} 60 C {x0 + 10} 80, {x0 + 10} 120, {x0} 140 C {x0 - 8} 120, {x0 - 8} 80, {x0} 60 Z"/>'
        i += "".join(f'<path class="s2" fill="none" d="M{x0} {y0} l 9 0" />' for y0 in range(70, 136, 9))
    i += '<circle class="d" cx="440" cy="76" r="6"/>'
    i += pfeil(560, 100, 470, 104, "s k-blau") + text(560, 86, "Wasser", "hk", "start")
    i += pfeil(440, 120, 330, 110, "s k-blau", 10)
    i += pfeil(300, 168, 240, 220, "s k-blau") + text(200, 238, "Wasser strömt hinaus", "hk")
    i += text(350, 214, "Kiemen", "h") + linie(350, 196, 360, 140)
    i += text(620, 238, "Sauerstoff geht aus dem Wasser ins Blut über.", "hk", "end")
    return svg("0 0 640 250", i, "Kiemenatmung beim Fisch",
               "Der Fisch nimmt Wasser durch das Maul auf. Es strömt an den gut durchbluteten Kiemen vorbei und tritt unter dem Kiemendeckel wieder aus. "
               "Dabei geht Sauerstoff aus dem Wasser ins Blut über.")


# ---------------------------------------------------------------- Frosch
def laich(x, y, s=1.0):
    return _g(x, y, s, "".join(f'<circle class="s2 f-blau-weich" cx="{cx}" cy="{cy}" r="9"/><circle class="d" cx="{cx}" cy="{cy}" r="3"/>' for cx, cy in [(-18, -6), (0, -10), (18, -6), (-10, 8), (8, 8), (26, 8), (-26, 10)]))


def kaulquappe(x, y, s=1.0, hinterbeine=False, vorderbeine=False, kiemen=False, schwanz=1.0):
    i = f'<path class="s f-braun" d="M-10 0 C -10 -14, 18 -16, 22 0 C 18 16, -10 14, -10 0 Z"/>'
    if schwanz > 0:
        i += f'<path class="s f-braun" opacity=".9" d="M-8 -4 C {-30 * schwanz} -10, {-50 * schwanz} -4, {-58 * schwanz} 0 C {-50 * schwanz} 4, {-30 * schwanz} 10, -8 4 Z"/>'
    if kiemen:
        i += '<path class="s2 k-rosa" fill="none" d="M10 -12 l 4 -8 m -2 8 l 8 -6 M 10 12 l 4 8 m -2 -8 l 8 6"/>'
    if hinterbeine:
        i += '<path class="s2" fill="none" d="M-6 8 l -10 10 l 8 2 M -6 -8 l -10 -10 l 8 -2"/>'
    if vorderbeine:
        i += '<path class="s2" fill="none" d="M10 10 l 6 8 M 10 -10 l 6 -8"/>'
    i += '<circle class="d" cx="14" cy="-5" r="1.8"/><circle class="d" cx="14" cy="5" r="1.8"/>'
    return _g(x, y, s, i)


def frosch_entwicklung():
    stationen = [
        (laich(0, 0, 1.0), "Laich", "im Wasser"),
        (kaulquappe(0, 0, 1.0, kiemen=True), "Kaulquappe", "mit Außenkiemen"),
        (kaulquappe(0, 0, 1.1, hinterbeine=True), "Hinterbeine", "wachsen"),
        (kaulquappe(0, 0, 1.1, hinterbeine=True, vorderbeine=True, schwanz=0.6), "Vorderbeine", "Lungen entstehen"),
        (frosch(0, 0, 0.42) + '<path class="s f-gruen" opacity=".8" d="M-22 14 C -34 16, -40 20, -46 22 C -38 24, -30 22, -20 20 Z"/>', "Jungfrosch", "Schwanz schrumpft"),
        (frosch(0, 0, 0.62), "Frosch", "an Land und im Wasser"),
    ]
    i = '<ellipse class="f-blau-weich" cx="380" cy="215" rx="330" ry="195" opacity=".6"/>'
    cx, cy, rx, ry = 380, 205, 200, 150
    pos = []
    for k, (bild, t, u) in enumerate(stationen):
        a = math.radians(-90 + k * 60)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        pos.append((x, y))
        i += f'<circle class="s2 f-weiss" cx="{x:.0f}" cy="{y:.0f}" r="42"/><g transform="translate({x:.0f} {y:.0f})">{bild}</g>'
        if math.cos(a) > 0.3:
            i += text(x + 52, y - 2, t, "h", "start") + text(x + 52, y + 20, u, "hk", "start")
        elif math.cos(a) < -0.3:
            i += text(x - 52, y - 2, t, "h", "end") + text(x - 52, y + 20, u, "hk", "end")
        else:
            i += text(x, y + 62, t, "h") + text(x, y + 84, u, "hk")
    for k in range(6):
        a1, a2 = math.radians(-90 + k * 60 + 20), math.radians(-90 + k * 60 + 34)
        i += pfeil(cx + rx * math.cos(a1), cy + ry * math.sin(a1), cx + rx * math.cos(a2), cy + ry * math.sin(a2), "s2 k-gruen")
    i += text(380, 206, "Metamorphose", "h") + text(380, 230, "(Umwandlung)", "hk")
    return svg("0 0 760 450", i, "Die Entwicklung des Frosches",
               "Im Kreis: Aus dem Laich schlüpfen Kaulquappen mit Außenkiemen. Ihnen wachsen erst Hinterbeine, dann Vorderbeine, und es entstehen Lungen. "
               "Der Schwanz schrumpft, aus dem Jungfrosch wird ein erwachsener Frosch, der wieder Laich ablegt.")


# ---------------------------------------------------------------- Wechselwarm und gleichwarm
def temperaturkurven():
    x0, y0, w, h = 80, 30, 520, 240
    def px(t): return x0 + (t - 6) / 18 * w
    def py(c): return y0 + h - (c - 0) / 40 * h
    i = f'<rect class="f-weiss" x="{x0}" y="{y0}" width="{w}" height="{h}"/>'
    for c in range(0, 41, 10):
        i += f'<path class="s2" opacity=".25" d="M{x0} {py(c):.0f} H {x0 + w}"/>' + text(x0 - 10, py(c) + 5, f"{c} °C", "hk", "end")
    for t in range(6, 25, 3):
        i += text(px(t), y0 + h + 22, f"{t} Uhr", "hk")
    i += f'<path class="s" fill="none" d="M{x0} {y0} V {y0 + h} H {x0 + w}"/>'
    luft = [(6, 8), (9, 13), (12, 22), (15, 25), (18, 19), (21, 12), (24, 9)]
    eid = [(6, 10), (9, 17), (12, 30), (15, 33), (18, 24), (21, 14), (24, 10)]
    def kurve(pkte):
        return "M" + " L ".join(f"{px(t):.0f} {py(c):.0f}" for t, c in pkte)
    i += f'<path class="k-bernstein" stroke-width="3" stroke-dasharray="6 6" fill="none" d="{kurve(luft)}"/>'
    i += f'<path class="k-gruen" stroke-width="4" fill="none" d="{kurve(eid)}"/>'
    i += f'<path class="k-koralle" stroke-width="4" fill="none" d="M{px(6):.0f} {py(37):.0f} H {px(24):.0f}"/>'
    i += text(px(23.6), py(37) - 10, "Maus (gleichwarm)", "hk", "end") + text(px(16.4), py(31), "Eidechse (wechselwarm)", "hk", "start")
    i += text(px(21), py(12) + 26, "Lufttemperatur", "hk")
    i += text(30, 20, "Körpertemperatur", "hk", "start")
    return svg("0 0 640 310", i, "Körpertemperatur von Eidechse und Maus im Laufe eines Tages",
               "Liniendiagramm von 6 bis 24 Uhr. Die Lufttemperatur steigt von 8 auf 25 Grad und fällt abends wieder. "
               "Die Körpertemperatur der Eidechse folgt der Umgebung und schwankt zwischen etwa 10 und 33 Grad. Die Maus hat immer etwa 37 Grad.")


# ---------------------------------------------------------------- Vögel
def federn():
    i = '<path class="s2" fill="none" d="M150 270 V 40"/>'
    i += '<path class="s f-blau" d="M150 50 C 120 70, 100 140, 110 220 L 150 230 Z"/><path class="s f-blau" d="M150 50 C 180 70, 196 140, 186 220 L 150 230 Z"/>'
    i += "".join(f'<path class="s2" fill="none" opacity=".5" d="M150 {y0} L {150 - 34 + abs(y0 - 140) * 0.12:.0f} {y0 + 14} M 150 {y0} L {150 + 30 - abs(y0 - 140) * 0.1:.0f} {y0 + 14}"/>' for y0 in range(70, 220, 14))
    i += '<path class="s2" d="M150 230 V 280" style="stroke-width:3"/>'
    i += text(150, 304, "Konturfeder", "h") + text(150, 326, "gibt Form, zum Fliegen", "hk")
    i += text(40, 120, "Fahne", "hk", "start") + linie(84, 116, 118, 120) + text(220, 270, "Kiel", "hk", "start") + linie(216, 266, 156, 266) + text(220, 60, "Schaft", "hk", "start") + linie(216, 58, 154, 70)
    # Daune
    d = ""
    for k in range(16):
        a = math.radians(-160 + k * 9)
        d += f'<path class="s2" fill="none" d="M450 200 C {450 + math.cos(a) * 40:.0f} {200 + math.sin(a) * 40:.0f}, {450 + math.cos(a) * 70:.0f} {200 + math.sin(a) * 70 + 10:.0f}, {450 + math.cos(a + 0.2) * 90:.0f} {200 + math.sin(a + 0.2) * 90 + 16:.0f}"/>'
    i += d + '<path class="s2" d="M450 200 V 250"/>'
    i += text(450, 304, "Daunenfeder", "h") + text(450, 326, "weich und flauschig, hält warm", "hk")
    return svg("0 0 600 340", i, "Konturfeder und Daunenfeder",
               "Links eine Konturfeder mit Kiel, Schaft und Fahne. Sie gibt dem Vogel seine Form und bildet die Flügel. Rechts eine weiche Daunenfeder. Sie liegt nah am Körper und hält warm.")


def _vogelkopf(x, y, schnabel, farbe="f-gelb"):
    i = f'<circle class="s {farbe}" cx="{x}" cy="{y}" r="30"/><circle class="d" cx="{x + 8}" cy="{y - 8}" r="4"/>'
    s = {
        "meissel": f'<path class="s f-braun" d="M{x + 26} {y - 6} L {x + 80} {y} L {x + 26} {y + 8} Z"/>',
        "pinzette": f'<path class="s f-braun" d="M{x + 28} {y - 4} L {x + 64} {y + 2} L {x + 28} {y + 6} Z"/>',
        "kegel": f'<path class="s f-sand" d="M{x + 22} {y - 18} C {x + 52} {y - 10}, {x + 56} {y + 4}, {x + 50} {y + 6} C {x + 40} {y + 14}, {x + 30} {y + 16}, {x + 22} {y + 16} Z"/>',
        "haken": f'<path class="s f-gelb" d="M{x + 22} {y - 16} C {x + 50} {y - 22}, {x + 66} {y - 4}, {x + 58} {y + 18} C {x + 54} {y + 8}, {x + 46} {y + 4}, {x + 24} {y + 10} Z"/>',
        "seih": f'<path class="s f-gelb" d="M{x + 22} {y - 8} C {x + 50} {y - 14}, {x + 80} {y - 10}, {x + 84} {y} C {x + 80} {y + 10}, {x + 50} {y + 12}, {x + 22} {y + 10} Z"/><path class="s2" fill="none" d="M{x + 34} {y + 1} H {x + 78}"/>',
    }[schnabel]
    return i + s


SCHNAEBEL = [
    ("meissel", "Meißelschnabel", "Specht", "Insekten im Holz", "f-rosa"),
    ("pinzette", "Pinzettenschnabel", "Rotkehlchen", "Insekten, Würmer", "f-gelb"),
    ("kegel", "Kegelschnabel", "Gimpel", "Samen, Körner", "f-rosa-tief"),
    ("haken", "Hakenschnabel", "Mäusebussard", "Mäuse, Fleisch", "f-braun"),
    ("seih", "Seihschnabel", "Stockente", "Pflanzen im Wasser", "f-gruen"),
]


def schnaebel():
    i = ""
    for k, (art, name, vogel_, nahrung, farbe) in enumerate(SCHNAEBEL):
        x = 76 + k * 142
        i += f'<rect class="s2 f-weiss" x="{x - 68}" y="8" width="136" height="200" rx="14"/>' + _vogelkopf(x - 18, 76, art, farbe)
        i += text(x, 146, vogel_, "h") + text(x, 172, name, "hk") + text(x, 196, nahrung, "hk")
    return svg("0 0 720 216", i, "Schnabelformen und Nahrung",
               "Specht mit Meißelschnabel hackt Insekten aus Holz. Rotkehlchen mit Pinzettenschnabel pickt Insekten. Gimpel mit Kegelschnabel knackt Samen. "
               "Mäusebussard mit Hakenschnabel zerreißt Fleisch. Stockente mit Seihschnabel siebt Nahrung aus dem Wasser.")


def vogelknochen():
    i = '<path class="s f-gelb-weich" d="M40 70 C 40 40, 90 40, 100 60 H 500 C 510 40, 560 40, 560 70 C 560 100, 510 100, 500 80 H 100 C 90 100, 40 100, 40 70 Z"/>'
    i += '<rect class="f-papier" x="104" y="64" width="392" height="12"/>'
    i += '<path class="s2" fill="none" d="M100 63 H 500 M 100 77 H 500"/>'
    i += "".join(f'<path class="s2" fill="none" d="M{x0} 64 L {x0 + 20} 76 M {x0 + 20} 64 L {x0} 76"/>' for x0 in range(130, 480, 50))
    i += text(300, 130, "Röhrenknochen eines Vogels, aufgeschnitten: hohl mit stützenden Streben", "hk")
    return svg("0 0 600 150", i, "Hohler Vogelknochen", "Ein aufgeschnittener Vogelknochen ist innen hohl und durch kleine Streben stabil.")


# ---------------------------------------------------------------- Säugetiere
def maulwurf(x, y, s=1.0):
    i = '<path class="s d" d="M-60 0 C -60 -34, 40 -40, 60 -10 L 80 -4 C 86 0, 84 6, 78 8 L 56 12 C 30 26, -50 26, -60 0 Z"/>'
    i += '<path class="s f-rosa" d="M78 -6 C 90 -6, 92 6, 80 8 Z"/>'
    i += '<path class="s f-rosa" d="M20 14 C 10 30, 30 44, 46 36 C 50 30, 44 20, 36 16 Z"/><path class="s2" fill="none" d="M24 36 l -4 6 M 32 40 l -2 7 M 40 38 l 2 7"/>'
    return _g(x, y, s, i)


def fledermaus(x, y, s=1.0):
    i = '<path class="s f-braun" d="M0 -6 C -20 -40, -60 -50, -100 -30 C -86 -20, -82 -6, -84 6 C -70 0, -56 4, -48 14 C -36 6, -20 8, -10 16 Z"/>'
    i += '<path class="s f-braun" d="M0 -6 C 20 -40, 60 -50, 100 -30 C 86 -20, 82 -6, 84 6 C 70 0, 56 4, 48 14 C 36 6, 20 8, 10 16 Z"/>'
    i += '<ellipse class="s f-braun" cx="0" cy="0" rx="14" ry="22"/><path class="s f-braun" d="M-8 -18 L -12 -36 L -2 -22 Z M 8 -18 L 12 -36 L 2 -22 Z"/>'
    i += '<circle class="d" cx="-5" cy="-12" r="2"/><circle class="d" cx="5" cy="-12" r="2"/>'
    i += '<path class="s2" fill="none" d="M-60 -44 L -48 14 M -80 -38 L -84 6 M 60 -44 L 48 14 M 80 -38 L 84 6" opacity=".5"/>'
    return _g(x, y, s, i)


def delfin(x, y, s=1.0):
    i = '<path class="s f-blau" d="M-90 0 C -60 -40, 40 -46, 80 -14 L 106 -8 C 110 -4, 106 2, 100 2 L 80 4 C 50 26, -40 30, -90 0 Z"/>'
    i += '<path class="s f-blau" d="M-10 -34 C 0 -60, 20 -62, 26 -36 Z"/><path class="s f-blau" d="M-90 0 L -122 -20 L -112 2 L -126 20 Z"/>'
    i += '<path class="s f-blau-weich" d="M-60 10 C -20 22, 40 20, 78 6 C 40 26, -20 28, -60 10 Z"/><path class="s f-blau" d="M20 16 C 20 34, 36 40, 40 26 Z"/>'
    i += '<circle class="d" cx="70" cy="-10" r="3"/><path class="s2" fill="none" d="M34 -38 q 2 -10 -2 -16"/>'
    return _g(x, y, s, i)


def saeuger_angepasst():
    i = ""
    tiere = [(maulwurf(0, 0, 1.0), "Maulwurf", "Grabhände wie Schaufeln, lebt unter der Erde"),
             (fledermaus(0, 0, 0.85), "Fledermaus", "Flughaut zwischen den Fingern, fliegt"),
             (delfin(0, 0, 0.8), "Delfin", "Körper wie ein Fisch, atmet aber mit Lungen")]
    for k, (b, t, u) in enumerate(tiere):
        x = 115 + k * 230
        i += f'<rect class="s2 f-weiss" x="{x - 108}" y="8" width="216" height="220" rx="16"/><g transform="translate({x} 92)">{b}</g>'
        i += text(x, 168, t, "h") + text(x, 194, u.split(", ")[0], "hk") + text(x, 214, u.split(", ")[1], "hk")
    return svg("0 0 700 236", i, "Säugetiere in verschiedenen Lebensräumen",
               "Der Maulwurf gräbt mit schaufelartigen Händen unter der Erde. Die Fledermaus fliegt mit einer Flughaut zwischen den Fingern. "
               "Der Delfin lebt im Meer und sieht aus wie ein Fisch, atmet aber mit Lungen.")


FIGUREN = {
    "fisch_aufbau": (fisch_aufbau, "So ist ein Fisch gebaut."),
    "kiemenatmung": (kiemenatmung, "Fische atmen mit Kiemen (schematisch, Kiemendeckel geöffnet gedacht)."),
    "frosch_entwicklung": (frosch_entwicklung, "Vom Laich zum Frosch: die Metamorphose."),
    "temperaturkurven": (temperaturkurven, "Körpertemperatur einer Eidechse und einer Maus an einem Sommertag (Beispielwerte)."),
    "federn": (federn, "Vögel haben zwei Arten von Federn."),
    "vogelknochen": (vogelknochen, "Vogelknochen sind hohl und trotzdem stabil."),
    "schnaebel": (schnaebel, "Die Form des Schnabels passt zur Nahrung."),
    "saeuger_angepasst": (saeuger_angepasst, "Säugetiere leben in fast allen Lebensräumen."),
}


# ---------------------------------------------------------------- Kopfbilder und Symbole
def reihe3_kopf():
    i = (blob(270, 140, 250, 110, "f-gruen-weich", -3)
         + '<path class="f-blau-weich" d="M30 200 C 120 180, 220 220, 300 200 C 380 180, 460 210, 520 196 V 260 H 30 Z"/>'
         + fisch(120, 220, 0.6) + frosch(250, 180, 0.6) + eidechse(380, 120, 0.7) + vogel(440, 60, 0.6) + maus(150, 110, 0.6)
         + funkeln(510, 30, 0.9))
    return deko("0 0 540 270", i, "ill kopf-bild")


def kopf(slug):
    h = blob(300, 112, 280, 96, "f-gruen-weich", 2)
    b = {
        "01-fische": '<path class="f-blau-weich" d="M40 60 H 560 V 200 H 40 Z" opacity=".6"/>' + fisch(200, 120, 1.0) + fisch(420, 90, 0.6) + "".join(f'<circle class="s2" fill="none" cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [(290, 80, 6), (300, 60, 4), (306, 44, 3)]),
        "02-amphibien": frosch(220, 130, 0.9) + laich(380, 150, 1.2) + kaulquappe(470, 120, 1.4, hinterbeine=True),
        "03-reptilien": eidechse(260, 120, 1.4) + sonne(500, 50, 22),
        "04-voegel": vogel(200, 110, 1.1) + _vogelkopf(400, 110, "haken", "f-braun") + Z.funkeln(540, 40, 0.8),
        "05-saeugetiere": maulwurf(140, 140, 0.8) + fledermaus(310, 90, 0.8) + delfin(470, 140, 0.7),
    }[slug]
    return deko("0 0 600 220", h + b, "ill lt-kopf")


SYMBOLE = {
    "01-fische": fisch(34, 32, 0.42),
    "02-amphibien": frosch(32, 34, 0.5),
    "03-reptilien": eidechse(34, 32, 0.38),
    "04-voegel": vogel(34, 36, 0.38),
    "05-saeugetiere": fledermaus(32, 34, 0.28),
    "schwimmblase-modell": fisch(34, 32, 0.42) + '<ellipse class="s2 f-weiss" cx="30" cy="30" rx="8" ry="4"/>',
    "temperatur-modell": '<rect class="s f-weiss" x="26" y="6" width="12" height="40" rx="6"/><circle class="s f-rosa-tief" cx="32" cy="50" r="9"/><rect class="f-rosa-tief" x="29" y="24" width="6" height="24"/>',
}
for _slug, _f in [("r3-klassen-sortieren", Z.sym_sortieren), ("r3-frosch-reihenfolge", Z.sym_reihenfolge), ("r3-fisch-lueckentext", Z.sym_luecke),
                  ("r3-schnabel-zuordnen", Z.sym_zuordnen), ("r3-temperatur-sortieren", Z.sym_sortieren), ("r3-quiz", Z.sym_quiz),
                  ("r3-fachbegriffe", Z.sym_training), ("r3-schreiben", Z.sym_schreiben)]:
    SYMBOLE[_slug] = _f()

Z.SYMBOLE.update(SYMBOLE)
for _slug in ["01-fische", "02-amphibien", "03-reptilien", "04-voegel", "05-saeugetiere"]:
    Z.KOEPFE[_slug] = (lambda s=_slug: kopf(s))
Z.KOPFBILDER[3] = reihe3_kopf
