"""Escenas de la Parte 16 · La noche larga (rama B ganadora en la 15: 0 votos, <10 → la correcta).
Hugo se recupera de lado; una furgoneta sin rótulos se para ante el portal; Carmen, signos de ictus."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from draw import *
from draw4 import hugo, cunado, candle
from draw5 import radio
from t1_p9 import BEAM_ON
from t1_p12 import clipboard
from t1_p13 import portal
from t1_p14 import salon_noche, stopwatch as _sw
from t1_p15 import night_street, hugo_lying, cushion, ABU, RED, DARK, SHADE

OUT = pathlib.Path(__file__).resolve().parent.parent / "t1" / "p16"


def stopwatch(x, y, s=1.0, label="2 min"):
    return _sw(x, y, s).replace('>10 min<', f'>{label}<')


def van(x=540, y=1640, s=1.0, lights=True, doors_open=False):
    """Furgoneta blanca sin rótulos, de perfil."""
    beam = ('<polygon points="420,-260 1400,-560 1400,40 420,-200" fill="#fff3d1" opacity="0.2"/>' if lights else "")
    head = '<circle cx="420" cy="-230" r="22" fill="#fff3d1"/>' if lights else '<circle cx="420" cy="-230" r="18" fill="#6b6f78"/>'
    doors = ('<rect x="-470" y="-560" width="70" height="520" fill="#d9dde2" stroke="#8a919b" stroke-width="6"/>'
             '<rect x="-400" y="-540" width="30" height="500" fill="#1a1d24"/>') if doors_open else ""
    return (f'<g transform="translate({x} {y}) scale({s})">' + beam +
            '<path d="M -400 -40 L -400 -560 L 200 -560 L 330 -360 L 440 -320 L 440 -40 Z" fill="#e6e9ec"/>'
            '<path d="M 215 -530 L 310 -370 L 215 -370 Z" fill="#1c2433"/>'
            '<rect x="-360" y="-520" width="160" height="110" rx="8" fill="#1c2433"/>'
            '<path d="M -60 -540 L -60 -60" stroke="#b9bfc7" stroke-width="5"/>'
            '<rect x="-400" y="-120" width="840" height="30" fill="#c4c9cf"/>'
            '<circle cx="-250" cy="-40" r="66" fill="#0a0a0a"/><circle cx="300" cy="-40" r="66" fill="#0a0a0a"/>'
            '<circle cx="-250" cy="-40" r="26" fill="#555"/><circle cx="300" cy="-40" r="26" fill="#555"/>'
            + head + doors + '</g>')


def man_silhouette(x, y, s=1.0, list_=False):
    lst = ('<rect x="70" y="-560" width="110" height="150" rx="8" fill="#e8e2d0" transform="rotate(-12 120 -480)"/>'
           '<path d="M 90 -530 L 160 -545 M 92 -500 L 162 -515 M 94 -470 L 150 -482" stroke="#6b6f78" stroke-width="6" transform="rotate(-12 120 -480)"/>'
           ) if list_ else ""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<circle cx="0" cy="-760" r="80" fill="#05070d"/>'
            '<path d="M -150 0 L -130 -620 C -120 -680, 120 -680, 130 -620 L 150 0 Z" fill="#05070d"/>'
            + lst + '</g>')


def abuela_ictus(x, y, s, arm=None):
    """Carmen con la boca torcida hacia un lado; arm='raise' levanta un brazo y el otro cae."""
    face = ('<ellipse cx="365" cy="938" rx="36" ry="16" fill="url(#skin)"/>'
            '<path d="M 338 926 Q 364 938 392 958" stroke="#7a2e2c" stroke-width="10" fill="none" stroke-linecap="round"/>'
            '<path d="M 404 858 Q 410 850 418 846" stroke="#3b2d26" stroke-width="5" fill="none"/>')
    arms = ""
    if arm == "raise":
        arms = ('<path d="M 245 1110 C 210 980, 200 860, 210 740" stroke="#8d939e" stroke-width="64" fill="none" stroke-linecap="round"/>'
                '<circle cx="210" cy="720" r="36" fill="url(#skin)"/>'
                '<path d="M 485 1110 C 560 1150, 600 1230, 610 1300" stroke="#8d939e" stroke-width="64" fill="none" stroke-linecap="round"/>'
                '<circle cx="612" cy="1320" r="36" fill="url(#skin)"/>'
                '<path d="M 640 1060 L 640 1220 M 610 1190 L 640 1230 L 670 1190" stroke="#e10600" stroke-width="14" fill="none" stroke-linecap="round"/>')
    return (f'<g transform="translate({x} {y}) scale({s}) translate(-362 -850)">'
            + abuela(362, 850, 1.0, mood="ok", cannula=True, lips="#c98a88") + face + arms + '</g>')


def words_broken(x, y):
    return (f'<g transform="translate({x} {y})" font-family="DejaVu Sans" font-weight="bold" font-size="70" fill="#cfd6e6" opacity="0.75">'
            '<text x="0" y="0" transform="rotate(-8)">e...</text><text x="150" y="40" transform="rotate(6)">so...</text>'
            '<text x="40" y="140" transform="rotate(-4)">...a</text></g>')


def sleeping_moon(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<circle cx="0" cy="0" r="120" fill="#e9e3c4"/><circle cx="50" cy="-30" r="110" fill="#0e1424"/>'
            '<text x="60" y="60" font-family="DejaVu Sans" font-weight="bold" font-size="70" fill="#9aa3b8">Zz</text></g>')


def note_time(x, y, s=1.0):
    """Papel con la hora apuntada."""
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-6)">'
            '<rect x="-170" y="-120" width="340" height="240" fill="#f3ecd6"/>'
            '<text x="0" y="30" font-family="DejaVu Sans Mono" font-weight="bold" font-size="90" fill="#1a1a1a" text-anchor="middle">23:10</text>'
            '<path d="M 120 60 L 260 -60" stroke="#e1b000" stroke-width="22" stroke-linecap="round"/></g>')


def decision_split():
    left = (ABU(270, 1000, 0.75) + sleeping_moon(270, 520, 0.9)
            + '<text x="270" y="300" font-family="DejaVu Sans" font-weight="bold" font-size="150" fill="#e10600" text-anchor="middle">A</text>')
    right = (abuela_ictus(810, 1050, 0.62) + note_time(810, 560, 0.75) + radio(840, 1500, 0.5)
             + '<text x="810" y="300" font-family="DejaVu Sans" font-weight="bold" font-size="150" fill="#3fd27a" text-anchor="middle">B</text>')
    return ('<rect width="540" height="1920" fill="#0e1424"/><rect x="540" width="540" height="1920" fill="#101a14"/>'
            + left + right + '<rect x="532" y="0" width="16" height="1600" fill="#e10600"/>')


def window_frame():
    return ('<rect x="0" y="0" width="1080" height="120" fill="#05070d"/><rect x="0" y="1800" width="1080" height="120" fill="#05070d"/>'
            '<rect x="0" y="0" width="90" height="1920" fill="#05070d"/><rect x="990" y="0" width="90" height="1920" fill="#05070d"/>'
            '<rect x="525" y="0" width="30" height="1920" fill="#05070d"/><rect x="0" y="940" width="1080" height="26" fill="#05070d"/>')


GROUND = '<rect y="1200" width="1080" height="720" fill="#1a1512"/>'

scenes = {
    # apertura B: convulsión bien manejada
    "01_cojin": svg(DARK("#0d1610") + BEAM_ON(540, 800) + GROUND + cushion(260, 1080, 1.0) + hugo_lying(300, 1050, 0.9, mood="sick")
                    + '<g opacity="0.8"><rect x="700" y="1250" width="300" height="40" fill="#3a2a1d"/><rect x="720" y="1290" width="24" height="200" fill="#3a2a1d"/><rect x="956" y="1290" width="24" height="200" fill="#3a2a1d"/></g>'
                    + '<path d="M 640 1380 L 760 1380 M 730 1350 L 770 1380 L 730 1410" stroke="#ffd400" stroke-width="12" fill="none" stroke-linecap="round"/>'),
    "02_reloj": svg(DARK("#0c0f1a") + BEAM_ON(540, 900) + stopwatch(540, 960, 1.9)),
    "03_lado": svg(DARK("#0d1610") + BEAM_ON(540, 800) + GROUND + cushion(330, 1120, 0.9)
                   + f'<g transform="translate(560 1200) rotate(-80) scale(0.85) translate(-540 -900)">{hugo(540, 900, 1.0, mood="ok")}</g>'
                   + '<text x="820" y="760" font-family="DejaVu Sans" font-weight="bold" font-size="80" fill="#9aa3b8">Zz</text>'),
    # la furgoneta
    "04_furgoneta": svg(night_street(1640) + van(520, 1700, 1.0, lights=True)),
    "05_motor": svg(night_street(1640) + van(540, 1700, 1.0, lights=False) + SHADE(0.25)),
    "06_tio_vela": svg(salon_noche(people=False) + SHADE(0.3) + BEAM_ON(540, 900) + tio(540, 1000, 1.05, mood="whisper", point=False, wounded=True)
                       + candle(860, 1420, 1.0, lit=False)
                       + '<path d="M 860 1260 C 830 1200, 890 1160, 860 1100 C 840 1060, 880 1020, 860 980" stroke="#7b8294" stroke-width="10" fill="none" opacity="0.7"/>'),
    "07_ramon_radio": svg(DARK("#0a0d16") + BEAM_ON(540, 900) + don_ramon(540, 1000, 1.05, mood="serious", radio_hand=True)),
    # Carmen
    "08_abuela_habla": svg(salon_noche(people=False) + SHADE(0.4) + BEAM_ON(540, 900) + abuela_ictus(540, 1000, 1.5) + words_broken(620, 520)),
    "09_boca": svg(DARK("#0a0a10") + BEAM_ON(540, 900) + abuela_ictus(540, 1250, 2.4) + RED(0.08)),
    "10_brazos": svg(salon_noche(people=False) + SHADE(0.35) + BEAM_ON(540, 900) + abuela_ictus(520, 950, 1.25, arm="raise") + RED(0.1)),
    "11_cunado": svg(salon_noche(people=False) + SHADE(0.2) + cunado(540, 1000, 1.05, mood="serious")),
    # decisión
    "12_decision": svg(decision_split()),
    "12b_opcion_b": svg(DARK("#0d1610") + BEAM_ON(540, 800) + note_time(540, 760, 1.4) + radio(540, 1420, 0.9)),
    # suspenso
    "13_puertas": svg(night_street(1640) + van(420, 1700, 0.9, lights=False, doors_open=True)
                      + man_silhouette(660, 1720, 0.85) + man_silhouette(840, 1720, 0.85, list_=True) + window_frame()),
    "14_lista": svg(DARK("#06070c") + '<rect x="0" y="0" width="1080" height="1920" fill="#101521"/>' + clipboard(540, 980, 1.5, highlight=False) + RED(0.12)),
    "15_final": svg(night_street(1640) + van(420, 1700, 0.9, lights=False, doors_open=True)
                    + man_silhouette(660, 1720, 0.85) + man_silhouette(840, 1720, 0.85, list_=True) + window_frame() + SHADE(0.45) + RED(0.1)),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, s in scenes.items():
        print(render(s, OUT / f"{name}.png"))
