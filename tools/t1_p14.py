"""Escenas de la Parte 14 · La radio (rama B ganadora en la 13: presión directa; la radio avisa de las furgonetas; la tía, dolor en el pecho)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from draw import *
from draw2 import wallpaper, floor_tiles, living_room
from draw4 import hugo, cunado
from draw5 import radio
from draw7 import bedroom
from t1_p9 import BEAM_ON
from t1_p11 import vans_night
from t1_p13 import portal

OUT = pathlib.Path(__file__).resolve().parent.parent / "t1" / "p14"

RED = lambda op: f'<rect width="1080" height="1920" fill="#e10600" opacity="{op}"/>'
DARK = lambda c: f'<rect width="1080" height="1920" fill="{c}"/>'
SHADE = lambda op: f'<rect width="1080" height="1920" fill="#000" opacity="{op}"/>'


def press_wound(x=540, y=1000, s=1.0, blood=True):
    """Primer plano: dos manos aprietan una camiseta doblada contra el antebrazo del tío."""
    drops = ('<path d="M 0 120 C -5 170, 5 210, 0 250" stroke="#b30d0d" stroke-width="16" fill="none" stroke-linecap="round"/>'
             '<ellipse cx="0" cy="290" rx="14" ry="22" fill="#b30d0d"/>') if blood else ""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<path d="M -620 0 L 620 0" stroke="#2f4f86" stroke-width="230"/>'
            '<path d="M -200 -120 C -60 -150, 120 -150, 230 -120 L 230 110 C 120 140, -60 140, -200 110 Z" fill="#e9e4da"/>'
            + ('<ellipse cx="0" cy="0" rx="130" ry="70" fill="#b30d0d" opacity="0.75"/>' if blood else
               '<ellipse cx="0" cy="0" rx="110" ry="55" fill="#7a2a22" opacity="0.45"/>') +
            '<path d="M -420 -560 C -300 -420, -230 -280, -170 -180" stroke="#2c3550" stroke-width="120" fill="none" stroke-linecap="round"/>'
            '<path d="M 420 -560 C 300 -420, 230 -280, 170 -180" stroke="#2c3550" stroke-width="120" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="-70" cy="-90" rx="170" ry="105" fill="url(#skin)" stroke="#b98a66" stroke-width="6"/>'
            '<ellipse cx="80" cy="-130" rx="160" ry="95" fill="url(#skin)" stroke="#b98a66" stroke-width="6"/>'
            + "".join(f'<path d="M {fx} -200 C {fx+10} -140, {fx+10} -90, {fx} -40" stroke="#b98a66" stroke-width="7" fill="none"/>' for fx in (20, 75, 130))
            + '<path d="M -260 -420 L -200 -330 M 260 -420 L 200 -330" stroke="#ffd400" stroke-width="16" stroke-linecap="round"/>'
            '<path d="M 0 -470 L 0 -330 M -40 -370 L 0 -320 L 40 -370" stroke="#ffd400" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            + drops + '</g>')


def belt_floor(x=760, y=1650, s=1.0):
    """Cinturón tirado en el suelo."""
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-8)">'
            '<path d="M -260 0 C -150 60, -20 -40, 120 20 C 200 50, 240 10, 260 -20" stroke="#4a2a14" stroke-width="40" fill="none" stroke-linecap="round"/>'
            '<rect x="250" y="-60" width="70" height="80" rx="10" fill="none" stroke="#c9ccd2" stroke-width="12"/></g>')


def stopwatch(x=840, y=520, s=1.0):
    """Reloj de pulsera grande: 10 minutos."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<rect x="-60" y="-200" width="120" height="400" rx="20" fill="#2a2a30"/>'
            '<circle r="150" fill="#f4efe4" stroke="#1d1d20" stroke-width="16"/>'
            '<path d="M 0 0 L 0 -150 A 150 150 0 0 1 130 -75 Z" fill="#ffd400" opacity="0.6"/>'
            '<line x1="0" y1="0" x2="0" y2="-110" stroke="#111" stroke-width="10" stroke-linecap="round"/>'
            '<line x1="0" y1="0" x2="95" y2="-55" stroke="#e10600" stroke-width="8" stroke-linecap="round"/>'
            '<circle r="12" fill="#111"/>'
            '<text x="0" y="90" font-family="DejaVu Sans" font-weight="bold" font-size="46" fill="#111" text-anchor="middle">10 min</text></g>')


def climb():
    """Escalera a oscuras: tres siluetas suben; una sostiene a otra del brazo."""
    steps = "".join(f'<rect x="{-100 + i*130}" y="{1700 - i*110}" width="1300" height="40" fill="#151a28"/>' for i in range(10))
    figs = "".join(
        f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-230" r="34" fill="#05070d"/>'
        '<path d="M -50 0 L -45 -180 C -40 -200, 40 -200, 45 -180 L 50 0 Z" fill="#05070d"/>'
        '<path d="M -30 0 L -50 90 M 30 0 L 50 60" stroke="#05070d" stroke-width="30" stroke-linecap="round"/></g>'
        for x, y, s in ((330, 1430, 1.15), (470, 1330, 1.2), (640, 1190, 1.05)))
    return ('<rect width="1080" height="1920" fill="#080b14"/>' + steps +
            '<path d="M 0 1500 L 1080 400" stroke="#2a3048" stroke-width="18"/>' + figs +
            '<path d="M 400 1260 L 470 1230" stroke="#05070d" stroke-width="36" stroke-linecap="round"/>'
            '<rect x="780" y="200" width="160" height="300" fill="#121a30"/><rect x="790" y="210" width="140" height="280" fill="#1c2a4a" opacity="0.6"/>')


def salon_noche(people=True):
    """Salón a oscuras con una vela: tío en el sofá (brazo vendado) y la tía de pie."""
    base = (wallpaper() + floor_tiles(1400) +
            '<rect x="620" y="300" width="360" height="520" fill="#1d2f52" opacity="0.7"/>'
            '<rect x="620" y="300" width="360" height="520" fill="none" stroke="#05070d" stroke-width="16"/>'
            '<line x1="800" y1="300" x2="800" y2="820" stroke="#05070d" stroke-width="10"/>'
            '<path d="M 60 1760 C 60 1500, 140 1440, 300 1440 L 820 1440 C 960 1440, 1020 1500, 1020 1760 Z" fill="#4b2a2a"/>'
            '<rect x="60" y="1600" width="960" height="200" rx="30" fill="#5a3232"/>'
            '<g transform="translate(150 1360)"><rect x="-10" y="0" width="20" height="70" fill="#f1e6c8"/>'
            '<ellipse cx="0" cy="-12" rx="12" ry="22" fill="#ffb84d"/><circle cx="0" cy="-10" r="90" fill="#ffb84d" opacity="0.12"/></g>')
    return base + (tio(700, 1150, 0.72, mood="whisper", point=False, wounded=True) if people else "")


def heart_icon(x=540, y=900, s=1.0, op=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" opacity="{op}">'
            '<path d="M 0 120 C -260 -40, -180 -260, 0 -140 C 180 -260, 260 -40, 0 120 Z" fill="#e10600"/>'
            '<path d="M -320 -20 L -120 -20 L -70 -110 L -10 90 L 50 -60 L 90 -20 L 320 -20" stroke="#fff" stroke-width="16" fill="none" stroke-linejoin="round"/></g>')


def paper_bag(x=540, y=1100, s=1.0, rot=-6):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            '<path d="M -120 -200 L 120 -200 L 150 200 L -150 200 Z" fill="#b08a5a" stroke="#7a5a34" stroke-width="6"/>'
            '<path d="M -120 -200 L -100 -160 L -80 -200 L -60 -160 L -40 -200 L -20 -160 L 0 -200 L 20 -160 L 40 -200 L 60 -160 L 80 -200 L 100 -160 L 120 -200" fill="none" stroke="#7a5a34" stroke-width="5"/>'
            '<path d="M -60 -60 L -40 120 M 40 -40 L 70 140" stroke="#8e6a3e" stroke-width="5"/></g>')


def arm_pain(x=540, y=1000, s=1.0):
    """Brazo izquierdo de la tía con el dolor bajando desde el pecho (rayos rojos)."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<path d="M -420 -520 C -200 -380, -60 -120, 40 300 L 200 700" stroke="#5b2d7a" stroke-width="210" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="230" cy="800" rx="90" ry="110" fill="url(#skin)"/>'
            '<path d="M -380 -470 L -300 -380 L -360 -330 L -220 -220 L -280 -170 L -120 -40 L -170 20 L -20 160 L -60 220 L 80 380" stroke="#e10600" stroke-width="22" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
            '<circle cx="-400" cy="-500" r="110" fill="#e10600" opacity="0.35"/></g>')


def hospital_bed():
    """Pasillo de hospital con luz de emergencia: Carmen en una cama, con las gafas nasales."""
    return ('<rect width="1080" height="1920" fill="#0d1416"/>'
            '<rect x="0" y="0" width="1080" height="220" fill="#0a1012"/>'
            + "".join(f'<rect x="{x}" y="90" width="160" height="30" rx="10" fill="#7dffb0" opacity="0.35"/>' for x in (140, 460, 780)) +
            '<rect x="0" y="1450" width="1080" height="470" fill="#1a2224"/>'
            + "".join(f'<rect x="{x}" y="1450" width="6" height="470" fill="#121a1c"/>' for x in range(0, 1080, 180)) +
            '<rect x="80" y="1180" width="920" height="60" rx="10" fill="#c9ccd2"/>'
            '<rect x="100" y="1240" width="20" height="300" fill="#8a8f9c"/><rect x="960" y="1240" width="20" height="300" fill="#8a8f9c"/>'
            '<rect x="120" y="1040" width="860" height="160" rx="40" fill="#e9eef2"/>'
            '<g transform="translate(330 1000) scale(0.7) translate(-362 -850)">' + abuela(362, 850, 1.0, mood="ok", cannula=True, lips="#c98a88") + '</g>'
            '<rect x="380" y="1060" width="600" height="140" rx="30" fill="#9fb8c9"/>'
            '<path d="M 880 400 L 880 1040" stroke="#8a8f9c" stroke-width="10"/><rect x="840" y="400" width="80" height="120" rx="14" fill="#cfe9ff" opacity="0.7"/>'
            '<rect width="1080" height="1920" fill="#0f2a22" opacity="0.25"/>')


def decision_split():
    """A: la tía respira en una bolsa de papel · B: la tía sentada, en reposo, y alguien pide ayuda por la radio."""
    left = ('<g transform="translate(270 900) scale(0.55) translate(-540 -900)">' + tia(540, 900, 1.0, mood="worry") + '</g>'
            + paper_bag(270, 1010, 0.33, rot=0))
    right = ('<rect x="580" y="1000" width="460" height="300" rx="40" fill="#4b2a2a"/>'
             '<g transform="translate(810 960) scale(0.55) translate(-540 -900)">' + tia(540, 900, 1.0, mood="worry", hold="pecho") + '</g>'
             + radio(940, 600, 0.35) +
             '<text x="810" y="380" font-family="DejaVu Sans" font-weight="bold" font-size="64" fill="#ffd400" text-anchor="middle">AYUDA</text>')
    return ('<rect width="540" height="1920" fill="#0e1424"/><rect x="540" width="540" height="1920" fill="#14100c"/>'
            + left + right + '<rect x="532" y="0" width="16" height="1280" fill="#e10600"/>')


scenes = {
    # apertura B: presión directa
    "01_presion": svg(portal(lit=True, sitter=False, blood=True) + SHADE(0.55) + press_wound(540, 1050, 1.0) + belt_floor(780, 1700, 0.8)),
    "02_diez_min": svg(DARK("#0c0f1a") + BEAM_ON(540, 900) + press_wound(540, 1150, 0.9, blood=False) + stopwatch(820, 480, 0.9)),
    "03_tetanos": svg(portal(lit=True, sitter=False, blood=True) + SHADE(0.3) + tio(540, 1000, 1.05, mood="whisper", point=False, wounded=True)),
    "04_subis": svg(climb()),
    # hora 100
    "05_salon": svg(salon_noche(people=True) + SHADE(0.25)),
    "06_ramon_baja": svg(stairs() + SHADE(0.3) + BEAM_ON(540, 900) + don_ramon(540, 950, 1.05, mood="serious", radio_hand=True)),
    "07_ramon_escuchad": svg(DARK("#0e0c14") + BEAM_ON(540, 800) + don_ramon(540, 1000, 1.3, mood="shout", radio_hand=True)),
    "08_radio": svg(DARK("#0a0a10") + BEAM_ON(540, 900) + radio(540, 1050, 1.25)),
    "09_furgonetas": svg(vans_night(people=True) + SHADE(0.15) + RED(0.08)),
    "10_tio_sofa": svg(salon_noche(people=False) + tio(540, 1050, 1.1, mood="whisper", point=True, wounded=True)),
    # la tía
    "11_tia_levanta": svg(salon_noche(people=True) + SHADE(0.2) + tia(290, 1000, 0.9, mood="worry", hold="pecho") + RED(0.1)),
    "12_tia_pecho": svg(DARK("#110a10") + BEAM_ON(540, 900) +
                        '<g transform="translate(540 1150) scale(1.5) translate(-540 -900)">' + tia(540, 900, 1.0, mood="shout", hold="pecho") + '</g>'),
    "13_brazo": svg(DARK("#0e0810") + BEAM_ON(540, 900) + arm_pain(560, 900, 1.0) + RED(0.12)),
    "14_bolsa": svg(salon_noche(people=False) + SHADE(0.15) + cunado(560, 980, 1.05, mood="happy") + paper_bag(850, 1250, 0.9)),
    "15_nervios_corazon": svg(DARK("#0b0d18") +
                              '<g opacity="0.55">' + "".join(f'<path d="M {x} 500 q 40 -60 80 0 t 80 0 t 80 0" stroke="#7aa7ff" stroke-width="14" fill="none"/>' for x in (120, 620)) + '</g>'
                              + heart_icon(540, 1050, 1.6)),
    # decisión
    "16_decision": svg(decision_split()),
    # suspenso
    "17_radio_final": svg(DARK("#0b0a10") + BEAM_ON(540, 900) + radio(540, 1100, 1.1) + RED(0.06)),
    "18_hospital": svg(hospital_bed() + RED(0.1)),
    "19_final": svg(hospital_bed() + SHADE(0.5) + RED(0.1)),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, s in scenes.items():
        print(render(s, OUT / f"{name}.png"))
