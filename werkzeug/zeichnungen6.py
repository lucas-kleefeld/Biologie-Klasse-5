"""Zeichnungen der Reihe 6: Lebensraum vor der Haustür und Naturschutz."""
import math
import zeichnungen as Z
from zeichnungen import (svg, deko, text, pfeil, linie, blob, funkeln, blatt, _g, sonne, blume, marienkaefer, ameise,
                         schnecke, regenwurm, vogel, maus, spinne)


# ---------------------------------------------------------------- weitere Tiere und Pflanzen
def heuschrecke(x, y, s=1.0):
    i = '<path class="s2" fill="none" d="M-10 6 L -36 -24 L -44 20 M 10 8 l 4 14 M 20 8 l 6 12"/>'
    i += '<path class="s f-gruen" d="M-40 0 C -40 -14, 30 -16, 40 -4 C 40 8, -30 12, -40 0 Z"/><path class="s f-gruen-weich" d="M-30 -6 C -10 -14, 20 -14, 34 -8" fill="none"/>'
    i += '<ellipse class="s f-gruen" cx="42" cy="-4" rx="11" ry="10"/><circle class="d" cx="46" cy="-7" r="2"/><path class="s2" fill="none" d="M48 -12 q 20 -30 40 -34 M 46 -13 q 14 -26 30 -34"/>'
    return _g(x, y, s, i)


def raupe(x, y, s=1.0):
    i = "".join(f'<circle class="s f-gruen" cx="{-40 + k * 13}" cy="{4 * math.sin(k / 1.5):.1f}" r="9"/>' for k in range(7))
    i += '<circle class="s f-gruen" cx="52" cy="-2" r="11"/><circle class="d" cx="56" cy="-5" r="2"/><path class="s2" fill="none" d="M54 -12 l 4 -10 M 48 -12 l -2 -10"/>'
    return _g(x, y, s, i)


def greifvogel(x, y, s=1.0):
    i = '<path class="s f-braun" d="M0 0 C -40 -30, -90 -30, -120 -10 C -90 -6, -60 4, -40 14 Z"/><path class="s f-braun" d="M0 0 C 40 -30, 90 -30, 120 -10 C 90 -6, 60 4, 40 14 Z"/>'
    i += '<path class="s f-sand" d="M-16 -2 C -16 -16, 16 -16, 16 -2 L 10 40 L 0 50 L -10 40 Z"/><path class="s2" fill="none" d="M-8 10 h 16 M -8 20 h 16 M -6 30 h 12"/>'
    i += '<circle class="s f-braun" cx="0" cy="-18" r="10"/><path class="s f-gelb" d="M-4 -12 L 0 -4 L 4 -12 Z"/><circle class="d" cx="-4" cy="-20" r="1.8"/><circle class="d" cx="4" cy="-20" r="1.8"/>'
    i += "".join(f'<path class="s2" fill="none" d="M{sg * (70 + k * 12)} {-20 + k * 2} l {sg * 8} 14"/>' for sg in (-1, 1) for k in range(3))
    return _g(x, y, s, i)


def igel(x, y, s=1.0):
    i = "".join(f'<path class="s2" fill="none" d="M{-40 + k * 8} {-8 - 16 * math.sin(k / 10 * math.pi):.0f} l -6 -12"/>' for k in range(11))
    i += '<path class="s f-braun" d="M-50 10 C -54 -30, 30 -40, 40 -4 L 56 4 C 60 8, 56 14, 50 14 L 40 16 C 20 22, -40 22, -50 10 Z"/>'
    i += "".join(f'<path class="s2" fill="none" d="M{-40 + k * 9} {-14 - 10 * math.sin(k / 9 * math.pi):.0f} l -4 -10"/>' for k in range(10))
    i += '<path class="s f-sand" d="M36 -4 L 56 4 C 60 8, 56 14, 50 14 L 36 14 Z"/><circle class="d" cx="58" cy="8" r="2.6"/><circle class="d" cx="44" cy="2" r="2"/>'
    i += '<path class="s2" fill="none" d="M-30 18 v 8 M -14 20 v 8 M 14 20 v 8 M 28 18 v 8"/>'
    return _g(x, y, s, i)


def gras(x, y, s=1.0, n=7):
    return _g(x, y, s, "".join(f'<path class="k-gruen" stroke-width="3" fill="none" d="M{(k - n / 2) * 6} 0 C {(k - n / 2) * 6} -20, {(k - n / 2) * 9} -40, {(k - n / 2) * 12} -{50 + (k % 3) * 10}"/>' for k in range(n)))


def strauch(x, y, s=1.0, beeren="f-rosa-tief"):
    i = '<path class="s2 k-bernstein" fill="none" stroke-width="4" d="M0 0 V -40 M 0 -20 L -30 -50 M 0 -30 L 26 -60"/>'
    i += "".join(f'<circle class="s f-gruen{"-weich" if k % 2 else ""}" cx="{cx}" cy="{cy}" r="{r}"/>' for k, (cx, cy, r) in enumerate([(-34, -60, 28), (24, -70, 30), (-4, -86, 30), (-10, -50, 24), (20, -40, 22)]))
    i += "".join(f'<circle class="s2 {beeren}" cx="{cx}" cy="{cy}" r="4"/>' for cx, cy in [(-30, -50), (-22, -70), (10, -60), (30, -76), (0, -96)])
    return _g(x, y, s, i)


def baum(x, y, s=1.0):
    i = '<path class="s f-braun" d="M-12 0 L -8 -80 H 8 L 12 0 Z"/>'
    i += "".join(f'<circle class="s f-gruen{"-weich" if k % 2 else ""}" cx="{cx}" cy="{cy}" r="{r}"/>' for k, (cx, cy, r) in enumerate([(-40, -100, 40), (40, -100, 40), (0, -140, 46), (0, -96, 36)]))
    return _g(x, y, s, i)


def insektenhotel(x, y, s=1.0):
    i = '<path class="s f-braun" d="M-50 -40 L 0 -80 L 50 -40 Z"/><rect class="s f-sand" x="-44" y="-40" width="88" height="90"/>'
    i += "".join(f'<circle class="s2 f-braun" cx="{cx}" cy="{cy}" r="4"/>' for cx in (-32, -20, -8) for cy in (-28, -16, -4))
    i += '<rect class="s2 f-gelb-weich" x="2" y="-34" width="36" height="34"/>' + "".join(f'<circle class="s2 f-papier" cx="{cx}" cy="{cy}" r="3"/>' for cx in (10, 20, 30) for cy in (-26, -16, -6))
    i += '<rect class="s2 f-gruen-weich" x="-38" y="6" width="76" height="38"/>' + "".join(f'<path class="s2" fill="none" d="M{-34 + k * 8} 8 V 42"/>' for k in range(10))
    return _g(x, y, s, i)


def nistkasten(x, y, s=1.0):
    i = '<path class="s f-braun" d="M-36 -40 L 0 -64 L 36 -40 Z"/><rect class="s f-sand" x="-30" y="-40" width="60" height="76"/><circle class="d" cx="0" cy="-12" r="9"/><path class="s2" d="M0 4 v 8"/>'
    return _g(x, y, s, i)


# ---------------------------------------------------------------- Figuren
def wiese():
    i = '<rect class="f-blau-weich" x="0" y="0" width="700" height="200" opacity=".5"/>' + sonne(620, 50, 22)
    i += '<path class="f-gruen-weich" d="M0 200 C 120 180, 260 210, 400 196 C 520 186, 620 200, 700 194 V 330 H 0 Z"/>'
    i += '<rect class="f-braun" x="0" y="330" width="700" height="70" opacity=".35"/>'
    for gx in range(30, 700, 46):
        i += gras(gx, 300 + (gx % 3) * 8, 1.0 + (gx % 5) * 0.08)
    i += blume(120, 200, 0.7, "f-blau") + blume(300, 220, 0.6, "f-weiss") + blume(450, 190, 0.75, "f-gelb") + blume(560, 230, 0.55, "f-violett")
    i += blume(220, 210, 0.65, "f-gelb")
    i += heuschrecke(380, 270, 0.6) + marienkaefer(130, 168, 0.25, -30) + ameise(500, 300, 0.3)
    i += vogel(260, 70, 0.5) + regenwurm(240, 368, 0.6) + maus(560, 300, 0.4)
    i += f'<g transform="translate(470 120)">{_biene_klein()}</g>'
    return svg("0 0 700 400", i, "Lebensraum Wiese",
               "Eine sonnige Wiese mit Gräsern und verschiedenen Blüten. Darauf leben eine Heuschrecke, eine Biene, ein Marienkäfer, eine Ameise und eine Maus. Ein Vogel fliegt darüber, im Boden lebt ein Regenwurm.")


def _biene_klein():
    return ('<ellipse class="s f-weiss" cx="-2" cy="-10" rx="7" ry="4" opacity=".8"/><ellipse class="s f-gelb" cx="0" cy="0" rx="10" ry="7"/>'
            '<path class="d" d="M-4 -6 v 12 h 3 v -12 Z M 2 -7 v 14 h 3 v -14 Z"/><circle class="s f-braun" cx="11" cy="0" r="5"/>')


def hecke():
    i = '<rect class="f-blau-weich" x="0" y="0" width="760" height="300" opacity=".45"/><rect class="f-braun" x="0" y="300" width="760" height="70" opacity=".35"/>'
    i += '<path class="f-gruen-weich" d="M0 300 H 760 V 330 H 0 Z"/>'
    i += "".join(gras(gx, 304, 0.6, 5) for gx in range(20, 160, 30)) + "".join(gras(gx, 304, 0.6, 5) for gx in range(620, 760, 30))
    i += blume(110, 270, 0.4, "f-gelb") + blume(660, 268, 0.4, "f-blau")
    i += strauch(230, 300, 1.2) + strauch(530, 300, 1.2, "f-violett") + baum(380, 300, 1.25)
    i += nistkasten(380, 180, 0.5) + vogel(300, 90, 0.5) + igel(300, 316, 0.45) + raupe(560, 220, 0.4)
    zonen = [("Saum", 80, "Kräuter und Gräser"), ("Mantel", 230, "dichte Sträucher"), ("Kern", 380, "Bäume und hohe Sträucher"), ("Mantel", 530, "dichte Sträucher"), ("Saum", 680, "Kräuter")]
    for n, x, u in zonen:
        i += text(x, 352, n, "h") + text(x, 374, u, "hk")
    i += '<path class="s2 gestrichelt" fill="none" d="M155 30 V 340 M 305 30 V 340 M 455 30 V 340 M 605 30 V 340"/>'
    return svg("0 0 760 384", i, "Aufbau einer Hecke",
               "Querschnitt durch eine Hecke: In der Mitte der Kern mit Bäumen, beidseitig der Mantel aus dichten Sträuchern mit Beeren, außen der Saum aus Kräutern und Gräsern. "
               "Ein Vogel, ein Nistkasten, ein Igel und eine Raupe zeigen, dass die Hecke vielen Tieren Lebensraum bietet.")


def nahrungskette():
    glieder = [(blatt(0, 0, 1.4, 20), "Brennnessel", "Produzent"), (raupe(0, 0, 0.8), "Raupe", "Konsument 1. Ordnung"),
               (vogel(0, 0, 0.7), "Meise", "Konsument 2. Ordnung"), (greifvogel(0, 0, 0.45), "Sperber", "Konsument 3. Ordnung")]
    i = ""
    for k, (b, n, r) in enumerate(glieder):
        x = 90 + k * 170
        i += f'<circle class="s2 f-weiss" cx="{x}" cy="100" r="62"/><g transform="translate({x} 100)">{b}</g>'
        i += text(x, 196, n, "h") + text(x, 220, r, "hk")
        if k < 3:
            i += pfeil(x + 68, 100, x + 102, 100, "s k-koralle")
    i += text(350, 260, "Der Pfeil bedeutet: „wird gefressen von“", "hk")
    i += sonne(36, 30, 14)
    return svg("0 0 700 270", i, "Eine Nahrungskette",
               "Die Brennnessel ist der Produzent. Sie wird von der Raupe gefressen, die Raupe von der Meise und die Meise vom Sperber. Die Pfeile bedeuten wird gefressen von.")


# Nahrungsnetz: auch Grundlage für das Modell
NETZ_ARTEN = {
    "gras": ("Gras", "Produzent", 120, 380),
    "loewenzahn": ("Löwenzahn", "Produzent", 290, 380),
    "brennnessel": ("Brennnessel", "Produzent", 460, 380),
    "beeren": ("Holunderbeeren", "Produzent", 640, 380),
    "heuschrecke": ("Heuschrecke", "Pflanzenfresser", 105, 250),
    "maus": ("Feldmaus", "Pflanzenfresser", 270, 250),
    "raupe": ("Raupe", "Pflanzenfresser", 460, 250),
    "igel": ("Igel", "Fleischfresser", 120, 120),
    "meise": ("Meise", "Fleischfresser", 330, 120),
    "amsel": ("Amsel", "Allesfresser", 620, 120),
    "fuchs": ("Fuchs", "Fleischfresser", 250, 22),
    "sperber": ("Sperber", "Fleischfresser", 520, 22),
}
NETZ_FRESSEN = {   # Fresser: Nahrung
    "heuschrecke": ["gras", "loewenzahn"], "maus": ["gras", "loewenzahn"], "raupe": ["brennnessel", "loewenzahn"],
    "amsel": ["beeren", "raupe"], "igel": ["heuschrecke", "raupe"], "meise": ["raupe", "heuschrecke"],
    "fuchs": ["maus", "igel", "amsel"], "sperber": ["meise", "amsel", "maus"],
}


def nahrungsnetz(interaktiv=False):
    i = ""
    for fr, nahrung in NETZ_FRESSEN.items():
        for n in nahrung:
            _, _, x1, y1 = NETZ_ARTEN[n]
            _, _, x2, y2 = NETZ_ARTEN[fr]
            dx, dy = x2 - x1, y2 - y1
            t = min(66 / abs(dx) if dx else 9, 24 / abs(dy) if dy else 9)
            a = (x1 + dx * t, y1 + dy * t)
            b = (x2 - dx * t * 1.08, y2 - dy * t * 1.08)
            i += f'<g class="nn-pfeil" data-von="{n}" data-zu="{fr}">' + pfeil(round(a[0]), round(a[1]), round(b[0]), round(b[1]), "s2") + '</g>'
    for k, (name, rolle, x, y) in NETZ_ARTEN.items():
        farbe = "f-gruen-weich" if rolle == "Produzent" else "f-gelb-weich" if rolle == "Pflanzenfresser" else "f-blau-weich" if rolle == "Allesfresser" else "f-rosa-weich"
        attr = f' class="nn-art" data-art="{k}" tabindex="0" role="button" aria-label="{name}"' if interaktiv else ""
        i += f'<g{attr}><rect class="s {farbe} kf" x="{x - 62}" y="{y - 20}" width="124" height="40" rx="14"/>' + text(x, y + 6, name, "hk") + '</g>'
    if interaktiv:
        return f'<svg id="nn-bild" class="ill" viewBox="40 0 680 410" role="group" aria-label="Nahrungsnetz zum Anklicken" xmlns="http://www.w3.org/2000/svg">{i}</svg>'
    return svg("40 0 680 410", i, "Ein Nahrungsnetz auf Wiese und Hecke",
               "Ganz unten die Pflanzen Gras, Löwenzahn, Brennnessel und Holunderbeeren. Pfeile führen zu den Tieren, die sie fressen: Heuschrecke, Feldmaus, Raupe und Amsel. "
               "Diese werden von Igel und Meise gefressen, ganz oben stehen Fuchs und Sperber.")


def zersetzer():
    i = '<rect class="f-braun" x="0" y="160" width="700" height="140" opacity=".35"/><path class="s2" fill="none" d="M0 160 H 700"/>'
    i += "".join(blatt(x0, 148, 0.6, d, "f-gelb" if k % 2 else "f-sand") for k, (x0, d) in enumerate([(60, 80), (110, -60), (160, 100), (200, -20)]))
    i += text(130, 110, "totes Laub", "h")
    i += pfeil(240, 150, 300, 150, "s k-koralle")
    i += regenwurm(380, 210, 0.9) + '<path class="s f-weiss" d="M330 142 c 0 -20, 30 -20, 30 0 Z"/><path class="s2" d="M345 142 v 18"/>' + text(400, 96, "Regenwurm, Asseln,", "hk") + text(400, 116, "Pilze, Bakterien", "hk")
    i += pfeil(470, 200, 530, 200, "s k-koralle")
    i += '<ellipse class="f-braun" cx="610" cy="220" rx="70" ry="30"/>' + text(610, 228, "Humus", "h")
    i += text(610, 270, "Mineralstoffe für die Pflanzen", "hk")
    i += Z.keimling(650, 140, 1.0)
    return svg("0 0 700 300", i, "Zersetzer machen aus totem Laub Humus",
               "Totes Laub fällt auf den Boden. Regenwürmer, Asseln, Pilze und Bakterien zersetzen es. Dabei entsteht Humus mit Mineralstoffen, die Pflanzen wieder aufnehmen.")


def schutzmassnahmen():
    kacheln = [(insektenhotel(0, 0, 0.9), "Insektenhotel", "Nistplatz für Wildbienen"),
               (nistkasten(0, 10, 1.0) + '<path class="s2 k-bernstein" stroke-width="5" d="M0 46 V 80"/>', "Nistkasten", "Brutplatz für Meisen"),
               ("".join(blatt(x0, y0, 0.5, d, "f-sand") for x0, y0, d in [(-30, 20, 40), (0, 10, -30), (30, 24, 80), (-10, 30, 120), (14, 0, 10)]) + igel(0, 40, 0.4), "Laubhaufen", "Winterplatz für Igel"),
               (blume(-30, 0, 0.45, "f-blau") + blume(0, -10, 0.5, "f-gelb") + blume(30, 4, 0.45, "f-rosa") + _biene_klein().replace('cx="0"', 'cx="0"'), "Blühstreifen", "Nahrung für Insekten")]
    i = ""
    for k, (b, n, u) in enumerate(kacheln):
        x = 88 + k * 172
        i += f'<rect class="s2 f-gruen-weich" x="{x - 80}" y="8" width="160" height="220" rx="16"/><g transform="translate({x} 90)">{b}</g>'
        i += text(x, 186, n, "h") + text(x, 210, u, "hk")
    return svg("0 0 700 236", i, "Naturschutz vor der Haustür",
               "Vier Beispiele: Ein Insektenhotel bietet Nistplätze für Wildbienen. Ein Nistkasten ist ein Brutplatz für Meisen. Ein Laubhaufen dient Igeln als Winterquartier. Ein Blühstreifen liefert Nahrung für Insekten.")


FIGUREN = {
    "wiese": (wiese, "Eine Wiese ist Lebensraum für viele Pflanzen und Tiere."),
    "hecke": (hecke, "Querschnitt durch eine Hecke (schematisch)."),
    "nahrungskette": (nahrungskette, "Eine Nahrungskette beginnt immer mit einer Pflanze."),
    "nahrungsnetz": (lambda: nahrungsnetz(), "Viele Nahrungsketten verbinden sich zu einem Nahrungsnetz. Die Pfeile zeigen: „wird gefressen von“."),
    "zersetzer": (zersetzer, "Zersetzer schließen den Kreislauf der Stoffe."),
    "schutzmassnahmen": (schutzmassnahmen, "Jeder kann etwas für die Natur tun."),
}


# ---------------------------------------------------------------- Kopfbilder und Symbole
def reihe6_kopf():
    i = (blob(270, 140, 250, 110, "f-violett", -3).replace("f-violett", "f-gruen-weich")
         + strauch(120, 240, 0.9) + baum(260, 240, 0.8) + igel(400, 220, 0.6) + heuschrecke(160, 120, 0.5) + vogel(420, 80, 0.6)
         + blume(480, 180, 0.5, "f-gelb") + funkeln(510, 30, 0.9))
    return deko("0 0 540 270", i, "ill kopf-bild")


def kopf(slug):
    h = blob(300, 112, 280, 96, "f-gruen-weich", 2)
    b = {
        "01-wiese": "".join(gras(x0, 200, 1.1) for x0 in range(60, 560, 60)) + blume(160, 120, 0.7, "f-blau") + blume(420, 110, 0.7, "f-gelb") + heuschrecke(300, 150, 0.7),
        "02-hecke": strauch(160, 200, 1.0) + baum(300, 200, 0.85) + strauch(440, 200, 1.0, "f-violett") + igel(520, 190, 0.5),
        "03-nahrungsbeziehungen": blatt(120, 110, 1.2, 20) + pfeil(170, 110, 220, 110, "s k-koralle") + raupe(280, 110, 0.7) + pfeil(340, 110, 390, 110, "s k-koralle") + vogel(460, 110, 0.7),
        "04-naturschutz": insektenhotel(160, 130, 1.0) + nistkasten(330, 120, 1.1) + igel(470, 150, 0.7),
    }[slug]
    return deko("0 0 600 220", h + b, "ill lt-kopf")


SYMBOLE = {
    "01-wiese": blume(32, 22, 0.42, "f-blau"),
    "02-hecke": strauch(32, 58, 0.45),
    "03-nahrungsbeziehungen": raupe(28, 32, 0.4),
    "04-naturschutz": insektenhotel(32, 42, 0.42),
    "netz-modell": '<circle class="s f-gruen-weich" cx="16" cy="48" r="7"/><circle class="s f-gelb-weich" cx="48" cy="48" r="7"/><circle class="s f-rosa-weich" cx="32" cy="16" r="7"/><path class="s2" d="M20 42 L 28 22 M 44 42 L 36 22 M 23 48 H 41"/>',
    "maehen-modell": gras(32, 56, 0.6, 5) + blume(46, 26, 0.25, "f-gelb"),
}
for _slug, _f in [("r6-rollen-sortieren", Z.sym_sortieren), ("r6-kette-reihenfolge", Z.sym_reihenfolge), ("r6-hecke-lueckentext", Z.sym_luecke),
                  ("r6-schutz-sortieren", Z.sym_sortieren), ("r6-begriffe-zuordnen", Z.sym_zuordnen), ("r6-quiz", Z.sym_quiz),
                  ("r6-fachbegriffe", Z.sym_training), ("r6-schreiben", Z.sym_schreiben)]:
    SYMBOLE[_slug] = _f()

Z.SYMBOLE.update(SYMBOLE)
for _slug in ["01-wiese", "02-hecke", "03-nahrungsbeziehungen", "04-naturschutz"]:
    Z.KOEPFE[_slug] = (lambda s=_slug: kopf(s))
Z.KOPFBILDER[6] = reihe6_kopf
