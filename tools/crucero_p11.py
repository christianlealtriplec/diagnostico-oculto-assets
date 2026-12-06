"""Capas y plan de montaje de la Parte 11 del crucero (vidIQ compose). Guion v3 (final adelantado)."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import crucero_v2 as V
import crucero as C
from draw import W, H, render
from crucero_p03 import weight, _blur

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "crucero" / "p11"; OUT.mkdir(parents=True, exist_ok=True)
RAW = "https://raw.githubusercontent.com/christianlealtriplec/diagnostico-oculto-assets/main/crucero/p11/"
VOZ = 72.83; COLA = 2.5
VOZ_URL = "https://assets.vidiq.com/voiceovers/4065b5e6-8066-45ac-a648-6f0f86e15b82/e5dde49e-f586-4976-8441-457990dfe089.mp3"
_E = json.loads((ROOT / "temporadas/estado.json").read_text())["series"]["crucero"]["imagenes"]
IMG = {k: _E[k] for k in ("noa", "lucia", "aerea")}
PROPIAS = ("lista", "lista2", "lista3", "sanz")
AUTORES = ["Havvanur Akın", "Manjit Singh", "Michal Petráš", "Cemrecan Yurtman", "Necip Duman", "Radd",
           "Pavel Danilyuk", "MART PRODUCTION", "Nothing Ahead", "Kuiyibo Campos", "Mizuno K", "Ali Alcántara",
           "Artem Podrez", "정규송 Nui MALAMA", "Mila Fedorova"]
VID = {
 "grifo": "https://videos.pexels.com/video-files/41202351/17648622_1080_1920_30fps.mp4",
 "bote": "https://videos.pexels.com/video-files/38811222/16497025_1080_1920_120fps.mp4",
 "heli": "https://videos.pexels.com/video-files/39872733/17004035_1080_1920_30fps.mp4",
 "salvavidas": "https://videos.pexels.com/video-files/34208169/14498612_1080_1920_25fps.mp4",
 "muelle": "https://videos.pexels.com/video-files/39661168/16907265_1080_1920_50fps.mp4",
 "isla": "https://videos.pexels.com/video-files/18468317/18468317-hd_1080_1920_30fps.mp4",
 "sala": "https://videos.pexels.com/video-files/6998653/6998653-hd_1080_1920_25fps.mp4",
 "sentado": "https://videos.pexels.com/video-files/8458510/8458510-hd_1080_2048_25fps.mp4",
 "camahombre": "https://videos.pexels.com/video-files/7279032/7279032-hd_1080_1920_25fps.mp4",
 "router": "https://videos.pexels.com/video-files/39918565/17032444_1080_1920_60fps.mp4",
 "datos": "https://videos.pexels.com/video-files/28709421/12457750_1080_1920_30fps.mp4",
 "pov": "https://videos.pexels.com/video-files/6998655/6998655-hd_1080_1920_25fps.mp4",
 "mujerventana": "https://videos.pexels.com/video-files/7279743/7279743-hd_1080_1920_25fps.mp4",
 "ventana": "https://videos.pexels.com/video-files/13801255/13801255-hd_1080_1920_24fps.mp4",
 "viales": "https://videos.pexels.com/video-files/7230311/7230311-hd_1080_1920_25fps.mp4",
 "manos": "https://videos.pexels.com/video-files/15689201/15689201-hd_1080_1920_24fps.mp4",
 "botella": "https://videos.pexels.com/video-files/8166014/8166014-hd_1080_2048_25fps.mp4",
 "espejo": "https://videos.pexels.com/video-files/4604026/4604026-hd_1080_1920_27fps.mp4",
 "pasillo": "https://videos.pexels.com/video-files/7251759/7251759-hd_1080_1920_25fps.mp4",
 "olas": "https://videos.pexels.com/video-files/35072027/14856546_1080_1920_30fps.mp4",
 "puente": "https://videos.pexels.com/video-files/5097124/5097124-hd_1080_1920_30fps.mp4",
}
KB = lambda s0, x0, y0, s1, x1, y1: {"from": {"scale": s0, "x": x0, "y": y0}, "to": {"scale": s1, "x": x1, "y": y1}}
SHOTS = [
 ("grifo", "Lo que sabemos: fue el agua.", "Lo que sabemos: fue el *agua*.", "", None, "cut"),
 ("bote", "Y los botes del Perséfone están en Isla Garza.", "Y los botes están en *Isla* *Garza*.", "", None, "fade"),
 ("heli", "Llegamos al amanecer, en dos helicópteros de la Guardia Civil.", "Al amanecer, en dos *helicópteros* de la Guardia Civil.", "", None, "dip_to_black"),
 ("salvavidas", "En el muelle, los catorce botes.", "En el muelle, los *14* botes.", "", None, "fade"),
 ("muelle", "Ni un guardia.", "Ni un *guardia*.", "", None, "cut"),
 ("isla", "Junto al faro, un pabellón enorme.", "Junto al faro, un pabellón *enorme*.", "", None, "fade"),
 ("sala", "Camas en filas.", "Camas en *filas*.", "", None, "cut"),
 ("sentado", "Gente sentada, mirando la pared.", "Gente sentada, mirando la *pared*.", "", None, "cut"),
 ("camahombre", "Vivos.", "", "sello:VIVOS", None, "cut"),
 ("router", "En una sala, un ordenador con antena propia:", "Un ordenador con *antena* *propia*:", "", None, "dip_to_black"),
 ("datos", "desde ahí se publicaban sus historias.", "desde ahí se publicaban sus *historias*.", "", None, "cut"),
 ("pov", "Busqué a Noa cama por cama.", "Busqué a *Noa* cama por cama.", "", None, "fade"),
 ("mujerventana", "Estaba junto a la ventana.", "Junto a la *ventana*.", "", None, "cut"),
 ("noa", "La llamé por su nombre.", "La llamé por su *nombre*.", "", KB(1.0, .5, .42, 1.08, .5, .40), "fade"),
 ("noa", "Me miró un segundo largo:", "Me miró un segundo *largo*:", "", KB(1.15, .5, .38, 1.28, .5, .36), "cut"),
 ("ventana", "\"¿Quién eres?\".", "«¿Quién *eres*?»", "", None, "dip_to_black"),
 ("viales", "El ORF-11 borra recuerdos.", "El ORF-11 borra *recuerdos*.", "sello:BORRA RECUERDOS", None, "cut"),
 ("manos", "Entonces una chica con sudadera roja me agarró del brazo.", "Una chica con sudadera *roja* me agarró del brazo.", "", None, "fade"),
 ("lucia", "Lucía.", "*Lucía*.", "", KB(1.0, .5, .42, 1.1, .5, .40), "cut"),
 ("botella", "Ella lo recordaba todo: solo bebía agua embotellada.", "Lo recordaba *todo*: solo bebía agua *embotellada*.", "", None, "fade"),
 ("espejo", "Ella escribió en el espejo.", "Ella escribió en el *espejo*.", "", None, "cut"),
 ("pasillo", "La noche del cinco vio a la gente perderse por los pasillos,", "Vio a la gente *perderse* por los pasillos,", "", None, "dip_to_black"),
 ("olas", "a un tripulante caer al mar entre empujones,", "a un tripulante caer al *mar*,", "", None, "cut"),
 ("puente", "y oyó a la capitana anunciar un rumbo \"por seguridad\".", "y a la capitana anunciar un rumbo «por *seguridad*».", "", None, "cut"),
 ("lista", "Rey trajo la lista de Orfeo: quinientos ochenta y nueve nombres.", "La lista de Orfeo: *589* nombres.", "", KB(1.0, .5, .45, 1.05, .5, .45), "dip_to_black"),
 ("lista2", "Contamos dos veces.", "Contamos dos *veces*.", "", KB(1.0, .5, .5, 1.05, .5, .5), "cut"),
 ("lista3", "Quinientos ochenta y ocho.", "*588*.", "", KB(1.0, .5, .5, 1.06, .5, .5), "cut"),
 ("sanz", "Faltaba el doctor Sanz.", "Faltaba el doctor *Sanz*.", "", KB(1.0, .5, .45, 1.06, .5, .42), "fade"),
 ("aerea", "¿Dónde está el doctor Sanz?", "", "cierre", KB(1.0, .5, .5, 1.1, .5, .5), "dip_to_black"),
]
S, M = C.SANS, C.MONO

NOMBRES = ["ABAD, M.", "ARTEAGA, M.", "BENÍTEZ, L.", "CANO, A.", "DÍAZ, P.", "FERRER, A.", "FERRER, L.",
           "IBARRA, N.", "MARÍN, E.", "NAVARRO, I.", "RÍOS, D.", "SANZ, A.", "SOLER, G.", "VEGA, H."]


def _lista(paso):
    b = f'<rect width="{W}" height="{H}" fill="#070c0e"/>'
    b += (f'<g transform="rotate(-2 540 960)"><rect x="110" y="300" width="860" height="900" fill="#efece3"/>'
          f'<rect x="110" y="300" width="860" height="90" fill="#123447"/>'
          f'<text x="140" y="358" {M} font-size="32" fill="#efece3">ORFEO BIOTECH · ESTUDIO ORF-11</text>'
          f'<text x="140" y="440" {M} font-size="28" fill="#333">PARTICIPANTES · PERSÉFONE</text>')
    for k, n in enumerate(NOMBRES):
        y = 500 + 44 * k
        b += f'<text x="150" y="{y}" {M} font-size="28" fill="#222">{k * 42 + 1:03d}  {n}</text>'
        b += f'<rect x="520" y="{y - 20}" width="{220 + (k * 37) % 160}" height="16" fill="#b9b4a6"/>'
        if paso >= 1:
            ok = not (paso >= 2 and n == "SANZ, A.")
            col = "#1d7a3a" if ok else C.RED
            b += f'<text x="900" y="{y}" {S} font-size="30" fill="{col}" text-anchor="middle">{"✓" if ok else "✗"}</text>'
        if paso >= 2 and n == "SANZ, A.":
            b += f'<rect x="140" y="{y - 30}" width="800" height="40" fill="none" stroke="{C.RED}" stroke-width="5"/>'
    b += f'<text x="150" y="1150" {M} font-size="36" fill="#111">TOTAL: 589</text></g>'
    if paso >= 1:
        b += (f'<rect x="560" y="1700" width="440" height="{90 if paso == 1 else 150}" fill="#000" fill-opacity="0.6"/>'
              f'<text x="590" y="1760" {M} font-size="34" fill="{C.ICE}">1.er RECUENTO: 588</text>')
        if paso >= 2:
            b += f'<text x="590" y="1820" {M} font-size="34" fill="{C.ICE}">2.º RECUENTO: 588</text>'
    if paso >= 2:
        b += V.sello("FALTA 1", 540, 1290, -6, 70)
    return C._svg(b)


def capas():
    bgm = _blur(ROOT / "crucero/maestro/barco_maestro.jpg", OUT / "_bg_maestro.png")
    for n, p in (("lista", 0), ("lista2", 1), ("lista3", 2)):
        render(_lista(p), OUT / f"{n}.png")
    sanz = render(C.ficha("Dr. Abel Sanz", "Médico del Perséfone",
                          ["EN LA LISTA: sí", "EN EL PABELLÓN: no", "SITUACIÓN: desaparecido"]), OUT / "_sanz.png")
    V.componer(bgm, [sanz], OUT / "sanz.png")
    V.capa(V.vineta(), OUT / "L_vineta.png")
    render(V.svg(V.portada(11, "Están *vivos*"), V.GRAD), OUT / "L_portada.png")
    for i, (src, habla, sub, extra, kb, tr) in enumerate(SHOTS):
        if extra == "cierre":
            body = V.cierre("¿Dónde está el doctor *Sanz*?", "FINAL EL MARTES")
        else:
            body = V.barra() + (V.sub(sub) if sub else "")
            for e in filter(None, extra.split(";")):
                if e.startswith("sello:"):
                    t = e[6:]
                    body += V.sello(t, 540, 820, -6, 90 if len(t) < 8 else 60)
        render(V.svg(body, V.GRAD), OUT / f"L{i:02d}.png")


def plan():
    total = sum(weight(s[1]) for s in SHOTS)
    durs = [VOZ * weight(s[1]) / total for s in SHOTS]
    MIN = 1.25  # planos de una palabra: la voz hace pausa; suelo para leerlos
    falta = sum(MIN - d for d in durs if d < MIN)
    largos = sum(d for d in durs if d >= MIN)
    durs = [MIN if d < MIN else d - falta * d / largos for d in durs]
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
