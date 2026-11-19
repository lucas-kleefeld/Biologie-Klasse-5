"""Zeichnungen der Reihe 4: Blütenpflanzen."""
import math
import zeichnungen as Z
from zeichnungen import svg, deko, text, pfeil, linie, blob, funkeln, blatt, _g, sonne, blume, tropfen


# ---------------------------------------------------------------- Pflanze
def pflanze_aufbau():
    i = '<rect class="f-braun" x="0" y="300" width="640" height="120" opacity=".35"/><path class="s2" fill="none" d="M0 300 H 640"/>'
    # Wurzeln
    i += '<path class="s2 k-bernstein" fill="none" stroke-width="3" d="M300 300 C 300 340, 290 370, 280 410 M 300 320 C 270 330, 250 350, 236 380 M 300 320 C 330 330, 350 350, 366 386 M 296 350 C 280 360, 270 370, 262 400 M 304 350 C 320 362, 330 380, 334 404"/>'
    # Sprossachse
    i += '<path class="k-gruen" stroke-width="7" fill="none" stroke-linecap="round" d="M300 300 C 304 240, 296 170, 300 90"/>'
    i += blatt(250, 220, 1.5, -60) + blatt(352, 180, 1.4, 60) + blatt(262, 140, 1.0, -55)
    # Blüte
    i += "".join(f'<ellipse class="s f-rosa" cx="300" cy="50" rx="13" ry="26" transform="rotate({a} 300 76)"/>' for a in range(0, 360, 72))
    i += '<circle class="s f-gelb" cx="300" cy="76" r="14"/>'
    lab = [("Blüte", 470, 70, 330, 72, "Fortpflanzung"), ("Laubblatt", 470, 170, 380, 176, "bildet Nährstoffe mithilfe von Licht"),
           ("Sprossachse", 60, 250, 296, 250, "trägt die Pflanze, leitet Wasser"), ("Wurzel", 470, 360, 350, 372, "hält fest, nimmt Wasser auf")]
    for t, tx, ty, zx, zy, u in lab:
        anker = "start" if tx > 300 else "start"
        i += text(tx, ty, t, "h", anker) + text(tx, ty + 22, u, "hk", anker)
        i += linie(tx - 6 if tx > 300 else tx + 120, ty - 6, zx, zy)
    return svg("0 0 680 420", i, "Aufbau einer Blütenpflanze",
               "Eine Blütenpflanze besteht aus Wurzel, Sprossachse, Laubblättern und Blüte. Die Wurzel hält die Pflanze im Boden und nimmt Wasser auf. "
               "Die Sprossachse trägt die Pflanze und leitet Wasser. Die Laubblätter bilden mithilfe von Licht Nährstoffe. Die Blüte dient der Fortpflanzung.")


# ---------------------------------------------------------------- Blüte im Längsschnitt (auch für das Modell)
BLUETEN_TEILE = [
    ("kronblatt", "Kronblätter", "Die großen, farbigen Blätter locken mit Farbe und Duft Insekten an."),
    ("kelchblatt", "Kelchblätter", "Die kleinen grünen Blätter umhüllen und schützen die Knospe, bevor sie aufblüht."),
    ("staubbeutel", "Staubbeutel", "Im Staubbeutel entsteht der Blütenstaub, der Pollen. Er enthält die männlichen Keimzellen."),
    ("staubfaden", "Staubfaden", "Der Staubfaden trägt den Staubbeutel. Staubbeutel und Staubfaden bilden zusammen ein Staubblatt, den männlichen Teil der Blüte."),
    ("narbe", "Narbe", "Die klebrige Narbe fängt Pollenkörner auf."),
    ("griffel", "Griffel", "Durch den Griffel wächst nach der Bestäubung der Pollenschlauch nach unten."),
    ("fruchtknoten", "Fruchtknoten", "Im Fruchtknoten liegt die Samenanlage. Aus dem Fruchtknoten wird nach der Befruchtung die Frucht. Narbe, Griffel und Fruchtknoten bilden zusammen den Stempel, den weiblichen Teil der Blüte."),
    ("samenanlage", "Samenanlage", "Die Samenanlage enthält die weibliche Eizelle. Nach der Befruchtung entwickelt sie sich zum Samen."),
    ("bluetenboden", "Blütenboden", "Auf dem Blütenboden sitzen alle Blütenteile. Er enthält oft Nektar, einen süßen Saft für Insekten."),
]


def _bluete_teile():
    T = {}
    T["kronblatt"] = ('<path class="s f-rosa kf" d="M250 196 C 170 150, 110 90, 130 60 C 160 40, 230 120, 262 182 Z"/>'
                      '<path class="s f-rosa kf" d="M390 196 C 470 150, 530 90, 510 60 C 480 40, 410 120, 378 182 Z"/>')
    T["kelchblatt"] = ('<path class="s f-gruen kf" d="M262 214 C 220 230, 180 230, 170 216 C 190 200, 230 196, 262 200 Z"/>'
                       '<path class="s f-gruen kf" d="M378 214 C 420 230, 460 230, 470 216 C 450 200, 410 196, 378 200 Z"/>')
    T["bluetenboden"] = '<path class="s f-gruen-weich kf" d="M250 200 C 260 250, 380 250, 390 200 L 372 196 C 360 226, 280 226, 268 196 Z"/><path class="k-gruen" stroke-width="10" d="M320 240 V 300"/>'
    fil, beu = "", ""
    for k, (x0, x1, y1) in enumerate([(276, 236, 110), (290, 262, 96), (350, 378, 96), (364, 404, 110)]):
        fil += f'<path class="s2 kf-s" d="M{x0} 206 C {x0} 160, {x1} 140, {x1} {y1 + 10}" fill="none" style="stroke:var(--tinte)" stroke-width="3.5"/>'
        beu += f'<ellipse class="s f-gelb kf" cx="{x1}" cy="{y1}" rx="9" ry="14"/>'
    T["staubfaden"] = fil
    T["staubbeutel"] = beu
    T["fruchtknoten"] = '<path class="s f-gruen kf" d="M290 210 C 286 176, 300 160, 320 160 C 340 160, 354 176, 350 210 C 340 224, 300 224, 290 210 Z"/>'
    T["samenanlage"] = '<ellipse class="s f-weiss kf" cx="320" cy="194" rx="10" ry="14"/>'
    T["griffel"] = '<path class="s f-gruen-weich kf" d="M314 162 L 314 86 H 326 L 326 162 Z"/>'
    T["narbe"] = '<path class="s f-gelb kf" d="M304 86 C 304 70, 336 70, 336 86 Z"/>'
    return T


def bluete_bild(beschriften=True, interaktiv=False):
    T = _bluete_teile()
    reihe = ["kronblatt", "kelchblatt", "bluetenboden", "staubfaden", "staubbeutel", "fruchtknoten", "samenanlage", "griffel", "narbe"]
    namen = {k: n for k, n, _ in BLUETEN_TEILE}
    teile = ""
    for k in reihe:
        if interaktiv:
            teile += f'<g class="sk-teil" data-teil="{k}" tabindex="0" role="button" aria-label="{namen[k]}">{T[k]}</g>'
        else:
            teile += T[k]
    if not beschriften:
        if interaktiv:
            return f'<svg class="ill bl-bild" viewBox="100 40 440 270" role="group" aria-label="Blüte im Längsschnitt zum Anklicken" xmlns="http://www.w3.org/2000/svg">{teile}</svg>'
        return deko("100 40 440 270", teile)
    lab = [("Narbe", 30, 60, 304, 80), ("Staubbeutel", 30, 110, 228, 108), ("Kronblatt", 30, 160, 166, 120), ("Kelchblatt", 30, 230, 176, 216),
           ("Griffel", 620, 60, 328, 120), ("Staubfaden", 620, 120, 396, 150), ("Fruchtknoten", 620, 180, 350, 196), ("Samenanlage", 620, 240, 330, 196),
           ("Blütenboden", 620, 290, 380, 220)]
    b = ""
    for t, tx, ty, zx, zy in lab:
        b += text(tx, ty + 6, t, "hk", "start" if tx < 300 else "end")
        b += linie(tx + len(t) * 7.8 if tx < 300 else tx - len(t) * 7.8, ty, zx, zy, "s2 gestrichelt")
    b += text(320, 330, "Stempel = Narbe + Griffel + Fruchtknoten", "hk")
    return svg("0 0 640 340", teile + b, "Aufbau einer Kirschblüte im Längsschnitt",
               "Längsschnitt durch eine Blüte: außen grüne Kelchblätter und rosa Kronblätter, innen Staubblätter aus Staubfaden und Staubbeutel. "
               "In der Mitte der Stempel aus Narbe, Griffel und Fruchtknoten mit der Samenanlage. Alles sitzt auf dem Blütenboden.")


def legebild():
    i = ""
    reihen = [("5 Kelchblätter", 5, lambda x: f'<path class="s f-gruen" d="M{x} 60 C {x - 18} 40, {x - 12} 10, {x} 0 C {x + 12} 10, {x + 18} 40, {x} 60 Z"/>'),
              ("5 Kronblätter", 5, lambda x: f'<path class="s f-rosa" d="M{x} 70 C {x - 30} 50, {x - 30} 0, {x} -6 C {x + 30} 0, {x + 30} 50, {x} 70 Z"/>'),
              ("viele Staubblätter", 12, lambda x: f'<path class="s2" d="M{x} 60 V 12"/><ellipse class="s f-gelb" cx="{x}" cy="8" rx="5" ry="8"/>'),
              ("1 Stempel", 1, lambda x: f'<path class="s f-gruen" d="M{x - 14} 60 C {x - 16} 40, {x + 16} 40, {x + 14} 60 Z"/><path class="s f-gruen-weich" d="M{x - 3} 42 V 6 H {x + 3} V 42 Z"/><path class="s f-gelb" d="M{x - 8} 6 C {x - 8} -4, {x + 8} -4, {x + 8} 6 Z"/>')]
    for k, (t, n, f) in enumerate(reihen):
        y = 20 + k * 100
        i += f'<g transform="translate(0 {y})">' + "".join(f(200 + j * (440 // max(n, 1)) // 1 if n > 1 else 420) for j in range(n)) + '</g>'
        i += text(20, y + 40, t, "h", "start")
    return svg("0 0 680 420", i, "Legebild einer Kirschblüte",
               "Die Teile einer Kirschblüte sind von außen nach innen nebeneinandergelegt: 5 Kelchblätter, 5 Kronblätter, viele Staubblätter und 1 Stempel.")


# ---------------------------------------------------------------- Biene, Bestäubung, Befruchtung
def biene(x, y, s=1.0, drehung=0):
    i = '<ellipse class="s f-weiss" cx="-4" cy="-24" rx="16" ry="10" opacity=".85" transform="rotate(-20 -4 -24)"/><ellipse class="s f-weiss" cx="12" cy="-22" rx="14" ry="8" opacity=".85" transform="rotate(20 12 -22)"/>'
    i += '<ellipse class="s f-gelb" cx="-10" cy="0" rx="24" ry="15"/><path class="d" d="M-20 -14 q 4 14 0 28 h 6 q 4 -14 0 -28 Z M -4 -15 q 4 15 0 30 h 6 q 4 -15 0 -30 Z"/>'
    i += '<circle class="s f-braun" cx="20" cy="-2" r="10"/><circle class="d" cx="24" cy="-5" r="2.4"/><path class="s2" fill="none" d="M26 -10 q 8 -12 14 -10 M 22 -11 q 4 -14 10 -14"/>'
    i += '<path class="s2" fill="none" d="M-30 0 l -6 2"/>' + "".join(f'<circle class="f-gelb" cx="{cx}" cy="{cy}" r="3"/>' for cx, cy in [(-6, 16), (0, 18), (6, 15)])
    return _g(x, y, s, i, drehung)


def bestaeubung():
    i = '<rect class="s2 f-weiss" x="10" y="10" width="420" height="300" rx="16"/><rect class="s2 f-weiss" x="450" y="10" width="220" height="300" rx="16"/>'
    i += text(220, 40, "Insektenbestäubung", "h") + text(560, 40, "Windbestäubung", "h")
    i += blume(110, 170, 0.9, "f-rosa") + blume(330, 170, 0.9, "f-rosa")
    i += biene(220, 110, 0.9)
    i += '<path class="s2 gestrichelt" fill="none" d="M126 150 C 150 90, 180 80, 200 100"/>' + pfeil(240, 116, 312, 150, "s2 gestrichelt", -20)
    i += text(220, 286, "Die Biene trägt Pollen von Blüte zu Blüte.", "hk")
    # Hasel
    i += '<path class="s2 k-bernstein" fill="none" stroke-width="4" d="M480 80 C 540 90, 600 80, 650 100"/>'
    for k, x0 in enumerate((510, 560, 610)):
        i += f'<path class="s f-gelb" d="M{x0} {86 + k * 2} C {x0 - 6} 120, {x0 + 2} 150, {x0 + 6} 160 C {x0 + 12} 150, {x0 + 12} 120, {x0 + 6} {86 + k * 2} Z"/>'
        i += "".join(f'<path class="s2" fill="none" d="M{x0 - 2} {y0} h 8"/>' for y0 in range(96 + k * 2, 156, 8))
    i += "".join(f'<circle class="f-gelb s2" cx="{x}" cy="{y}" r="2.5"/>' for x, y in [(530, 190), (560, 210), (600, 180), (620, 220), (580, 240), (540, 230), (640, 200)])
    i += pfeil(470, 200, 650, 250, "s2 k-blau", 20)
    i += text(560, 276, "Hasel: viel Pollen,", "hk") + text(560, 296, "unscheinbare Blüten", "hk")
    return svg("0 0 680 320", i, "Insektenbestäubung und Windbestäubung",
               "Links fliegt eine Biene von Blüte zu Blüte und trägt dabei Pollen mit. Rechts hängen Haselkätzchen an einem Zweig, der Wind trägt ihren Pollen davon.")


def befruchtung():
    i = '<g transform="translate(80 0)">' + '<path class="s f-gruen" d="M120 300 C 100 230, 140 200, 170 200 C 200 200, 240 230, 220 300 C 200 320, 140 320, 120 300 Z"/>'
    i += '<ellipse class="s f-weiss" cx="170" cy="270" rx="16" ry="22"/><circle class="s2 f-rosa" cx="170" cy="270" r="5"/>'
    i += '<path class="s f-gruen-weich" d="M162 204 V 70 H 178 V 204 Z"/><path class="s f-gelb" d="M150 70 C 150 46, 190 46, 190 70 Z"/>'
    i += '<circle class="s f-gelb" cx="176" cy="52" r="7"/>'
    i += '<path class="k-bernstein" stroke-width="3" fill="none" d="M176 58 C 168 90, 174 140, 168 180 C 164 220, 172 240, 170 256"/>'
    i += '</g>'
    i += text(20, 60, "Pollenkorn", "hk", "start") + linie(96, 54, 248, 52)
    i += text(20, 140, "Pollenschlauch", "hk", "start") + linie(126, 134, 248, 140)
    i += text(20, 250, "Eizelle in der", "hk", "start") + text(20, 270, "Samenanlage", "hk", "start") + linie(110, 262, 240, 268)
    i += pfeil(330, 210, 390, 210, "s k-koralle") + text(360, 190, "wird zu", "hk")
    # Kirsche
    i += '<path class="s2 k-gruen" fill="none" stroke-width="3" d="M470 60 C 480 100, 476 130, 470 150"/>' + blatt(500, 70, 0.7, 50)
    i += '<circle class="s f-rosa-tief" cx="470" cy="210" r="64"/><path class="f-weiss" opacity=".5" d="M430 180 a 20 30 0 0 1 20 -20"/>'
    i += '<path class="s f-sand" d="M470 230 m -18 0 a 18 24 0 1 0 36 0 a 18 24 0 1 0 -36 0"/>' + '<path class="s2" stroke-dasharray="4 4" fill="none" d="M406 210 h 128"/>'
    i += text(600, 150, "Frucht", "h", "start") + text(600, 172, "aus dem", "hk", "start") + text(600, 192, "Fruchtknoten", "hk", "start") + linie(596, 160, 530, 190)
    i += text(600, 250, "Samen (Kern)", "h", "start") + text(600, 272, "aus der Samenanlage", "hk", "start") + linie(596, 246, 490, 236)
    return svg("0 0 760 330", i, "Von der Befruchtung zur Frucht",
               "Ein Pollenkorn liegt auf der Narbe. Es bildet einen Pollenschlauch, der durch den Griffel bis zur Eizelle in der Samenanlage wächst. "
               "Nach der Befruchtung wird aus dem Fruchtknoten die Frucht, zum Beispiel eine Kirsche, und aus der Samenanlage der Samen, der Kirschkern.")


# ---------------------------------------------------------------- Verbreitung
def loewenzahn_frucht(x, y, s=1.0):
    i = '<path class="s2" d="M0 40 V -20"/><ellipse class="s f-braun" cx="0" cy="46" rx="4" ry="9"/>'
    i += "".join(f'<path class="s2" fill="none" d="M0 -20 L {math.cos(math.radians(a)) * 30:.1f} {-20 + math.sin(math.radians(a)) * 18:.1f}"/>' for a in range(-180, 1, 20))
    return _g(x, y, s, i)


def ahorn_frucht(x, y, s=1.0):
    i = '<path class="s f-gelb-weich" d="M0 0 C -20 -10, -60 -20, -76 -6 C -60 6, -30 10, 0 8 Z"/><path class="s f-gelb-weich" d="M0 0 C 20 -10, 60 -20, 76 -6 C 60 6, 30 10, 0 8 Z"/>'
    i += '<ellipse class="s f-braun" cx="-8" cy="4" rx="9" ry="7"/><ellipse class="s f-braun" cx="8" cy="4" rx="9" ry="7"/>'
    return _g(x, y, s, i)


def klette(x, y, s=1.0):
    i = '<circle class="s f-gruen" cx="0" cy="0" r="22"/>' + "".join(f'<path class="s2" fill="none" d="M{math.cos(math.radians(a)) * 20:.1f} {math.sin(math.radians(a)) * 20:.1f} L {math.cos(math.radians(a)) * 34:.1f} {math.sin(math.radians(a)) * 34:.1f} q 4 4 -2 6"/>' for a in range(0, 360, 30))
    return _g(x, y, s, i)


def springkraut(x, y, s=1.0):
    i = '<path class="s f-gruen" d="M-50 0 C -40 -14, 40 -14, 50 0 C 40 14, -40 14, -50 0 Z"/>'
    i += '<path class="s2 k-gruen" fill="none" d="M10 -8 C 40 -40, 70 -30, 80 -10 M 10 8 C 40 40, 70 30, 84 12"/>'
    i += "".join(f'<circle class="s f-braun" cx="{cx}" cy="{cy}" r="5"/>' for cx, cy in [(96, -30), (110, 4), (92, 36)])
    i += pfeil(70, -20, 110, -40, "s2 k-koralle") + pfeil(70, 20, 110, 40, "s2 k-koralle")
    return _g(x, y, s, i)


def verbreitung():
    kacheln = [("Wind", "Löwenzahn: Schirmchen", loewenzahn_frucht(0, 0, 1.0), "f-blau-weich"),
               ("Wind", "Ahorn: Propeller", ahorn_frucht(0, 0, 0.9), "f-blau-weich"),
               ("Tiere fressen", "Kirsche: Vögel fressen sie", '<circle class="s f-rosa-tief" cx="0" cy="10" r="26"/><path class="s2 k-gruen" fill="none" stroke-width="3" d="M0 -16 C 4 -30, 10 -40, 20 -46"/>', "f-rosa-weich"),
               ("Tiere tragen", "Klette: Haken im Fell", klette(0, 0, 1.0), "f-rosa-weich"),
               ("Selbst", "Springkraut: schleudert Samen", springkraut(-30, 0, 0.75), "f-gelb-weich")]
    i = ""
    for k, (art, bsp, bild, farbe) in enumerate(kacheln):
        x = 72 + k * 138
        i += f'<rect class="s2 {farbe}" x="{x - 64}" y="8" width="128" height="220" rx="14"/><g transform="translate({x} 90)">{bild}</g>'
        i += text(x, 176, art, "h") + text(x, 200, bsp.split(": ")[0], "hk") + text(x, 220, bsp.split(": ")[1], "hk")
    return svg("0 0 700 236", i, "Wie Samen und Früchte verbreitet werden",
               "Wind: Die Löwenzahnfrucht fliegt mit einem Schirmchen, die Ahornfrucht dreht sich wie ein Propeller. Tiere fressen Kirschen und scheiden die Kerne woanders aus. "
               "Kletten haken sich im Fell von Tieren fest. Das Springkraut schleudert seine Samen selbst weg.")


# ---------------------------------------------------------------- Bohnensamen und Keimung
def bohnensamen():
    i = '<path class="s f-sand" d="M60 120 C 60 50, 220 40, 230 110 C 236 160, 200 200, 140 196 C 90 194, 60 170, 60 120 Z"/>'
    i += '<path class="s2" fill="none" d="M110 110 q 20 -10 40 0"/>' + text(145, 236, "Bohnensamen", "h")
    i += pfeil(250, 120, 320, 120, "s k-koralle") + text(285, 100, "öffnen", "hk")
    i += '<path class="s f-sand" d="M340 120 C 340 50, 500 40, 510 110 C 516 160, 480 200, 420 196 C 370 194, 340 170, 340 120 Z"/>'
    i += '<path class="s f-gelb-weich" d="M352 120 C 352 64, 494 56, 500 112 C 504 156, 474 186, 422 184 C 380 182, 352 162, 352 120 Z"/>'
    i += '<path class="s2 k-gruen" fill="none" stroke-width="4" d="M420 150 C 410 160, 404 170, 400 180"/><path class="s f-gruen" d="M420 150 C 430 126, 450 120, 460 124 C 452 140, 436 150, 420 150 Z"/>'
    i += text(560, 70, "Samenschale", "hk", "start") + linie(556, 66, 506, 92)
    i += text(560, 120, "Keimblatt", "hk", "start") + text(560, 140, "(Nährstoffvorrat)", "hk", "start") + linie(556, 118, 480, 120)
    i += text(560, 190, "erste Laubblätter", "hk", "start") + linie(556, 186, 456, 132)
    i += text(400, 236, "Keimwurzel", "hk") + linie(400, 220, 402, 178)
    return svg("0 0 720 250", i, "Aufbau eines Bohnensamens",
               "Ein Bohnensamen ist außen von der Samenschale umgeben. Innen liegen zwei große Keimblätter mit Nährstoffvorrat. Dazwischen sitzt der Keimling mit Keimwurzel und ersten Laubblättern.")


def _keimstadium(x, tag):
    i = f'<path class="s2" d="M{x - 50} 200 H {x + 50}"/>'
    if tag == 0:
        i += f'<ellipse class="s f-sand" cx="{x}" cy="220" rx="18" ry="12"/>'
    elif tag == 1:
        i += f'<ellipse class="s f-sand" cx="{x}" cy="220" rx="20" ry="14"/><path class="s2 k-bernstein" fill="none" stroke-width="3" d="M{x + 6} 230 C {x + 8} 250, {x + 4} 262, {x + 6} 276"/>'
    elif tag == 2:
        i += f'<path class="k-gruen" stroke-width="5" fill="none" d="M{x} 214 C {x} 190, {x + 16} 180, {x + 16} 196"/><ellipse class="s f-sand" cx="{x + 16}" cy="200" rx="12" ry="9"/>'
        i += f'<path class="s2 k-bernstein" fill="none" stroke-width="3" d="M{x} 216 C {x} 250, {x - 6} 270, {x - 2} 290 M {x} 240 l -14 14 M {x} 250 l 12 16"/>'
    elif tag == 3:
        i += f'<path class="k-gruen" stroke-width="5" fill="none" d="M{x} 214 V 140"/><ellipse class="s f-gelb-weich" cx="{x - 14}" cy="160" rx="14" ry="9"/><ellipse class="s f-gelb-weich" cx="{x + 14}" cy="160" rx="14" ry="9"/>'
        i += blatt(x - 14, 130, 0.5, -40) + blatt(x + 14, 130, 0.5, 40)
        i += f'<path class="s2 k-bernstein" fill="none" stroke-width="3" d="M{x} 216 C {x} 250, {x - 6} 270, {x - 2} 296 M {x} 236 l -16 14 M {x} 252 l 14 16 M {x} 270 l -12 12"/>'
    else:
        i += f'<path class="k-gruen" stroke-width="5" fill="none" d="M{x} 214 V 70"/>' + blatt(x - 22, 120, 0.9, -50) + blatt(x + 22, 120, 0.9, 50) + blatt(x - 14, 76, 0.6, -30) + blatt(x + 14, 76, 0.6, 30)
        i += f'<path class="s f-gelb-weich" opacity=".7" d="M{x - 6} 180 c -10 4, -14 12, -8 16 Z"/>'
        i += f'<path class="s2 k-bernstein" fill="none" stroke-width="3" d="M{x} 216 C {x} 250, {x - 6} 270, {x - 2} 300 M {x} 236 l -20 16 M {x} 252 l 18 18 M {x} 270 l -14 14 M {x} 284 l 12 10"/>'
    return i


def keimung():
    i = '<rect class="f-braun" x="0" y="200" width="700" height="110" opacity=".3"/>'
    for k, t in enumerate(["Tag 0", "Tag 2", "Tag 4", "Tag 7", "Tag 14"]):
        x = 70 + k * 140
        i += _keimstadium(x, k) + text(x, 30, t, "h")
    i += text(350, 330, "Die Keimblätter werden aufgebraucht und schrumpfen.", "hk")
    return svg("0 0 700 340", i, "Keimung einer Bohne",
               "Am Tag 0 liegt der Samen in der Erde. Nach zwei Tagen ist die Samenschale aufgeplatzt und die Keimwurzel wächst nach unten. "
               "Nach vier Tagen schiebt sich der Stängel als Bogen aus der Erde. Nach einer Woche entfalten sich die ersten Laubblätter, nach zwei Wochen ist eine kleine Pflanze gewachsen.")


FIGUREN = {
    "pflanze_aufbau": (pflanze_aufbau, "Die Grundorgane einer Blütenpflanze."),
    "bluete": (lambda: bluete_bild(), "Längsschnitt durch eine Kirschblüte (schematisch)."),
    "legebild": (legebild, "Ein Legebild zeigt alle Teile einer Blüte nebeneinander."),
    "bestaeubung": (bestaeubung, "Pollen wird von Insekten oder vom Wind übertragen."),
    "befruchtung": (befruchtung, "Nach der Befruchtung entstehen Frucht und Samen."),
    "verbreitung": (verbreitung, "Pflanzen verbreiten ihre Samen auf ganz verschiedene Weise."),
    "bohnensamen": (bohnensamen, "So ist ein Samen aufgebaut."),
    "keimung": (keimung, "Aus dem Bohnensamen wächst eine junge Pflanze."),
}


# ---------------------------------------------------------------- Kopfbilder und Symbole
def reihe4_kopf():
    i = (blob(270, 140, 250, 110, "f-gelb-weich", -3) + blume(130, 110, 1.0, "f-rosa") + blume(230, 90, 1.2, "f-blau") + blume(340, 120, 0.9, "f-gelb")
         + biene(430, 80, 0.9, -10) + loewenzahn_frucht(470, 170, 0.8) + funkeln(510, 30, 0.9))
    return deko("0 0 540 270", i, "ill kopf-bild")


def kopf(slug):
    h = blob(300, 112, 280, 96, "f-gelb-weich", 2)
    b = {
        "01-pflanze": blume(300, 40, 1.2, "f-rosa") + sonne(480, 50, 20) + tropfen(130, 150, 1.4),
        "02-bluete": f'<g transform="translate(110 0) scale(0.62)">{"".join(_bluete_teile().values())}</g>',
        "03-bestaeubung": blume(180, 90, 1.0) + biene(320, 70, 1.1) + blume(440, 100, 1.0, "f-blau"),
        "04-verbreitung": loewenzahn_frucht(160, 90, 1.4) + ahorn_frucht(330, 110, 1.2) + klette(480, 110, 1.1),
        "05-keimung": f'<g transform="translate(60 -70)">{_keimstadium(80, 1) + _keimstadium(250, 3) + _keimstadium(420, 4)}</g>',
    }[slug]
    return deko("0 0 600 220", h + b, "ill lt-kopf")


SYMBOLE = {
    "01-pflanze": blume(32, 20, 0.4, "f-rosa"),
    "02-bluete": f'<g transform="translate(-6 -10) scale(0.12)">{"".join(_bluete_teile().values())}</g>',
    "03-bestaeubung": biene(32, 34, 0.8),
    "04-verbreitung": loewenzahn_frucht(32, 30, 0.6),
    "05-keimung": f'<g transform="translate(-2 -6) scale(0.25)">{_keimstadium(130, 3)}</g>',
    "bluete-modell": f'<g transform="translate(-6 -10) scale(0.12)">{"".join(_bluete_teile().values())}</g><circle class="s2 k-koralle" cx="32" cy="12" r="8" fill="none"/>',
    "keimung-modell": tropfen(22, 30, 1.0) + sonne(44, 22, 7) + '<path class="k-gruen" stroke-width="3" fill="none" d="M34 58 V 40"/>',
}
for _slug, _f in [("r4-organe-zuordnen", Z.sym_zuordnen), ("r4-bluete-lueckentext", Z.sym_luecke), ("r4-befruchtung-reihenfolge", Z.sym_reihenfolge),
                  ("r4-verbreitung-sortieren", Z.sym_sortieren), ("r4-bestaeubung-sortieren", Z.sym_sortieren), ("r4-quiz", Z.sym_quiz),
                  ("r4-fachbegriffe", Z.sym_training), ("r4-schreiben", Z.sym_schreiben)]:
    SYMBOLE[_slug] = _f()

Z.SYMBOLE.update(SYMBOLE)
for _slug in ["01-pflanze", "02-bluete", "03-bestaeubung", "04-verbreitung", "05-keimung"]:
    Z.KOEPFE[_slug] = (lambda s=_slug: kopf(s))
Z.KOPFBILDER[4] = reihe4_kopf
