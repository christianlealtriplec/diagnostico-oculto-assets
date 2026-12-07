"""Escenas de la Parte 18 · La escalera (rama B ganadora en la 17: 0 votos, <10 → la correcta).
Punto sanitario: cura, tétanos y tratamiento propio; el tío habla con la Guardia Civil; Don Ramón hace de cebo;
el cuñado tapa la ventana desde una escalera de mano y cae sobre el brazo; suspenso: llaman al cuarto."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from draw import *
from draw2 import wallpaper, floor_tiles, hallway_door
from draw3 import wall_clock
from draw4 import cunado, candle
from t1_p9 import BEAM_ON
from t1_p12 import poli_facade
from t1_p14 import climb
from t1_p15 import night_street, RED, DARK, SHADE
from t1_p16 import van, man_silhouette
from t1_p17 import pill_box

OUT = pathlib.Path(__file__).resolve().parent.parent / "t1" / "p18"
ORANGE = "#c4621f"


def punto_interior():
    """Interior del polideportivo convertido en punto sanitario: camilla, biombo blanco, cruz roja."""
    return ('<rect width="1080" height="1920" fill="#1b2230"/>'
            '<rect x="0" y="1500" width="1080" height="420" fill="#3a4a5e"/>'
            + "".join(f'<rect x="{x}" y="1500" width="6" height="420" fill="#2c3a4c"/>' for x in range(0, 1080, 140)) +
            '<rect x="60" y="260" width="300" height="1240" fill="#e9ecef" opacity="0.85"/>'
            '<rect x="370" y="260" width="300" height="1240" fill="#dfe3e7" opacity="0.85"/>'
            '<g transform="translate(860 420)"><circle r="110" fill="#fff"/><path d="M 0 -70 L 0 70 M -70 0 L 70 0" stroke="#e10600" stroke-width="44"/></g>'
            '<rect x="200" y="1380" width="700" height="60" rx="12" fill="#cfd6df"/>'
            '<rect x="230" y="1440" width="20" height="200" fill="#8a919b"/><rect x="850" y="1440" width="20" height="200" fill="#8a919b"/>'
            '<polygon points="540,0 760,0 1080,1920 0,1920" fill="#fff6d8" opacity="0.07"/>')


def gauze_hands(x=540, y=1000, s=1.0):
    """Primer plano: unas manos con guantes azules limpian la herida del antebrazo con una gasa."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<path d="M -560 200 C -200 120, 200 40, 560 -60" stroke="#e7c09c" stroke-width="260" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="0" cy="70" rx="200" ry="80" fill="#e10600" opacity="0.18" transform="rotate(-12)"/>'
            '<path d="M -130 100 C -50 75, 50 50, 130 25" stroke="#7a1a12" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '<g transform="translate(60 -90) rotate(-12)"><rect x="-110" y="-60" width="220" height="120" rx="14" fill="#f8f8f8" stroke="#d0d4da" stroke-width="5"/>'
            '<path d="M -90 -30 L 90 -30 M -90 0 L 90 0 M -90 30 L 90 30" stroke="#e1e4e8" stroke-width="4"/></g>'
            '<path d="M 400 -560 C 300 -400, 200 -260, 110 -150" stroke="#2a4a8a" stroke-width="130" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="110" cy="-140" rx="95" ry="70" fill="#5aa0e6"/>'
            '<path d="M -480 -560 C -380 -420, -300 -330, -200 -250" stroke="#2a4a8a" stroke-width="120" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="-190" cy="-230" rx="85" ry="64" fill="#5aa0e6"/>'
            '<g transform="translate(-60 260) rotate(-8)"><rect x="-140" y="-40" width="280" height="80" rx="14" fill="#f8f8f8" stroke="#d0d4da" stroke-width="4"/>'
            '<rect x="-40" y="-40" width="80" height="80" fill="#efe6d6"/></g></g>')


def tetanus(x=540, y=950, s=1.0):
    """Jeringa y vial de vacuna junto al hombro con una tirita; caja de tratamiento con el nombre del tío."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<g transform="rotate(-35)"><rect x="-60" y="-320" width="120" height="420" rx="16" fill="#eef3f8" stroke="#9aa3ad" stroke-width="8"/>'
            '<rect x="-60" y="-120" width="120" height="220" rx="10" fill="#bfe6ff" opacity="0.8"/>'
            + "".join(f'<path d="M -60 {-280 + k*50} L -20 {-280 + k*50}" stroke="#6b7480" stroke-width="6"/>' for k in range(8)) +
            '<rect x="-14" y="100" width="28" height="70" fill="#9aa3ad"/><path d="M 0 170 L 0 330" stroke="#c7ccd3" stroke-width="8"/>'
            '<rect x="-30" y="-420" width="60" height="110" fill="#6b7480"/><rect x="-90" y="-440" width="180" height="30" rx="8" fill="#6b7480"/></g>'
            '<g transform="translate(260 260)"><rect x="-70" y="-60" width="140" height="190" rx="14" fill="#eef3f8" stroke="#9aa3ad" stroke-width="6"/>'
            '<rect x="-50" y="-100" width="100" height="50" rx="8" fill="#e10600"/><rect x="-50" y="10" width="100" height="40" fill="#bfe6ff"/></g></g>')


def own_box(x=540, y=1000, s=1.0):
    """Caja de tratamiento con una etiqueta de farmacia a nombre de «TU TÍO»."""
    return (pill_box(x, y, s)
            + f'<g transform="translate({x} {y}) scale({s}) rotate(-8)"><rect x="-240" y="-150" width="330" height="110" fill="#fffbe6" stroke="#222" stroke-width="5"/>'
            '<text x="-75" y="-82" font-family="DejaVu Sans" font-weight="bold" font-size="54" fill="#111" text-anchor="middle">TU TÍO</text></g>')


def three_icons():
    """Furgoneta, lista y residencia: lo que el tío le cuenta al guardia."""
    lst = ('<g transform="translate(540 1050)"><rect x="-120" y="-160" width="240" height="320" rx="12" fill="#e8e2d0"/>'
           + "".join(f'<path d="M -80 {-110 + k*55} L 80 {-110 + k*55}" stroke="#6b6f78" stroke-width="10"/>' for k in range(5)) +
           '<path d="M -90 -25 L 90 -25" stroke="#e10600" stroke-width="12"/></g>')
    res = ('<g transform="translate(830 1550)"><rect x="-150" y="-180" width="300" height="200" fill="#5a4a3a"/>'
           '<polygon points="-180,-180 0,-300 180,-180" fill="#7a3a2a"/>'
           + "".join(f'<rect x="{-120 + k*90}" y="-140" width="60" height="60" fill="#14161d"/>' for k in range(3)) +
           '<rect x="-30" y="-60" width="60" height="80" fill="#14161d"/>'
           '<text x="0" y="90" font-family="DejaVu Sans" font-weight="bold" font-size="54" fill="#e10600" text-anchor="middle">?</text></g>')
    return ('<rect width="1080" height="1920" fill="#0b0e18"/>' + van(300, 760, 0.55, lights=False) + lst + res
            + '<path d="M 400 700 C 470 800, 480 860, 470 900 M 660 1200 C 720 1290, 750 1330, 760 1360" stroke="#e10600" stroke-width="12" fill="none" stroke-dasharray="20 14"/>')


def dusk_window():
    """Ventana del salón al atardecer: el cielo se apaga; el reloj marca la hora."""
    return (wallpaper() + floor_tiles(1500)
            + '<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2a5a"/><stop offset="1" stop-color="#c66a4a"/></linearGradient></defs>'
            + '<rect x="560" y="300" width="440" height="640" fill="url(#dusk)"/>'
            + '<rect x="560" y="780" width="440" height="160" fill="#14161f"/>'
            + '<rect x="560" y="300" width="440" height="640" fill="none" stroke="#05070d" stroke-width="18"/>'
            + '<line x1="780" y1="300" x2="780" y2="940" stroke="#05070d" stroke-width="12"/>'
            + wall_clock(h=6, m=10, x=300, y=640, r=190) + candle(300, 1320, 0.9))


def facade_4a(lit=True, card=0.0):
    """Fachada del bloque desde la calle de noche; la ventana del 4.º A con luz de vela y, si card, tapada a medias."""
    wins = "".join(f'<rect x="{x}" y="{y}" width="130" height="170" fill="#141a2b" stroke="#0a0d16" stroke-width="6"/>'
                   for y in (360, 620, 880, 1140) for x in (110, 475, 840))
    lit_ = '<rect x="475" y="360" width="130" height="170" fill="#ffb84d" opacity="0.85"/><circle cx="540" cy="445" r="190" fill="#ffb84d" opacity="0.12"/>' if lit else ""
    c = f'<rect x="475" y="360" width="{130*card:.0f}" height="170" fill="#8a6a44"/>' if card else ""
    return ('<rect width="1080" height="1920" fill="#070b17"/><rect x="40" y="260" width="1000" height="1380" fill="#1a1f30"/>'
            + wins + lit_ + c
            + '<text x="540" y="320" font-family="DejaVu Sans" font-weight="bold" font-size="44" fill="#c9a24a" text-anchor="middle">4.º A</text>'
            + '<path d="M 540 330 L 540 355" stroke="#c9a24a" stroke-width="6"/>'
            + '<rect y="1640" width="1080" height="280" fill="#15151c"/>'
            + man_silhouette(880, 1820, 0.5) + '<circle cx="880" cy="1470" r="160" fill="#000" opacity="0.0"/>')


def ladder(x=560, top=1180, bottom=1850, crack=False):
    """Escalera de mano de aluminio, de tijera; con crack: un peldaño partido."""
    out = (f'<path d="M {x-150} {bottom} L {x-40} {top}" stroke="#b9bfc7" stroke-width="26"/>'
           f'<path d="M {x+150} {bottom} L {x+40} {top}" stroke="#9aa1aa" stroke-width="26"/>')
    n = 5
    for k in range(1, n + 1):
        yy = top + (bottom - top) * k / (n + 1)
        w = 40 + 110 * k / (n + 1)
        if crack and k == 2:
            out += (f'<path d="M {x-w} {yy} L {x-10} {yy+6} L {x+5} {yy+30} M {x+15} {yy-20} L {x+25} {yy} L {x+w} {yy+14}" '
                    'stroke="#b9bfc7" stroke-width="18" fill="none" stroke-linejoin="round"/>')
        else:
            out += f'<path d="M {x-w} {yy} L {x+w} {yy}" stroke="#d6dbe1" stroke-width="18"/>'
    return out


def ramon_room():
    """Piso de Don Ramón (4.º A) de noche: ventana grande, cortina, vela."""
    return ('<rect width="1080" height="1920" fill="#10131f"/>' + floor_tiles(1600, "#1d1712", "#18130f")
            + '<rect x="200" y="220" width="680" height="720" fill="#1b2a4a"/>'
            + '<rect x="200" y="220" width="680" height="720" fill="none" stroke="#05070d" stroke-width="22"/>'
            + '<line x1="540" y1="220" x2="540" y2="940" stroke="#05070d" stroke-width="14"/>'
            + '<path d="M 120 200 C 160 500, 120 800, 170 1000 L 210 1000 L 210 200 Z" fill="#5a2e2e"/>'
            + candle(120, 1560, 0.9))


def cunado_on_ladder(stage="tapa"):
    """El cuñado en la escalera de mano sujetando un cartón contra la ventana."""
    legs = ('<path d="M 500 1240 L 500 1420 M 620 1240 L 630 1420" stroke="#1d2433" stroke-width="58" stroke-linecap="round"/>'
            '<ellipse cx="495" cy="1430" rx="44" ry="20" fill="#0b0b0b"/><ellipse cx="635" cy="1430" rx="44" ry="20" fill="#0b0b0b"/>')
    board = ('<g transform="rotate(-4 540 520)"><rect x="250" y="330" width="560" height="440" fill="#a07a4c" stroke="#6b4f2e" stroke-width="10"/>'
             '<path d="M 250 550 L 810 550" stroke="#8a6640" stroke-width="6"/></g>')
    arms = ('<path d="M 470 900 C 400 800, 360 700, 330 620" stroke="' + ORANGE + '" stroke-width="66" fill="none" stroke-linecap="round"/>'
            '<path d="M 650 900 C 720 800, 760 700, 780 620" stroke="' + ORANGE + '" stroke-width="66" fill="none" stroke-linecap="round"/>'
            '<circle cx="330" cy="610" r="36" fill="url(#skin)"/><circle cx="780" cy="610" r="36" fill="url(#skin)"/>')
    return (ramon_room() + ladder(560, 1420, 1880) + legs + board
            + cunado(560, 830, 0.62, mood="serious") + arms + BEAM_ON(540, 900))


def falling():
    """Cae de lado: cuñado inclinado en el aire, escalera volcando, cartón suelto."""
    return (ramon_room() + SHADE(0.2)
            + '<g transform="rotate(28 560 1650)">' + ladder(560, 1260, 1880, crack=True) + '</g>'
            + '<g transform="rotate(-62 540 1150)">' + cunado(540, 1100, 0.7, mood="serious")
            + '</g>'
            + '<g transform="rotate(25 820 560)"><rect x="660" y="420" width="320" height="250" fill="#a07a4c" stroke="#6b4f2e" stroke-width="8"/></g>'
            + '<path d="M 210 1500 L 120 1560 M 230 1580 L 110 1640 M 260 1440 L 190 1470" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity="0.7"/>')


def curved_arm(x=540, y=1000, s=1.0, splint=False):
    """Primer plano del antebrazo del cuñado con una curva antinatural y un hematoma.
    splint: apoyado tal como está sobre un cartón doblado, con un pañuelo al cuello."""
    arm = ('<path d="M -560 -60 C -300 -60, -150 -40, -40 20 C 40 70, 120 170, 300 200 L 560 220" stroke="#e7c09c" stroke-width="190" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
           '<ellipse cx="-20" cy="40" rx="120" ry="80" fill="#6a3a7a" opacity="0.45"/>'
           '<path d="M -560 -60 L -340 -60" stroke="' + ORANGE + '" stroke-width="230" stroke-linecap="butt"/>'
           '<ellipse cx="610" cy="225" rx="110" ry="95" fill="url(#skin)"/>')
    if not splint:
        return (f'<g transform="translate({x} {y}) scale({s})">{arm}'
                '<path d="M -40 -120 C -10 -180, 30 -180, 60 -120" stroke="#e10600" stroke-width="12" fill="none" stroke-dasharray="16 12"/>'
                '<path d="M -90 -230 L -60 -150 M 0 -260 L 0 -170 M 90 -230 L 60 -150" stroke="#e10600" stroke-width="14" stroke-linecap="round"/></g>')
    board = ('<path d="M -600 40 C -300 40, -150 60, -40 120 C 40 170, 120 270, 300 300 L 620 320 L 620 380 L 300 360 C 100 330, 20 230, -60 180 C -160 120, -300 110, -600 110 Z" fill="#a07a4c" stroke="#6b4f2e" stroke-width="8"/>')
    scarf = ('<path d="M -260 -120 L -200 120 M 120 30 L 200 260" stroke="#e10600" stroke-width="60" stroke-linecap="round" opacity="0.9"/>'
             '<path d="M -230 -110 C -100 -600, 200 -600, 160 40" stroke="#e10600" stroke-width="60" fill="none" opacity="0.9"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{board}{arm}{scarf}</g>'


def pull_arms(x=540, y=1000, s=1.0):
    """Unas manos agarran la muñeca y tiran (opción A)."""
    return (curved_arm(x, y, s)
            + f'<g transform="translate({x} {y}) scale({s})">'
            '<ellipse cx="600" cy="220" rx="120" ry="80" fill="#c99a76"/>'
            '<path d="M 700 220 L 980 220" stroke="#fff" stroke-width="22" stroke-linecap="round"/>'
            '<polygon points="980,180 1060,220 980,260" fill="#fff"/></g>')


def tia_grita():
    return (ramon_room() + SHADE(0.15) + BEAM_ON(540, 900) + tia(540, 1000, 1.05, mood="shout"))


def peephole():
    """Vista por la mirilla: dos hombres en el rellano, uno con la lista; ojo de pez."""
    inner = (DARK("#121521") + '<rect x="0" y="1300" width="1080" height="620" fill="#1d2030"/>'
             + man_silhouette(380, 1700, 0.95) + man_silhouette(720, 1720, 0.95, list_=True))
    return ('<defs><clipPath id="ph"><circle cx="540" cy="960" r="430"/></clipPath></defs>'
            '<rect width="1080" height="1920" fill="#000"/>'
            f'<g clip-path="url(#ph)">{inner}<circle cx="540" cy="960" r="430" fill="#3a4a7a" opacity="0.15"/></g>'
            '<circle cx="540" cy="960" r="430" fill="none" stroke="#2a2a2a" stroke-width="40"/>' + RED(0.12))


scenes = {
    # apertura B: el punto sanitario
    "01_cura": svg(punto_interior() + voluntario(330, 1000, 0.85, mood="serious")
                   + tio(760, 1060, 0.8, mood="whisper", point=False, wounded=True)),
    "02_gasa": svg(DARK("#0f1420") + '<rect width="1080" height="1920" fill="#dfe6ee" opacity="0.06"/>' + gauze_hands(540, 1000, 1.05)),
    "03_tetanos": svg(DARK("#101826") + BEAM_ON(540, 900) + tetanus(500, 900, 1.2)),
    "04_receta": svg(DARK("#0c111c") + BEAM_ON(540, 900) + own_box(540, 900, 1.25)),
    # la Guardia Civil
    "05_guardia": svg(poli_facade(sign=True, door_lit=True) + SHADE(0.3)
                      + tio(300, 1180, 0.7, mood="whisper", point=False) + guardia_civil(780, 1150, 0.78, mood="serious")),
    "06_iconos": svg(three_icons()),
    "07_apunta": svg(poli_facade(sign=True, door_lit=True) + SHADE(0.45) + guardia_civil(540, 1000, 1.05, mood="talk", notebook=True)),
    # hora 124: el plan
    "08_hora": svg(dusk_window()),
    "09_ramon": svg(ramon_room() + BEAM_ON(540, 900) + don_ramon(540, 1050, 1.0, mood="serious", radio_hand=True)),
    "10_fachada": svg(facade_4a(lit=True)),
    "11_escalera": svg(cunado_on_ladder()),
    "12_cruje": svg(DARK("#0d1018") + BEAM_ON(540, 900) + '<g transform="translate(-560 -1000) scale(2)">' + ladder(560, 1000, 1900, crack=True) + '</g>' + RED(0.06)),
    "13_cae": svg(falling() + RED(0.1)),
    "14_curva": svg(DARK("#140c0c") + curved_arm(500, 980, 1.0) + RED(0.06)),
    "15_tia": svg(tia_grita()),
    # decisión
    "16_decision": svg('<rect width="1080" height="1920" fill="#1a1012"/>' + pull_arms(420, 900, 0.75)
                       + '<text x="540" y="400" font-family="DejaVu Sans" font-weight="bold" font-size="170" fill="#e10600" text-anchor="middle">A</text>'),
    "17_ferula": svg('<rect width="1080" height="1920" fill="#101a14"/>' + BEAM_ON(540, 900) + curved_arm(500, 1000, 0.8, splint=True)
                     + '<text x="540" y="400" font-family="DejaVu Sans" font-weight="bold" font-size="170" fill="#3fd27a" text-anchor="middle">B</text>'),
    # suspenso
    "18_motor": svg(night_street(1640) + SHADE(0.2) + van(560, 1720, 0.9, lights=True)),
    "19_pasos": svg(climb() + RED(0.05)),
    "20_llaman": svg(hallway_door(label="4.º A", knock=True) + RED(0.1)),
    "21_final": svg(peephole()),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, s in scenes.items():
        print(render(s, OUT / f"{name}.png"))
