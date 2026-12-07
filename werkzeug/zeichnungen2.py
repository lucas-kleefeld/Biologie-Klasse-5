"""Zeichnungen der Reihe 2: Haustiere und Nutztiere."""
import math
import zeichnungen as Z
from zeichnungen import svg, deko, text, pfeil, linie, blob, funkeln, blatt, _g, hund, katze


# ---------------------------------------------------------------- Tiere
def hund_pose(ohren="auf", schwanz="mitte", maul="zu", koerper="normal", fell="f-sand", x=0, y=0, s=1.0, wolf=False):
    """Hund von der Seite (Kopf rechts) mit veränderbarer Körpersprache, um (0, 0), etwa 200 breit."""
    dy = 12 if koerper == "geduckt" else 0
    i = ""
    sw = {"hoch": "M-62 -30 C -78 -50, -80 -76, -70 -90", "mitte": "M-62 -30 C -80 -32, -96 -30, -108 -24",
          "unten": "M-62 -26 C -70 -10, -72 6, -66 20", "eingeklemmt": "M-62 -6 C -58 14, -48 26, -34 30"}[schwanz]
    schwanz_svg = f'<path d="{sw}" fill="none" style="stroke:var(--tinte)" stroke-width="13" stroke-linecap="round"/><path d="{sw}" fill="none" class="kf-s" style="stroke:var(--ill-{fell[2:]})" stroke-width="8" stroke-linecap="round"/>'
    if schwanz != "eingeklemmt":
        i += schwanz_svg
    if schwanz == "hoch":
        i += '<path class="s2" fill="none" d="M-90 -80 q -6 -8 -2 -16 M -96 -66 q -8 -4 -8 -12"/>'
    # Beine
    beine = [(-48, -10), (-30, -10), (40, -10), (56, -10)]
    for bx, by in beine:
        knick = 10 if koerper == "geduckt" else 0
        i += f'<path class="s {fell}" d="M{bx - 8} {by + dy} L {bx - 9 - knick * 0.3} {40} H {bx + 7} L {bx + 8} {by + dy} Z"/>'
    # Rumpf
    i += f'<path class="s {fell}" d="M-66 {-30 + dy} C -66 {-52 + dy}, 50 {-56 + dy}, 66 {-40 + dy} C 74 {-30 + dy}, 70 {-4 + dy}, 60 {0 + dy} C 20 {6 + dy}, -40 {6 + dy}, -60 {0 + dy} C -70 {-6 + dy}, -70 {-20 + dy}, -66 {-30 + dy} Z"/>'
    if schwanz == "eingeklemmt":
        i += schwanz_svg
    if koerper == "gestraeubt":
        i += "".join(f'<path class="s2" fill="none" d="M{x0} {-50 + dy} l 4 -12 l 4 12"/>' for x0 in range(-10, 50, 9))
    # Kopf
    ky = -58 + dy * 1.6
    i += f'<path class="s {fell}" d="M52 {ky + 14} C 50 {ky - 6}, 70 {ky - 18}, 90 {ky - 12} L 108 {ky - 4} C 118 {ky}, 116 {ky + 14}, 104 {ky + 16} L 86 {ky + 18} C 78 {ky + 30}, 62 {ky + 32}, 54 {ky + 26} Z"/>'
    if wolf:
        i += f'<path class="s2" fill="none" d="M60 {ky + 20} q 10 -2 20 4"/>'
    # Ohren
    if ohren == "auf":
        i += f'<path class="s {fell}" d="M66 {ky - 10} L 70 {ky - 40} L 84 {ky - 14} Z"/>'
    elif ohren == "angelegt":
        i += f'<path class="s {fell}" d="M66 {ky - 8} L 44 {ky - 16} L 60 {ky + 4} Z"/>'
    else:
        i += f'<path class="s f-braun" d="M66 {ky - 10} C 56 {ky - 8}, 54 {ky + 16}, 62 {ky + 20} C 70 {ky + 14}, 74 {ky}, 74 {ky - 8} Z"/>'
    # Auge, Nase, Maul
    i += f'<circle class="d" cx="88" cy="{ky - 4}" r="3"/><circle class="d" cx="111" cy="{ky + 4}" r="4.5"/>'
    if maul == "zaehne":
        i += f'<path class="s f-weiss" d="M86 {ky + 12} L 112 {ky + 14} L 110 {ky + 22} L 88 {ky + 22} Z"/>'
        i += f'<path class="s2" fill="none" d="M92 {ky + 12} v 6 M 98 {ky + 13} v 7 M 104 {ky + 13} v 6 M 90 {ky - 8} l 6 3"/>'
    elif maul == "offen":
        i += f'<path class="s f-rosa" d="M88 {ky + 12} C 96 {ky + 24}, 104 {ky + 24}, 108 {ky + 14} Z"/><path class="s f-rosa-tief" d="M94 {ky + 18} q 4 12 10 4 Z"/>'
    else:
        i += f'<path class="s2" fill="none" d="M90 {ky + 14} q 10 4 18 0"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{i}</g>'


def wolf(x, y, s=1.0):
    return hund_pose("auf", "unten", "zu", "normal", "f-blau-weich", x, y, s, wolf=True)


def rind(x, y, s=1.0):
    i = '<path d="M-74 -30 C -84 -10, -84 10, -80 26" fill="none" style="stroke:var(--tinte)" stroke-width="4"/><path class="d" d="M-84 22 q 4 10 8 0 Z"/>'
    for bx in (-56, -40, 40, 56):
        i += f'<path class="s f-weiss" d="M{bx - 8} 0 V 44 H {bx + 8} V 0 Z"/><rect class="d" x="{bx - 8}" y="40" width="16" height="7" rx="2"/>'
    i += '<path class="s f-weiss" d="M-76 -36 C -76 -64, 50 -66, 66 -46 C 74 -34, 70 4, 60 8 C 20 14, -40 14, -66 8 C -78 2, -80 -20, -76 -36 Z"/>'
    i += '<path class="d" d="M-50 -58 C -30 -60, -20 -44, -32 -30 C -46 -24, -62 -40, -50 -58 Z M 10 -60 C 30 -62, 40 -46, 26 -34 C 12 -30, 2 -46, 10 -60 Z"/>'
    i += '<path class="s f-rosa" d="M-10 8 C -10 20, 10 20, 10 8 Z"/>'
    i += '<path class="s f-weiss" d="M58 -50 C 60 -70, 84 -76, 96 -64 L 108 -34 C 112 -22, 96 -16, 84 -20 L 70 -24 C 62 -28, 56 -36, 58 -50 Z"/>'
    i += '<path class="s f-rosa" d="M92 -34 C 104 -38, 114 -30, 110 -22 C 104 -16, 90 -18, 88 -24 Z"/><circle class="d" cx="98" cy="-28" r="1.6"/><circle class="d" cx="106" cy="-27" r="1.6"/>'
    i += '<circle class="d" cx="80" cy="-54" r="3"/><path class="s f-sand" d="M70 -66 q -6 -16 4 -22 q -2 10 6 18 Z M 90 -68 q 4 -16 14 -16 q -6 8 -4 18 Z"/>'
    i += '<path class="s f-weiss" d="M62 -60 l -16 -8 l 14 14 Z"/>'
    return _g(x, y, s, i)


def schwein(x, y, s=1.0):
    i = '<path class="s2" fill="none" d="M-70 -18 c -12 -6, -8 -18, 0 -14 c 8 4, 0 14, -8 10"/>'
    for bx in (-46, -30, 34, 50):
        i += f'<path class="s f-rosa" d="M{bx - 7} 4 V 34 H {bx + 7} V 4 Z"/><path class="d" d="M{bx - 7} 30 h 14 v 6 h -14 Z"/>'
    i += '<path class="s f-rosa" d="M-70 -14 C -72 -50, 50 -56, 66 -30 C 74 -16, 70 10, 54 14 C 20 20, -40 20, -60 12 C -70 6, -70 -4, -70 -14 Z"/>'
    i += '<path class="s f-rosa" d="M60 -34 C 70 -48, 92 -44, 98 -30 L 104 -14 C 104 -4, 94 0, 84 -2 L 68 -6 Z"/>'
    i += '<ellipse class="s f-rosa-tief" cx="104" cy="-14" rx="7" ry="10"/><circle class="d" cx="103" cy="-17" r="1.5"/><circle class="d" cx="103" cy="-10" r="1.5"/>'
    i += '<circle class="d" cx="84" cy="-30" r="2.6"/><path class="s f-rosa-tief" d="M70 -42 L 66 -62 L 84 -46 Z"/>'
    return _g(x, y, s, i)


def huhn(x, y, s=1.0, fill="f-braun"):
    i = '<path class="s2 k-bernstein" fill="none" stroke-width="3" d="M-6 30 V 50 l -8 6 M -6 50 l 6 6 M 10 30 V 50 l -8 6 M 10 50 l 6 6"/>'
    i += f'<path class="s {fill}" d="M-56 -30 C -50 -10, -40 4, -40 4 C -60 -4, -70 -24, -66 -46 C -60 -40, -56 -36, -56 -30 Z"/>'
    i += f'<path class="s {fill}" d="M-46 0 C -50 -26, -10 -30, 14 -24 L 24 -40 C 30 -50, 44 -50, 48 -40 L 46 -18 C 44 6, 30 30, 0 32 C -26 34, -42 22, -46 0 Z"/>'
    i += '<path class="s f-rosa-tief" d="M30 -50 c 0 -10, 6 -10, 6 -2 c 2 -8, 8 -8, 8 0 c 4 -4, 8 0, 4 6 Z"/><path class="s f-rosa-tief" d="M46 -30 c 6 4, 6 12, 0 14 c -4 -2, -4 -10, 0 -14 Z"/>'
    i += '<path class="s f-gelb" d="M48 -38 L 60 -34 L 48 -30 Z"/><circle class="d" cx="38" cy="-38" r="2.4"/>'
    i += '<path class="s2" fill="none" d="M-20 -8 C -10 6, 10 8, 20 -4"/>'
    return _g(x, y, s, i)


# ---------------------------------------------------------------- Figuren
def wolf_zu_hund():
    i = blob(130, 120, 110, 90, "f-blau-weich", 0) + wolf(130, 120, 0.85)
    i += text(130, 214, "Wolf", "h") + text(130, 238, "Vorfahre aller Hunde", "hk")
    i += pfeil(250, 110, 320, 110, "s k-koralle") + text(285, 92, "Zucht", "hk")
    i += text(285, 136, "über viele", "hk") + text(285, 156, "Generationen", "hk")
    i += hund_pose("haengend", "hoch", "zu", "normal", "f-sand", 420, 120, 0.7)
    i += f'<g transform="translate(540 150) scale(1.15 0.55)">{hund_pose("haengend", "mitte", "zu", "normal", "f-braun", 0, 0, 0.6)}</g>'
    i += hund_pose("auf", "mitte", "zu", "normal", "f-gelb", 600, 92, 0.42)
    i += text(500, 214, "Hunderassen", "h") + text(500, 238, "groß, klein, kurzbeinig …", "hk")
    return svg("0 0 680 250", i, "Vom Wolf zum Hund",
               "Links ein Wolf. Ein Pfeil mit der Aufschrift Zucht über viele Generationen führt zu verschiedenen Hunderassen: einem großen Hund mit Schlappohren, einem kurzbeinigen und einem kleinen Hund.")


def koerpersprache():
    posen = [("freundlich", ("haengend", "hoch", "offen", "normal"), "Schwanz wedelt, Maul locker"),
             ("ängstlich", ("angelegt", "eingeklemmt", "zu", "geduckt"), "Schwanz eingeklemmt, geduckt"),
             ("drohend", ("auf", "hoch", "zaehne", "gestraeubt"), "Zähne zeigen, Fell gesträubt")]
    i = ""
    for k, (name, pose, unter) in enumerate(posen):
        x = 115 + k * 225
        i += f'<rect class="s2 f-weiss" x="{x - 108}" y="8" width="216" height="244" rx="16"/>'
        i += hund_pose(*pose, x=x - 6, y=128, s=0.78)
        i += text(x, 206, name, "h") + text(x, 232, unter, "hk")
    return svg("0 0 690 260", i, "Die Körpersprache des Hundes",
               "Drei Hunde: Freundlich mit wedelndem Schwanz und lockerem Maul. Ängstlich mit angelegten Ohren, eingeklemmtem Schwanz und geducktem Körper. "
               "Drohend mit gezeigten Zähnen, gesträubtem Fell und steil erhobenem Schwanz.")


def _kiefer(x, y, art):
    """Schematischer Ober- und Unterkiefer von der Seite (Maul links)."""
    i = ""
    if art == "hund":
        i += f'<path class="s f-gelb-weich" d="M{x} {y} H {x + 240} V {y - 34} C {x + 180} {y - 60}, {x + 40} {y - 40}, {x} {y - 14} Z"/>'
        i += f'<path class="s f-gelb-weich" d="M{x} {y + 30} H {x + 240} V {y + 66} C {x + 180} {y + 74}, {x + 40} {y + 56}, {x} {y + 40} Z"/>'
        # Zähne oben (nach unten zeigend)
        z = ""
        z += "".join(f'<path class="s f-weiss" d="M{x + 6 + k * 9} {y} v 10 l 3 3 l 3 -3 v -10 Z"/>' for k in range(3))
        z += f'<path class="s f-weiss" d="M{x + 36} {y} L {x + 42} {y + 30} L {x + 50} {y} Z"/>'
        z += "".join(f'<path class="s f-weiss" d="M{x + 62 + k * 22} {y} l 8 14 l 8 -14 Z"/>' for k in range(3))
        z += f'<path class="s f-rosa" d="M{x + 130} {y} l 10 22 l 10 -14 l 10 18 l 12 -26 Z"/>'
        z += "".join(f'<path class="s f-weiss" d="M{x + 180 + k * 26} {y} v 10 q 10 6 20 0 v -10 Z"/>' for k in range(2))
        # Zähne unten (nach oben zeigend)
        z += "".join(f'<path class="s f-weiss" d="M{x + 6 + k * 9} {y + 30} v -10 l 3 -3 l 3 3 v 10 Z"/>' for k in range(3))
        z += f'<path class="s f-weiss" d="M{x + 52} {y + 30} L {x + 58} {y} L {x + 66} {y + 30} Z"/>'
        z += "".join(f'<path class="s f-weiss" d="M{x + 80 + k * 20} {y + 30} l 7 -12 l 7 12 Z"/>' for k in range(2))
        z += f'<path class="s f-rosa" d="M{x + 140} {y + 30} l 8 -20 l 12 12 l 8 -16 l 12 24 Z"/>'
        z += "".join(f'<path class="s f-weiss" d="M{x + 188 + k * 24} {y + 30} v -10 q 10 -6 20 0 v 10 Z"/>' for k in range(2))
        i += z
    else:
        i += f'<path class="s f-gelb-weich" d="M{x} {y} H {x + 240} V {y - 34} C {x + 180} {y - 56}, {x + 40} {y - 40}, {x} {y - 14} Z"/>'
        i += f'<path class="s f-gelb-weich" d="M{x} {y + 30} H {x + 240} V {y + 66} C {x + 180} {y + 74}, {x + 40} {y + 56}, {x} {y + 40} Z"/>'
        i += f'<rect class="s f-sand" x="{x + 2}" y="{y - 2}" width="50" height="10" rx="4"/>'
        i += "".join(f'<path class="s f-weiss" d="M{x + 4 + k * 12} {y + 30} l 2 -16 h 8 l 2 16 Z"/>' for k in range(4))
        for k in range(6):
            bx = x + 112 + k * 21
            i += f'<rect class="s f-weiss" x="{bx}" y="{y}" width="19" height="13" rx="2"/><path class="s2" fill="none" d="M{bx + 3} {y + 9} l 4 -5 l 4 5 l 4 -5"/>'
            i += f'<rect class="s f-weiss" x="{bx}" y="{y + 17}" width="19" height="13" rx="2"/><path class="s2" fill="none" d="M{bx + 3} {y + 21} l 4 5 l 4 -5 l 4 5"/>'
    return i


def gebisse():
    i = '<rect class="s2 f-weiss" x="10" y="10" width="330" height="250" rx="16"/><rect class="s2 f-weiss" x="360" y="10" width="330" height="250" rx="16"/>'
    i += text(175, 42, "Hund: Fleischfresser", "h") + text(525, 42, "Rind: Pflanzenfresser", "h")
    i += _kiefer(55, 120, "hund") + _kiefer(405, 120, "rind")
    i += text(98, 70, "Fangzahn", "hk") + linie(98, 76, 98, 138)
    i += text(206, 70, "Reißzahn", "hk") + linie(206, 76, 206, 134)
    i += text(66, 222, "Schneidezähne", "hk") + linie(70, 206, 70, 152)
    i += text(262, 222, "Backenzähne", "hk") + linie(258, 206, 252, 152)
    i += text(432, 70, "Hornplatte", "hk") + linie(432, 76, 432, 118)
    i += text(590, 70, "breite Mahlzähne", "hk") + linie(590, 76, 590, 118)
    i += text(420, 222, "Schneidezähne", "hk") + linie(430, 206, 432, 150)
    i += text(510, 222, "Lücke", "hk") + linie(500, 206, 488, 140)
    return svg("0 0 700 270", i, "Fleischfressergebiss und Pflanzenfressergebiss",
               "Links das Gebiss des Hundes: kleine Schneidezähne, lange spitze Fangzähne, scharfe Reißzähne und Backenzähne. "
               "Rechts das Gebiss des Rindes: oben eine Hornplatte statt Schneidezähnen, unten Schneidezähne, eine Lücke und breite Mahlzähne mit Schmelzfalten.")


def katze_krallen():
    def pfote(x, y, krallen):
        i = f'<path class="s f-gelb" d="M{x - 50} {y + 40} C {x - 54} {y - 10}, {x + 54} {y - 10}, {x + 50} {y + 40} Z"/>'
        for k, dx in enumerate((-32, -11, 11, 32)):
            i += f'<ellipse class="s f-gelb" cx="{x + dx}" cy="{y - 2}" rx="12" ry="16"/><ellipse class="s f-rosa" cx="{x + dx}" cy="{y + 2}" rx="6" ry="8"/>'
            if krallen:
                i += f'<path class="s f-weiss" d="M{x + dx - 4} {y - 16} C {x + dx - 2} {y - 34}, {x + dx + 8} {y - 40}, {x + dx + 10} {y - 36} C {x + dx + 4} {y - 30}, {x + dx + 4} {y - 22}, {x + dx + 4} {y - 16} Z"/>'
        i += f'<path class="s f-rosa" d="M{x - 22} {y + 30} C {x - 24} {y + 14}, {x + 24} {y + 14}, {x + 22} {y + 30} Z"/>'
        return i
    i = pfote(150, 120, False) + pfote(470, 120, True)
    i += text(150, 200, "Krallen eingezogen", "h") + text(150, 226, "lautlos schleichen, Krallen bleiben scharf", "hk")
    i += text(470, 200, "Krallen ausgefahren", "h") + text(470, 226, "zum Festhalten der Beute und Klettern", "hk")
    i += pfeil(250, 110, 360, 110, "s k-koralle")
    return svg("0 0 640 240", i, "Die Krallen der Katze",
               "Links eine Katzenpfote mit eingezogenen Krallen und weichen Ballen. Rechts dieselbe Pfote mit ausgefahrenen, gebogenen Krallen.")


def katzenauge():
    def auge(x, y, breite, titel, unter):
        i = f'<path class="s f-weiss" d="M{x - 80} {y} C {x - 40} {y - 50}, {x + 40} {y - 50}, {x + 80} {y} C {x + 40} {y + 50}, {x - 40} {y + 50}, {x - 80} {y} Z"/>'
        i += f'<circle class="s f-gruen" cx="{x}" cy="{y}" r="36"/><ellipse class="d" cx="{x}" cy="{y}" rx="{breite}" ry="32"/><circle class="f-weiss" cx="{x + 10}" cy="{y - 12}" r="4"/>'
        return i + text(x, y + 74, titel, "h") + text(x, y + 98, unter, "hk")
    i = auge(160, 80, 4, "bei hellem Licht", "Pupille ist ein schmaler Schlitz") + auge(480, 80, 28, "in der Dämmerung", "Pupille ist weit geöffnet")
    i += Z.sonne(40, 30, 14)
    return svg("0 0 640 200", i, "Das Katzenauge bei Licht und bei Dämmerung",
               "Bei hellem Licht ist die Pupille der Katze ein schmaler senkrechter Schlitz. In der Dämmerung ist sie weit geöffnet und lässt viel Licht ins Auge.")


def wiederkaeuer():
    i = '<path class="s f-rosa-weich" d="M120 70 C 80 40, 60 120, 120 160 C 200 220, 330 200, 360 140 C 380 100, 340 60, 290 70 C 240 80, 180 100, 120 70 Z"/>'
    i += '<circle class="s f-rosa" cx="400" cy="100" r="34"/><path class="s2" fill="none" d="M380 86 l 40 28 M 384 112 l 32 -24"/>'
    i += '<ellipse class="s f-gelb-weich" cx="480" cy="150" rx="40" ry="34"/><path class="s2" fill="none" d="M450 136 h 60 M 448 150 h 64 M 450 164 h 60"/>'
    i += '<path class="s f-gruen-weich" d="M530 150 C 560 110, 640 130, 630 180 C 620 220, 560 214, 540 196 Z"/>'
    i += '<path d="M40 30 C 120 30, 200 40, 260 74" fill="none" style="stroke:var(--tinte)" stroke-width="12" stroke-linecap="round"/><path d="M40 30 C 120 30, 200 40, 260 74" fill="none" style="stroke:var(--ill-rosa)" stroke-width="7" stroke-linecap="round"/>'
    i += text(230, 150, "Pansen", "h") + text(400, 160, "Netzmagen", "hk") + text(480, 214, "Blättermagen", "hk") + text(585, 170, "Labmagen", "hk")
    i += text(40, 20, "Speiseröhre", "hk", "start")
    i += pfeil(130, 50, 200, 70, "s2 k-gruen") + text(150, 104, "1 Gras", "hk")
    i += pfeil(380, 66, 230, 40, "s2 k-koralle", 30) + text(320, 24, "2 zurück ins Maul: wiederkauen", "hk")
    i += pfeil(434, 104, 452, 124, "s2 k-gruen") + pfeil(520, 150, 540, 152, "s2 k-gruen") + pfeil(630, 196, 660, 230, "s2 k-gruen") + text(664, 250, "Darm", "hk", "end")
    return svg("0 0 680 260", i, "Der Magen eines Wiederkäuers",
               "Das Gras gelangt über die Speiseröhre in den großen Pansen und den Netzmagen. Von dort wird der Futterbrei zum Wiederkauen zurück ins Maul gebracht. "
               "Danach gelangt er in den Blättermagen, den Labmagen und schließlich in den Darm.")


def eiercode():
    i = '<path class="s f-sand" d="M140 24 C 210 24, 250 130, 250 180 C 250 244, 200 276, 140 276 C 80 276, 30 244, 30 180 C 30 130, 70 24, 140 24 Z"/>'
    i += '<text class="h" x="140" y="160" text-anchor="middle" style="font-size:26px;fill:var(--koralle)">1-DE-0512341</text>'
    teile = [("1", "Haltungsform", 90, 104, "k-koralle"), ("DE", "Herkunftsland", 112, 142, "k-blau"), ("0512341", "Betrieb und Stall", 150, 232, "k-gruen")]
    for k, (t, erkl, x1, x2, farbe) in enumerate(teile):
        i += f'<path class="{farbe}" stroke-width="4" stroke-linecap="round" fill="none" d="M{x1} 170 H {x2}"/>'
        i += f'<path class="{farbe}" stroke-width="4" stroke-linecap="round" fill="none" d="M300 {58 + k * 60} H 330"/>' + text(340, 66 + k * 60, f"{t} = {erkl}", "h", "start")
    tab = [("0", "Ökologische Haltung (Bio)"), ("1", "Freilandhaltung"), ("2", "Bodenhaltung"), ("3", "Käfighaltung")]
    y0 = 236
    i += text(310, y0 - 20, "Haltungsform:", "hk", "start")
    for k, (c, n) in enumerate(tab):
        i += text(310 + (k % 2) * 190, y0 + 4 + (k // 2) * 24, f"{c}  {n}", "hk", "start")
    return svg("0 0 700 300", i, "Der Code auf dem Ei",
               "Auf einem Ei steht zum Beispiel 1-DE-0512341. Die erste Ziffer zeigt die Haltungsform: 0 Bio, 1 Freiland, 2 Boden, 3 Käfig. "
               "DE steht für Deutschland, die Zahlen danach für den Betrieb und den Stall.")


FIGUREN = {
    "wolf_zu_hund": (wolf_zu_hund, "Alle Hunderassen stammen vom Wolf ab."),
    "koerpersprache": (koerpersprache, "Hunde zeigen mit ihrem Körper, wie sie sich fühlen."),
    "gebisse": (gebisse, "Das Gebiss verrät, was ein Tier frisst (schematisch)."),
    "katze_krallen": (katze_krallen, "Katzen können ihre Krallen einziehen und ausfahren."),
    "katzenauge": (katzenauge, "Die Pupille der Katze passt sich dem Licht an."),
    "wiederkaeuer": (wiederkaeuer, "Der Weg des Grases durch den Magen eines Rindes (schematisch)."),
    "eiercode": (eiercode, "Der Erzeugercode auf dem Ei verrät, wie die Hennen gehalten wurden."),
}


# ---------------------------------------------------------------- Kopfbilder und Symbole
def reihe2_kopf():
    i = (blob(270, 140, 250, 110, "f-rosa-weich", -3) + hund_pose("haengend", "hoch", "offen", "normal", "f-sand", 130, 150, 0.8)
         + katze(300, 150, 1.1) + huhn(420, 180, 0.8) + schwein(470, 90, 0.5) + funkeln(520, 30, 0.9) + funkeln(40, 40, 0.7, "k-blau"))
    return deko("0 0 540 270", i, "ill kopf-bild")


def kopf(slug):
    h = blob(300, 112, 280, 96, "f-rosa-weich", 2)
    bilder = {
        "01-vom-wolf-zum-hund": wolf(170, 130, 0.8) + pfeil(270, 110, 330, 110, "s k-koralle") + hund_pose("haengend", "hoch", "offen", "normal", "f-sand", 440, 130, 0.8),
        "02-der-hund": hund_pose("auf", "hoch", "offen", "normal", "f-sand", 260, 140, 0.95) + Z.funkeln(480, 50, 0.8) + '<path class="s2 k-blau" fill="none" d="M400 70 q 20 10 40 0 M 410 90 q 20 10 40 0"/>',
        "03-die-katze": katze(200, 120, 1.3) + Z.maus(400, 160, 0.9),
        "04-nutztiere": rind(160, 120, 0.8) + schwein(340, 130, 0.65) + huhn(480, 130, 0.7),
        "05-artgerechte-haltung": huhn(170, 130, 0.8) + huhn(260, 140, 0.6, "f-weiss") + '<path class="s2 k-gruen" fill="none" d="M60 190 C 200 170, 400 200, 560 180"/>' + Z.sonne(500, 50, 18) + blatt(380, 150, 0.8, 20),
    }
    return deko("0 0 600 220", h + bilder[slug], "ill lt-kopf")


SYMBOLE = {
    "01-vom-wolf-zum-hund": wolf(30, 40, 0.24),
    "02-der-hund": hund_pose("auf", "hoch", "zu", "normal", "f-sand", 26, 42, 0.24),
    "03-die-katze": katze(32, 34, 0.5),
    "04-nutztiere": rind(30, 36, 0.24),
    "05-artgerechte-haltung": huhn(30, 34, 0.5),
    "koerpersprache-modell": hund_pose("angelegt", "eingeklemmt", "zu", "geduckt", "f-sand", 26, 42, 0.24),
    "gebiss-modell": '<path class="s f-weiss" d="M16 16 L 24 48 L 32 16 Z"/><path class="s f-weiss" d="M34 16 l 6 14 l 6 -10 l 6 14 l 4 -18 Z"/>',
}
for _slug, _f in [("r2-gebiss-zuordnen", Z.sym_zuordnen), ("r2-hund-katze-sortieren", Z.sym_sortieren), ("r2-wiederkaeuer-reihenfolge", Z.sym_reihenfolge),
                  ("r2-nutztiere-lueckentext", Z.sym_luecke), ("r2-eiercode-zuordnen", Z.sym_zuordnen), ("r2-quiz", Z.sym_quiz),
                  ("r2-fachbegriffe", Z.sym_training), ("r2-schreiben", Z.sym_schreiben)]:
    SYMBOLE[_slug] = _f()

Z.SYMBOLE.update(SYMBOLE)
for _slug in ["01-vom-wolf-zum-hund", "02-der-hund", "03-die-katze", "04-nutztiere", "05-artgerechte-haltung"]:
    Z.KOEPFE[_slug] = (lambda s=_slug: kopf(s))
Z.KOPFBILDER[2] = reihe2_kopf

# ---------------------------------------------------------------- Übungstest
TEST_POSEN = [("A", ("auf", "hoch", "zaehne", "gestraeubt")), ("B", ("auf", "unten", "zu", "normal")),
              ("C", ("angelegt", "eingeklemmt", "zu", "geduckt")), ("D", ("haengend", "hoch", "offen", "normal"))]


def koerpersprache_test():
    i = ""
    for k, (b, pose) in enumerate(TEST_POSEN):
        x = 90 + k * 170
        i += f'<rect class="s2 f-weiss" x="{x - 80}" y="8" width="160" height="196" rx="14"/>'
        i += hund_pose(*pose, x=x - 4, y=112, s=0.62)
        i += f'<circle class="s2 f-gelb" cx="{x}" cy="176" r="15"/>' + text(x, 182, b, "h")
    return svg("0 0 690 212", i, "Vier Hunde in verschiedenen Stimmungen",
               "Hund A zeigt die Zähne, das Fell ist gesträubt, der Schwanz steht hoch. Hund B steht ruhig mit hängendem Schwanz und geschlossenem Maul. "
               "Hund C ist geduckt, die Ohren sind angelegt, der Schwanz ist eingeklemmt. Hund D hat ein offenes Maul und einen hoch wedelnden Schwanz.")


def gebiss_test():
    i = '<rect class="s2 f-weiss" x="10" y="10" width="340" height="250" rx="16"/>' + _kiefer(55, 120, "hund")
    marken = [("1", 98, 138, 98, 52), ("2", 252, 152, 290, 222), ("3", 70, 152, 40, 222), ("4", 206, 134, 206, 52)]
    for n, px, py, tx, ty in marken:
        i += linie(px, py, tx, ty + (14 if ty < 100 else -14)) + f'<circle class="s2 f-gelb" cx="{tx}" cy="{ty}" r="14"/>' + text(tx, ty + 6, n, "h")
    return svg("0 0 360 270", i, "Gebiss des Hundes mit nummerierten Zähnen",
               "Schematisches Hundegebiss von der Seite, das Maul zeigt nach links. Nummer 1 zeigt auf den langen, spitzen Zahn vorne im Oberkiefer. "
               "Nummer 2 zeigt auf die hinteren Zähne. Nummer 3 zeigt auf die kleinen Zähne ganz vorne. Nummer 4 zeigt auf den großen, scharfen Zahn in der Mitte des Oberkiefers.")


FIGUREN["koerpersprache_test"] = (koerpersprache_test, "Welche Stimmung zeigt welcher Hund?")
FIGUREN["gebiss_test"] = (gebiss_test, "Das Gebiss des Hundes (schematisch)")
SYMBOLE["r2-uebungstest"] = Z.sym_quiz()
Z.SYMBOLE.update(SYMBOLE)
