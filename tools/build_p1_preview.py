"""Monta la Parte 1 (vista previa sin voz) con fundidos suaves entre planos."""
import sys, pathlib, subprocess, html
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from draw import W, H, ui, render

ROOT = pathlib.Path(__file__).resolve().parent.parent
SC = ROOT / "t1" / "p1"
TMP = pathlib.Path("/tmp/do_build")
TMP.mkdir(parents=True, exist_ok=True)
CPS = 12.3   # caracteres por segundo de la voz
XF = 0.35    # duración del fundido
CLOCK = "HORA 00 / 72"
FINAL = ROOT / "t1" / "p1" / "p1_preview_sin_voz.mp4"
MOCHILA = None  # p. ej. ["+ VELAS", "+ PILAS", "- SIN AGUA"]: recuadro fijo arriba a la derecha
SALUD = None  # p. ej. {"CARMEN": 3, "HUGO": 3, "LUIS": 2}: marcador fijo de corazones (0–3)
LABEL = None  # p. ej. "PARTE 08": etiqueta bajo el gancho (portada)

# (escena, zoom inicial, zoom final, foco x, foco y, texto, tipo)
SHOTS = [
    ("05_abuela_cara", 1.0, 1.10, .40, .45, "TU ABUELA RESPIRA CON|UNA MÁQUINA. Y SE APAGÓ.", "hook"),
    ("09_salon", 1.0, 1.08, .5, .6, "Son las nueve de la noche.", "sub"),
    ("09_salon", 1.35, 1.5, .25, .35, "Se va la luz.", "sub"),
    ("01_apagon", 1.0, 1.08, .5, .4, "No en tu casa: en toda España.", "sub"),
    ("02_sin_servicio", 1.0, 1.12, .5, .4, "El móvil, sin cobertura.", "sub"),
    ("10_calle", 1.0, 1.1, .5, .6, "La calle, a oscuras.", "sub"),
    ("01_apagon", 1.3, 1.45, .7, .3, "Y entonces lo oyes: el silencio.", "sub"),
    ("11_puerta_3b", 1.0, 1.1, .5, .3, "En el tercero,", "sub"),
    ("06_maquina_off", 1.0, 1.08, .5, .45, "la máquina de oxígeno de tu abuela Carmen", "sub"),
    ("06_maquina_off", 1.45, 1.6, .45, .3, "ha dejado de sonar.", "sub"),
    ("03_escalera", 1.0, 1.15, .5, .55, "Subes con la linterna del móvil.", "sub"),
    ("04_abuela_plano", 1.0, 1.08, .45, .5, "Está sentada en la cama,", "sub"),
    ("05_abuela_cara", 1.15, 1.3, .38, .5, "respirando rápido,", "sub"),
    ("05_abuela_cara", 1.7, 1.9, .33, .58, "los labios empiezan a ponerse grises.", "sub"),
    ("04_abuela_plano", 1.25, 1.35, .6, .5, "Sus pulmones necesitan ese oxígeno.", "sub"),
    ("12_enchufe", 1.0, 1.12, .5, .45, "Y la máquina va enchufada a la pared.", "sub"),
    ("13_armario", 1.0, 1.08, .5, .5, "Buscas, piensas… y en el armario", "sub"),
    ("07_botella", 1.0, 1.08, .5, .5, "ves una botella metálica alta,", "sub"),
    ("07_botella", 1.5, 1.7, .45, .24, "con una ruedecita.", "sub"),
    ("08_tio_grita", 1.0, 1.08, .5, .45, "Pero tu tío te grita desde la puerta:", "sub"),
    ("08_tio_grita", 1.3, 1.45, .5, .4, "«¡Ni la toques, eso es peligroso!", "sub"),
    ("14_hueco_escalera", 1.0, 1.2, .5, .5, "Bajémosla a la calle, ahí hay más aire».", "sub"),
    ("14_hueco_escalera", 1.3, 1.6, .5, .5, "Tres pisos. A oscuras.", "sub"),
    ("05_abuela_cara", 1.3, 1.42, .45, .45, "Con una mujer de ochenta años que no puede respirar.", "sub"),
    ("13_armario", 1.2, 1.3, .55, .65, "OXÍGENO EN CASA:|TEN SIEMPRE UNA|BOTELLA DE RESERVA", "card"),
    ("15_decision", 1.0, 1.04, .5, .5, "DECIDES TÚ|A) ABRO LA BOTELLA|B) LA BAJAMOS A LA CALLE|COMENTA A o B", "decision"),
]


def ui_png(i, text, kind):
    t = html.escape(text, quote=False)
    if kind == "hook":
        foot = ('<text x="540" y="1830" font-family="DejaVu Sans" font-size="30" fill="#fff" '
                'stroke="#000" stroke-width="6" paint-order="stroke" text-anchor="middle">Ficción con fines educativos</text>')
        body = ui(hook=t)
        if LABEL:
            y = 215 + 70 + 72 * len(t.split("|")) + 30
            body += (f'<rect x="290" y="{y}" width="500" height="84" rx="14" fill="#000" fill-opacity="0.85"/>'
                     f'<text x="540" y="{y+58}" font-family="DejaVu Sans" font-weight="bold" font-size="46" fill="#ffd400" '
                     f'text-anchor="middle">{html.escape(LABEL)}</text>')
        # con 4 objetos la mochila llega más abajo que el gancho: bajarlo para que no se solapen
        off = max(0, 92 + 52 + 34 * len(MOCHILA or []) + 15 - 215)
        if off:
            body = f'<g transform="translate(0 {off})">{body}</g>'
        body += foot
    elif kind == "card":
        body = ui(card=t)
    elif kind == "decision":
        l = t.split("|")
        body = ui() + '<rect x="60" y="1220" width="960" height="430" rx="16" fill="#000" fill-opacity="0.85"/>'
        cols = ["#ffd400", "#3fd27a", "#ff3b30", "#fff"]
        body += "".join(f'<text x="540" y="{1310+95*k}" font-family="DejaVu Sans" font-weight="bold" font-size="{60 if k == 0 else 52}" '
                        f'fill="{cols[k]}" text-anchor="middle">{x}</text>' for k, x in enumerate(l))
    elif kind.startswith("dialogo:"):
        body = bubble(kind.split(":", 1)[1], t)
    else:  # sub y alarma
        body = ui(sub=t)
    return render(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{body}</svg>', TMP / f"ui_{i:02d}.png")


def heart(x, y, on, s=1.0):
    d = (f"M{x},{y+6*s} C{x},{y-2*s} {x-13*s},{y-2*s} {x-13*s},{y+7*s} C{x-13*s},{y+14*s} {x-4*s},{y+19*s} {x},{y+24*s} "
         f"C{x+4*s},{y+19*s} {x+13*s},{y+14*s} {x+13*s},{y+7*s} C{x+13*s},{y-2*s} {x},{y-2*s} {x},{y+6*s} Z")
    return (f'<path d="{d}" fill="#ff2d2d" stroke="#000" stroke-width="2"/>' if on else
            f'<path d="{d}" fill="#2a2a2a" fill-opacity="0.8" stroke="#888" stroke-width="2"/>')


def hud(salud):
    if not salud:
        return ""
    rows = list(salud.items())
    out = f'<rect x="24" y="92" width="290" height="{12 + 34 * len(rows)}" rx="12" fill="#000" fill-opacity="0.6"/>'
    for i, (name, v) in enumerate(rows):
        y = 100 + 34 * i
        out += f'<text x="40" y="{y + 24}" font-family="DejaVu Sans" font-weight="bold" font-size="23" fill="#fff">{html.escape(name)}</text>'
        out += "".join(heart(204 + 36 * k, y + 4, k < v, 0.98) for k in range(3))
    return out


VOZ_COL = {"CARMEN": "#ff8fa3", "ABUELA": "#ff8fa3", "HUGO": "#6ec6ff", "LUIS": "#7ee081", "CUÑADO": "#ffb347",
           "MADRE": "#d7a6ff", "TU MADRE": "#d7a6ff", "TÍA": "#ffd400", "TU TÍA": "#ffd400", "RAMÓN": "#cfcfcf",
           "DON RAMÓN": "#cfcfcf", "TÚ": "#ffffff", "RADIO": "#ff3b30", "MEGÁFONO": "#ff3b30", "PROTECCIÓN CIVIL": "#ff9500", "MUJER DE LUIS": "#f5b971",
           "VOLUNTARIO": "#ff9500", "GUARDIA CIVIL": "#5fd35f", "SEÑOR": "#9fd4ff", "SEÑORA": "#e0a84a"}


def bubble(name, text):
    """Bocadillo de diálogo: caja blanca con texto negro y etiqueta con el nombre de quien habla."""
    lines, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > 26:
            lines.append(cur); cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    h = 50 + 64 * len(lines)
    y = 1420 - 32 * (len(lines) - 1)
    col = VOZ_COL.get(name.upper(), "#ffd400")
    out = (f'<path d="M180,{y} L220,{y - 46} L260,{y} Z" fill="#fff"/>'
           f'<rect x="70" y="{y}" width="940" height="{h}" rx="28" fill="#fff" stroke="#000" stroke-width="4"/>'
           f'<rect x="100" y="{y - 30}" width="{40 + 26 * len(name)}" height="56" rx="12" fill="{col}" stroke="#000" stroke-width="3"/>'
           f'<text x="{120}" y="{y + 10}" font-family="DejaVu Sans" font-weight="bold" font-size="34" fill="#000">{html.escape(name.upper())}</text>')
    out += "".join(f'<text x="540" y="{y + 78 + 64 * i}" font-family="DejaVu Sans" font-weight="bold" font-size="50" fill="#111" '
                   f'text-anchor="middle">{l}</text>' for i, l in enumerate(lines))
    return out


def mochila(items):
    if not items:
        return ""
    out = f'<rect x="766" y="92" width="290" height="{52 + 34 * len(items)}" rx="12" fill="#000" fill-opacity="0.6"/>'
    out += '<text x="911" y="126" font-family="DejaVu Sans" font-weight="bold" font-size="22" fill="#ffd400" text-anchor="middle">MOCHILA</text>'
    for i, it in enumerate(items):
        good = not it.strip().startswith(("-", "−"))
        out += (f'<text x="784" y="{162 + 34 * i}" font-family="DejaVu Sans" font-weight="bold" font-size="23" '
                f'fill="{"#7ee081" if good else "#ff6b61"}">{html.escape(it.strip())}</text>')
    return out


def dur(text, kind):
    if kind == "hook":
        return 3.2
    if kind in ("card", "decision"):
        return 4.0
    return max(1.9, len(text) / CPS + 0.25)


def ease(z0, z1, n):
    # zoom con aceleración suave (ease-in-out)
    return f"{z0}+({z1}-{z0})*(0.5-0.5*cos(PI*on/{n}))"


def build():
    clips, durs = [], []
    for i, (sc, z0, z1, fx, fy, text, kind) in enumerate(SHOTS):
        d = dur(text.replace("|", " "), kind) + XF
        n = int(d * 30)
        u = ui_png(i, text, kind)
        out = TMP / f"shot_{i:02d}.mp4"
        # «alarma»: temblor de cámara los primeros 0,6 s + destello rojo (momentos de golpe/peligro)
        jx = "+18*sin(on*2.7)*lt(on,18)" if kind == "alarma" else ""
        jy = "+14*cos(on*3.1)*lt(on,18)" if kind == "alarma" else ""
        flash = ",drawbox=x=0:y=0:w=iw:h=ih:color=red@0.32:t=fill:enable='lt(t,0.22)'" if kind == "alarma" else ""
        vf = (f"[0:v]scale=2160:3840,zoompan=z='{ease(z0, z1, n)}':x='(iw-iw/zoom)*{fx}{jx}':y='(ih-ih/zoom)*{fy}{jy}':d={n}:s={W}x{H}:fps=30{flash}[bg];"
              f"[1:v]format=rgba,{'' if i == 0 else 'fade=in:st=0:d=0.12:alpha=1,'}fade=out:st={d - XF - 0.05:.2f}:d=0.05:alpha=1[ui];[bg][ui]overlay=0:0,format=yuv420p")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(SC / f"{sc}.png"), "-loop", "1", "-i", str(u),
                        "-filter_complex", vf, "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(out)], check=True)
        clips.append(out); durs.append(n / 30)
    # cadena de fundidos
    inputs, fc, prev, off = [], [], "[0:v]", 0.0
    for c in clips:
        inputs += ["-i", str(c)]
    for k in range(1, len(clips)):
        off += durs[k - 1] - XF
        lab = f"[v{k}]"
        fc.append(f"{prev}[{k}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}{lab}")
        prev = lab
    final = FINAL
    clock = render(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{ui(clock=CLOCK)}{hud(SALUD)}{mochila(MOCHILA)}</svg>', TMP / "clock.png")
    inputs += ["-i", str(clock)]
    fc.append(f"{prev}[{len(clips)}:v]overlay=0:0[out]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[out]",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(final)], check=True)
    return final


if __name__ == "__main__":
    f = build()
    print(f, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                            capture_output=True, text=True).stdout.strip())
