"""Escenas de la Parte 15 · Carmen vuelve (rama B ganadora en la 14: reposo y ayuda; vuelve Carmen; Hugo convulsiona con fiebre)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from draw import *
from draw4 import hugo, cunado
from draw5 import radio
from t1_p9 import BEAM_ON
from t1_p12 import clipboard
from t1_p13 import portal, grab_hand
from t1_p14 import salon_noche, hospital_bed, stopwatch as _sw


def stopwatch(*a, **k):
    """Cronómetro sin la cifra (en la convulsión se mira la hora, no se esperan 10 min)."""
    return _sw(*a, **k).replace('>10 min<', '><')

OUT = pathlib.Path(__file__).resolve().parent.parent / "t1" / "p15"

RED = lambda op: f'<rect width="1080" height="1920" fill="#e10600" opacity="{op}"/>'
DARK = lambda c: f'<rect width="1080" height="1920" fill="{c}"/>'
SHADE = lambda op: f'<rect width="1080" height="1920" fill="#000" opacity="{op}"/>'


def ambulance(x=540, y=1560, s=1.0, doors_open=False, lights=True):
    """Ambulancia blanca de Protección Civil (franjas naranja y azul, sirena azul)."""
    doors = ('<rect x="-330" y="-470" width="90" height="430" fill="#e9eef2" stroke="#9aa3ad" stroke-width="6"/>'
             '<rect x="-250" y="-470" width="20" height="430" fill="#2b3038"/>'
             '<rect x="-230" y="-460" width="10" height="420" fill="#fff3d1" opacity="0.7"/>') if doors_open else ""
    glow = ('<circle cx="-120" cy="-520" r="140" fill="#3a7bff" opacity="0.25"/><circle cx="160" cy="-520" r="140" fill="#3a7bff" opacity="0.25"/>') if lights else ""
    return (f'<g transform="translate({x} {y}) scale({s})">' + glow +
            '<rect x="-240" y="-480" width="520" height="440" rx="20" fill="#eef1f4"/>'
            '<path d="M 280 -360 L 400 -360 L 450 -220 L 450 -40 L 280 -40 Z" fill="#e3e7eb"/>'
            '<path d="M 300 -340 L 390 -340 L 425 -230 L 300 -230 Z" fill="#1c2a44"/>'
            '<rect x="-240" y="-250" width="690" height="40" fill="#f08a12"/>'
            '<rect x="-240" y="-200" width="690" height="22" fill="#1f4fbf"/>'
            '<rect x="-40" y="-430" width="120" height="120" fill="#1f4fbf"/>'
            '<path d="M 20 -420 L 20 -320 M -30 -370 L 70 -370" stroke="#fff" stroke-width="26"/>'
            '<rect x="-150" y="-510" width="80" height="34" rx="8" fill="#3a7bff"/><rect x="120" y="-510" width="80" height="34" rx="8" fill="#3a7bff"/>'
            '<circle cx="-140" cy="-30" r="56" fill="#0a0a0a"/><circle cx="330" cy="-30" r="56" fill="#0a0a0a"/>'
            '<circle cx="-140" cy="-30" r="22" fill="#555"/><circle cx="330" cy="-30" r="22" fill="#555"/>'
            + doors + '</g>')


def night_street(ground=1640):
    """Calle de noche frente al portal, sin luz en las ventanas."""
    b = "".join(f'<rect x="{x}" y="{y}" width="110" height="80" fill="#121a2e" stroke="#0a0d18" stroke-width="4"/>'
                for y in range(100, 1300, 130) for x in range(30, 1080, 140))
    return ('<rect width="1080" height="1920" fill="#0a0f1d"/>' + b +
            f'<rect y="{ground}" width="1080" height="{1920-ground}" fill="#0d0f16"/>'
            f'<rect y="{ground-20}" width="1080" height="20" fill="#232631"/>')


def stretcher_tia(x=540, y=1450, s=1.0):
    """Camilla con la tía tumbada, tapada con una manta."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<rect x="-330" y="-40" width="660" height="40" rx="10" fill="#c9ccd2"/>'
            '<rect x="-300" y="0" width="16" height="180" fill="#8a8f9c"/><rect x="284" y="0" width="16" height="180" fill="#8a8f9c"/>'
            '<circle cx="-292" cy="190" r="22" fill="#222"/><circle cx="292" cy="190" r="22" fill="#222"/>'
            '<path d="M -300 -40 C -300 -130, 200 -150, 320 -60 L 320 -40 Z" fill="#c43a3a"/>'
            '<ellipse cx="-260" cy="-90" rx="70" ry="64" fill="url(#skin)"/>'
            '<path d="M -330 -100 C -330 -170, -200 -170, -195 -110 C -230 -140, -290 -140, -330 -100 Z" fill="#6b3a1f"/>'
            '</g>')


def white_eyes(cx, cy, s):
    """Tapa los ojos de hugo() con ojos en blanco (pupilas hacia arriba)."""
    def p(x, y):
        return cx + (x - 540) * s, cy + (y - 900) * s
    out = ""
    for ex in (500, 580):
        x, y = p(ex, 875)
        out += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{26*s:.0f}" ry="{20*s:.0f}" fill="#f4f4f4" stroke="#3b2d26" stroke-width="{5*s:.0f}"/>'
                f'<ellipse cx="{x:.0f}" cy="{y-14*s:.0f}" rx="{10*s:.0f}" ry="{6*s:.0f}" fill="#2b211c"/>')
    return out


def fever(x, y, s=1.0):
    """Ondas de calor y un termómetro en rojo."""
    waves = "".join(f'<path d="M {dx} 0 q 25 -40 0 -80 t 0 -80 t 0 -80" stroke="#ff5a3c" stroke-width="12" fill="none" opacity="0.7" stroke-linecap="round"/>'
                    for dx in (-200, -120, 120, 200))
    thermo = ('<g transform="translate(300 -150) rotate(20)"><rect x="-22" y="-200" width="44" height="260" rx="22" fill="#f4efe4" stroke="#333" stroke-width="5"/>'
              '<rect x="-10" y="-150" width="20" height="200" fill="#e10600"/><circle cx="0" cy="80" r="40" fill="#e10600" stroke="#333" stroke-width="5"/></g>')
    return f'<g transform="translate({x} {y}) scale({s})">{waves}{thermo}</g>'


def hugo_lying(x=540, y=1350, s=0.9, mood="sick", shake=False, eyes_white=False):
    """Hugo tumbado en el suelo (girado 90°)."""
    body = hugo(0, 0, 1.0, mood=mood)
    eyes = white_eyes(0, 0, 1.0) if eyes_white else ""
    lines = ""
    if shake:
        lines = "".join(f'<path d="M {a} {b} q 20 -20 40 0 t 40 0" stroke="#ffd400" stroke-width="10" fill="none" stroke-linecap="round"/>'
                        for a, b in ((-560, -300), (-560, 300), (520, -360), (520, 340), (-140, -560), (-140, 520)))
    return (f'<g transform="translate({x} {y}) rotate(-90) scale({s})">' + body + eyes + '</g>'
            + (f'<g transform="translate({x} {y}) scale({s})">' + lines + '</g>' if shake else ""))


def spoon(x, y, s=1.0, rot=-30):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            '<rect x="-14" y="-40" width="28" height="300" rx="14" fill="#c9ccd2" stroke="#7d828c" stroke-width="5"/>'
            '<ellipse cx="0" cy="-110" rx="62" ry="90" fill="#dfe2e6" stroke="#7d828c" stroke-width="6"/></g>')


def cushion(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<rect x="-150" y="-60" width="300" height="120" rx="50" fill="#6a4fa0" stroke="#3d2c63" stroke-width="6"/></g>')


def headlights_window():
    """Desde la ventana: la calle de noche y unos faros que la recorren despacio."""
    return (night_street(1500) +
            '<g transform="translate(260 1560)"><rect x="-200" y="-140" width="380" height="150" rx="20" fill="#111520"/>'
            '<circle cx="-120" cy="10" r="36" fill="#050505"/><circle cx="110" cy="10" r="36" fill="#050505"/>'
            '<circle cx="180" cy="-70" r="22" fill="#fff3d1"/>'
            '<polygon points="180,-95 1200,-420 1200,260 180,-45" fill="#fff3d1" opacity="0.22"/></g>'
            # marco de ventana en primer plano
            '<rect x="0" y="0" width="1080" height="120" fill="#05070d"/><rect x="0" y="1800" width="1080" height="120" fill="#05070d"/>'
            '<rect x="0" y="0" width="90" height="1920" fill="#05070d"/><rect x="990" y="0" width="90" height="1920" fill="#05070d"/>'
            '<rect x="525" y="0" width="30" height="1920" fill="#05070d"/><rect x="0" y="940" width="1080" height="26" fill="#05070d"/>')


def decision_split():
    """A: sujetar a Hugo y una cuchara · B: suelo despejado, cojín bajo la cabeza, reloj y de lado."""
    left = (hugo_lying(140, 1150, 0.5, mood="sick", shake=True)
            + '<path d="M 40 960 C 120 1040, 180 1080, 230 1110" stroke="#2c3550" stroke-width="60" fill="none" stroke-linecap="round"/>'
              '<path d="M 500 960 C 420 1040, 360 1080, 320 1110" stroke="#2c3550" stroke-width="60" fill="none" stroke-linecap="round"/>'
            + spoon(330, 820, 0.7, rot=-40)
            + '<text x="270" y="420" font-family="DejaVu Sans" font-weight="bold" font-size="150" fill="#e10600" text-anchor="middle">A</text>')
    right = (cushion(650, 1150, 0.5) + hugo_lying(660, 1150, 0.5, mood="sick") + stopwatch(900, 700, 0.6)
             + '<text x="810" y="420" font-family="DejaVu Sans" font-weight="bold" font-size="150" fill="#3fd27a" text-anchor="middle">B</text>')
    return ('<rect width="540" height="1920" fill="#0e1424"/><rect x="540" width="540" height="1920" fill="#101a14"/>'
            + left + right + '<rect x="532" y="0" width="16" height="1600" fill="#e10600"/>')


ABU = lambda x, y, s, mood="ok": f'<g transform="translate({x} {y}) scale({s}) translate(-362 -850)">' + abuela(362, 850, 1.0, mood=mood, cannula=True, lips="#c98a88") + '</g>'

scenes = {
    # apertura B: reposo y ayuda
    "01_sientas": svg(salon_noche(people=False) + SHADE(0.2) +
                      '<g transform="translate(540 1150) scale(0.95) translate(-540 -900)">' + tia(540, 900, 1.0, mood="worry", hold="pecho") + '</g>'
                      + '<g transform="translate(0 0)">' + '</g>'),
    "02_ramon_radio": svg(salon_noche(people=False) + SHADE(0.35) + BEAM_ON(540, 900) + don_ramon(540, 1000, 1.05, mood="serious", radio_hand=True)),
    "03_ambulancia": svg(night_street() + ambulance(520, 1640, 1.05, doors_open=True) + stretcher_tia(440, 1470, 0.6)),
    "04_abuela_baja": svg(night_street() + ambulance(620, 1640, 1.05, doors_open=True) + ABU(300, 1080, 0.95)),
    # hora 106
    "05_alta": svg(portal(lit=True, sitter=False) + SHADE(0.35) + ABU(540, 900, 1.35)),
    "06_bombona": svg(DARK("#0c0f1a") + BEAM_ON(540, 900) + oxygen_bottle(430, 620, 1.05, hand=True, open_=True)),
    "07_mano": svg(DARK("#0d0b12") + BEAM_ON(540, 900) +
                   '<g transform="translate(540 1050) scale(-1 1) translate(-540 -1050)">' + grab_hand(540, 1050, 1.0) + '</g>'),
    "08_abuela_cerca": svg(salon_noche(people=False) + SHADE(0.4) + BEAM_ON(540, 900) + ABU(540, 1000, 1.6)),
    "09_hombre_hospital": svg(hospital_bed() + '<g opacity="0.97"><circle cx="760" cy="700" r="70" fill="#05070d"/>'
                              '<path d="M 650 1450 L 660 820 C 670 790, 850 790, 860 820 L 870 1450 Z" fill="#05070d"/></g>'
                              + clipboard(660, 1000, 0.6, highlight=False) + RED(0.08)),
    "10_tio_blanco": svg(salon_noche(people=False) + SHADE(0.3) + tio(540, 1050, 1.1, mood="whisper", point=False, wounded=True)
                         + '<rect width="1080" height="1920" fill="#dfe6ff" opacity="0.12"/>'),
    # Hugo
    "11_hugo_fiebre": svg(salon_noche(people=False) + SHADE(0.25) + ABU(300, 1050, 0.8) + hugo(700, 1050, 0.85, mood="sick") + fever(700, 700, 0.9)),
    "12_rigido": svg(DARK("#0e0a12") + BEAM_ON(540, 800) + '<rect y="1200" width="1080" height="720" fill="#1a1512"/>' + hugo_lying(260, 1050, 0.9, mood="sick") + RED(0.1)),
    "13_sacudidas": svg(DARK("#0e0a12") + BEAM_ON(540, 800) + '<rect y="1200" width="1080" height="720" fill="#1a1512"/>' + hugo_lying(260, 1050, 0.9, mood="sick", shake=True) + RED(0.12)),
    "14_ojos": svg(DARK("#0a0a10") + BEAM_ON(540, 900) + hugo(540, 1150, 1.7, mood="sick") + white_eyes(540, 1150, 1.7) + RED(0.1)),
    "15_cuchara": svg(salon_noche(people=False) + SHADE(0.2) + cunado(500, 1000, 1.05, mood="serious") + spoon(860, 1000, 1.0, rot=25)),
    # decisión
    "16_decision": svg(decision_split()),
    "16b_opcion_b": svg(DARK("#0d1610") + BEAM_ON(540, 800) + '<rect y="1200" width="1080" height="720" fill="#1a1512"/>'
                        + cushion(260, 1080, 1.0) + hugo_lying(300, 1050, 0.9, mood="sick") + stopwatch(820, 600, 1.1)),
    # suspenso
    "17_faros": svg(headlights_window()),
    "18_final": svg(headlights_window() + SHADE(0.45) + RED(0.1)),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, s in scenes.items():
        print(render(s, OUT / f"{name}.png"))
