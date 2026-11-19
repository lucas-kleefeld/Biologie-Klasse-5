"""Zeichnungen der Reihe 5: Nutzpflanzen."""
import math
import zeichnungen as Z
from zeichnungen import svg, deko, text, pfeil, linie, blob, funkeln, blatt, _g, aehre, kartoffel, apfel, tropfen


# ---------------------------------------------------------------- Getreide
def _aehre_typ(x, y, art, s=1.0):
    i = f'<path class="s2 k-bernstein" fill="none" stroke-width="3" d="M0 0 V 120"/>'
    if art == "weizen":
        for k in range(7):
            yy = -k * 13
            i += f'<ellipse class="s f-gelb" cx="-7" cy="{yy}" rx="7" ry="10" transform="rotate(-20 -7 {yy})"/><ellipse class="s f-gelb" cx="7" cy="{yy}" rx="7" ry="10" transform="rotate(20 7 {yy})"/>'
    elif art == "roggen":
        for k in range(9):
            yy = -k * 11
            i += f'<ellipse class="s f-gelb-weich" cx="-5" cy="{yy}" rx="5" ry="8" transform="rotate(-20 -5 {yy})"/><ellipse class="s f-gelb-weich" cx="5" cy="{yy}" rx="5" ry="8" transform="rotate(20 5 {yy})"/>'
            i += f'<path class="s2" fill="none" d="M-6 {yy - 7} l -6 -22 M 6 {yy - 7} l 6 -22"/>'
    elif art == "gerste":
        for k in range(7):
            yy = -k * 12
            i += f'<ellipse class="s f-gelb" cx="-6" cy="{yy}" rx="6" ry="9" transform="rotate(-15 -6 {yy})"/><ellipse class="s f-gelb" cx="6" cy="{yy}" rx="6" ry="9" transform="rotate(15 6 {yy})"/>'
            i += f'<path class="s2" fill="none" d="M-7 {yy - 8} l -10 -46 M 7 {yy - 8} l 10 -46"/>'
    elif art == "hafer":
        i += '<path class="s2 k-bernstein" fill="none" stroke-width="2" d="M0 0 V -80 M0 -20 L -30 0 M 0 -40 L 30 -18 M 0 -60 L -26 -40 M 0 -70 L 22 -56"/>'
        for x0, y0 in [(-30, 0), (30, -18), (-26, -40), (22, -56), (0, -84)]:
            i += f'<path class="s f-gelb-weich" d="M{x0} {y0} C {x0 - 6} {y0 + 10}, {x0 + 6} {y0 + 20}, {x0} {y0 + 24} C {x0 + 4} {y0 + 16}, {x0 + 6} {y0 + 8}, {x0} {y0} Z"/>'
    else:  # mais
        i = '<path class="k-gruen" stroke-width="6" fill="none" d="M0 40 V 120"/>'
        i += '<path class="s f-gruen" d="M-4 40 C -30 10, -28 -60, -6 -80 C -12 -40, -10 0, -4 40 Z"/><path class="s f-gruen" d="M4 40 C 30 10, 28 -60, 6 -80 C 12 -40, 10 0, 4 40 Z"/>'
        i += '<ellipse class="s f-gelb" cx="0" cy="-20" rx="15" ry="52"/>' + "".join(f'<path class="s2" fill="none" d="M-13 {yy} H 13"/>' for yy in range(-60, 30, 9))
        i += '<path class="s2 k-bernstein" fill="none" d="M0 -72 q -8 -16 -16 -20 M 0 -72 q 6 -18 14 -22"/>'
    return _g(x, y, s, i)


def getreidearten():
    arten = [("weizen", "Weizen", "Brot, Nudeln, Kuchen"), ("roggen", "Roggen", "dunkles Brot"), ("gerste", "Gerste", "Tierfutter, Malz"),
             ("hafer", "Hafer", "Haferflocken"), ("mais", "Mais", "Futter, Popcorn")]
    i = ""
    for k, (a, n, u) in enumerate(arten):
        x = 70 + k * 136
        i += f'<rect class="s2 f-weiss" x="{x - 62}" y="8" width="124" height="280" rx="14"/>' + _aehre_typ(x, 120, a, 0.9)
        i += text(x, 250, n, "h") + text(x, 274, u, "hk")
    return svg("0 0 690 296", i, "Fünf Getreidearten",
               "Weizen mit dicker Ähre, Roggen mit schlanker Ähre und kurzen Grannen, Gerste mit sehr langen Grannen, Hafer mit lockerer Rispe und Mais mit Kolben.")


def getreidekorn():
    i = '<path class="s f-sand" d="M140 40 C 230 40, 260 160, 240 240 C 230 290, 50 290, 40 240 C 20 160, 50 40, 140 40 Z"/>'
    i += '<path class="s f-weiss" d="M140 54 C 218 54, 244 160, 226 236 C 216 276, 64 276, 54 236 C 36 160, 62 54, 140 54 Z"/>'
    i += '<path class="s f-gelb" d="M120 250 C 120 230, 160 230, 162 252 C 160 272, 120 272, 120 250 Z"/>'
    i += '<path class="s2" fill="none" d="M140 60 V 230"/>'
    i += text(320, 70, "Schale (Kleie)", "h", "start") + text(320, 94, "Ballaststoffe, Mineralstoffe, Vitamine", "hk", "start") + linie(316, 66, 236, 90)
    i += text(320, 160, "Mehlkörper", "h", "start") + text(320, 184, "vor allem Stärke", "hk", "start") + linie(316, 156, 200, 160)
    i += text(320, 250, "Keimling", "h", "start") + text(320, 274, "Fett, Eiweiß, Vitamine", "hk", "start") + linie(316, 246, 164, 252)
    i += text(140, 316, "Vollkornmehl: ganzes Korn", "hk") + text(500, 316, "Weißmehl: nur der Mehlkörper", "hk")
    return svg("0 0 680 330", i, "Längsschnitt durch ein Weizenkorn",
               "Ein Getreidekorn besteht außen aus der Schale, der Kleie, mit Ballaststoffen und Vitaminen. Innen liegt der große Mehlkörper mit Stärke. Unten sitzt der Keimling mit Fett, Eiweiß und Vitaminen. "
               "Für Vollkornmehl wird das ganze Korn gemahlen, für Weißmehl nur der Mehlkörper.")


# ---------------------------------------------------------------- Kartoffel
def kartoffelpflanze():
    i = '<rect class="f-braun" x="0" y="200" width="680" height="200" opacity=".3"/><path class="s2" fill="none" d="M0 200 H 680"/>'
    i += '<path class="k-gruen" stroke-width="6" fill="none" d="M340 200 V 70 M 340 150 L 290 110 M 340 120 L 392 86"/>'
    for x0, y0, d in [(280, 112, -40), (300, 80, -60), (400, 84, 40), (380, 120, 50), (340, 60, 0), (360, 150, 60), (316, 150, -60)]:
        i += blatt(x0, y0, 0.6, d)
    i += "".join(f'<ellipse class="s f-weiss" cx="{340 + 10 * math.cos(math.radians(a)):.0f}" cy="{40 + 10 * math.sin(math.radians(a)):.0f}" rx="7" ry="7"/>' for a in range(0, 360, 72)) + '<circle class="s f-gelb" cx="340" cy="40" r="5"/>'
    i += '<circle class="s f-gruen" cx="420" cy="64" r="9"/><circle class="s f-gruen" cx="432" cy="76" r="8"/>'
    i += '<path class="s2 k-bernstein" fill="none" stroke-width="3" d="M340 210 C 300 230, 250 240, 220 270 M 340 220 C 390 240, 430 250, 460 290 M 340 230 C 330 260, 300 300, 290 330"/>'
    i += kartoffel(210, 286, 0.7) + kartoffel(470, 300, 0.75) + kartoffel(290, 344, 0.55) + kartoffel(360, 262, 0.5)
    i += '<path class="s f-braun" d="M330 236 C 320 220, 360 220, 356 236 C 352 250, 334 250, 330 236 Z" opacity=".8"/>'
    i += '<path class="s2" fill="none" d="M340 240 l -14 30 M 340 240 l 6 34 M 340 240 l 20 26"/>'
    lab = [("Blüte", 520, 40, 352, 40), ("grüne Beeren (giftig!)", 520, 74, 440, 70), ("Laubblätter", 520, 130, 404, 120),
           ("Ausläufer", 520, 230, 440, 260), ("Knolle", 560, 300, 500, 300), ("Mutterknolle", 30, 200, 330, 236), ("Wurzeln", 30, 360, 330, 270)]
    for t, tx, ty, zx, zy in lab:
        i += text(tx, ty + 6, t, "hk", "start") + linie(tx - 4 if tx > 300 else tx + len(t) * 8, ty, zx, zy, "s2 gestrichelt")
    return svg("0 0 700 400", i, "Die Kartoffelpflanze",
               "Oben wachsen Laubblätter, Blüten und grüne, giftige Beeren. Unter der Erde liegen die alte Mutterknolle mit Wurzeln und lange Ausläufer, an deren Enden neue Knollen wachsen.")


def staerkenachweis():
    i = '<ellipse class="s f-gelb-weich" cx="140" cy="140" rx="100" ry="80"/><ellipse class="s2" fill="none" cx="140" cy="140" rx="84" ry="66"/>'
    i += tropfen(140, 46, 1.4, "f-braun") + '<rect class="s f-weiss" x="126" y="-6" width="28" height="36" rx="4"/>'
    i += text(140, 250, "Kartoffelscheibe + Iod-Lösung", "hk")
    i += pfeil(270, 140, 360, 140, "s k-koralle") + text(315, 120, "nach", "hk") + text(315, 166, "1 Minute", "hk")
    i += '<ellipse class="s f-gelb-weich" cx="510" cy="140" rx="100" ry="80"/><ellipse class="s2" fill="none" cx="510" cy="140" rx="84" ry="66"/>'
    i += '<path class="d" opacity=".85" d="M470 120 C 480 90, 540 90, 550 120 C 560 150, 540 180, 510 176 C 480 172, 460 150, 470 120 Z" style="fill:#1f2a5c"/>'
    i += text(510, 250, "blauschwarz: Stärke ist enthalten", "hk")
    return svg("0 0 660 270", i, "Stärkenachweis mit Iod-Lösung",
               "Auf eine Kartoffelscheibe wird ein Tropfen braune Iod-Kaliumiodid-Lösung gegeben. Nach kurzer Zeit färbt sich die Stelle blauschwarz. Das zeigt: Die Kartoffel enthält Stärke.")


# ---------------------------------------------------------------- Gemüse aus allen Pflanzenteilen
def moehre(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-orange" d="M-14 -30 C -14 0, -6 40, 0 60 C 6 40, 14 0, 14 -30 Z"/><path class="s2" fill="none" d="M-10 -10 h 6 M 4 6 h 6 M -6 22 h 5"/>'
                  '<path class="k-gruen" stroke-width="4" fill="none" d="M0 -30 C -6 -50, -16 -60, -20 -70 M 0 -30 C 0 -50, 2 -62, 0 -74 M 0 -30 C 6 -50, 16 -58, 22 -66"/>')


def salat(x, y, s=1.0):
    i = '<ellipse class="s f-gruen" cx="0" cy="10" rx="40" ry="30"/>'
    i += '<path class="s f-gruen-weich" d="M-34 10 C -34 -20, -6 -30, 0 -10 C 6 -30, 34 -20, 34 10 C 20 30, -20 30, -34 10 Z"/>'
    i += '<path class="s f-gruen-weich" d="M-18 6 C -16 -14, 16 -14, 18 6 C 8 18, -8 18, -18 6 Z"/>'
    i += '<path class="s2 k-gruen" fill="none" d="M0 -6 V 28 M -24 4 L -8 20 M 24 4 L 8 20"/>'
    return _g(x, y, s, i)


def spargel(x, y, s=1.0):
    return _g(x, y, s, "".join(f'<path class="s f-gruen-weich" d="M{dx - 6} 50 V -40 C {dx - 6} -56, {dx + 6} -56, {dx + 6} -40 V 50 Z"/><path class="s2" fill="none" d="M{dx - 5} -20 l 5 4 l 5 -4 M {dx - 5} 0 l 5 4 l 5 -4"/>' for dx in (-14, 0, 14)) + '<path class="s k-violett" stroke-width="3" fill="none" d="M-24 30 H 24"/>')


def brokkoli(x, y, s=1.0):
    i = '<path class="s f-gruen-weich" d="M-10 60 L -6 10 H 6 L 10 60 Z"/>'
    i += "".join(f'<circle class="s f-gruen" cx="{cx}" cy="{cy}" r="{r}"/>' for cx, cy, r in [(-24, 0, 18), (24, 0, 18), (0, -14, 22), (-12, -30, 14), (14, -30, 14)])
    return _g(x, y, s, i)


def tomate(x, y, s=1.0):
    return _g(x, y, s, '<circle class="s f-rosa-tief" cx="0" cy="6" r="34"/><path class="s f-gruen" d="M0 -26 l -16 -6 l 10 10 l -12 8 l 14 -4 l 4 12 l 4 -12 l 14 4 l -12 -8 l 10 -10 Z"/>')


def erbse(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-gruen-weich" d="M-50 0 C -30 -26, 30 -26, 50 0 C 30 20, -30 20, -50 0 Z"/>' + "".join(f'<circle class="s f-gruen" cx="{cx}" cy="-2" r="9"/>' for cx in (-28, -9, 10, 29)))


GEMUESE = [("Wurzel", "Möhre", moehre), ("Blatt", "Salat", salat), ("Sprossachse", "Spargel", spargel),
           ("Blüte", "Brokkoli", brokkoli), ("Frucht", "Tomate", tomate), ("Samen", "Erbse", erbse)]


def gemuese():
    i = ""
    for k, (teil, name, f) in enumerate(GEMUESE):
        x = 60 + k * 116
        i += f'<rect class="s2 f-weiss" x="{x - 54}" y="8" width="108" height="210" rx="14"/>' + f(x, 90, 0.8)
        i += text(x, 178, name, "h") + text(x, 202, teil, "hk")
    return svg("0 0 700 226", i, "Gemüse aus verschiedenen Pflanzenteilen",
               "Wir essen von verschiedenen Pflanzen verschiedene Teile: die Wurzel bei der Möhre, Blätter beim Salat, die Sprossachse beim Spargel, die Blüte beim Brokkoli, die Frucht bei der Tomate und die Samen bei der Erbse.")


# ---------------------------------------------------------------- Wildkohl und Kohlsorten
def _kohl(art):
    if art == "wild":
        return '<path class="k-gruen" stroke-width="5" fill="none" d="M0 60 V -30"/>' + blatt(-18, 20, 0.7, -50) + blatt(18, 0, 0.7, 50) + blatt(-14, -20, 0.5, -40) + '<circle class="s f-gelb" cx="-6" cy="-40" r="5"/><circle class="s f-gelb" cx="6" cy="-46" r="5"/><circle class="s f-gelb" cx="0" cy="-34" r="5"/>'
    if art == "kopf":
        return '<circle class="s f-gruen-weich" cx="0" cy="10" r="38"/><path class="s2" fill="none" d="M-30 0 C -10 -20, 10 -20, 30 0 M -34 18 C -10 0, 10 0, 34 18"/>'
    if art == "kohlrabi":
        return '<circle class="s f-violett" cx="0" cy="20" r="30"/><path class="k-gruen" stroke-width="4" fill="none" d="M-10 -6 L -24 -40 M 0 -10 V -46 M 10 -6 L 24 -40"/>' + blatt(-26, -44, 0.4, -30) + blatt(26, -44, 0.4, 30)
    if art == "blume":
        return '<path class="s f-gruen" d="M-40 30 C -40 -10, -20 -30, 0 -20 C 20 -30, 40 -10, 40 30 Z"/>' + "".join(f'<circle class="s f-weiss" cx="{cx}" cy="{cy}" r="12"/>' for cx, cy in [(-18, 4), (0, -8), (18, 4), (-8, 16), (10, 18)])
    if art == "rosen":
        return '<path class="k-gruen" stroke-width="7" fill="none" d="M0 60 V -50"/>' + "".join(f'<circle class="s f-gruen" cx="{sx * 10}" cy="{y0}" r="8"/>' for sx, y0 in [(-1, 40), (1, 26), (-1, 12), (1, -2), (-1, -16), (1, -30)])
    return '<path class="k-gruen" stroke-width="4" fill="none" d="M0 60 V -10"/>' + blatt(-20, 20, 1.0, -45) + blatt(20, 10, 1.0, 45) + blatt(-14, -24, 0.8, -25) + blatt(14, -30, 0.8, 25)


def kohlsorten():
    i = '<rect class="s2 f-gelb-weich" x="270" y="140" width="160" height="170" rx="16"/><g transform="translate(350 220)">' + _kohl("wild") + '</g>'
    i += text(350, 296, "Wildkohl", "h")
    sorten = [("kopf", "Weißkohl", "große Endknospe", 90, 70), ("kohlrabi", "Kohlrabi", "dicke Sprossachse", 610, 70), ("blume", "Blumenkohl", "Blütenstand", 90, 370),
              ("rosen", "Rosenkohl", "Seitenknospen", 610, 370), ("gruen", "Grünkohl", "Blätter", 350, 450)]
    for art, n, u, x, y in sorten:
        i += f'<g transform="translate({x} {y})">{_kohl(art)}</g>' + text(x, y + 74, n, "h") + text(x, y + 96, u, "hk")
        i += pfeil(350 + (x - 350) * 0.25, 225 + (y - 225) * 0.32, 350 + (x - 350) * 0.62, 225 + (y - 225) * 0.62, "s2 k-koralle")
    return svg("0 0 700 570", i, "Vom Wildkohl zu vielen Kohlsorten",
               "In der Mitte der Wildkohl. Pfeile führen zu den gezüchteten Sorten: Weißkohl mit großer Endknospe, Kohlrabi mit dicker Sprossachse, Blumenkohl mit verdicktem Blütenstand, Rosenkohl mit vielen Seitenknospen und Grünkohl mit krausen Blättern.")


def teosinte_mais():
    i = '<g transform="translate(110 150) scale(1.4)"><path class="s2 k-bernstein" fill="none" stroke-width="3" d="M0 -60 V 70"/>' + "".join(f'<path class="s f-braun" d="M-6 {y0} h 12 l -2 10 h -8 Z"/>' for y0 in range(-56, -6, 10)) + '</g>'
    i += text(110, 250, "Teosinte", "h") + text(110, 274, "Wildform, 5 bis 12 harte Körner", "hk")
    i += pfeil(220, 150, 400, 150, "s k-koralle") + text(310, 130, "Auslese über", "hk") + text(310, 176, "Tausende Jahre", "hk")
    i += _aehre_typ(540, 150, "mais", 1.2) + text(540, 322, "Mais", "h") + text(540, 346, "Kulturform, Hunderte Körner", "hk")
    return svg("0 0 680 360", i, "Von der Teosinte zum Mais",
               "Links die wilde Teosinte mit einer kleinen Ähre aus wenigen harten Körnern. Rechts ein großer Maiskolben mit Hunderten Körnern. Durch Auslese über Tausende Jahre ist aus der Teosinte der Mais geworden.")


FIGUREN = {
    "getreidearten": (getreidearten, "Unsere wichtigsten Getreidearten."),
    "getreidekorn": (getreidekorn, "So ist ein Getreidekorn aufgebaut (Längsschnitt, schematisch)."),
    "kartoffelpflanze": (kartoffelpflanze, "Die Kartoffelpflanze über und unter der Erde."),
    "staerkenachweis": (staerkenachweis, "Mit Iod-Lösung kann man Stärke nachweisen."),
    "gemuese": (gemuese, "Gemüse kann aus jedem Teil einer Pflanze bestehen."),
    "kohlsorten": (kohlsorten, "Alle diese Kohlsorten stammen vom Wildkohl ab."),
    "teosinte_mais": (teosinte_mais, "Aus einem unscheinbaren Wildgras wurde der Mais."),
}


# ---------------------------------------------------------------- Kopfbilder und Symbole
def reihe5_kopf():
    i = (blob(270, 140, 250, 110, "f-gelb-weich", -3) + _aehre_typ(110, 120, "weizen", 1.0) + _aehre_typ(160, 130, "gerste", 0.9)
         + kartoffel(280, 200, 1.0) + apfel(390, 120, 1.6) + tomate(470, 190, 0.9) + moehre(240, 90, 0.8) + funkeln(510, 30, 0.9))
    return deko("0 0 540 270", i, "ill kopf-bild")


def kopf(slug):
    h = blob(300, 112, 280, 96, "f-gelb-weich", 2)
    b = {
        "01-getreide": "".join(_aehre_typ(120 + k * 90, 110, a, 0.8) for k, a in enumerate(["weizen", "roggen", "gerste", "hafer", "mais"])),
        "02-kartoffel": kartoffel(200, 120, 1.6) + kartoffel(380, 140, 1.2) + '<path class="k-gruen" stroke-width="5" fill="none" d="M480 180 V 60"/>' + blatt(460, 90, 0.8, -50) + blatt(500, 70, 0.8, 50),
        "03-obst-und-gemuese": apfel(130, 110, 1.6) + moehre(230, 110, 0.9) + brokkoli(330, 110, 0.9) + tomate(430, 120, 0.9) + erbse(520, 130, 0.6),
        "04-zuechtung": f'<g transform="translate(160 120)">{_kohl("wild")}</g>' + pfeil(220, 110, 300, 110, "s k-koralle") + f'<g transform="translate(360 120)">{_kohl("kopf")}</g><g transform="translate(470 120)">{_kohl("kohlrabi")}</g>',
    }[slug]
    return deko("0 0 600 220", h + b, "ill lt-kopf")


SYMBOLE = {
    "01-getreide": _aehre_typ(32, 40, "weizen", 0.36),
    "02-kartoffel": kartoffel(32, 32, 0.6),
    "03-obst-und-gemuese": moehre(32, 34, 0.38),
    "04-zuechtung": f'<g transform="translate(32 34) scale(0.4)">{_kohl("kohlrabi")}</g>',
    "zuechtung-modell": _aehre_typ(32, 40, "mais", 0.32),
    "staerke-modell": tropfen(32, 30, 1.3, "f-braun"),
}
for _slug, _f in [("r5-gemuese-sortieren", Z.sym_sortieren), ("r5-kartoffel-lueckentext", Z.sym_luecke), ("r5-getreide-zuordnen", Z.sym_zuordnen),
                  ("r5-kohl-zuordnen", Z.sym_zuordnen), ("r5-zuechtung-reihenfolge", Z.sym_reihenfolge), ("r5-quiz", Z.sym_quiz),
                  ("r5-fachbegriffe", Z.sym_training), ("r5-schreiben", Z.sym_schreiben)]:
    SYMBOLE[_slug] = _f()

Z.SYMBOLE.update(SYMBOLE)
for _slug in ["01-getreide", "02-kartoffel", "03-obst-und-gemuese", "04-zuechtung"]:
    Z.KOEPFE[_slug] = (lambda s=_slug: kopf(s))
Z.KOPFBILDER[5] = reihe5_kopf
