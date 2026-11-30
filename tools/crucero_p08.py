"""Capas y plan de montaje de la Parte 08 del crucero (vidIQ compose). Guion v2 «hilo conductor»."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import crucero_v2 as V
import crucero as C
from draw import W, H, render
from crucero_p03 import weight, _inner, _blur
from crucero_p02 import _datauri as _datauri_raw

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "crucero" / "p08"; OUT.mkdir(parents=True, exist_ok=True)
RAW = "https://raw.githubusercontent.com/christianlealtriplec/diagnostico-oculto-assets/main/crucero/p08/"
VOZ = 65.96; COLA = 2.5
VOZ_URL = "https://assets.vidiq.com/voiceovers/4065b5e6-8066-45ac-a648-6f0f86e15b82/c60ef6ef-e6ea-433f-93f2-d896594d33ce.mp3"
IMG = {
 "lucia": "https://ai-thumbnails.s3.amazonaws.com/editor/4065b5e6-8066-45ac-a648-6f0f86e15b82/fd3a7999-5d56-41dd-bb22-69dca8c3d8ff.jpeg",
 "popa": "https://ai-thumbnails.s3.amazonaws.com/editor/4065b5e6-8066-45ac-a648-6f0f86e15b82/5afabeb8-e91c-42a9-8a13-f2620868b45e.jpeg",
}
PROPIAS = ("ferrer", "arteaga", "doc_hora", "doc_ordenes", "doc_coord", "firma", "mapa", "lago", "frase")
AUTORES = ["Messiedo Xadinho", "cottonbro studio", "Mila Fedorova", "SHVETS production", "HÜSEYİN AVCI",
           "Mikhail Nilov", "utopia 36"]
VID = {
 "tuberias": "https://videos.pexels.com/video-files/40197522/17173489_1080_1920_30fps.mp4",
 "muelle": "https://videos.pexels.com/video-files/5302619/5302619-hd_1080_2048_25fps.mp4",
 "puente": "https://videos.pexels.com/video-files/5097124/5097124-hd_1080_1920_30fps.mp4",
 "tableta": "https://videos.pexels.com/video-files/7988255/7988255-hd_1080_1920_25fps.mp4",
 "timon": "https://videos.pexels.com/video-files/37594472/15933289_1080_1920_60fps.mp4",
 "tele": "https://videos.pexels.com/video-files/8847404/8847404-hd_1080_1920_25fps.mp4",
 "micros": "https://videos.pexels.com/video-files/12330883/12330883-hd_1080_1920_25fps.mp4",
}
KB = lambda s0, x0, y0, s1, x1, y1: {"from": {"scale": s0, "x": x0, "y": y0}, "to": {"scale": s1, "x": x1, "y": y1}}
# Sin chips de fecha/hora/lugar (norma del 20-nov): lo dice la narración.
SHOTS = [
 ("tuberias", "Lo que sabemos: la empresa de Andrés Ferrer, el padre de Lucía,", "La empresa del *padre* de Lucía…", "", None, "cut"),
 ("tuberias2", "instaló el sistema de agua potable del barco.", "…instaló el *agua* *potable* del barco.", "sello:AGUA POTABLE", None, "fade"),
 ("muelle", "Rey fue a por él.", "Rey fue a por *él*.", "", None, "dip_to_black"),
 ("ferrer", "No pudo: Ferrer era uno de los quinientos noventa desaparecidos.", "Ferrer era uno de los *590* desaparecidos.", "sello:DESAPARECIDO", KB(1.0, .5, .45, 1.06, .5, .42), "cut"),
 ("lucia", "Viajaba con su hija. Nadie pone en peligro el agua del barco en el que va su hija.", "Nadie pone en peligro el agua donde va su *hija*.", "historia_lucia", KB(1.15, .5, .4, 1.25, .5, .42), "fade"),
 ("puente", "Así que volvimos al puente.", "Así que volvimos al *puente*.", "", None, "dip_to_black"),
 ("arteaga", "En un cajón, la tableta de la capitana, Miren Arteaga.", "La tableta de la capitana, *Miren* *Arteaga*.", "", KB(1.0, .5, .45, 1.06, .5, .42), "cut"),
 ("tableta", "Aún tenía batería. Último documento abierto: \"Protocolo Silencio\".", "Último documento: «Protocolo *Silencio*».", "sello:PROTOCOLO SILENCIO", None, "fade"),
 ("doc_hora", "Seis de octubre, cero horas y cinco minutos.", "6 de octubre, *00:05*.", "", KB(1.0, .5, .4, 1.08, .5, .38), "cut"),
 ("doc_ordenes", "Apagar radio y localizador. No informar a tierra. Cambiar el rumbo.", "Apagar. *No* *informar*. Cambiar el rumbo.", "", KB(1.0, .5, .45, 1.06, .5, .45), "cut"),
 ("doc_coord", "Las coordenadas, borradas.", "Las coordenadas, *borradas*.", "sello:BORRADAS", KB(1.0, .5, .45, 1.06, .5, .5), "cut"),
 ("firma", "Y abajo, la firma: V. L.", "Y abajo, la firma: *V.* *L.*", "", KB(1.0, .5, .5, 1.25, .5, .6), "cut"),
 ("mapa", "Siete minutos después, el Perséfone desaparecía del mapa.", "Siete minutos después, *desapareció* del mapa.", "", KB(1.0, .5, .45, 1.08, .5, .45), "dip_to_black"),
 ("timon", "La capitana obedeció.", "La capitana *obedeció*.", "", None, "fade"),
 ("lago", "Busqué las iniciales en la naviera. Víctor Lago. Presidente de Naviera Aurelia.", "*Víctor* *Lago*. Presidente de Naviera Aurelia.", "", KB(1.0, .5, .45, 1.06, .5, .42), "dip_to_black"),
 ("tele", "Esa noche, Lago salió en televisión.", "Esa noche, Lago salió en *televisión*.", "rotulo", None, "fade"),
 ("micros", "Nadie le había preguntado por eso. Y aun así lo dijo:", "*Nadie* le había preguntado. Y aun así lo dijo:", "", None, "cut"),
 ("frase", "\"No había ningún programa médico a bordo\".", "", "", KB(1.0, .5, .5, 1.06, .5, .5), "cut"),
 ("popa", "¿Por qué niega algo que nadie le ha preguntado?", "", "cierre", KB(1.0, .5, .5, 1.12, .5, .45), "dip_to_black"),
]

S, M = C.SANS, C.MONO


def _doc(paso):
    """Documento «Protocolo Silencio» en la tableta de la capitana, revelado por pasos (1..4)."""
    b = (f'<rect width="{W}" height="{H}" fill="#04090b"/>'
         f'<rect x="120" y="250" width="840" height="1030" rx="44" fill="#0a0d0e" stroke="#2c3639" stroke-width="10"/>'
         f'<rect x="150" y="285" width="780" height="960" rx="18" fill="#eef1f0"/>'
         f'<rect x="150" y="285" width="780" height="100" rx="18" fill="{C.TEAL}"/>'
         f'<text x="540" y="350" {S} font-size="44" fill="{C.ICE}" text-anchor="middle" letter-spacing="3">PROTOCOLO SILENCIO</text>'
         f'<text x="190" y="450" {M} font-size="30" fill="#555">PERSÉFONE · USO INTERNO</text>'
         f'<text x="190" y="510" {M} font-size="40" fill="#111">06-OCT · 00:05</text>')
    if paso == 1:
        b += f'<rect x="180" y="465" width="400" height="66" fill="none" stroke="{C.RED}" stroke-width="6"/>'
    if paso >= 2:
        for k, o in enumerate(("1. Apagar radio y localizador.", "2. No informar a tierra.", "3. Cambiar el rumbo.")):
            b += f'<text x="190" y="{620 + 75 * k}" {S} font-size="38" fill="#111">{C.esc(o)}</text>'
    if paso >= 3:
        b += (f'<text x="190" y="880" {M} font-size="32" fill="#555">NUEVO RUMBO:</text>'
              f'<rect x="190" y="900" width="700" height="70" fill="#cfd5d4"/>'
              f'<text x="210" y="948" {M} font-size="36" fill="#999">██° ██′ N · ██° ██′ W</text>')
        if paso == 3:
            b += f'<line x1="180" y1="935" x2="900" y2="935" stroke="{C.RED}" stroke-width="10"/>'
    if paso >= 4:
        b += (f'<line x1="520" y1="1140" x2="880" y2="1140" stroke="#333" stroke-width="3"/>'
              f'<text x="700" y="1120" font-family="DejaVu Serif" font-style="italic" font-weight="bold" font-size="96" '
              f'fill="#1a2a6c" text-anchor="middle">V. L.</text>'
              f'<text x="700" y="1228" {M} font-size="26" fill="#555" text-anchor="middle">FIRMA AUTORIZADA</text>'
              f'<ellipse cx="700" cy="1095" rx="210" ry="85" fill="none" stroke="{C.RED}" stroke-width="7"/>')
    return C._svg(b)


def _mapa():
    b = f'<rect width="{W}" height="{H}" fill="#06161b"/>'
    for i in range(0, W, 90):
        b += f'<line x1="{i}" y1="300" x2="{i}" y2="1400" stroke="#123039" stroke-width="2"/>'
    for j in range(300, 1401, 90):
        b += f'<line x1="0" y1="{j}" x2="{W}" y2="{j}" stroke="#123039" stroke-width="2"/>'
    b += (f'<path d="M820,300 Q760,520 860,700 Q930,860 1080,900 L1080,300 Z" fill="#17323a"/>'
          f'<path d="M140,1180 Q220,1120 300,1170 Q260,1240 160,1230 Z" fill="#17323a"/>'
          f'<text x="540" y="380" {M} font-size="34" fill="{C.ICE}" fill-opacity="0.8" text-anchor="middle">SEGUIMIENTO AIS · PERSÉFONE</text>'
          f'<path d="M780,620 L640,760 L520,900" fill="none" stroke="{C.ICE}" stroke-opacity="0.6" stroke-width="6" stroke-dasharray="14 12"/>'
          f'<circle cx="520" cy="900" r="22" fill="none" stroke="{C.RED}" stroke-width="6"/>'
          f'<circle cx="520" cy="900" r="60" fill="none" stroke="{C.RED}" stroke-opacity="0.5" stroke-width="4"/>'
          f'<text x="520" y="1010" {M} font-size="40" fill="{C.RED}" text-anchor="middle">06-OCT · 00:12</text>'
          f'<text x="520" y="1065" {M} font-size="40" fill="{C.RED}" text-anchor="middle">SEÑAL PERDIDA</text>')
    return C._svg(b)


def _frase():
    b = (f'<rect width="{W}" height="{H}" fill="#000" fill-opacity="0.45"/>'
         f'<text x="140" y="700" font-family="DejaVu Serif" font-weight="bold" font-size="260" fill="{C.RED}">«</text>')
    for k, l in enumerate(("No había ningún", "programa médico", "a bordo».")):
        b += f'<text x="540" y="{860 + 120 * k}" {S} font-size="92" fill="{C.ICE}" text-anchor="middle">{C.esc(l)}</text>'
    b += (f'<text x="540" y="1290" {M} font-size="34" fill="{C.ICE}" fill-opacity="0.75" text-anchor="middle">VÍCTOR LAGO · NAVIERA AURELIA</text>'
          + V.sello("NADIE LO PREGUNTÓ", 540, 1480, -5, 52))
    return C._svg(b)


def _rotulo():
    return (f'<rect x="0" y="1180" width="{W}" height="120" fill="{C.TEAL}" fill-opacity="0.92"/>'
            f'<rect x="0" y="1180" width="260" height="120" fill="{V.RED}"/>'
            f'<text x="130" y="1255" {V.COND} font-size="38" fill="#fff" text-anchor="middle">EN DIRECTO</text>'
            f'<text x="285" y="1255" {V.COND} font-size="40" fill="{V.ICE}">NAVIERA AURELIA · RUEDA DE PRENSA</text>')


def _marco_lucia():
    h = _inner(C.historia("lucia.ferrer", 1, "06-OCT", total=1, actual=1))
    return h.replace("DÍA 1 · 06-OCT", "06-OCT · 00:31")


def capas():
    import crucero_p02
    crucero_p02.OUT = OUT
    bgm = _blur(ROOT / "crucero/maestro/barco_maestro.jpg", OUT / "_bg_maestro.png")
    fer = render(C.ficha("Andrés Ferrer", "Pasajero · camarote 6214 · padre de Lucía",
                         ["EDAD: 47", "EMPRESA: Ferrer Hidráulica", "SITUACIÓN: desaparecido"]), OUT / "_ferrer.png")
    V.componer(bgm, [fer], OUT / "ferrer.png")
    art = render(C.ficha("Miren Arteaga", "Capitana del Perséfone",
                         ["EDAD: 51", "CARGO: capitana", "SITUACIÓN: desaparecida"]), OUT / "_arteaga.png")
    V.componer(bgm, [art], OUT / "arteaga.png")
    lag = render(C.ficha("Víctor Lago", "Presidente de Naviera Aurelia",
                         ["INICIALES: V. L.", "CARGO: presidente", "A BORDO: no"]), OUT / "_lago.png")
    V.componer(bgm, [lag], OUT / "lago.png")
    for n, p in (("doc_hora", 1), ("doc_ordenes", 2), ("doc_coord", 3), ("firma", 4)):
        render(_doc(p), OUT / f"{n}.png")
    render(_mapa(), OUT / "mapa.png")
    bgt = _blur(ROOT / "crucero/maestro/barco_maestro.jpg", OUT / "_bg_frase.png", -0.4)
    V.componer(bgt, [render(_frase(), OUT / "_frase.png")], OUT / "frase.png")
    V.capa(V.vineta(), OUT / "L_vineta.png")
    render(V.svg(V.portada(8, "Firmado: *V. L.*"), V.GRAD), OUT / "L_portada.png")
    for i, (src, habla, sub, extra, kb, tr) in enumerate(SHOTS):
        if extra == "cierre":
            body = V.cierre("¿Por qué lo *niega*?", "PARTE 09 EL MIÉRCOLES")
        else:
            body = (V.sub(sub) if sub else "")
            if extra != "historia_lucia":
                body = V.barra() + body
            for e in filter(None, extra.split(";")):
                if e.startswith("sello:"):
                    t = e[6:]
                    sy = 400 if src in PROPIAS else 820
                    body += V.sello(t, 540, sy, -6, 60 if len(t) < 14 else 50)
                elif e == "historia_lucia":
                    body += _marco_lucia()
                elif e == "rotulo":
                    body += _rotulo()
        render(V.svg(body, V.GRAD), OUT / f"L{i:02d}.png")


def plan():
    total = sum(weight(s[1]) for s in SHOTS)
    durs = [VOZ * weight(s[1]) / total for s in SHOTS]
    durs[-1] += COLA
    full = {"x": 0, "y": 0, "width": 1, "height": 1}
    scenes, overlays, t = [], [], 0.0
    overlays.append({"kind": "image", "src": RAW + "L_vineta.png", "start": 0, "duration": round(sum(durs), 2), "position": full})
    for i, ((src, habla, sub, extra, kb, tr), d) in enumerate(zip(SHOTS, durs)):
        key = src[:-1] if src.endswith("2") else src
        url = RAW + f"{src}.png" if src in PROPIAS else (IMG.get(key) or VID[key])
        sc = {"source": url, "type": "image" if src in PROPIAS or key in IMG else "video", "duration": round(d, 2)}
        if src == "tuberias2":
            sc["startFromSeconds"] = 12
        if sc["type"] == "image" and kb:
            sc["kenBurns"] = kb
        if i and tr != "cut":
            sc["transitionIn"] = {"kind": tr, "duration": 0.3 if tr == "fade" else 0.4}
        scenes.append(sc)
        if i == 0:
            p = min(d, 2.2)
            overlays.append({"kind": "image", "src": RAW + "L_portada.png", "start": 0, "duration": round(p, 2), "position": full})
            if d > p + 0.05:
                overlays.append({"kind": "image", "src": RAW + "L00.png", "start": round(p, 2), "duration": round(d - p, 2), "position": full})
        else:
            overlays.append({"kind": "image", "src": RAW + f"L{i:02d}.png", "start": round(t, 2), "duration": round(d, 2), "position": full})
        t += d
    return {"format": "vertical", "scenes": scenes, "overlays": overlays,
            "voiceover": {"audioUrl": VOZ_URL, "volume": 1.1},
            "music": {"audioUrl": "https://ai-music-tracks.s3.us-east-1.amazonaws.com/4065b5e6-8066-45ac-a648-6f0f86e15b82/74581a90-9381-4108-9197-4193bd755598.wav", "volume": 0.7, "duckTo": 0.25, "fadeMs": 400},
            "captions": {"style": "none"}}


if __name__ == "__main__":
    capas()
    p = plan()
    (OUT / "compose.json").write_text(json.dumps(p, ensure_ascii=False, indent=1))
    print(len(p["scenes"]), "escenas ·", len(p["overlays"]), "capas ·", round(sum(s["duration"] for s in p["scenes"]), 2), "s")
    for s, (src, *_ ) in zip(p["scenes"], SHOTS):
        print(f'{src:16s} {s["duration"]}')
