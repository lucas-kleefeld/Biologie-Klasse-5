"""Zeichnungen der Reihe 1: Biologie – die Lehre vom Leben."""
import math
import zeichnungen as Z
from zeichnungen import (svg, deko, text, pfeil, linie, blob, funkeln, blatt, sonne, tropfen, herz,
                         marienkaefer, ameise, spinne, assel, tausendfuesser, schnecke, regenwurm, fisch,
                         frosch, vogel, hund, katze, blume, sonnenblume, kerze, keimling, lupe, eidechse)


def _kachel(x, y, w, h, titel, unter, inhalt, fill="f-weiss"):
    return (f'<rect class="s2 {fill}" x="{x}" y="{y}" width="{w}" height="{h}" rx="16"/>' + inhalt
            + text(x + w / 2, y + h - 34, titel, "h") + text(x + w / 2, y + h - 12, unter, "hk"))


# ---------------------------------------------------------------- Kennzeichen des Lebendigen
def kennzeichen():
    w, h = 210, 200
    i = ""
    # 1 Bewegung
    i += _kachel(10, 10, w, h, "Bewegung", "Die Katze springt.",
                 katze(80, 80, 0.75) + pfeil(130, 110, 196, 50, "s k-koralle", 30))
    # 2 Stoffwechsel
    i += _kachel(240, 10, w, h, "Stoffwechsel", "fressen, atmen, ausscheiden",
                 hund(320, 104, 0.8) + '<path class="s f-blau" d="M384 104 h 48 l -6 14 h -36 Z"/>' + "".join(f'<circle class="s2 f-sand" cx="{392 + k * 8}" cy="{100 - (k % 2) * 4}" r="5"/>' for k in range(5)))
    # 3 Wachstum und Entwicklung
    i += _kachel(470, 10, w, h, "Wachstum", "und Entwicklung",
                 keimling(510, 120, 0.6) + pfeil(530, 104, 556, 104, "s2")
                 + Z.blume(620, 60, 0.55))
    # 4 Fortpflanzung
    i += _kachel(10, 230, w, h, "Fortpflanzung", "Nachwuchs bekommen",
                 vogel(70, 300, 0.6) + vogel(150, 330, 0.32) + vogel(180, 340, 0.3) + '<path class="s f-sand" d="M120 352 C 130 332, 200 332, 210 352 Z"/>')
    # 5 Reizbarkeit
    i += _kachel(240, 230, w, h, "Reizbarkeit", "auf Reize reagieren",
                 schnecke(320, 330, 0.75) + '<path class="s2 k-koralle" fill="none" d="M380 270 l 8 8 m 4 -16 l 0 12 m 12 -6 l -8 8"/>' + text(392, 262, "Berührung!", "hk"))
    # 6 Zellen
    zellen = ""
    for r in range(3):
        for c in range(4):
            zellen += f'<rect class="s f-gruen-weich" x="{505 + c * 36 + (r % 2) * 10}" y="{262 + r * 30}" width="36" height="30" rx="4"/><circle class="s2 f-gruen" cx="{520 + c * 36 + (r % 2) * 10}" cy="{276 + r * 30}" r="5"/>'
    i += _kachel(470, 230, w, h, "Aufbau aus Zellen", "kleinste Bausteine", f'<clipPath id="zk"><rect x="480" y="250" width="190" height="96" rx="10"/></clipPath><g clip-path="url(#zk)">{zellen}</g>')
    return svg("0 0 690 450", i, "Die Kennzeichen des Lebendigen",
               "Sechs Bilder: Eine Katze springt (Bewegung). Ein Hund frisst (Stoffwechsel). Aus einem Keimling wird eine Pflanze (Wachstum und Entwicklung). "
               "Ein Vogel hat Junge (Fortpflanzung). Eine Schnecke zieht bei Berührung die Fühler ein (Reizbarkeit). Lebewesen bestehen aus Zellen.")


# ---------------------------------------------------------------- Forscherweg
SCHRITTE = [
    ("Beobachten", "Mir fällt etwas auf.", "f-blau-weich"),
    ("Frage stellen", "Warum ist das so?", "f-gelb-weich"),
    ("Vermutung", "Ich glaube, dass …", "f-rosa-weich"),
    ("Versuch", "planen und durchführen", "f-gruen-weich"),
    ("Ergebnis", "beobachten und notieren", "f-blau-weich"),
    ("Auswertung", "Stimmt meine Vermutung?", "f-gelb-weich"),
]


def forscherweg():
    i = ""
    pos = [(110, 70), (340, 70), (570, 70), (570, 230), (340, 230), (110, 230)]
    for k, ((t, u, f), (x, y)) in enumerate(zip(SCHRITTE, pos)):
        i += f'<rect class="s {f}" x="{x - 100}" y="{y - 46}" width="200" height="92" rx="18"/>'
        i += f'<circle class="s f-weiss" cx="{x - 100}" cy="{y - 46}" r="16"/>' + text(x - 100, y - 39, str(k + 1), "h")
        i += text(x, y - 4, t, "h") + text(x, y + 22, u, "hk")
    i += pfeil(212, 70, 238, 70, "s") + pfeil(442, 70, 468, 70, "s") + pfeil(570, 118, 570, 182, "s")
    i += pfeil(468, 230, 442, 230, "s") + pfeil(238, 230, 212, 230, "s")
    i += text(340, 316, "Stimmt die Vermutung nicht? Dann stellt man eine neue auf und beginnt wieder bei Schritt 3.", "hk")
    return svg("0 0 680 330", i, "Der Weg zur Erkenntnis in sechs Schritten",
               "1 Beobachten, 2 Frage stellen, 3 Vermutung aufstellen, 4 Versuch planen und durchführen, 5 Ergebnis beobachten und notieren, "
               "6 Auswertung: Stimmt die Vermutung? Wenn nicht, stellt man eine neue Vermutung auf.")


def _schale(x, y, nass, keime):
    i = f'<ellipse class="s f-weiss" cx="{x}" cy="{y + 30}" rx="110" ry="26"/>'
    i += f'<path class="s f-weiss" d="M{x - 110} {y + 30} V {y + 44} C {x - 110} {y + 80}, {x + 110} {y + 80}, {x + 110} {y + 44} V {y + 30}"/>'
    i += f'<ellipse class="{"f-blau-weich" if nass else "f-papier"}" cx="{x}" cy="{y + 32}" rx="96" ry="19"/>'
    i += f'<ellipse class="s2" fill="none" cx="{x}" cy="{y + 32}" rx="96" ry="19"/>'
    for k in range(9):
        sx = x - 72 + k * 18
        sy = y + 30 + (k % 3 - 1) * 6
        if keime:
            i += keimling(sx, sy - 24, 0.55)
        else:
            i += f'<ellipse class="s2 f-sand" cx="{sx}" cy="{sy}" rx="4" ry="2.6"/>'
    if nass:
        i += tropfen(x + 90, y - 20, 0.8)
    return i


def kresseversuch():
    i = _schale(150, 60, True, True) + _schale(480, 60, False, False)
    i += text(150, 190, "Schale A: feuchte Watte", "h") + text(150, 216, "Die Samen keimen.", "hk")
    i += text(480, 190, "Schale B: trockene Watte", "h") + text(480, 216, "Die Samen keimen nicht.", "hk")
    i += text(315, 30, "nach 3 Tagen", "hk")
    i += text(315, 260, "Alles andere ist gleich: Licht, Wärme, Zahl der Samen, Watte.", "hk")
    return svg("0 0 630 280", i, "Versuch: Brauchen Kressesamen Wasser zum Keimen?",
               "Zwei gleiche Schalen mit Kressesamen. In Schale A ist die Watte feucht, in Schale B trocken. Nach drei Tagen sind in Schale A Keimlinge gewachsen, in Schale B nicht.")


# ---------------------------------------------------------------- Lupe und Zeichnung
def lupe_benutzen():
    i = blob(320, 140, 300, 120, "f-blau-weich", -2)
    # Gesicht von der Seite
    i += '<path class="s f-gelb-weich" d="M60 40 C 120 30, 150 60, 150 100 L 162 124 L 148 130 C 152 150, 150 170, 140 180 C 120 200, 90 210, 60 210 Z"/>'
    i += '<path class="s2" fill="none" d="M126 92 q 10 -4 18 2"/><circle class="d" cx="136" cy="100" r="3"/>'
    i += lupe(186, 100, 0.6, 90)
    i += blatt(360, 100, 1.2, 90) + marienkaefer(350, 96, 0.28)
    i += pfeil(400, 150, 300, 150, "s k-koralle") + text(350, 176, "heranführen", "hk")
    i += text(200, 40, "1. Lupe dicht ans Auge", "h", "middle")
    i += text(470, 70, "2. Gegenstand langsam", "h", "start") + text(470, 96, "heranführen, bis das", "h", "start") + text(470, 122, "Bild scharf ist", "h", "start")
    i += text(320, 250, "Tipp: Gutes Licht hilft. Nicht in die Sonne schauen!", "hk")
    return svg("0 0 640 270", i, "So benutzt man eine Lupe",
               "Die Lupe wird dicht vor das Auge gehalten. Dann führt man den Gegenstand, zum Beispiel ein Blatt mit einem Marienkäfer, langsam heran, bis das Bild scharf ist.")


def _blattform(x, y, s, klasse="s f-weiss"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path class="{klasse}" d="M0 -110 C 46 -90, 60 -20, 40 30 C 26 64, 8 80, 0 90 C -8 80, -26 64, -40 30 C -60 -20, -46 -90, 0 -110 Z"/>'
            '<path class="s2" fill="none" d="M0 -100 V 130 M0 -60 L 26 -80 M0 -30 L 36 -48 M0 0 L 38 -14 M0 30 L 30 16 M0 -60 L -26 -80 M0 -30 L -36 -48 M0 0 L -38 -14 M0 30 L -30 16"/></g>')


def biozeichnung():
    i = '<rect class="s2 f-weiss" x="10" y="10" width="360" height="330" rx="10"/>'
    i += text(30, 44, "Blatt der Rotbuche", "h", "start") + text(30, 68, "Vergrößerung: 1 : 1", "hk", "start")
    i += _blattform(150, 190, 1.0)
    i += linie(190, 150, 270, 150, "s2") + text(278, 156, "Blattspreite", "hk", "start")
    i += linie(170, 200, 270, 200, "s2") + text(278, 206, "Blattader", "hk", "start")
    i += linie(152, 310, 270, 310, "s2") + text(278, 316, "Blattstiel", "hk", "start")
    i += '<path class="s k-gruen" stroke-width="5" fill="none" d="M330 30 l 10 12 l 20 -26"/>'
    # falsch
    i += '<rect class="s2 f-rosa-weich" x="400" y="10" width="270" height="330" rx="10"/>'
    i += '<g transform="translate(535 180) rotate(14)">' + _blattform(0, 0, 0.75, "s f-gruen")[0:] + '</g>'
    i += "".join(f'<path class="s2" fill="none" opacity=".6" d="M{500 + k * 10} {120 + (k % 3) * 8} l 14 -10"/>' for k in range(8))
    i += '<path class="s2" fill="none" d="M470 90 q 10 -6 18 2 q 6 -8 14 0"/>'
    i += text(430, 300, "Blatt", "hk", "start") + text(600, 120, "Ader?", "hk", "start")
    i += '<path class="s k-koralle" stroke-width="5" d="M630 26 l 24 24 m 0 -24 l -24 24"/>'
    i += text(535, 330, "bunt, schraffiert, ohne Titel", "hk")
    return svg("0 0 680 350", i, "Eine biologische Zeichnung: richtig und falsch",
               "Links eine richtige biologische Zeichnung: Bleistift, klare Umrisse, Überschrift, Vergrößerung, Beschriftung mit geraden Linien rechts. "
               "Rechts eine ungeeignete Zeichnung: bunt, schraffiert, ohne Überschrift und mit ungenauer Beschriftung.")


# ---------------------------------------------------------------- Wirbeltiere und Wirbellose
def skelett_vergleich():
    i = ""
    # Fisch mit Innenskelett
    i += '<rect class="s2 f-weiss" x="10" y="10" width="320" height="240" rx="16"/>'
    i += '<g transform="translate(170 110) scale(1.7)"><path class="s f-blau-weich" opacity=".75" d="M-44 0 C -30 -26, 26 -30, 50 -4 C 54 0, 54 2, 50 6 C 26 30, -30 26, -44 0 Z M -38 0 L -62 -20 L -56 0 L -62 20 Z"/>'
    i += '<path d="M-52 0 H 34" fill="none" style="stroke:var(--tinte)" stroke-width="3.2"/>'
    i += "".join(f'<path class="s2" fill="none" d="M{x} -2 C {x - 2} -12, {x - 6} -18, {x - 8} -20 M{x} 2 C {x - 2} 12, {x - 6} 18, {x - 8} 20"/>' for x in range(-30, 30, 7))
    i += '<path class="s f-weiss" d="M34 -12 C 46 -12, 52 -4, 50 4 C 46 10, 38 12, 34 8 Z"/><circle class="d" cx="40" cy="-4" r="2.5"/></g>'
    i += text(170, 202, "Wirbeltier", "h") + text(170, 228, "Innenskelett mit Wirbelsäule", "hk")
    # Insekt mit Außenskelett
    i += '<rect class="s2 f-weiss" x="350" y="10" width="320" height="240" rx="16"/>'
    i += marienkaefer(510, 110, 1.9)
    i += text(510, 202, "Wirbelloses Tier", "h") + text(510, 228, "harte Außenhülle, keine Wirbelsäule", "hk")
    return svg("0 0 680 260", i, "Innenskelett und Außenskelett",
               "Links ein Fisch, durch den man hindurchsieht: Er hat eine Wirbelsäule mit Gräten, also ein Innenskelett. "
               "Rechts ein Marienkäfer: Er hat keine Wirbelsäule, sein Körper wird von einer harten Außenhülle gestützt.")


def wirbeltierklassen():
    tiere = [(fisch, "Fische", 0.85), (frosch, "Amphibien", 0.8), (eidechse, "Reptilien", 0.75), (vogel, "Vögel", 0.75), (hund, "Säugetiere", 0.75)]
    i = ""
    for k, (f, name, s) in enumerate(tiere):
        x = 70 + k * 135
        i += f'<rect class="s2 f-weiss" x="{x - 62}" y="10" width="124" height="160" rx="14"/>'
        i += f(x, 84, s) + text(x, 154, name, "h")
    return svg("0 0 690 180", i, "Die fünf Klassen der Wirbeltiere",
               "Fische, Amphibien wie der Frosch, Reptilien wie die Eidechse, Vögel und Säugetiere wie der Hund.")


# ---------------------------------------------------------------- Bestimmungsschlüssel
SCHLUESSEL = {
    # id: (Frage, ja -> id, nein -> id)  /  Blätter: ("=Name", Beschreibung)
    "1": ("Hat das Tier Beine?", "3", "2"),
    "2": ("Hat es ein Schneckenhaus?", "=schnecke", "2b"),
    "2b": ("Besteht der Körper aus Ringen?", "=regenwurm", "=nacktschnecke"),
    "3": ("Hat es 6 Beine?", "=insekt", "4"),
    "4": ("Hat es 8 Beine?", "=spinne", "5"),
    "5": ("Hat es 14 Beine?", "=assel", "=tausendfuesser"),
}
ERGEBNISSE = {
    "insekt": ("Insekt (zum Beispiel Ameise)", ameise),
    "spinne": ("Spinne", spinne),
    "assel": ("Assel", assel),
    "tausendfuesser": ("Tausendfüßer", tausendfuesser),
    "schnecke": ("Gehäuseschnecke", lambda x, y, s: schnecke(x, y, s)),
    "nacktschnecke": ("Nacktschnecke", lambda x, y, s: schnecke(x, y, s, False)),
    "regenwurm": ("Regenwurm", regenwurm),
}


def bestimmungsschluessel():
    i = ""
    kn = {"1": (380, 40), "2": (180, 140), "3": (580, 140), "2b": (260, 270), "4": (650, 270), "5": (680, 400)}
    blaetter = {"schnecke": (70, 270), "regenwurm": (170, 410), "nacktschnecke": (350, 410), "insekt": (460, 270),
                "spinne": (530, 410), "assel": (600, 540), "tausendfuesser": (730, 540)}
    def ziel(z):
        return blaetter[z[1:]] if z.startswith("=") else kn[z]
    for k, (fr, ja, nein) in SCHLUESSEL.items():
        x, y = kn[k]
        for z, lab in ((ja, "ja"), (nein, "nein")):
            zx, zy = ziel(z)
            i += f'<path class="s2" fill="none" d="M{x} {y + 18} C {x} {(y + zy) / 2}, {zx} {(y + zy) / 2}, {zx} {zy - 30}"/>'
            i += text((x + zx) / 2 + (8 if zx > x else -8), (y + zy) / 2 + 4, lab, "hk", "start" if zx > x else "end")
    for k, (fr, ja, nein) in SCHLUESSEL.items():
        x, y = kn[k]
        breite = max(150, len(fr) * 8.2)
        i += f'<rect class="s f-gelb-weich" x="{x - breite / 2}" y="{y - 18}" width="{breite}" height="36" rx="12"/>' + text(x, y + 6, fr, "hk")
    for name, (x, y) in blaetter.items():
        titel, f = ERGEBNISSE[name]
        i += f'<circle class="s2 f-weiss" cx="{x}" cy="{y}" r="34"/>' + f(x, y, 0.42) + text(x, y + 52, titel.split(" (")[0], "hk")
    return svg("0 0 780 610", i, "Bestimmungsschlüssel für Bodentiere",
               "Erste Frage: Hat das Tier Beine? Wenn nein: Hat es ein Schneckenhaus? Ja: Gehäuseschnecke. Nein: Besteht der Körper aus vielen Ringen? "
               "Ja: Regenwurm, nein: Nacktschnecke. Wenn das Tier Beine hat: 6 Beine: Insekt. 8 Beine: Spinne. 14 Beine: Assel. Noch mehr Beine: Tausendfüßer.")


FIGUREN = {
    "kennzeichen": (kennzeichen, "Woran man Lebewesen erkennt: die Kennzeichen des Lebendigen."),
    "forscherweg": (forscherweg, "So gehen Forscherinnen und Forscher vor."),
    "kresseversuch": (kresseversuch, "Ein Versuch mit Kressesamen. Nur eine Bedingung ist verschieden: das Wasser."),
    "lupe_benutzen": (lupe_benutzen, "So benutzt du eine Lupe richtig."),
    "biozeichnung": (biozeichnung, "Links eine gute biologische Zeichnung, rechts eine ungeeignete."),
    "skelett_vergleich": (skelett_vergleich, "Wirbeltiere haben ein Innenskelett mit Wirbelsäule, viele Wirbellose eine harte Außenhülle."),
    "wirbeltierklassen": (wirbeltierklassen, "Die fünf Klassen der Wirbeltiere. Mehr dazu in Reihe 3."),
    "bestimmungsschluessel": (bestimmungsschluessel, "Ein einfacher Bestimmungsschlüssel für Tiere unter Steinen und im Laub."),
}


# ---------------------------------------------------------------- Kopfbilder und Symbole
def reihe1_kopf():
    i = (blob(270, 140, 250, 110, "f-gruen-weich", -3)
         + lupe(170, 120, 1.0, 30) + marienkaefer(170, 120, 0.55, -20)
         + keimling(330, 150, 1.4) + schnecke(430, 210, 0.8) + ameise(440, 70, 0.6, -15)
         + funkeln(510, 40, 0.9) + funkeln(60, 220, 0.7, "k-blau"))
    return deko("0 0 540 270", i, "ill kopf-bild")


def kopf(slug):
    h = blob(300, 112, 280, 96, "f-gruen-weich", 2)
    if slug == "01-biologie":
        i = h + sonnenblume(140, 80, 0.7) + hund(300, 150, 1.0) + vogel(450, 80, 0.7) + funkeln(560, 40, 0.8)
    elif slug == "02-kennzeichen":
        i = h + kerze(200, 110, 1.0) + text(300, 120, "oder", "h") + katze(400, 110, 1.0) + text(300, 60, "?", "h")
    elif slug == "03-forschen":
        i = h + _schale(300, 80, True, True).replace("", "") + funkeln(520, 40, 0.8) + tropfen(120, 100, 1.5)
    elif slug == "04-lupe-und-zeichnung":
        i = h + lupe(200, 100, 1.1, 30) + _blattform(420, 120, 0.7)
    elif slug == "05-wirbeltiere-und-wirbellose":
        i = h + fisch(160, 110, 1.0) + marienkaefer(340, 110, 0.9) + regenwurm(480, 120, 0.8)
    else:
        i = h + ameise(130, 110, 0.9) + spinne(280, 110, 0.9) + assel(450, 110, 0.9)
    return deko("0 0 600 220", i, "ill lt-kopf")


SYMBOLE = {
    "01-biologie": blatt(32, 34, 0.75, 20),
    "02-kennzeichen": herz(32, 32, 1.1, "f-rosa-tief"),
    "03-forschen": keimling(32, 34, 0.8),
    "04-lupe-und-zeichnung": lupe(26, 28, 0.42, 30),
    "05-wirbeltiere-und-wirbellose": fisch(34, 32, 0.42),
    "06-bestimmen": ameise(32, 32, 0.5),
    "kennzeichen-check": katze(32, 34, 0.5),
    "bestimmen-modell": spinne(32, 32, 0.45),
    "lupen-suche": lupe(26, 28, 0.42, 30) + marienkaefer(26, 28, 0.2),
}
for _slug, _f in [("r1-kennzeichen-zuordnen", Z.sym_zuordnen), ("r1-forscherweg", Z.sym_reihenfolge), ("r1-versuch-lueckentext", Z.sym_luecke),
                  ("r1-zeichnung-sortieren", Z.sym_sortieren), ("r1-tiere-sortieren", Z.sym_sortieren), ("r1-quiz", Z.sym_quiz),
                  ("r1-fachbegriffe", Z.sym_training), ("r1-bodentiere", Z.sym_zuordnen), ("r1-schreiben", Z.sym_schreiben)]:
    SYMBOLE[_slug] = _f()

Z.SYMBOLE.update(SYMBOLE)
for _slug in ["01-biologie", "02-kennzeichen", "03-forschen", "04-lupe-und-zeichnung", "05-wirbeltiere-und-wirbellose", "06-bestimmen"]:
    Z.KOEPFE[_slug] = (lambda s=_slug: kopf(s))
Z.KOPFBILDER[1] = reihe1_kopf
