"""Eigene Symbolzeichnungen (64 x 64) für die Infotexte Nutztiere."""
from zeichnungen2 import rind, schwein, huhn
from zeichnungen4 import biene


def schaf():
    pk = [(18, 20), (28, 14), (40, 14), (48, 22), (16, 32), (50, 34), (22, 44), (42, 46), (32, 48)]
    i = "".join(f'<circle class="s f-weiss" cx="{x}" cy="{y}" r="9"/>' for x, y in pk)
    i += "".join(f'<circle class="f-weiss" cx="{x}" cy="{y}" r="7.6"/>' for x, y in pk)
    i += '<path class="f-weiss" d="M16 22 h32 v24 h-32 Z"/>'
    i += '<path class="d" d="M8 26 q -6 4 0 8 l 12 -2 Z M56 26 q 6 4 0 8 l -12 -2 Z"/>'
    i += '<path class="d" d="M22 24 C 22 16, 42 16, 42 24 L 40 46 C 38 54, 26 54, 24 46 Z"/>'
    i += '<circle class="f-weiss" cx="27" cy="30" r="2.6"/><circle class="f-weiss" cx="37" cy="30" r="2.6"/>'
    i += '<circle class="d" cx="27.5" cy="30.5" r="1.2"/><circle class="d" cx="36.5" cy="30.5" r="1.2"/>'
    i += '<path class="s2 k-weiss" fill="none" style="stroke:#fff" d="M29 47 q 3 2 6 0"/>'
    return i


def ziege():
    i = '<path class="s f-sand" d="M24 14 C 18 4, 8 4, 6 12 C 12 8, 18 10, 22 18 Z M40 14 C 46 4, 56 4, 58 12 C 52 8, 46 10, 42 18 Z"/>'
    i += '<path class="s f-weiss" d="M10 24 l 14 2 l -4 6 Z M54 24 l -14 2 l 4 6 Z"/>'
    i += '<path class="s f-weiss" d="M22 18 C 22 12, 42 12, 42 18 L 40 44 C 38 50, 26 50, 24 44 Z"/>'
    i += '<path class="s f-weiss" d="M27 48 L 32 62 L 37 48 Z"/>'
    i += '<circle class="d" cx="27" cy="27" r="2"/><circle class="d" cx="37" cy="27" r="2"/>'
    i += '<path class="s f-rosa" d="M27 40 C 27 46, 37 46, 37 40 Z"/>'
    return i


def esel():
    i = '<path class="s f-blau-weich" d="M22 22 L 16 0 C 22 2, 26 10, 28 18 Z M42 22 L 48 0 C 42 2, 38 10, 36 18 Z"/>'
    i += '<path class="f-rosa" d="M21 17 L 18 5 C 21 8, 23 12, 24 17 Z M43 17 L 46 5 C 43 8, 41 12, 40 17 Z"/>'
    i += '<path class="s f-blau-weich" d="M20 22 C 20 14, 44 14, 44 22 L 42 46 L 22 46 Z"/>'
    i += '<path class="s f-weiss" d="M20 42 C 18 60, 46 60, 44 42 C 40 38, 24 38, 20 42 Z"/>'
    i += '<circle class="d" cx="27" cy="30" r="2.2"/><circle class="d" cx="37" cy="30" r="2.2"/>'
    i += '<circle class="d" cx="27" cy="50" r="1.6"/><circle class="d" cx="37" cy="50" r="1.6"/>'
    i += '<path class="d" d="M28 16 q 4 -6 8 0 q -4 3 -8 0 Z"/>'
    return i


def pferd():
    i = '<path class="d" d="M18 14 C 10 24, 8 40, 12 58 L 22 56 C 18 40, 20 26, 26 18 Z"/>'
    i += '<path class="s f-braun" d="M22 20 L 24 6 L 30 14 C 40 12, 50 20, 54 34 L 60 46 C 62 54, 54 58, 48 54 L 38 46 C 32 52, 26 58, 18 58 C 18 42, 18 30, 22 20 Z"/>'
    i += '<circle class="d" cx="38" cy="26" r="2.4"/><circle class="d" cx="56" cy="50" r="1.6"/>'
    i += '<path class="s2" fill="none" d="M48 54 q 4 -2 8 0"/>'
    return i


def alpaka():
    i = '<path class="s f-sand" d="M24 40 L 22 64 L 42 64 L 40 40 Z"/>'
    i += '<path class="s f-sand" d="M18 12 L 16 0 L 24 8 Z M46 12 L 48 0 L 40 8 Z"/>'
    i += '<path class="s f-sand" d="M20 20 C 20 12, 44 12, 44 20 L 42 40 C 40 46, 24 46, 22 40 Z"/>'
    i += "".join(f'<circle class="s f-sand" cx="{x}" cy="{y}" r="6"/>' for x, y in [(24, 12), (32, 8), (40, 12), (32, 14)])
    i += '<circle class="d" cx="26" cy="26" r="2.4"/><circle class="d" cx="38" cy="26" r="2.4"/>'
    i += '<path class="s f-weiss" d="M26 34 C 26 44, 38 44, 38 34 C 36 32, 28 32, 26 34 Z"/>'
    i += '<path class="s2" fill="none" d="M30 36 l 2 2 l 2 -2 M32 38 v 3"/>'
    return i


def kaninchen():
    i = '<path class="s f-sand" d="M20 30 C 14 18, 14 2, 20 2 C 26 2, 28 18, 28 26 Z M44 30 C 50 18, 50 2, 44 2 C 38 2, 36 18, 36 26 Z"/>'
    i += '<path class="f-rosa" d="M20 26 C 18 18, 18 8, 20 6 C 23 8, 24 18, 25 24 Z M44 26 C 46 18, 46 8, 44 6 C 41 8, 40 18, 39 24 Z"/>'
    i += '<ellipse class="s f-sand" cx="32" cy="42" rx="18" ry="16"/>'
    i += '<circle class="d" cx="25" cy="38" r="2.4"/><circle class="d" cx="39" cy="38" r="2.4"/>'
    i += '<path class="s f-rosa" d="M29 45 h6 l -3 3 Z"/><path class="s2" fill="none" d="M32 48 v3 M10 46 l 12 -1 M10 51 l 12 -3 M54 46 l -12 -1 M54 51 l -12 -3"/>'
    return i


def gans():
    i = '<path class="s f-weiss" d="M6 50 C 6 40, 24 36, 34 42 C 28 30, 24 22, 26 14 C 28 6, 40 4, 44 12 C 46 18, 40 22, 38 28 C 40 34, 46 40, 50 46 C 54 58, 20 62, 6 50 Z"/>'
    i += '<path class="s f-orange" d="M43 10 L 58 14 L 44 18 Z"/><path class="s f-orange" d="M42 9 q 3 -4 5 1 Z"/>'
    i += '<circle class="d" cx="36" cy="11" r="2"/>'
    i += '<path class="s2" fill="none" d="M16 48 C 22 44, 32 46, 38 52"/>'
    return i


def ente():
    i = '<path class="s f-sand" d="M4 46 C 4 36, 22 32, 34 38 C 42 40, 54 36, 58 42 C 60 56, 30 62, 12 58 C 6 56, 4 50, 4 46 Z"/>'
    i += '<path class="s f-weiss" d="M28 36 C 26 32, 34 30, 38 34 Z"/>'
    i += '<path class="s f-gruen" d="M24 34 C 18 26, 20 10, 32 10 C 42 10, 44 22, 38 30 C 36 32, 30 36, 24 34 Z"/>'
    i += '<path class="s f-gelb" d="M40 18 C 48 16, 58 18, 58 22 C 56 26, 46 26, 40 24 Z"/>'
    i += '<circle class="d" cx="34" cy="18" r="2"/>'
    i += '<path class="s2" fill="none" d="M16 48 C 24 44, 36 46, 42 50"/>'
    return i


def _ganz(f, s, dx=32, dy=34):
    return f(dx, dy, s)


SYMBOL_FKT = {
    "honigbiene": lambda: biene(30, 38, 0.72),
    "kuh": lambda: rind(24, 38, 0.3),
    "schwein": lambda: schwein(24, 38, 0.34),
    "huhn": lambda: huhn(34, 31, 0.44),
    "ziege": ziege, "schaf": schaf, "esel": esel, "pferd": pferd,
    "alpaka": alpaka, "kaninchen": kaninchen, "gans": gans, "ente": ente,
}
