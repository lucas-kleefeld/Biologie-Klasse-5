"""Eigene Zeichnungen im Skizzenbuch-Stil (wie Biologie Klasse 6 und 8). Farben kommen über CSS-Klassen
(siehe style.css, Abschnitt Zeichnungen), damit sie im hellen und dunklen Modus funktionieren.

Klassen:  s = Tintenlinie, s2 = dünne Linie, d = Tintenfläche
          f-blau, f-rosa, f-gruen, f-gelb, f-sand, f-weiss, f-papier (+ -weich/-tief) = Füllfarben
          k-blau, k-rosa, k-gruen, k-bernstein, k-koralle, k-violett = farbige Linien
          h = Handschrift-Beschriftung, hk = kleine Handschrift
"""
import math
import hashlib


def svg(viewbox, inhalt, titel, beschreibung="", klasse="ill"):
    vid = "i" + hashlib.md5(titel.encode()).hexdigest()[:8]
    desc = f'<desc id="{vid}d">{beschreibung}</desc>' if beschreibung else ""
    lab = f'{vid}t {vid}d' if beschreibung else f'{vid}t'
    return (f'<svg class="{klasse}" viewBox="{viewbox}" role="img" aria-labelledby="{lab}" xmlns="http://www.w3.org/2000/svg">'
            f'<title id="{vid}t">{titel}</title>{desc}{inhalt}</svg>')


def deko(viewbox, inhalt, klasse="ill"):
    return f'<svg class="{klasse}" viewBox="{viewbox}" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg">{inhalt}</svg>'


# ---------------------------------------------------------------- Grundbausteine
def text(x, y, t, klasse="h", anker="middle", drehung=0):
    rot = f' transform="rotate({drehung} {x} {y})"' if drehung else ""
    return f'<text class="{klasse}" x="{x}" y="{y}" text-anchor="{anker}"{rot}>{t}</text>'


def pfeil(x1, y1, x2, y2, klasse="s2", bogen=0):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - bogen
    ang = math.atan2(y2 - my, x2 - mx)
    a1 = (x2 - 9 * math.cos(ang - 0.45), y2 - 9 * math.sin(ang - 0.45))
    a2 = (x2 - 9 * math.cos(ang + 0.45), y2 - 9 * math.sin(ang + 0.45))
    return (f'<path class="{klasse}" fill="none" d="M{x1} {y1} Q{mx} {my} {x2} {y2}"/>'
            f'<path class="{klasse}" fill="none" d="M{a1[0]:.1f} {a1[1]:.1f} L{x2} {y2} L{a2[0]:.1f} {a2[1]:.1f}"/>')


def linie(x1, y1, x2, y2, klasse="s2"):
    return f'<path class="{klasse}" fill="none" d="M{x1} {y1} L{x2} {y2}"/>'


def funkeln(x, y, s=1.0, klasse="k-bernstein"):
    return f'<path transform="translate({x} {y}) scale({s})" class="s2 {klasse}" d="M0 -8 V8 M-8 0 H8 M-5 -5 L5 5 M5 -5 L-5 5" fill="none"/>'


def blob(x, y, rx, ry, fill, drehung=0):
    return (f'<path transform="translate({x} {y}) rotate({drehung})" class="{fill}" '
            f'd="M{-rx} 0 C {-rx} {-ry * 0.9:.1f}, {-rx * 0.3:.1f} {-ry}, {rx * 0.2:.1f} {-ry} C {rx * 0.9:.1f} {-ry}, {rx} {-ry * 0.4:.1f}, {rx} {ry * 0.1:.1f} '
            f'C {rx} {ry * 0.8:.1f}, {rx * 0.4:.1f} {ry}, {-rx * 0.1:.1f} {ry} C {-rx * 0.8:.1f} {ry}, {-rx} {ry * 0.6:.1f}, {-rx} 0 Z"/>')


def tropfen(x, y, s=1.0, fill="f-blau"):
    return f'<path transform="translate({x} {y}) scale({s})" class="s {fill}" d="M0 -14 C 6 -5, 10 0, 10 5 A 10 10 0 0 1 -10 5 C -10 0, -6 -5, 0 -14 Z"/>'


def herz(x, y, s=1.0, fill="f-rosa-tief"):
    return (f'<path transform="translate({x} {y}) scale({s})" class="s {fill}" '
            'd="M0 18 C -22 4, -26 -12, -14 -18 C -6 -22, 0 -16, 0 -10 C 0 -16, 6 -22, 14 -18 C 26 -12, 22 4, 0 18 Z"/>')


def sonne(x, y, r=16):
    strahlen = "".join(f'<line class="s2 k-bernstein" x1="{x + math.cos(math.radians(a)) * (r + 6):.1f}" y1="{y + math.sin(math.radians(a)) * (r + 6):.1f}" '
                       f'x2="{x + math.cos(math.radians(a)) * (r + 13):.1f}" y2="{y + math.sin(math.radians(a)) * (r + 13):.1f}"/>' for a in range(0, 360, 45))
    return strahlen + f'<circle class="s f-gelb" cx="{x}" cy="{y}" r="{r}"/>'


def blatt(x, y, s=1.0, drehung=0, fill="f-gruen"):
    return (f'<g transform="translate({x} {y}) rotate({drehung}) scale({s})"><path class="s {fill}" d="M0 30 C -22 10, -20 -20, 0 -34 C 20 -20, 22 10, 0 30 Z"/>'
            '<path class="s2 k-gruen" fill="none" d="M0 34 V -26 M0 0 L -10 -10 M0 12 L 10 2 M 0 -12 L 8 -20"/></g>')


def auge(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path class="s f-weiss" d="M-30 0 C -16 -18, 16 -18, 30 0 C 16 18, -16 18, -30 0 Z"/>'
            '<circle class="s f-blau" r="10"/><circle class="d" r="4.5"/><circle class="f-weiss" cx="3" cy="-3" r="1.8"/></g>')


def apfel(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path class="s f-rosa-tief" d="M0 -14 C -8 -22, -26 -18, -26 0 C -26 18, -12 28, 0 22 C 12 28, 26 18, 26 0 C 26 -18, 8 -22, 0 -14 Z"/>'
            '<path class="s2" fill="none" d="M0 -14 C 0 -20, 2 -26, 6 -30"/>' + blatt(10, -26, 0.32, 60) + '</g>')


# ---------------------------------------------------------------- Tiere, Pflanzen, Gegenstände
# Alle Figuren sind um (0, 0) gezeichnet und etwa 100 Einheiten breit.
def _g(x, y, s, i, drehung=0):
    r = f" rotate({drehung})" if drehung else ""
    return f'<g transform="translate({x} {y}){r} scale({s})">{i}</g>'


def _beine(paare, x0, x1, y, laenge, knick=8, klasse="s2"):
    """Beinpaare links und rechts eines Körpers (Aufsicht)."""
    i = ""
    for k in range(paare):
        bx = x0 + (x1 - x0) * (k / max(1, paare - 1))
        r = (k - (paare - 1) / 2) * 6
        for sgn in (-1, 1):
            i += (f'<path class="{klasse}" fill="none" d="M{bx:.1f} {y * sgn:.1f} L {bx + r * 0.6:.1f} {(y + laenge * 0.55) * sgn:.1f} '
                  f'L {bx + r + knick * (1 if bx > (x0 + x1) / 2 else -1):.1f} {(y + laenge) * sgn:.1f}"/>')
    return i


def marienkaefer(x, y, s=1.0, drehung=0):
    i = _beine(3, -14, 14, 18, 16)
    i += '<path class="s2" fill="none" d="M30 -6 q 12 -6 16 -14 M30 6 q 12 6 16 14"/>'
    i += '<ellipse class="s d" cx="28" cy="0" rx="10" ry="12"/>'
    i += '<ellipse class="s f-rosa-tief" cx="-2" cy="0" rx="28" ry="24"/>'
    i += '<path class="s2" fill="none" d="M24 0 H -30"/>'
    i += "".join(f'<circle class="d" cx="{cx}" cy="{cy}" r="{r}"/>' for cx, cy, r in [(-12, -11, 5), (-12, 11, 5), (8, -12, 4), (8, 12, 4), (-24, -4, 3), (-24, 4, 3)])
    i += '<circle class="f-weiss" cx="31" cy="-6" r="2.4"/><circle class="f-weiss" cx="31" cy="6" r="2.4"/>'
    return _g(x, y, s, i, drehung)


def ameise(x, y, s=1.0, drehung=0):
    i = _beine(3, -6, 10, 4, 22)
    i += '<path class="s2" fill="none" d="M34 -4 q 10 -16 22 -16 M34 4 q 10 16 22 16"/>'
    i += '<ellipse class="s f-sand" cx="-26" cy="0" rx="18" ry="12"/><ellipse class="s f-sand" cx="2" cy="0" rx="11" ry="6"/>'
    i += '<ellipse class="s f-sand" cx="26" cy="0" rx="10" ry="9"/><circle class="d" cx="30" cy="-4" r="2"/><circle class="d" cx="30" cy="4" r="2"/>'
    return _g(x, y, s, i, drehung)


def spinne(x, y, s=1.0, drehung=0):
    import math as _m
    i = ""
    cx = 10
    for a in (-145, -112, -72, -38):
        for sgn in (-1, 1):
            w = _m.radians(a if sgn < 0 else -a)
            wk = w + _m.radians(-14 if sgn < 0 else 14) * (1 if _m.cos(w) > 0 else -1)
            knie = (cx + _m.cos(wk) * 30, _m.sin(wk) * 30)
            fuss = (cx + _m.cos(w) * 52, _m.sin(w) * 52 + sgn * 8)
            i += f'<path class="s2" fill="none" d="M{cx} 0 L {knie[0]:.1f} {knie[1]:.1f} L {fuss[0]:.1f} {fuss[1]:.1f}"/>'
    i += '<ellipse class="s f-sand" cx="-28" cy="0" rx="24" ry="19"/><path class="s2 k-bernstein" fill="none" d="M-42 -6 q 12 6 26 0 M -42 6 q 12 -6 26 0"/>'
    i += '<ellipse class="s f-sand" cx="10" cy="0" rx="14" ry="12"/>' + "".join(f'<circle class="d" cx="20" cy="{dy}" r="1.8"/>' for dy in (-5, -2, 2, 5))
    return _g(x, y, s, i, drehung)


def assel(x, y, s=1.0, drehung=0):
    i = _beine(7, -30, 22, 16, 9, 3)
    i += '<path class="s2" fill="none" d="M36 -6 q 14 -10 24 -10 M36 6 q 14 10 24 10"/>'
    i += '<ellipse class="s f-blau-weich" cx="0" cy="0" rx="40" ry="20"/>'
    i += "".join(f'<path class="s2" fill="none" d="M{x0} -19 Q {x0 + 4} 0 {x0} 19"/>' for x0 in range(-28, 32, 8))
    i += '<path class="s2" fill="none" d="M-40 -6 l -10 -6 M -40 6 l -10 6"/>'
    return _g(x, y, s, i, drehung)


def tausendfuesser(x, y, s=1.0, drehung=0):
    i = ""
    for k in range(14):
        bx = -54 + k * 8
        by = 6 * __import__("math").sin(k / 2.2)
        i += f'<path class="s2" fill="none" d="M{bx} {by - 6:.1f} l -3 -9 M{bx} {by + 6:.1f} l -3 9"/>'
    for k in range(14):
        bx = -54 + k * 8
        by = 6 * __import__("math").sin(k / 2.2)
        i += f'<ellipse class="s f-sand" cx="{bx}" cy="{by:.1f}" rx="5.4" ry="7"/>'
    i += '<circle class="s f-sand" cx="56" cy="1" r="7"/><path class="s2" fill="none" d="M62 -3 q 8 -8 14 -6 M 62 5 q 8 8 14 6"/>'
    return _g(x, y, s, i, drehung)


def schnecke(x, y, s=1.0, gehaeuse=True):
    i = '<path class="s f-gelb-weich" d="M-50 18 C -40 8, 10 6, 30 4 C 40 -6, 44 -18, 52 -14 C 58 -10, 56 4, 46 14 C 30 22, -30 24, -50 18 Z"/>'
    i += '<path class="s2" fill="none" d="M44 -12 L 50 -36 M 50 -10 L 62 -30 M 52 0 l 10 -2 M 48 6 l 10 4"/><circle class="d" cx="50" cy="-37" r="3"/><circle class="d" cx="62" cy="-31" r="3"/>'
    if gehaeuse:
        i += '<circle class="s f-sand" cx="-6" cy="-14" r="28"/><path class="s2 k-bernstein" fill="none" d="M-6 -14 m 0 -4 a 4 4 0 1 1 -4 4 a 9 9 0 1 1 9 9 a 15 15 0 1 1 -15 -15 a 21 21 0 1 1 21 21"/>'
    return _g(x, y, s, i)


def regenwurm(x, y, s=1.0):
    d = "M-60 6 C -40 -14, -20 20, 0 2 C 18 -14, 36 18, 60 -2"
    i = f'<path d="{d}" fill="none" style="stroke:var(--tinte)" stroke-width="16" stroke-linecap="round"/><path d="{d}" fill="none" style="stroke:var(--ill-rosa)" stroke-width="11" stroke-linecap="round"/>'
    i += '<path d="M-14 6 C -8 4, -4 4, 2 2" fill="none" style="stroke:var(--ill-rosa-tief)" stroke-width="11"/>'
    i += "".join(f'<circle class="d" cx="{cx}" cy="{cy}" r="0.9"/>' for cx, cy in [(-50, -2), (-40, -3), (-30, 4), (12, -4), (24, -2), (36, 6), (48, 4)])
    return _g(x, y, s, i)


def fisch(x, y, s=1.0, fill="f-blau"):
    i = '<path class="s f-blau-weich" d="M-38 0 L -62 -20 L -56 0 L -62 20 Z"/>'
    i += f'<path class="s {fill}" d="M-44 0 C -30 -26, 26 -30, 50 -4 C 54 0, 54 2, 50 6 C 26 30, -30 26, -44 0 Z"/>'
    i += '<path class="s f-blau-weich" d="M-6 -22 C 0 -36, 16 -34, 20 -24 Z M 0 20 L 10 32 L 16 20 Z"/>'
    i += '<path class="s2" fill="none" d="M28 -16 C 22 -6, 22 8, 28 16"/><circle class="s f-weiss" cx="38" cy="-6" r="5"/><circle class="d" cx="39" cy="-6" r="2.4"/>'
    i += '<path class="s2" fill="none" opacity=".5" d="M-20 -8 q 6 6 0 12 M -6 -10 q 6 8 0 16 M 8 -10 q 6 8 0 16"/>'
    return _g(x, y, s, i)


def frosch(x, y, s=1.0):
    i = '<path class="s f-gruen" d="M-50 30 C -60 10, -40 4, -30 14 L -14 30 Z M 50 30 C 60 10, 40 4, 30 14 L 14 30 Z"/>'
    i += '<path class="s f-gruen" d="M-40 26 C -46 -10, -20 -30, 0 -30 C 20 -30, 46 -10, 40 26 C 20 34, -20 34, -40 26 Z"/>'
    i += '<path class="s f-gruen-weich" d="M-24 24 C -20 8, 20 8, 24 24 C 10 30, -10 30, -24 24 Z"/>'
    i += '<circle class="s f-gruen" cx="-18" cy="-28" r="11"/><circle class="s f-gruen" cx="18" cy="-28" r="11"/>'
    i += '<circle class="d" cx="-18" cy="-28" r="5"/><circle class="d" cx="18" cy="-28" r="5"/><circle class="f-weiss" cx="-16" cy="-30" r="1.6"/><circle class="f-weiss" cx="20" cy="-30" r="1.6"/>'
    i += '<path class="s2" fill="none" d="M-14 -8 Q 0 2 14 -8"/>'
    i += '<path class="s f-gruen" d="M-30 26 l -8 8 l 6 0 l 2 -4 l 2 4 l 6 0 Z M 30 26 l 8 8 l -6 0 l -2 -4 l -2 4 l -6 0 Z"/>'
    return _g(x, y, s, i)


def vogel(x, y, s=1.0):
    i = '<path class="s f-blau" d="M-50 6 L -76 -6 L -72 12 Z"/>'
    i += '<path class="s f-gelb" d="M-56 4 C -50 -24, 10 -26, 26 -10 C 34 0, 26 24, 0 28 C -26 30, -50 22, -56 4 Z"/>'
    i += '<path class="s f-blau" d="M-38 0 C -24 -10, 0 -8, 8 6 C -6 16, -26 14, -38 0 Z"/>'
    i += '<circle class="s f-blau" cx="30" cy="-18" r="17"/><path class="s f-weiss" d="M28 -12 C 32 -20, 42 -18, 44 -12 C 40 -6, 32 -6, 28 -12 Z"/>'
    i += '<path class="s f-sand" d="M46 -20 L 58 -16 L 46 -12 Z"/><circle class="d" cx="38" cy="-22" r="2.6"/>'
    i += '<path class="s2" fill="none" d="M-6 28 l -4 14 m 4 -14 l 4 14 M 8 26 l -2 14 m 2 -14 l 6 12"/>'
    return _g(x, y, s, i)


def hund(x, y, s=1.0):
    i = '<path class="s f-sand" d="M-56 -8 C -70 -20, -72 -36, -64 -40 C -60 -28, -54 -20, -46 -16 Z"/>'
    i += '<path class="s f-sand" d="M-50 -14 C -40 -26, 20 -26, 30 -16 L 32 20 L 22 20 L 20 2 C 4 6, -20 6, -36 2 L -38 20 L -48 20 Z"/>'
    i += '<path class="s f-sand" d="M20 -14 L 32 -38 C 40 -48, 58 -46, 64 -38 L 74 -32 C 78 -26, 72 -20, 64 -22 L 52 -20 C 46 -12, 36 -8, 28 -8 Z"/>'
    i += '<path class="s f-braun" d="M38 -42 C 30 -38, 28 -22, 34 -18 C 40 -24, 44 -34, 44 -40 Z"/>'
    i += '<circle class="d" cx="54" cy="-36" r="2.6"/><circle class="d" cx="75" cy="-31" r="3"/><path class="s2" fill="none" d="M62 -22 q 4 4 10 2"/>'
    return _g(x, y, s, i)


def katze(x, y, s=1.0):
    i = '<path class="s f-gelb" d="M24 34 C 50 34, 60 20, 52 6 C 48 0, 40 6, 44 14 C 46 20, 40 26, 26 26"/>'
    i += '<path class="s f-gelb" d="M-28 34 C -34 10, -26 -10, -14 -18 L 14 -18 C 26 -10, 34 10, 28 34 Z"/>'
    i += '<path class="s f-gelb" d="M-26 -26 L -24 -52 L -10 -40 C -4 -42, 4 -42, 10 -40 L 24 -52 L 26 -26 C 26 -10, 14 -4, 0 -4 C -14 -4, -26 -10, -26 -26 Z"/>'
    i += '<path class="s2 k-bernstein" fill="none" d="M-16 4 l 8 2 M -18 14 l 8 2 M 16 4 l -8 2 M 18 14 l -8 2"/>'
    i += '<ellipse class="s f-gruen" cx="-10" cy="-26" rx="5" ry="6"/><ellipse class="s f-gruen" cx="10" cy="-26" rx="5" ry="6"/><path class="d" d="M-10 -31 v 10 M 10 -31 v 10" style="stroke:var(--tinte)" stroke-width="2"/>'
    i += '<path class="s f-rosa" d="M-3 -18 h 6 l -3 4 Z"/><path class="s2" fill="none" d="M-6 -14 q 6 6 12 0 M -14 -16 l -18 -2 M -14 -13 l -18 4 M 14 -16 l 18 -2 M 14 -13 l 18 4"/>'
    return _g(x, y, s, i)


def blume(x, y, s=1.0, fill="f-rosa"):
    i = '<path class="s2 k-gruen" fill="none" stroke-width="4" d="M0 0 C 2 30, -2 60, 0 90"/>' + blatt(-16, 54, 0.6, -50) + blatt(14, 70, 0.55, 50)
    i += "".join(f'<ellipse class="s {fill}" cx="0" cy="-16" rx="9" ry="17" transform="rotate({a} 0 0)"/>' for a in range(0, 360, 60))
    i += '<circle class="s f-gelb" cx="0" cy="0" r="10"/>'
    return _g(x, y, s, i)


def sonnenblume(x, y, s=1.0):
    i = '<path class="s2 k-gruen" fill="none" stroke-width="5" d="M0 20 C 2 50, -2 80, 0 110"/>' + blatt(-18, 70, 0.7, -55) + blatt(18, 88, 0.7, 55)
    i += "".join(f'<ellipse class="s f-gelb" cx="0" cy="-30" rx="8" ry="16" transform="rotate({a} 0 0)"/>' for a in range(0, 360, 30))
    i += '<circle class="s f-braun" cx="0" cy="0" r="20"/>' + "".join(f'<circle class="d" cx="{cx}" cy="{cy}" r="1.4"/>' for cx, cy in [(-8, -6), (0, -10), (8, -6), (-10, 4), (0, 0), (10, 4), (-4, 10), (6, 10)])
    return _g(x, y, s, i)


def aehre(x, y, s=1.0):
    i = '<path class="s2 k-bernstein" fill="none" stroke-width="3" d="M0 0 V 90"/>'
    for k in range(6):
        yy = -k * 14
        i += f'<ellipse class="s f-gelb" cx="-8" cy="{yy}" rx="7" ry="11" transform="rotate(-25 -8 {yy})"/><ellipse class="s f-gelb" cx="8" cy="{yy}" rx="7" ry="11" transform="rotate(25 8 {yy})"/>'
        i += f'<path class="s2 k-bernstein" fill="none" d="M-12 {yy - 8} l -10 -26 M 12 {yy - 8} l 10 -26"/>'
    return _g(x, y, s, i)


def maus(x, y, s=1.0):
    i = '<path class="s2" fill="none" d="M-40 10 C -70 14, -80 -6, -96 0"/>'
    i += '<path class="s f-blau-weich" d="M-44 10 C -46 -20, 10 -30, 30 -10 L 46 0 C 50 6, 44 12, 36 12 Z"/>'
    i += '<circle class="s f-rosa" cx="16" cy="-20" r="11"/><circle class="d" cx="32" cy="-6" r="2"/><circle class="d" cx="48" cy="3" r="2.6"/>'
    i += '<path class="s2" fill="none" d="M46 2 l 14 -6 M 46 4 l 14 4"/>'
    return _g(x, y, s, i)


def eidechse(x, y, s=1.0):
    i = '<path class="s f-gruen" d="M-70 6 C -50 10, -30 8, -20 4 L -16 -6 C -40 -4, -60 0, -70 6 Z"/>'
    i += '<path class="s f-gruen" d="M-22 -6 C -10 -16, 24 -16, 36 -8 C 46 -10, 58 -6, 62 0 C 58 6, 46 8, 36 6 C 24 12, -10 12, -22 4 Z"/>'
    i += '<path class="s2" fill="none" d="M-8 6 l -8 14 l -6 0 M -8 6 l -8 14 l -2 6 M 24 6 l 8 14 l 6 0 M 24 6 l 8 14 l 2 6 M -6 -12 l -10 -12 l -6 0 M 22 -12 l 8 -12 l 6 0"/>'
    i += '<circle class="d" cx="50" cy="-3" r="2.2"/><path class="s2 k-gruen" fill="none" d="M-10 -2 h 4 M 0 -4 h 4 M 10 -4 h 4 M 20 -2 h 4"/>'
    return _g(x, y, s, i)


def kartoffel(x, y, s=1.0):
    i = '<path class="s f-sand" d="M-44 4 C -46 -20, -14 -30, 10 -26 C 36 -22, 50 -6, 44 12 C 38 28, 4 30, -16 26 C -34 22, -42 16, -44 4 Z"/>'
    i += "".join(f'<path class="s2" fill="none" d="M{cx - 3} {cy} q 3 -3 6 0"/>' for cx, cy in [(-24, -8), (4, -14), (24, 4), (-8, 14)])
    return _g(x, y, s, i)


def lupe(x, y, s=1.0, drehung=0):
    i = '<rect class="s f-braun" x="34" y="-8" width="56" height="16" rx="8"/>'
    i += '<circle class="s f-blau-weich" cx="0" cy="0" r="36" opacity=".85"/><circle class="s" cx="0" cy="0" r="36" fill="none" stroke-width="6"/>'
    i += '<path class="f-weiss" opacity=".8" d="M-22 -14 A 26 26 0 0 1 -6 -26 L -4 -20 A 20 20 0 0 0 -16 -10 Z"/>'
    return _g(x, y, s, i, drehung)


def kerze(x, y, s=1.0):
    i = '<path class="s f-gelb" d="M0 -64 C 10 -50, 10 -40, 0 -34 C -10 -40, -10 -50, 0 -64 Z"/><path class="f-rosa" d="M0 -52 C 4 -46, 4 -42, 0 -38 C -4 -42, -4 -46, 0 -52 Z"/>'
    i += '<path class="s2" d="M0 -34 V -26"/><rect class="s f-weiss" x="-14" y="-26" width="28" height="70" rx="3"/><path class="s f-weiss" d="M6 -26 q 2 12 -2 16 q -4 -4 -2 -16"/>'
    i += '<ellipse class="s f-sand" cx="0" cy="46" rx="26" ry="7"/>'
    return _g(x, y, s, i)


def keimling(x, y, s=1.0):
    i = '<path class="s2 k-gruen" fill="none" stroke-width="3" d="M0 20 C 0 0, -2 -12, 0 -24"/>'
    i += '<path class="s f-gruen" d="M0 -24 C -14 -38, -30 -32, -30 -22 C -22 -18, -8 -18, 0 -24 Z"/><path class="s f-gruen" d="M0 -24 C 14 -38, 30 -32, 30 -22 C 22 -18, 8 -18, 0 -24 Z"/>'
    i += '<ellipse class="s f-sand" cx="-6" cy="22" rx="7" ry="4"/><path class="s2" fill="none" d="M0 20 l -4 10 m 4 -10 l 2 12 m -2 -12 l 6 8"/>'
    return _g(x, y, s, i)


# ---------------------------------------------------------------- Startseite und Karten
LOGO_INHALT = ('<path class="s f-gruen" d="M8 30 C 4 18, 12 6, 22 5 C 34 4, 38 16, 33 26 C 29 34, 14 36, 8 30 Z"/>'
               '<path class="s2 k-gruen" fill="none" d="M10 31 C 16 24, 22 18, 30 10"/>'
               '<circle class="s f-rosa-tief" cx="30" cy="30" r="6"/>')


def hero_bild():
    inhalt = (blob(300, 180, 260, 160, "f-gruen-weich", 6)
              + sonnenblume(130, 120, 1.0) + hund(310, 250, 1.3) + frosch(480, 270, 0.9)
              + vogel(330, 80, 0.9) + marienkaefer(500, 110, 0.7, -30) + schnecke(180, 300, 0.7)
              + lupe(470, 190, 0.55, 35)
              + funkeln(560, 40, 0.9) + funkeln(240, 30, 0.7, "k-rosa") + funkeln(60, 260, 0.7, "k-blau"))
    return deko("0 0 600 360", inhalt, "ill hero-bild")


def karte_bild(nr):
    if nr == 1:
        i = lupe(90, 66, 0.9, 35) + marienkaefer(90, 66, 0.5, -20) + keimling(190, 70, 1.1) + funkeln(30, 20, 0.6) + funkeln(220, 120, 0.6, "k-blau")
    elif nr == 2:
        i = hund(84, 96, 0.95) + katze(196, 80, 0.8) + funkeln(220, 20, 0.6)
    elif nr == 3:
        i = fisch(70, 50, 0.7) + frosch(70, 106, 0.55) + vogel(180, 52, 0.7) + '<path class="s2 k-blau" fill="none" d="M10 132 q 20 -8 40 0 t 40 0 t 40 0"/>' + funkeln(220, 110, 0.6)
    elif nr == 4:
        i = blume(60, 40, 0.8) + blume(130, 30, 0.9, "f-blau") + blume(196, 44, 0.75, "f-gelb") + funkeln(226, 16, 0.6)
    elif nr == 5:
        i = aehre(50, 56, 0.75) + aehre(96, 50, 0.75) + kartoffel(170, 100, 0.9) + apfel(190, 40, 1.0) + funkeln(20, 20, 0.6)
    else:
        i = ('<path class="s f-gruen-weich" d="M0 140 C 40 110, 80 120, 120 112 C 160 104, 200 116, 240 108 V 140 Z"/>'
             + blume(40, 70, 0.5, "f-weiss") + regenwurm(150, 126, 0.6) + schnecke(70, 112, 0.45) + ameise(190, 60, 0.5, -20) + marienkaefer(120, 40, 0.45, 20))
    return deko("0 0 240 140", i, "ill karte-bild")


# ---------------------------------------------------------------- Symbole für Listen
def sym_quiz():
    return ('<path class="s f-gelb" d="M10 14 Q 10 8 16 8 H 48 Q 54 8 54 14 V 38 Q 54 44 48 44 H 28 L 18 54 L 20 44 H 16 Q 10 44 10 38 Z"/>'
            '<text class="h" x="32" y="36" text-anchor="middle">?</text>')


def sym_training():
    return ('<rect class="s f-weiss" x="12" y="8" width="40" height="50" rx="5"/><rect class="s f-sand" x="22" y="4" width="20" height="9" rx="3"/>'
            '<path class="s2 k-gruen" fill="none" d="M18 24 l 4 4 l 7 -8 M 18 38 l 4 4 l 7 -8"/><path class="s2" d="M33 26 H 46 M 33 40 H 46 M 18 52 H 42"/>')


def sym_reihenfolge():
    return ('<rect class="s f-blau" x="10" y="8" width="44" height="12" rx="4"/><rect class="s f-rosa" x="10" y="26" width="44" height="12" rx="4"/>'
            '<rect class="s f-gelb" x="10" y="44" width="44" height="12" rx="4"/><text class="hk" x="16" y="18" style="font-size:12px">1</text>'
            '<text class="hk" x="16" y="36" style="font-size:12px">2</text><text class="hk" x="16" y="54" style="font-size:12px">3</text>')


def sym_schreiben():
    return ('<rect class="s f-weiss" x="8" y="10" width="38" height="46" rx="4"/><path class="s2" d="M14 22 H 38 M 14 32 H 38 M 14 42 H 30"/>'
            '<g transform="rotate(35 46 32)"><rect class="s f-gelb" x="42" y="6" width="9" height="40" rx="2"/><path class="s f-sand" d="M42 46 L 46.5 56 L 51 46 Z"/></g>')


def sym_sortieren():
    return ('<path class="s f-gruen" d="M8 30 H 28 V 54 H 8 Z"/><path class="s f-rosa" d="M36 30 H 56 V 54 H 36 Z"/>'
            '<rect class="s f-weiss" x="12" y="8" width="16" height="12" rx="3"/><rect class="s f-weiss" x="36" y="8" width="16" height="12" rx="3"/>'
            + pfeil(20, 20, 18, 28, "s2") + pfeil(44, 20, 46, 28, "s2"))


def sym_zuordnen():
    return ('<circle class="s f-blau" cx="14" cy="18" r="6"/><circle class="s f-rosa" cx="14" cy="46" r="6"/><rect class="s f-weiss" x="40" y="12" width="16" height="12" rx="3"/>'
            '<rect class="s f-weiss" x="40" y="40" width="16" height="12" rx="3"/><path class="s2" fill="none" d="M20 18 C 30 18, 30 46, 40 46 M 20 46 C 30 46, 30 18, 40 18"/>')


def sym_luecke():
    return ('<rect class="s f-weiss" x="8" y="10" width="48" height="44" rx="5"/><path class="s2" d="M14 22 H 28 M 44 22 H 50 M 14 34 H 22 M 38 34 H 50 M 14 46 H 34"/>'
            '<rect class="s2 f-gelb" x="30" y="16" width="12" height="11" rx="2"/><rect class="s2 f-gelb" x="24" y="28" width="12" height="11" rx="2"/>')


SYMBOLE = {}   # wird von den Reihen-Modulen gefüllt: slug -> svg-Inhalt (64 x 64)
KOEPFE = {}    # slug -> Funktion, die das Kopfbild eines Lerntextes liefert
KOPFBILDER = {}  # Reihennummer -> Kopfbild der Reihenübersicht


def symbol(name):
    return deko("0 0 64 64", SYMBOLE.get(name, ""), "ill symbol")


def lt_kopf(slug):
    f = KOEPFE.get(slug)
    return f() if f else ""


def reihe_kopf(nr):
    if nr in KOPFBILDER:
        return KOPFBILDER[nr]()
    return deko("0 0 240 140", karte_bild(nr)[karte_bild(nr).index(">") + 1:-6], "ill kopf-bild")
