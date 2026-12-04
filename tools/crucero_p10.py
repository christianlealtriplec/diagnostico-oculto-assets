"""Capas y plan de montaje de la Parte 10 del crucero (vidIQ compose). Guion v3 (final adelantado)."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import crucero_v2 as V
import crucero as C
from draw import W, H, render
from crucero_p03 import weight, _blur

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "crucero" / "p10"; OUT.mkdir(parents=True, exist_ok=True)
RAW = "https://raw.githubusercontent.com/christianlealtriplec/diagnostico-oculto-assets/main/crucero/p10/"
VOZ = 69.72; COLA = 2.5
VOZ_URL = "https://assets.vidiq.com/voiceovers/4065b5e6-8066-45ac-a648-6f0f86e15b82/2227e6ea-32d8-45d1-aa4a-8bfe3f54c7d1.mp3"
_E = json.loads((ROOT / "temporadas/estado.json").read_text())["series"]["crucero"]["imagenes"]
IMG = {k: _E[k] for k in ("aerea", "comedor", "popa_niebla")}
PROPIAS = ("plano", "plano2", "plano3", "claves", "claves2", "rey", "sanz", "fotos", "satelite")
AUTORES = ["MART PRODUCTION", "Havvanur Akın", "Kampus Production", "Timur Weber", "Eyüpcan Timur",
           "Hasan ACI", "Radd", "Manjit Singh"]
VID = {
 "viales": "https://videos.pexels.com/video-files/7230311/7230311-hd_1080_1920_25fps.mp4",
 "grifo": "https://videos.pexels.com/video-files/41202351/17648622_1080_1920_30fps.mp4",
 "lab": "https://videos.pexels.com/video-files/8381266/8381266-hd_1080_1920_25fps.mp4",
 "vaso": "https://videos.pexels.com/video-files/8678466/8678466-hd_1080_1920_30fps.mp4",
 "hombre": "https://videos.pexels.com/video-files/31286334/13359653_1080_1920_25fps.mp4",
 "pantalla": "https://videos.pexels.com/video-files/19532053/19532053-hd_1080_1920_30fps.mp4",
 "isla": "https://videos.pexels.com/video-files/18468317/18468317-hd_1080_1920_30fps.mp4",
 "bote": "https://videos.pexels.com/video-files/38811222/16497025_1080_1920_120fps.mp4",
}
KB = lambda s0, x0, y0, s1, x1, y1: {"from": {"scale": s0, "x": x0, "y": y0}, "to": {"scale": s1, "x": x1, "y": y1}}
SHOTS = [
 ("viales", "Lo que sabemos: el spa escondía un ensayo médico,", "El spa escondía un *ensayo* *médico*…", "", None, "cut"),
 ("grifo", "y en el agua del barco había un compuesto desconocido.", "…y en el agua, un compuesto *desconocido*.", "", None, "fade"),
 ("lab", "El laboratorio tardó una noche en ponerle nombre: ORF-11.", "Una noche para ponerle nombre: *ORF-11*.", "sello:ORF-11", None, "dip_to_black"),
 ("plano", "En los planos, el dosificador del spa compartía tubería con el agua potable.", "El dosificador del spa compartía *tubería* con el agua potable.", "", KB(1.0, .5, .45, 1.06, .5, .45), "fade"),
 ("plano2", "Una válvula, abierta.", "Una válvula, *abierta*.", "", KB(1.06, .5, .45, 1.14, .5, .5), "cut"),
 ("plano3", "El compuesto llegó a cada grifo.", "Llegó a *cada* *grifo*.", "", KB(1.0, .5, .45, 1.05, .5, .45), "cut"),
 ("vaso", "Casi todo el barco bebió lo mismo, la misma noche.", "Casi todo el barco bebió *lo* *mismo*.", "", None, "fade"),
 ("claves", "Cuando mucha gente enferma a la vez en un lugar cerrado, se busca lo que todos compartieron.", "Si muchos enferman a la vez en un lugar cerrado, se busca lo que todos *compartieron*.", "", KB(1.0, .5, .4, 1.05, .5, .4), "dip_to_black"),
 ("claves2", "Aquí fue el agua.", "Aquí fue el *agua*.", "", KB(1.0, .5, .4, 1.05, .5, .4), "cut"),
 ("aerea", "Ese era el diagnóstico oculto: no fue una desaparición.", "No fue una *desaparición*.", "", KB(1.0, .5, .5, 1.12, .5, .5), "fade"),
 ("comedor", "Fue una intoxicación masiva.", "Fue una intoxicación *masiva*.", "sello:INTOXICACIÓN MASIVA", KB(1.05, .5, .5, 1.15, .5, .5), "cut"),
 ("hombre", "Esa mañana, Rey por fin habló:", "Rey por fin *habló*:", "", None, "dip_to_black"),
 ("rey", "\"Fui asesor de seguridad de la naviera. Por eso conocía el barco\".", "«Fui asesor de *seguridad* de la naviera. Por eso conocía el barco».", "", KB(1.0, .5, .45, 1.06, .5, .42), "cut"),
 ("pantalla", "Bellini nos enseñó las únicas fotos reales que quedaban:", "Las únicas fotos *reales* que quedaban:", "", None, "fade"),
 ("sanz", "las del médico del barco, el doctor Abel Sanz.", "las del médico del barco, el doctor *Abel* *Sanz*.", "", KB(1.0, .5, .45, 1.06, .5, .42), "cut"),
 ("fotos", "En todas, al fondo, un faro blanco con una franja roja.", "Al fondo, un faro blanco con una franja *roja*.", "", KB(1.0, .5, .45, 1.1, .5, .45), "fade"),
 ("isla", "Isla Garza. Propiedad de Orfeo Biotech.", "*Isla* *Garza*. Propiedad de Orfeo Biotech.", "", None, "dip_to_black"),
 ("satelite", "En su puerto, en la imagen de satélite: catorce botes salvavidas naranjas.", "En su puerto: *14* botes salvavidas naranjas.", "", KB(1.0, .5, .5, 1.12, .55, .55), "cut"),
 ("bote", "Los del Perséfone.", "Los del *Perséfone*.", "", None, "cut"),
 ("popa_niebla", "¿Qué hay en Isla Garza?", "", "cierre", KB(1.0, .5, .5, 1.1, .5, .5), "dip_to_black"),
]
S, M = C.SANS, C.MONO
BLUE, LINE = "#0a2a3a", "#6fb3c9"


def _plano(paso):
    b = f'<rect width="{W}" height="{H}" fill="{BLUE}"/>'
    for x in range(0, W, 60):
        b += f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{LINE}" stroke-opacity="0.12" stroke-width="2"/>'
    for y in range(0, H, 60):
        b += f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{LINE}" stroke-opacity="0.12" stroke-width="2"/>'
    b += (f'<text x="540" y="300" {M} font-size="36" fill="{C.ICE}" text-anchor="middle" letter-spacing="3">PERSÉFONE · PLANO HIDRÁULICO</text>'
          f'<text x="540" y="350" {M} font-size="26" fill="{LINE}" text-anchor="middle">CUBIERTAS 2–9 · AGUA POTABLE</text>')
    # caja spa (arriba izq) y tanque potable (abajo)
    b += (f'<rect x="120" y="440" width="380" height="200" fill="none" stroke="{LINE}" stroke-width="5"/>'
          f'<text x="310" y="525" {S} font-size="34" fill="{C.ICE}" text-anchor="middle">SPA LETHE</text>'
          f'<text x="310" y="575" {M} font-size="26" fill="{LINE}" text-anchor="middle">DOSIFICADOR</text>'
          f'<rect x="580" y="440" width="380" height="200" fill="none" stroke="{LINE}" stroke-width="5"/>'
          f'<text x="770" y="525" {S} font-size="34" fill="{C.ICE}" text-anchor="middle">TANQUE</text>'
          f'<text x="770" y="575" {M} font-size="26" fill="{LINE}" text-anchor="middle">AGUA POTABLE</text>')
    flujo = C.RED if paso >= 2 else LINE
    # tubería spa → válvula → circuito
    b += (f'<path d="M310,640 L310,760 L540,760" fill="none" stroke="{C.RED if paso >= 1 else LINE}" stroke-width="12"/>'
          f'<path d="M770,640 L770,760 L540,760" fill="none" stroke="{flujo}" stroke-width="12"/>'
          f'<path d="M540,760 L540,900" fill="none" stroke="{flujo}" stroke-width="16"/>')
    vc = C.RED if paso >= 1 else LINE
    b += (f'<path d="M395,725 L455,795 L455,725 L395,795 Z" fill="{vc}" stroke="{C.ICE}" stroke-width="3"/>'
          f'<text x="425" y="700" {M} font-size="24" fill="{vc}" text-anchor="middle">VÁLVULA</text>')
    if paso >= 1:
        b += V.sello("ABIERTA", 300, 860, -8, 46)
    # circuito: colector y 6 ramales a grifos
    dest = ("CAMAROTES", "COCINAS", "BARES", "COMEDOR", "CAMAROTES", "TRIPULACIÓN")
    b += f'<path d="M180,900 L900,900" fill="none" stroke="{flujo}" stroke-width="14"/>'
    for k, d in enumerate(dest):
        x = 180 + 144 * k
        y1 = 1000 + (k % 2) * 160
        b += f'<path d="M{x},900 L{x},{y1}" fill="none" stroke="{flujo}" stroke-width="9"/>'
        # grifo
        col = C.RED if paso >= 2 else C.ICE
        b += (f'<rect x="{x - 26}" y="{y1}" width="52" height="22" rx="6" fill="{col}"/>'
              f'<rect x="{x + 14}" y="{y1 + 18}" width="14" height="34" fill="{col}"/>')
        if paso >= 2:
            b += f'<circle cx="{x + 21}" cy="{y1 + 70}" r="9" fill="{C.RED}"/>'
        b += f'<text x="{x}" y="{y1 + 120}" {M} font-size="20" fill="{LINE}" text-anchor="middle">{d}</text>'
    return C._svg(b)


def _claves(on):
    b = (f'<rect width="{W}" height="{H}" fill="#06161b"/>'
         f'<text x="540" y="330" {S} font-size="40" fill="{C.ICE}" fill-opacity="0.8" text-anchor="middle" letter-spacing="3">MUCHOS ENFERMOS A LA VEZ</text>'
         f'<text x="540" y="385" {S} font-size="40" fill="{C.ICE}" fill-opacity="0.8" text-anchor="middle" letter-spacing="3">EN UN LUGAR CERRADO:</text>'
         f'<text x="540" y="450" {S} font-size="40" fill="{C.ICE}" fill-opacity="0.8" text-anchor="middle" letter-spacing="3">¿QUÉ COMPARTIERON TODOS?</text>')
    for k, l in enumerate(("EL AGUA", "LA COMIDA", "EL AIRE")):
        y = 560 + 190 * k
        hit = on and k == 0
        dim = on and k > 0
        col = C.RED if hit else ("#3a5157" if dim else "#6fb3c9")
        b += (f'<rect x="130" y="{y}" width="820" height="140" rx="20" fill="{col}" fill-opacity="{0.22 if hit else 0.08}" stroke="{col}" stroke-width="5"/>'
              f'<circle cx="215" cy="{y + 70}" r="42" fill="{col}"/>'
              f'<text x="215" y="{y + 86}" {S} font-size="46" fill="#fff" text-anchor="middle">{"!" if hit else "?"}</text>'
              f'<text x="285" y="{y + 88}" {S} font-size="50" fill="{C.ICE if not dim else "#6c8288"}">{l}</text>')
    return C._svg(b)


def _faro(cx, base, h):
    w0, w1 = h * 0.16, h * 0.10
    return (f'<path d="M{cx - w0},{base} L{cx - w1},{base - h} L{cx + w1},{base - h} L{cx + w0},{base} Z" fill="#f4f4f0"/>'
            f'<path d="M{cx - w0 * 0.86},{base - h * 0.42} L{cx - w0 * 0.74},{base - h * 0.62} L{cx + w0 * 0.74},{base - h * 0.62} L{cx + w0 * 0.86},{base - h * 0.42} Z" fill="{C.RED}"/>'
            f'<rect x="{cx - w1 * 1.2}" y="{base - h - h * 0.14}" width="{w1 * 2.4}" height="{h * 0.14}" fill="#2a2f33"/>'
            f'<path d="M{cx - w1 * 1.3},{base - h - h * 0.14} L{cx},{base - h - h * 0.28} L{cx + w1 * 1.3},{base - h - h * 0.14} Z" fill="#2a2f33"/>')


def _foto(x, y, rot, escena):
    w, h = 400, 470
    b = (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h + 90}" fill="#f2efe6"/>'
         f'<rect x="{x + 20}" y="{y + 20}" width="{w - 40}" height="{h - 20}" fill="#8fb4c9"/>'
         f'<rect x="{x + 20}" y="{y + 300}" width="{w - 40}" height="{h - 300}" fill="#2f5d73"/>'
         f'<path d="M{x + 220},{y + 305} Q{x + 300},{y + 270} {x + w - 20},{y + 290} L{x + w - 20},{y + 310} L{x + 200},{y + 310} Z" fill="#5c6b55"/>')
    b += _faro(x + 320, y + 300, 150)
    if escena == 1:  # figura de espaldas en primer plano
        b += (f'<circle cx="{x + 120}" cy="{y + 300}" r="34" fill="#2b2b2b"/>'
              f'<path d="M{x + 60},{y + 450} Q{x + 120},{y + 320} {x + 180},{y + 450} Z" fill="#355a8a"/>')
    elif escena == 2:  # mesa con taza
        b += (f'<rect x="{x + 20}" y="{y + 380}" width="{w - 40}" height="70" fill="#6b4f3a"/>'
              f'<rect x="{x + 80}" y="{y + 340}" width="60" height="50" rx="8" fill="#f4f4f0"/>')
    b += f'<text x="{x + w / 2}" y="{y + h + 55}" font-family="DejaVu Serif" font-style="italic" font-size="34" fill="#1a2a6c" text-anchor="middle">A. Sanz</text>'
    return b + "</g>"


def _fotos():
    b = f'<rect width="{W}" height="{H}" fill="#070c0e"/>'
    b += _foto(90, 380, -7, 1) + _foto(560, 440, 6, 2) + _foto(320, 760, -2, 0)
    b += (f'<circle cx="{320 + 320}" cy="{760 + 230}" r="120" fill="none" stroke="{C.RED}" stroke-width="9"/>'
          f'<text x="540" y="330" {S} font-size="40" fill="{C.ICE}" text-anchor="middle" letter-spacing="3">FOTOS REALES · DR. ABEL SANZ</text>')
    return C._svg(b)


def _satelite():
    b = (f'<rect width="{W}" height="{H}" fill="#123447"/><g transform="translate(0,-150)">'
         f'<path d="M120,520 Q260,380 520,430 Q820,420 960,600 Q1010,820 900,1000 Q760,1180 520,1160 Q300,1170 180,1000 Q80,800 120,520 Z" fill="#4d5a44"/>'
         f'<path d="M200,560 Q400,480 600,540 Q760,600 820,760 Q700,700 520,720 Q320,720 200,560 Z" fill="#5f6b52"/>'
         f'<rect x="560" y="880" width="260" height="120" fill="#b9b4a6"/>'
         f'<circle cx="300" cy="640" r="16" fill="#f4f4f0"/><circle cx="300" cy="640" r="7" fill="{C.RED}"/></g>'
         f'<rect x="440" y="990" width="40" height="180" fill="#9a9384"/><rect x="440" y="1150" width="320" height="34" fill="#9a9384"/>')
    for k in range(14):
        col, fila = k % 7, k // 7
        x, y = 500 + 34 * col, (1090 if fila == 0 else 1196)
        b += f'<rect x="{x}" y="{y}" width="22" height="48" rx="8" fill="#ff7a1a" stroke="#5a2a00" stroke-width="2"/>'
    b += (f'<rect x="470" y="1060" width="300" height="210" fill="none" stroke="{C.RED}" stroke-width="6" stroke-dasharray="18 10"/>'
          f'<text x="790" y="1110" {M} font-size="34" fill="#ff7a1a">× 14</text>'
          f'<line x1="540" y1="0" x2="540" y2="{H}" stroke="#fff" stroke-opacity="0.18" stroke-width="2"/>'
          f'<line x1="0" y1="960" x2="{W}" y2="960" stroke="#fff" stroke-opacity="0.18" stroke-width="2"/>'
          f'<rect x="60" y="240" width="560" height="70" fill="#000" fill-opacity="0.55"/>'
          f'<text x="90" y="288" {M} font-size="32" fill="{C.ICE}">IMAGEN DE SATÉLITE</text>'
          f'<text x="1020" y="1300" {M} font-size="24" fill="{C.ICE}" fill-opacity="0.7" text-anchor="end">ISLA GARZA · PUERTO</text>')
    return C._svg(b)


def capas():
    bgm = _blur(ROOT / "crucero/maestro/barco_maestro.jpg", OUT / "_bg_maestro.png")
    for n, p in (("plano", 0), ("plano2", 1), ("plano3", 2)):
        render(_plano(p), OUT / f"{n}.png")
    render(_claves(False), OUT / "claves.png")
    render(_claves(True), OUT / "claves2.png")
    rey = render(C.ficha("Tomás Rey", "Inspector · Servicio Marítimo, Guardia Civil",
                         ["EDAD: 55", "ANTES: asesor de seguridad", "DE: Naviera Aurelia"]), OUT / "_rey.png")
    V.componer(bgm, [rey], OUT / "rey.png")
    sanz = render(C.ficha("Dr. Abel Sanz", "Médico del Perséfone",
                          ["CARGO: médico de a bordo", "FOTOS REALES: sí", "SITUACIÓN: desaparecido"]), OUT / "_sanz.png")
    V.componer(bgm, [sanz], OUT / "sanz.png")
    render(_fotos(), OUT / "fotos.png")
    render(_satelite(), OUT / "satelite.png")
    V.capa(V.vineta(), OUT / "L_vineta.png")
    render(V.svg(V.portada(10, "Fue el *agua*"), V.GRAD), OUT / "L_portada.png")
    for i, (src, habla, sub, extra, kb, tr) in enumerate(SHOTS):
        if extra == "cierre":
            body = V.cierre("¿Qué hay en *Isla* *Garza*?", "PARTE 11 EL DOMINGO")
        else:
            body = V.barra() + (V.sub(sub) if sub else "")
            for e in filter(None, extra.split(";")):
                if e.startswith("sello:"):
                    t = e[6:]
                    body += V.sello(t, 540, 820, -6, 60 if len(t) < 14 else 46)
        render(V.svg(body, V.GRAD), OUT / f"L{i:02d}.png")


def plan():
    total = sum(weight(s[1]) for s in SHOTS)
    durs = [VOZ * weight(s[1]) / total for s in SHOTS]
    durs[-1] += COLA
    full = {"x": 0, "y": 0, "width": 1, "height": 1}
    scenes, overlays, t = [], [], 0.0
    overlays.append({"kind": "image", "src": RAW + "L_vineta.png", "start": 0, "duration": round(sum(durs), 2), "position": full})
    for i, ((src, habla, sub, extra, kb, tr), d) in enumerate(zip(SHOTS, durs)):
        url = RAW + f"{src}.png" if src in PROPIAS else (IMG.get(src) or VID[src])
        sc = {"source": url, "type": "image" if src in PROPIAS or src in IMG else "video", "duration": round(d, 2)}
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
        print(f'{src:12s} {s["duration"]}')
