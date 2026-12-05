"""Escenas de la Parte 17 · La farmacia (rama B ganadora en la 16: 0 votos, <10 → la correcta).
Hora apuntada y ambulancia para Carmen; huye la furgoneta; amanece; brazo infectado del tío;
farmacia cerrada; la vecina del bajo ofrece sus antibióticos; suspenso: «A por el del cuarto»."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from draw import *
from draw4 import cunado, candle
from t1_p9 import BEAM_ON
from t1_p13 import portal
from t1_p12 import poli_facade
from t1_p14 import salon_noche
from t1_p15 import night_street, ambulance, ABU, RED, DARK, SHADE
from t1_p16 import van, man_silhouette, note_time

OUT = pathlib.Path(__file__).resolve().parent.parent / "t1" / "p17"

BLUE = lambda op: f'<rect width="1080" height="1920" fill="#2a6bff" opacity="{op}"/>'


def pencil_hand(x, y, s=1.0):
    """Mano que escribe: el lápiz apunta arriba a la izquierda; la manga entra desde abajo a la derecha."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<path d="M 40 40 C 140 160, 220 260, 340 420" stroke="#2c3550" stroke-width="120" fill="none" stroke-linecap="round"/>'
            '<g transform="rotate(-40)"><rect x="-14" y="-230" width="28" height="200" fill="#e1b000"/>'
            '<polygon points="-14,-230 14,-230 0,-275" fill="#e7c09c"/><polygon points="-5,-262 5,-262 0,-275" fill="#222"/></g>'
            '<ellipse cx="0" cy="0" rx="72" ry="58" fill="url(#skin)"/></g>')


def clock_cross(x, y, s=1.0):
    """Reloj con una cruz sanitaria: «la hora ayuda al hospital»."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<circle r="220" fill="#f3ecd6" stroke="#1a1a1a" stroke-width="18"/>'
            + "".join(f'<rect x="-6" y="-200" width="12" height="34" fill="#1a1a1a" transform="rotate({k*30})"/>' for k in range(12)) +
            '<path d="M 0 0 L 0 -150" stroke="#1a1a1a" stroke-width="16" stroke-linecap="round" transform="rotate(330)"/>'
            '<path d="M 0 0 L 0 -110" stroke="#1a1a1a" stroke-width="20" stroke-linecap="round" transform="rotate(-25)"/>'
            '<circle r="16" fill="#e10600"/>'
            '<g transform="translate(190 190)"><circle r="95" fill="#e10600"/>'
            '<path d="M 0 -55 L 0 55 M -55 0 L 55 0" stroke="#fff" stroke-width="34"/></g></g>')


def dawn_street(ground=1640):
    """La misma calle al amanecer: cielo naranja-rosado, ventanas aún apagadas."""
    b = "".join(f'<rect x="{x}" y="{y}" width="110" height="80" fill="#2a2b3e" stroke="#1a1b2a" stroke-width="4"/>'
                for y in range(520, 1300, 130) for x in range(30, 1080, 140))
    return ('<defs><linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3a6a"/>'
            '<stop offset="0.55" stop-color="#d9826a"/><stop offset="1" stop-color="#f3c07a"/></linearGradient></defs>'
            '<rect width="1080" height="1920" fill="url(#dawn)"/>'
            '<circle cx="760" cy="520" r="120" fill="#ffe2a8" opacity="0.9"/><circle cx="760" cy="520" r="260" fill="url(#glow)" opacity="0.35"/>'
            '<rect x="0" y="460" width="1080" height="1200" fill="#1d1f30"/>' + b +
            f'<rect y="{ground}" width="1080" height="{1920-ground}" fill="#24222a"/>'
            f'<rect y="{ground-20}" width="1080" height="20" fill="#3a3640"/>')


def infected_arm(x=540, y=1000, s=1.0):
    """Antebrazo del tío: herida con puntos de sutura caseros, roja, hinchada, con halo de calor."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<path d="M -560 260 C -200 140, 200 40, 560 -80" stroke="#e7c09c" stroke-width="300" fill="none" stroke-linecap="round"/>'
            '<path d="M -560 330 C -200 210, 200 110, 560 -10" stroke="#b98a66" stroke-width="80" fill="none" opacity="0.5"/>'
            '<ellipse cx="0" cy="80" rx="280" ry="140" fill="#e10600" opacity="0.35" transform="rotate(-14)"/>'
            '<ellipse cx="0" cy="80" rx="190" ry="90" fill="#c22a20" opacity="0.55" transform="rotate(-14)"/>'
            '<path d="M -150 120 C -60 90, 60 60, 150 30" stroke="#5a0f0a" stroke-width="16" fill="none" stroke-linecap="round"/>'
            + "".join(f'<path d="M {px} {py-30} L {px+10} {py+30}" stroke="#222" stroke-width="7"/>' for px, py in ((-110, 108), (-40, 88), (30, 68), (100, 46))) +
            '<path d="M -260 -130 q 20 -40 0 -80 q -20 -40 0 -80 M 0 -160 q 20 -40 0 -80 q -20 -40 0 -80 M 240 -230 q 20 -40 0 -80 q -20 -40 0 -80" '
            'stroke="#ff7a3a" stroke-width="12" fill="none" opacity="0.8" stroke-linecap="round"/></g>')


def pharmacy(closed=True):
    """Farmacia del barrio por la mañana: cruz verde apagada, persiana metálica bajada y cartel CERRADO."""
    slats = "".join(f'<rect x="150" y="{y}" width="780" height="10" fill="#6b707a"/>' for y in range(860, 1560, 34))
    return (dawn_street(1640) + SHADE(0.25)
            + '<rect x="100" y="560" width="880" height="1080" fill="#2a2d38" stroke="#15161d" stroke-width="12"/>'
            + '<rect x="180" y="640" width="720" height="140" fill="#14161d"/>'
            + '<text x="540" y="740" font-family="DejaVu Sans" font-weight="bold" font-size="90" fill="#5d7a66" text-anchor="middle">FARMACIA</text>'
            + '<g transform="translate(960 460)"><rect x="-40" y="-120" width="80" height="240" fill="#2b4a36"/><rect x="-120" y="-40" width="240" height="80" fill="#2b4a36"/></g>'
            + '<rect x="150" y="830" width="780" height="740" fill="#8a8f99"/>' + slats
            + ('<g transform="rotate(-6 540 1150)"><rect x="330" y="1060" width="420" height="160" fill="#f3ecd6" stroke="#222" stroke-width="6"/>'
               '<text x="540" y="1170" font-family="DejaVu Sans" font-weight="bold" font-size="86" fill="#e10600" text-anchor="middle">CERRADO</text></g>' if closed else ""))


def pill_box(x, y, s=1.0, cross=False):
    """Caja de antibióticos a medio usar, con un blíster fuera."""
    x_ = ('<path d="M -330 -250 L 330 250 M 330 -250 L -330 250" stroke="#e10600" stroke-width="40" stroke-linecap="round"/>' if cross else "")
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<g transform="rotate(-8)"><rect x="-260" y="-160" width="520" height="320" rx="10" fill="#f4f6f8" stroke="#c7ccd3" stroke-width="8"/>'
            '<rect x="-260" y="-160" width="520" height="80" fill="#2f8f5b"/>'
            '<rect x="-220" y="-40" width="300" height="34" fill="#9aa3ad"/><rect x="-220" y="20" width="200" height="26" fill="#c7ccd3"/>'
            '<rect x="-220" y="70" width="260" height="22" fill="#c7ccd3"/>'
            '<rect x="120" y="-50" width="100" height="140" rx="8" fill="#e10600" opacity="0.85"/>'
            '<text x="170" y="40" font-family="DejaVu Sans" font-weight="bold" font-size="60" fill="#fff" text-anchor="middle">℞</text></g>'
            '<g transform="translate(120 260) rotate(12)"><rect x="-200" y="-70" width="400" height="140" rx="16" fill="#cfd6df" stroke="#9aa3ad" stroke-width="5"/>'
            + "".join(f'<ellipse cx="{-150+k*75}" cy="{-25 + r*50}" rx="26" ry="16" fill="{"#f4f4f6" if (k+r)%3 else "#8a8f99"}"/>' for k in range(5) for r in range(2)) +
            '</g>' + x_ + '</g>')


def punto_sanitario():
    """El polideportivo de día con el cartel provisional de PUNTO SANITARIO y una cruz roja."""
    return (poli_facade(sign=True, door_lit=True)
            + '<rect x="250" y="830" width="580" height="120" fill="#f3ecd6" stroke="#e10600" stroke-width="10"/>'
            + '<text x="540" y="910" font-family="DejaVu Sans" font-weight="bold" font-size="46" fill="#e10600" text-anchor="middle">PUNTO SANITARIO</text>'
            + '<g transform="translate(860 1080)"><circle r="80" fill="#fff"/><path d="M 0 -50 L 0 50 M -50 0 L 50 0" stroke="#e10600" stroke-width="32"/></g>')


def bajo_door(open_=0.45):
    """Puerta del bajo, entreabierta, con la luz del día entrando por el portal."""
    return ('<rect width="1080" height="1920" fill="#1d1a20"/>'
            '<rect x="0" y="1560" width="1080" height="360" fill="#2a2420"/>'
            + "".join(f'<rect x="{x}" y="1560" width="6" height="360" fill="#1d1916"/>' for x in range(0, 1080, 120)) +
            '<rect x="230" y="300" width="620" height="1260" fill="#3a2a1d" stroke="#1b1612" stroke-width="20"/>'
            f'<rect x="250" y="320" width="{580*open_:.0f}" height="1220" fill="#0b0b10"/>'
            '<rect x="460" y="230" width="160" height="60" rx="6" fill="#c9a24a"/>'
            '<text x="540" y="276" font-family="DejaVu Serif" font-weight="bold" font-size="40" fill="#2a1f16" text-anchor="middle">BAJO</text>'
            '<polygon points="1080,0 1080,1920 760,1920 900,0" fill="#ffe2a8" opacity="0.08"/>')


def door_4a():
    """Rellano del 4.º A de noche: puerta de Don Ramón, con la mirilla."""
    return ('<rect width="1080" height="1920" fill="#0c0f18"/>' + door(260, 380, 560, 1220)
            + '<rect x="460" y="300" width="160" height="60" rx="6" fill="#c9a24a"/>'
            + '<text x="540" y="346" font-family="DejaVu Serif" font-weight="bold" font-size="40" fill="#2a1f16" text-anchor="middle">4.º A</text>'
            + '<circle cx="540" cy="720" r="18" fill="#c9a24a"/><circle cx="740" cy="1030" r="20" fill="#c9a24a"/>'
            + '<rect x="0" y="1600" width="1080" height="320" fill="#151821"/>')


def decision_split():
    left = (pill_box(270, 900, 0.75)
            + '<text x="270" y="300" font-family="DejaVu Sans" font-weight="bold" font-size="150" fill="#e10600" text-anchor="middle">A</text>')
    right = ('<g transform="translate(810 900) scale(1.2)"><circle r="150" fill="#fff"/><path d="M 0 -95 L 0 95 M -95 0 L 95 0" stroke="#e10600" stroke-width="60"/></g>'
             + '<text x="810" y="1260" font-family="DejaVu Sans" font-weight="bold" font-size="54" fill="#f3ecd6" text-anchor="middle">PUNTO</text>'
             + '<text x="810" y="1330" font-family="DejaVu Sans" font-weight="bold" font-size="54" fill="#f3ecd6" text-anchor="middle">SANITARIO</text>'
             + '<text x="810" y="300" font-family="DejaVu Sans" font-weight="bold" font-size="150" fill="#3fd27a" text-anchor="middle">B</text>')
    return ('<rect width="540" height="1920" fill="#1a1012"/><rect x="540" width="540" height="1920" fill="#101a14"/>'
            + left + right + '<rect x="532" y="0" width="16" height="1600" fill="#e10600"/>')


scenes = {
    # apertura B: la hora apuntada
    "01_hora": svg(salon_noche(people=False) + SHADE(0.35) + BEAM_ON(540, 900) + note_time(500, 860, 1.6)
                   + pencil_hand(760, 1180, 1.0) + candle(200, 1500, 0.9)),
    "02_ramon": svg(DARK("#0a0d16") + BEAM_ON(540, 900) + don_ramon(540, 1000, 1.05, mood="shout", radio_hand=True)),
    "03_reloj_hospital": svg(DARK("#0c0f1a") + BEAM_ON(540, 900) + clock_cross(520, 880, 1.5)),
    # llega la ambulancia; huye la furgoneta
    "04_luces_azules": svg(night_street(1640) + BLUE(0.18) + van(540, 1700, 0.9, lights=False, doors_open=True)
                           + man_silhouette(330, 1720, 0.8) + man_silhouette(820, 1720, 0.8, list_=True)
                           + '<circle cx="1080" cy="900" r="420" fill="#3a7bff" opacity="0.35"/>'),
    "05_arrancan": svg(night_street(1640) + BLUE(0.25) + van(380, 1700, 0.9, lights=True)
                       + '<path d="M -40 1560 L 120 1560 M -60 1610 L 90 1610 M -40 1660 L 110 1660" stroke="#9aa3b8" stroke-width="10" stroke-linecap="round" opacity="0.6"/>'),
    "06_ambulancia": svg(night_street(1640) + BLUE(0.12) + ambulance(620, 1640, 1.0, doors_open=True)
                         + ABU(300, 1150, 0.8) + voluntario(110, 1300, 0.6, mood="serious")),
    # amanece
    "07_amanecer": svg(dawn_street(1640)),
    "08_tio_brazo": svg(salon_noche(people=False) + '<rect width="1080" height="1920" fill="#f3c07a" opacity="0.12"/>'
                        + tio(540, 1000, 1.05, mood="pain", point=False, wounded=True)),
    "09_herida": svg(DARK("#140c0c") + infected_arm(540, 960, 1.1) + RED(0.08)),
    "10_farmacia": svg(pharmacy(True)),
    # la vecina del bajo
    "11_vecina": svg(bajo_door(0.5) + vecina(560, 1000, 1.05, mood="worry", hold="dedo")),
    "12_vecina_sobre": svg(bajo_door(0.5) + SHADE(0.15) + vecina(560, 1000, 1.05, mood="worry", hold="sobre")),
    "13_caja": svg(bajo_door(0.5) + vecina(480, 1000, 1.05, mood="ok", hold="caja")),
    "14_cunado": svg(salon_noche(people=False) + '<rect width="1080" height="1920" fill="#f3c07a" opacity="0.1"/>'
                     + cunado(540, 1000, 1.05, mood="happy", thumb=True)),
    # decisión
    "15_decision": svg(decision_split()),
    "16_punto_sanitario": svg(punto_sanitario()),
    # suspenso
    "17_susurro": svg(bajo_door(0.25) + SHADE(0.35) + vecina(500, 1050, 1.1, mood="worry", hold="dedo")),
    "18_puerta_4a": svg(door_4a() + BEAM_ON(540, 900) + don_ramon(540, 1180, 0.85, mood="serious", radio_hand=False) + RED(0.12)),
    "19_final": svg(door_4a() + SHADE(0.4) + man_silhouette(260, 1700, 0.8) + man_silhouette(860, 1700, 0.8, list_=True) + RED(0.1)),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, s in scenes.items():
        print(render(s, OUT / f"{name}.png"))
