"""Capas y plan de montaje de la Parte 12 (FINAL) del crucero (vidIQ compose). Guion v3 (final adelantado)."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import crucero_v2 as V
import crucero as C
from draw import W, H, render
from crucero_p03 import weight, _blur, _inner

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "crucero" / "p12"; OUT.mkdir(parents=True, exist_ok=True)
RAW = "https://raw.githubusercontent.com/christianlealtriplec/diagnostico-oculto-assets/main/crucero/p12/"
VOZ = 70.61; COLA = 2.5
VOZ_URL = "https://assets.vidiq.com/voiceovers/4065b5e6-8066-45ac-a648-6f0f86e15b82/3098be5c-f512-4c33-a12e-be8fdb2bd07c.mp3"
_E = json.loads((ROOT / "temporadas/estado.json").read_text())["series"]["crucero"]["imagenes"]
IMG = {k: _E[k] for k in ("noa", "popa_niebla", "aerea")}
PROPIAS = ("exif", "exif2", "sanz", "tel", "lago")
AUTORES = ["RDNE Stock project", "Cottonbro studio", "M", "Matthias Groeneveld", "HÜSEYİN AVCI", "SHVETS production",
           "ibnu cipta", "Tima Miroshnichenko", "Kindel Media", "KATRIN BOLOVTSOVA", "Necip Duman", "SHEMÁ",
           "Zenia Diamond", "Patt Garciia", "Havvanur Akın"]
VID = {
 "muelle": "https://videos.pexels.com/video-files/39661168/16907265_1080_1920_50fps.mp4",
 "pabellon": "https://videos.pexels.com/video-files/7279032/7279032-hd_1080_1920_25fps.mp4",
 "movil": "https://videos.pexels.com/video-files/8810534/8810534-hd_1080_1920_24fps.mp4",
 "ojobuey": "https://videos.pexels.com/video-files/20219727/20219727-hd_1080_1920_60fps.mp4",
 "escalera": "https://videos.pexels.com/video-files/6279825/6279825-hd_1080_1920_24fps.mp4",
 "linterna": "https://videos.pexels.com/video-files/18866694/18866694-hd_1080_1920_30fps.mp4",
 "tuberias": "https://videos.pexels.com/video-files/40197522/17173489_1080_1920_30fps.mp4",
 "viejo": "https://videos.pexels.com/video-files/8860238/8860238-hd_1080_2048_25fps.mp4",
 "viejo2": "https://videos.pexels.com/video-files/8860238/8860238-hd_1080_2048_25fps.mp4",
 "botella": "https://videos.pexels.com/video-files/8166014/8166014-hd_1080_2048_25fps.mp4",
 "suero": "https://videos.pexels.com/video-files/34263157/14517212_1080_1920_30fps.mp4",
 "viales": "https://videos.pexels.com/video-files/7230311/7230311-hd_1080_1920_25fps.mp4",
 "libreta": "https://videos.pexels.com/video-files/8873342/8873342-hd_1080_1920_25fps.mp4",
 "servidores": "https://videos.pexels.com/video-files/28709421/12457750_1080_1920_30fps.mp4",
 "galeria": "https://videos.pexels.com/video-files/5545115/5545115-hd_1080_1920_30fps.mp4",
 "esposas": "https://videos.pexels.com/video-files/7773356/7773356-hd_1080_1920_30fps.mp4",
 "juzgado": "https://videos.pexels.com/video-files/6101361/6101361-hd_1080_2048_30fps.mp4",
 "visita": "https://videos.pexels.com/video-files/6130573/6130573-hd_1080_1920_30fps.mp4",
 "vibra": "https://videos.pexels.com/video-files/7822022/7822022-hd_1080_1920_30fps.mp4",
}
START = {"viejo2": 12}
KB = lambda s0, x0, y0, s1, x1, y1: {"from": {"scale": s0, "x": x0, "y": y0}, "to": {"scale": s1, "x": x1, "y": y1}}
SHOTS = [
 ("pabellon", "Lo que sabemos: están vivos, pero falta el doctor Sanz.", "Están vivos. Pero falta el doctor *Sanz*.", "", None, "cut"),
 ("movil", "La respuesta estaba en mi móvil:", "La respuesta estaba en mi *móvil*:", "", None, "fade"),
 ("muelle", "la foto mía en el muelle, la que nadie pudo hacer.", "la foto que *nadie* pudo hacer.", "marco", None, "cut"),
 ("exif", "Bellini encontró un texto escondido en los datos de la imagen:", "Un texto *escondido* en los datos de la imagen:", "", KB(1.0, .5, .5, 1.04, .5, .5), "dip_to_black"),
 ("exif2", "\"Todavía estoy aquí\".", "«Todavía estoy *aquí*.»", "", KB(1.04, .5, .5, 1.1, .5, .52), "cut"),
 ("exif2", "La cámara que la hizo era del barco.", "La cámara era del *barco*.", "", KB(1.1, .5, .62, 1.18, .5, .64), "cut"),
 ("ojobuey", "Un ojo de buey de la cubierta tres.", "Un ojo de buey de la cubierta *tres*.", "", None, "fade"),
 ("escalera", "Donde oímos los golpes.", "Donde oímos los *golpes*.", "sello:TOC · TOC · TOC", None, "cut"),
 ("linterna", "Volvimos con linternas.", "Volvimos con *linternas*.", "", None, "dip_to_black"),
 ("tuberias", "Detrás de un panel, entre tuberías:", "Detrás de un panel, entre *tuberías*:", "", None, "cut"),
 ("sanz", "Abel Sanz.", "", "", KB(1.0, .5, .45, 1.06, .5, .43), "cut"),
 ("viejo", "Barba blanca, bata azul.", "Barba *blanca*, bata *azul*.", "", None, "fade"),
 ("botella", "Dos semanas escondido, racionando agua embotellada.", "Dos semanas *escondido*, racionando agua embotellada.", "", None, "cut"),
 ("viejo2", "Deshidratado, pero vivo.", "Deshidratado, pero *vivo*.", "sello:VIVO", None, "cut"),
 ("suero", "Le pusimos un suero allí mismo.", "Un *suero* allí mismo.", "", None, "fade"),
 ("viales", "En su mochila: las muestras,", "En su mochila: las *muestras*,", "", None, "cut"),
 ("libreta", "el registro del spa y la página arrancada del diario.", "el registro del spa y la página *arrancada*.", "", None, "cut"),
 ("servidores", "Fue él quien coló las fotos reales en Memoria,", "Él coló las fotos *reales* en Memoria,", "", None, "dip_to_black"),
 ("galeria", "para que alguien tirara del hilo.", "para que alguien tirara del *hilo*.", "", None, "cut"),
 ("esposas", "Víctor Lago fue detenido dos días después.", "Víctor Lago, *detenido* dos días después.", "sello:DETENIDO", None, "dip_to_black"),
 ("juzgado", "La capitana declaró contra él.", "La capitana declaró *contra* él.", "", None, "cut"),
 ("noa", "Noa sigue sin recordarme.", "Noa sigue sin *recordarme*.", "", KB(1.0, .5, .42, 1.08, .5, .40), "fade"),
 ("visita", "Pero ya me deja sentarme a su lado.", "Pero ya me deja sentarme a su *lado*.", "", None, "fade"),
 ("popa_niebla", "Expediente cerrado.", "", "sello:EXPEDIENTE CERRADO", KB(1.0, .5, .5, 1.08, .5, .5), "dip_to_black"),
 ("vibra", "Esa noche, el móvil de Noa vibró por última vez.", "El móvil de Noa vibró por *última* vez.", "", None, "cut"),
 ("tel", "Memoria había publicado una historia más.", "Una historia *más*.", "", KB(1.0, .5, .45, 1.06, .5, .45), "cut"),
 ("lago", "Desde la cuenta de Víctor Lago.", "Desde la cuenta de *Víctor* *Lago*.", "", KB(1.0, .5, .5, 1.08, .5, .5), "cut"),
 ("aerea", "", "", "cierre", KB(1.0, .5, .5, 1.1, .5, .5), "dip_to_black"),
]
S, M = C.SANS, C.MONO


def _exif(paso):
    b = f'<rect width="{W}" height="{H}" fill="#070c0e"/>'
    b += (f'<rect x="420" y="330" width="240" height="300" fill="#1a2426" stroke="{C.ICE}" stroke-width="3"/>'
          f'<path d="M450,590 L530,470 L590,550 L620,510 L640,590 Z" fill="#3a4a4d"/><circle cx="600" cy="420" r="28" fill="#3a4a4d"/>'
          f'<text x="540" y="690" {M} font-size="30" fill="{C.MUTE}" text-anchor="middle">IMG_7114.JPG · muelle</text>')
    b += f'<rect x="60" y="760" width="960" height="520" fill="#0d1517" stroke="#2c3a3d" stroke-width="3"/>'
    b += f'<text x="90" y="830" {M} font-size="32" fill="{C.MUTE}">DATOS OCULTOS DE LA IMAGEN</text>'
    filas = [("Fecha", "18-OCT · 10:58"), ("Programa", "MEMORIA 2.3"), ("Comentario", "Todavía estoy aquí"),
             ("Cámara", "PERSÉFONE · CUB 3")]
    for k, (a, v) in enumerate(filas):
        y = 920 + 95 * k
        destacar = (paso >= 0 and a == "Comentario") or (paso >= 1 and a == "Cámara")
        col = C.RED if destacar else C.ICE
        b += f'<text x="90" y="{y}" {M} font-size="34" fill="{C.MUTE}">{a}:</text>'
        b += f'<text x="350" y="{y}" {M} font-size="36" fill="{col}">{C.esc(v)}</text>'
        if destacar:
            b += f'<rect x="75" y="{y - 46}" width="930" height="66" fill="none" stroke="{C.RED}" stroke-width="4"/>'
    return C._svg(b)


def capas():
    import subprocess
    bgm = _blur(ROOT / "crucero/maestro/barco_maestro.jpg", OUT / "_bg_maestro.png")
    render(_exif(0), OUT / "exif.png")
    render(_exif(1), OUT / "exif2.png")
    sanz = render(C.ficha("Dr. Abel Sanz", "Médico del Perséfone",
                          ["LOCALIZADO: cubierta 3", "ESTADO: deshidratado", "SITUACIÓN: vivo"]), OUT / "_sanz.png")
    V.componer(bgm, [sanz], OUT / "sanz.png")
    tel = C.notificacion("Memoria", "Nueva historia publicada", "ahora").replace("06:31", "23:58").replace(
        "viernes, 17 de octubre", "esa misma noche")
    V.componer(bgm, [render(tel, OUT / "_tel.png")], OUT / "tel.png")
    # historia de la cuenta de Lago sobre el barco maestro (sin desenfocar)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(ROOT / "crucero/maestro/barco_maestro.jpg"), "-vf",
                    f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},eq=brightness=-0.12",
                    "-frames:v", "1", "-update", "1", str(OUT / "_bg_lago.png")], check=True)
    h = render(C._svg(_inner(C.historia("victor.lago", 1, "NUEVA", total=1, actual=1))), OUT / "_lago.png")
    V.componer(OUT / "_bg_lago.png", [h], OUT / "lago.png")
    V.capa(V.vineta(), OUT / "L_vineta.png")
    render(V.svg(V.portada(12, "*Todavía* estoy aquí"), V.GRAD), OUT / "L_portada.png")
    for i, (src, habla, sub, extra, kb, tr) in enumerate(SHOTS):
        if extra == "cierre":
            body = V.cierre("Expediente *cerrado*… ¿o no?", "FIN DE LA TEMPORADA")
        else:
            body = V.barra() + (V.sub(sub) if sub else "")
            for e in filter(None, extra.split(";")):
                if e == "marco":
                    body += _inner(C.historia("noa.viaja", 11, "18-OCT", total=12, actual=12)).replace("DÍA 11 · 18-OCT", "18-OCT · 10:58")
                elif e.startswith("sello:"):
                    t = e[6:]
                    body += V.sello(t, 540, 820, -6, 90 if len(t) < 8 else (60 if len(t) < 14 else 52))
        render(V.svg(body, V.GRAD), OUT / f"L{i:02d}.png")


def plan():
    hablados = [s for s in SHOTS if s[1]]
    total = sum(weight(s[1]) for s in hablados)
    durs = [VOZ * weight(s[1]) / total for s in hablados]
    MIN = 1.25
    falta = sum(MIN - d for d in durs if d < MIN)
    largos = sum(d for d in durs if d >= MIN)
    durs = [MIN if d < MIN else d - falta * d / largos for d in durs]
    durs.append(COLA + 1.0)  # cierre: solo cola
    full = {"x": 0, "y": 0, "width": 1, "height": 1}
    scenes, overlays, t = [], [], 0.0
    overlays.append({"kind": "image", "src": RAW + "L_vineta.png", "start": 0, "duration": round(sum(durs), 2), "position": full})
    for i, ((src, habla, sub, extra, kb, tr), d) in enumerate(zip(SHOTS, durs)):
        url = RAW + f"{src}.png" if src in PROPIAS else (IMG.get(src) or VID[src])
        sc = {"source": url, "type": "image" if src in PROPIAS or src in IMG else "video", "duration": round(d, 2)}
        if sc["type"] == "image" and kb:
            sc["kenBurns"] = kb
        if src in START:
            sc["startFromSeconds"] = START[src]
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
        print(f'{src:14s} {s["duration"]}')
