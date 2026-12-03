"""Parte 16 · La noche larga (rama B ganadora en la 15: 0 votos en YT e IG; <10 → la correcta, B)."""
CLOCK = "HORA 112 · SIN FECHA DE FIN"
HOOK_UI = "UNA FURGONETA EN EL PORTAL.|Y LA ABUELA NO PUEDE HABLAR."
DECISION_UI = "DECIDES TÚ|A) ESPERAR A MAÑANA|B) APUNTAR LA HORA Y AYUDA YA|COMENTA A o B"
CARD_UI = {4: "CONVULSIÓN:|NADA EN LA BOCA.|PROTEGE LA CABEZA,|RELOJ Y DE LADO"}
SALUD = {"CARMEN": 3, "HUGO": 3, "LUIS": 3}
MOCHILA = ["+ TU TÍO", "+ RADIO", "- FURGONETA ABAJO", "- CASI SIN COMIDA"]
SHOTS = [
    ("01_cojin", 1.0, 1.12, .4, .55, "Apartas la mesa, le pones un cojín bajo la cabeza", "hook"),
    ("01_cojin", 1.12, 1.25, .3, .5, "y nada en la boca.", "sub"),
    ("02_reloj", 1.0, 1.15, .5, .5, "Miras el reloj: dos minutos.", "sub"),
    ("03_lado", 1.0, 1.12, .5, .6, "Cuando para, le pones de lado. Respira.", "sub"),
    ("03_lado", 1.12, 1.22, .55, .6, "Se duerme agotado.", "sub"),
    ("04_furgoneta", 1.0, 1.12, .6, .8, "Los faros se paran justo delante del portal.", "alarma"),
    ("04_furgoneta", 1.12, 1.22, .45, .75, "Una furgoneta blanca, sin rótulos.", "sub"),
    ("05_motor", 1.0, 1.12, .5, .75, "Apaga el motor. Nadie baja.", "sub"),
    ("06_tio_vela", 1.0, 1.12, .6, .5, "Tu tío sopla la vela:", "sub"),
    ("06_tio_vela", 1.12, 1.25, .5, .45, "Son ellos.", "dialogo:TÍO"),
    ("07_ramon_radio", 1.0, 1.15, .5, .5, "Don Ramón, en voz baja, llama a la Guardia Civil por la radio.", "sub"),
    ("08_abuela_habla", 1.0, 1.1, .5, .5, "Hora ciento doce.", "sub"),
    ("08_abuela_habla", 1.1, 1.22, .5, .5, "Tu abuela intenta decir algo y no le sale. Arrastra las palabras.", "sub"),
    ("09_boca", 1.0, 1.15, .5, .6, "La boca se le tuerce hacia un lado.", "alarma"),
    ("10_brazos", 1.0, 1.12, .5, .55, "Le pides que levante los brazos: uno se le cae.", "alarma"),
    ("11_cunado", 1.0, 1.1, .5, .55, "Tu cuñado:", "sub"),
    ("11_cunado", 1.1, 1.22, .5, .5, "Está cansada del hospital. Que duerma y mañana vemos.", "dialogo:CUÑADO"),
    ("09_boca", 1.15, 1.3, .5, .6, "Pero eso no es cansancio.", "sub"),
    ("12_decision", 1.0, 1.08, .3, .5, "Decides tú. A: esperar a mañana.", "sub"),
    ("12b_opcion_b", 1.0, 1.12, .5, .5, "B: apuntar la hora y buscar ayuda ya. Comenta A o B.", "sub"),
    ("13_puertas", 1.0, 1.12, .6, .7, "Entonces se abren las puertas de la furgoneta.", "sub"),
    ("13_puertas", 1.12, 1.25, .7, .7, "Dos hombres miran hacia vuestra ventana.", "sub"),
    ("14_lista", 1.0, 1.2, .5, .5, "Uno lleva una lista.", "alarma"),
    ("15_final", 1.0, 1.06, .5, .5, "", "decision"),
]
