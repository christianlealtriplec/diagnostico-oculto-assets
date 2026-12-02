"""Capas y plan de montaje de la Parte 09 del crucero (vidIQ compose). Guion v2 «hilo conductor»."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import crucero_v2 as V
import crucero as C
from draw import W, H, render
from crucero_p03 import weight, _blur

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "crucero" / "p09"; OUT.mkdir(parents=True, exist_ok=True)
RAW = "https://raw.githubusercontent.com/christianlealtriplec/diagnostico-oculto-assets/main/crucero/p09/"
VOZ = 73.17; COLA = 2.5
VOZ_URL = "https://assets.vidiq.com/voiceovers/4065b5e6-8066-45ac-a648-6f0f86e15b82/7f687cb0-18f2-4390-921e-e27c9e7228e9.mp3"
IMG = {"maestro": "https://ai-thumbnails.s3.amazonaws.com/editor/4065b5e6-8066-45ac-a648-6f0f86e15b82/95d097a9-3e21-4cb2-800c-d957b170c3b9.jpeg"}
PROPIAS = ("form_portada", "form_letra", "form_letra2", "casillas", "claves", "claves2", "informe")
AUTORES = ["Mikhail Nilov", "utopia 36", "Rafael Fernanz", "Mai Nazzal", "Leah Faller", "cottonbro studio",
           "Kampus Production", "MART PRODUCTION", "Pavel Danilyuk", "Havvanur Akın"]
VID = {
 "tele": "https://videos.pexels.com/video-files/8847404/8847404-hd_1080_1920_25fps.mp4",
 "micros": "https://videos.pexels.com/video-files/12330883/12330883-hd_1080_1920_25fps.mp4",
 "pasillo": "https://videos.pexels.com/video-files/18866694/18866694-hd_1080_1920_30fps.mp4",
 "puerta": "https://videos.pexels.com/video-files/29138315/12587119_1080_1920_60fps.mp4",
 "spa": "https://videos.pexels.com/video-files/34711391/14712652_1080_1920_30fps.mp4",
 "archivador": "https://videos.pexels.com/video-files/6538598/6538598-hd_1080_2048_25fps.mp4",
 "firma": "https://videos.pexels.com/video-files/8814707/8814707-hd_1080_1920_25fps.mp4",
 "viales": "https://videos.pexels.com/video-files/7230311/7230311-hd_1080_1920_25fps.mp4",
 "lab": "https://videos.pexels.com/video-files/8381266/8381266-hd_1080_1920_25fps.mp4",
 "grifo": "https://videos.pexels.com/video-files/41202351/17648622_1080_1920_30fps.mp4",
}
KB = lambda s0, x0, y0, s1, x1, y1: {"from": {"scale": s0, "x": x0, "y": y0}, "to": {"scale": s1, "x": x1, "y": y1}}
SHOTS = [
 ("tele", "Lo que sabemos: Víctor Lago negó en televisión", "Víctor *Lago* lo negó en televisión…", "", None, "cut"),
 ("micros", "un programa médico por el que nadie le había preguntado.", "…un programa médico que *nadie* le preguntó.", "", None, "fade"),
 ("maestro", "A la mañana siguiente volví al barco a buscar ese programa que no existía.", "Volví al barco a buscar ese *programa*.", "", KB(1.0, .5, .5, 1.12, .5, .45), "dip_to_black"),
 ("pasillo", "Cubierta nueve.", "Cubierta *nueve*.", "", None, "fade"),
 ("puerta", "Una puerta de cristal: Spa Lethe.", "Una puerta de cristal: *Spa* *Lethe*.", "lethe", None, "cut"),
 ("spa", "Programa de bienestar. Solo con invitación.", "Programa de bienestar. Solo con *invitación*.", "sello:SOLO CON INVITACIÓN", None, "fade"),
 ("archivador", "En un archivador, sesenta y cuatro formularios firmados.", "*64* formularios firmados.", "sello:64", None, "cut"),
 ("firma", "Sesenta y cuatro invitados. Ninguno sabía qué firmaba.", "*Ninguno* sabía qué firmaba.", "", None, "cut"),
 ("form_portada", "La primera página hablaba de masajes y descanso.", "La primera página: masajes y *descanso*.", "", KB(1.0, .5, .4, 1.06, .5, .4), "fade"),
 ("form_letra", "La letra pequeña, en la página cuatro, decía otra cosa:", "La letra pequeña decía *otra* *cosa*:", "", KB(1.0, .5, .4, 1.06, .5, .4), "cut"),
 ("form_letra2", "\"participación en estudio\", \"Orfeo Biotech\", \"compuesto ORF-11\".", "«Estudio». «Orfeo Biotech». «*ORF-11*».", "", KB(1.06, .5, .4, 1.15, .5, .42), "cut"),
 ("casillas", "Ni qué era. Ni para qué. Ni qué riesgos tenía. Ni cómo dejarlo.", "Ni qué era. Ni *riesgos*. Ni cómo dejarlo.", "", KB(1.0, .5, .45, 1.06, .5, .45), "dip_to_black"),
 ("claves", "Un consentimiento de verdad te explica para qué es el estudio,", "Un consentimiento de verdad explica *para* *qué*…", "", KB(1.0, .5, .4, 1.05, .5, .4), "fade"),
 ("claves2", "qué riesgos tiene y que puedes retirarte cuando quieras. Antes de firmar.", "…sus *riesgos* y que puedes *retirarte*. Antes de firmar.", "", KB(1.0, .5, .4, 1.05, .5, .4), "cut"),
 ("archivador2", "Este lo escondía todo.", "Este lo *escondía* todo.", "sello:OCULTO", None, "dip_to_black"),
 ("viales", "El programa de bienestar era un ensayo médico. Encubierto.", "Era un *ensayo* *médico*. Encubierto.", "sello:ENCUBIERTO", None, "cut"),
 ("lab", "Esa tarde llegaron los análisis de las muestras de agua que tomé en los tanques el primer día.", "Llegaron los análisis del *agua* de los tanques.", "", None, "dip_to_black"),
 ("informe", "Agua normal. Y un compuesto que el laboratorio no supo identificar.", "Y un compuesto *sin* *identificar*.", "", KB(1.0, .5, .4, 1.08, .5, .42), "cut"),
 ("grifo", "¿Qué había en el agua?", "", "cierre", None, "dip_to_black"),
]
S, M = C.SANS, C.MONO
SERIF_I = 'font-family="DejaVu Serif" font-style="italic"'


def _papel(titulo, pag):
    return (f'<rect width="{W}" height="{H}" fill="#04090b"/>'
            f'<g transform="rotate(-2 540 700)"><rect x="150" y="230" width="780" height="960" fill="#f2efe6"/>'
            f'<rect x="150" y="230" width="780" height="110" fill="{C.TEAL}"/>'
            f'<text x="540" y="305" font-family="DejaVu Serif" font-style="italic" font-size="54" fill="{C.ICE}" text-anchor="middle">Lethe · bienestar</text>'
            f'<text x="190" y="400" {M} font-size="26" fill="#777">{C.esc(titulo)}</text>'
            f'<text x="890" y="1165" {M} font-size="24" fill="#999" text-anchor="end">PÁG. {pag}/4</text>')


def _form(paso):
    if paso == 0:
        b = _papel("PROGRAMA DE BIENESTAR · SOLO CON INVITACIÓN", 1)
        for k, l in enumerate(("Masajes con piedras volcánicas", "Circuito de agua y sauna", "Descanso guiado nocturno",
                               "Infusiones de autor")):
            b += (f'<circle cx="215" cy="{500 + 95 * k}" r="12" fill="{C.TEAL}"/>'
                  f'<text x="250" y="{512 + 95 * k}" {SERIF_I} font-size="40" fill="#222">{C.esc(l)}</text>')
        b += (f'<line x1="190" y1="1010" x2="560" y2="1010" stroke="#333" stroke-width="3"/>'
              f'<text x="190" y="1050" {M} font-size="24" fill="#777">FIRMA DEL INVITADO</text>'
              f'<text x="250" y="995" font-family="DejaVu Serif" font-style="italic" font-size="56" fill="#1a2a6c">M. G.</text>')
        return C._svg(b + "</g>")
    b = _papel("CONDICIONES ADICIONALES", 4)
    letra = ("El invitado acepta su participación en estudio", "promovido por Orfeo Biotech, que incluye la",
             "administración del compuesto ORF-11 durante", "la estancia. El invitado renuncia a recibir",
             "información adicional sobre el mismo y sobre", "su finalidad. Los datos obtenidos serán",
             "propiedad del promotor. La participación no", "podrá interrumpirse una vez iniciada la",
             "travesía. Estas condiciones se entienden", "aceptadas con la firma de la página 1.")
    claves = ("participación en estudio", "Orfeo Biotech", "compuesto ORF-11")
    for k, l in enumerate(letra):
        t = C.esc(l)
        if paso == 2:
            t = (t.replace("participación en estudio", f'<tspan fill="{C.RED}" font-weight="bold">participación en estudio</tspan>')
                  .replace("Orfeo Biotech", f'<tspan fill="{C.RED}" font-weight="bold">Orfeo Biotech</tspan>')
                  .replace("compuesto ORF-11", f'<tspan fill="{C.RED}" font-weight="bold">compuesto ORF-11</tspan>'))
        b += f'<text x="190" y="{470 + 50 * k}" font-family="DejaVu Sans" font-size="27" fill="#333">{t}</text>'
    if paso == 2:
        b += f'</g>{V.sello("ORF-11", 540, 1060, -6, 70)}'
        return C._svg(b)
    return C._svg(b + "</g>")


def _casillas():
    b = f'<rect width="{W}" height="{H}" fill="#04090b"/><g transform="rotate(-2 540 700)">'
    b += f'<rect x="170" y="300" width="740" height="820" fill="#f4ecd2"/>'
    b += f'<text x="210" y="390" {SERIF_I} font-size="44" fill="#1a2a6c">Lo que el formulario NO dice:</text>'
    for k, l in enumerate(("QUÉ ES", "PARA QUÉ", "RIESGOS", "CÓMO RETIRARSE")):
        y = 500 + 150 * k
        b += (f'<rect x="220" y="{y}" width="90" height="90" fill="none" stroke="#1a2a6c" stroke-width="6"/>'
              f'<text x="350" y="{y + 66}" {S} font-size="54" fill="#1a2a6c">{l}</text>'
              f'<path d="M232,{y + 12} L298,{y + 78} M298,{y + 12} L232,{y + 78}" stroke="{C.RED}" stroke-width="9"/>')
    return C._svg(b + "</g>")


def _claves(n):
    b = (f'<rect width="{W}" height="{H}" fill="#06161b"/>'
         f'<text x="540" y="330" {S} font-size="44" fill="{C.ICE}" fill-opacity="0.8" text-anchor="middle" letter-spacing="3">UN CONSENTIMIENTO DE VERDAD</text>'
         f'<text x="540" y="390" {S} font-size="44" fill="{C.ICE}" fill-opacity="0.8" text-anchor="middle" letter-spacing="3">TE EXPLICA, ANTES DE FIRMAR:</text>')
    for k, l in enumerate(("PARA QUÉ ES", "QUÉ RIESGOS TIENE", "QUE PUEDES RETIRARTE")):
        y = 520 + 190 * k
        on = k < n
        col = "#2fbf71" if on else "#3a5157"
        b += (f'<rect x="130" y="{y}" width="820" height="140" rx="20" fill="{col}" fill-opacity="{0.18 if on else 0.08}" stroke="{col}" stroke-width="5"/>'
              f'<circle cx="215" cy="{y + 70}" r="42" fill="{col}"/>')
        if on:
            b += f'<path d="M193,{y + 70} L210,{y + 88} L240,{y + 52}" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
        b += f'<text x="285" y="{y + 88}" {S} font-size="46" fill="{C.ICE if on else "#6c8288"}">{l}</text>'
    return C._svg(b)


def _informe():
    b = (f'<rect width="{W}" height="{H}" fill="#04090b"/>'
         f'<rect x="130" y="260" width="820" height="900" fill="#eef1f0"/>'
         f'<rect x="130" y="260" width="820" height="110" fill="{C.TEAL}"/>'
         f'<text x="540" y="330" {S} font-size="40" fill="{C.ICE}" text-anchor="middle" letter-spacing="2">INFORME DE LABORATORIO</text>'
         f'<text x="170" y="430" {M} font-size="28" fill="#555">MUESTRA: AGUA · TANQUES PERSÉFONE</text>'
         f'<text x="170" y="475" {M} font-size="28" fill="#555">RECOGIDA: DÍA 1 · FORENSE E. VARELA</text>')
    for k, (p, r) in enumerate((("pH", "NORMAL"), ("CLORO", "NORMAL"), ("METALES", "NORMAL"), ("BACTERIAS", "NEGATIVO"))):
        y = 580 + 85 * k
        b += (f'<text x="170" y="{y}" {M} font-size="36" fill="#222">{p}</text>'
              f'<text x="910" y="{y}" {M} font-size="36" fill="#2a7a4f" text-anchor="end">{r}</text>'
              f'<line x1="170" y1="{y + 25}" x2="910" y2="{y + 25}" stroke="#ccc" stroke-width="2"/>')
    b += (f'<rect x="150" y="935" width="780" height="110" fill="{C.RED}" fill-opacity="0.15" stroke="{C.RED}" stroke-width="5"/>'
          f'<text x="540" y="1005" {M} font-size="38" fill="{C.RED}" text-anchor="middle">COMPUESTO NO IDENTIFICADO</text>')
    return C._svg(b)


def _lethe():
    return (f'<rect x="290" y="560" width="500" height="170" fill="#000" fill-opacity="0.35"/>'
            f'<text x="540" y="680" font-family="DejaVu Serif" font-style="italic" font-size="120" fill="{V.ICE}" '
            f'text-anchor="middle" letter-spacing="10" {V.SHADOW}>LETHE</text>'
            f'<text x="540" y="790" {V.COND} font-size="34" fill="{V.ICE}" text-anchor="middle" letter-spacing="8" {V.SHADOW}>SPA · CUBIERTA 9</text>')


def capas():
    render(_form(0), OUT / "form_portada.png")
    render(_form(1), OUT / "form_letra.png")
    render(_form(2), OUT / "form_letra2.png")
    render(_casillas(), OUT / "casillas.png")
    render(_claves(1), OUT / "claves.png")
    render(_claves(3), OUT / "claves2.png")
    render(_informe(), OUT / "informe.png")
    V.capa(V.vineta(), OUT / "L_vineta.png")
    render(V.svg(V.portada(9, "Ninguno sabía qué *firmaba*"), V.GRAD), OUT / "L_portada.png")
    for i, (src, habla, sub, extra, kb, tr) in enumerate(SHOTS):
        if extra == "cierre":
            body = V.cierre("¿Qué había en el *agua*?", "PARTE 10 EL VIERNES")
        else:
            body = V.barra() + (V.sub(sub) if sub else "")
            for e in filter(None, extra.split(";")):
                if e.startswith("sello:"):
                    t = e[6:]
                    body += V.sello(t, 540, 820, -6, 60 if len(t) < 14 else 42)
                elif e == "lethe":
                    body += _lethe()
        render(V.svg(body, V.GRAD), OUT / f"L{i:02d}.png")


def plan():
    total = sum(weight(s[1]) for s in SHOTS)
    durs = [VOZ * weight(s[1]) / total for s in SHOTS]
    durs[-1] += COLA
    full = {"x": 0, "y": 0, "width": 1, "height": 1}
    scenes, overlays, t = [], [], 0.0
    overlays.append({"kind": "image", "src": RAW + "L_vineta.png", "start": 0, "duration": round(sum(durs), 2), "position": full})
    for i, ((src, habla, sub, extra, kb, tr), d) in enumerate(zip(SHOTS, durs)):
        key = src[:-1] if src.endswith("2") and src not in PROPIAS else src
        url = RAW + f"{src}.png" if src in PROPIAS else (IMG.get(key) or VID[key])
        sc = {"source": url, "type": "image" if src in PROPIAS or key in IMG else "video", "duration": round(d, 2)}
        if src == "archivador2":
            sc["startFromSeconds"] = 14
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
        print(f'{src:16s} {s["duration"]}  {s.get("startFromSeconds","")}')
