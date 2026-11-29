"""Parte 14 · La radio (rama B ganadora en la 13: 2 votos B en IG, 0 en YT; <10 → la correcta, B)."""
CLOCK = "HORA 100 · SIN FECHA DE FIN"
HOOK_UI = "TU TÍA SE AGARRA EL PECHO.|«ES ANSIEDAD», DICEN."
DECISION_UI = "DECIDES TÚ|A) ANSIEDAD: A LA BOLSA|B) INFARTO: REPOSO Y AYUDA|COMENTA A o B"
CARD_UI = {4: "HEMORRAGIA: PRESIÓN|DIRECTA Y FIRME,|SIN SOLTAR. DESPUÉS,|REVISA EL TÉTANOS"}
SALUD = {"CARMEN": 3, "HUGO": 3, "LUIS": 3}
MOCHILA = ["+ TU TÍO", "+ RADIO", "- SECRETO", "- CASI SIN COMIDA"]
SHOTS = [
    ("01_presion", 1.0, 1.12, .5, .55, "Tiras el cinturón.", "hook"),
    ("01_presion", 1.12, 1.3, .5, .5, "Aprietas la camiseta contra el corte con las dos manos, fuerte, sin soltar.", "sub"),
    ("02_diez_min", 1.0, 1.12, .6, .4, "Diez minutos. La sangre deja de gotear.", "sub"),
    ("03_tetanos", 1.0, 1.15, .5, .5, "Mañana, a mirar lo del tétanos.", "dialogo:TÚ"),
    ("04_subis", 1.0, 1.15, .5, .6, "Lo subís a casa a oscuras. Nadie os ha visto.", "sub"),
    ("05_salon", 1.0, 1.1, .5, .6, "Hora cien.", "sub"),
    ("06_ramon_baja", 1.0, 1.15, .5, .5, "Don Ramón baja con la radio pegada a la oreja:", "sub"),
    ("07_ramon_escuchad", 1.0, 1.15, .5, .5, "Escuchad.", "dialogo:DON RAMÓN"),
    ("08_radio", 1.0, 1.15, .5, .55, "Una voz entre la estática:", "sub"),
    ("09_furgonetas", 1.0, 1.12, .4, .7, "Furgonetas sin identificar recogen personas en el polideportivo.", "dialogo:RADIO"),
    ("08_radio", 1.15, 1.3, .6, .5, "No entreguen a sus familiares.", "dialogo:RADIO"),
    ("10_tio_sofa", 1.0, 1.1, .5, .6, "Tu tío, desde el sofá:", "sub"),
    ("10_tio_sofa", 1.1, 1.25, .5, .5, "Te lo dije.", "dialogo:TÍO"),
    ("11_tia_levanta", 1.0, 1.15, .4, .55, "Tu tía se levanta de golpe. Pálida, sudando.", "alarma"),
    ("12_tia_pecho", 1.0, 1.12, .5, .6, "El puño en el pecho:", "sub"),
    ("12_tia_pecho", 1.12, 1.25, .5, .5, "Me aprieta… como si me sentaran encima.", "dialogo:TÍA"),
    ("13_brazo", 1.0, 1.15, .5, .5, "Y le baja al brazo.", "alarma"),
    ("14_bolsa", 1.0, 1.1, .5, .6, "Tu cuñado le da una bolsa de papel:", "sub"),
    ("14_bolsa", 1.1, 1.22, .55, .5, "Es ansiedad. Respira aquí dentro, que se te pasa.", "dialogo:CUÑADO"),
    ("15_nervios_corazon", 1.0, 1.15, .5, .55, "Pueden ser los nervios. O puede ser el corazón.", "sub"),
    ("16_decision", 1.0, 1.08, .3, .5, "Decides tú. A: es ansiedad, que respire en la bolsa.", "sub"),
    ("16_decision", 1.0, 1.08, .7, .5, "B: tratarlo como un posible infarto: reposo y pedir ayuda ya. Comenta A o B.", "sub"),
    ("17_radio_final", 1.0, 1.12, .5, .55, "Y la radio termina:", "sub"),
    ("17_radio_final", 1.12, 1.28, .6, .5, "Por falta de camas, los hospitales empiezan a dar altas.", "dialogo:RADIO"),
    ("18_hospital", 1.0, 1.2, .35, .6, "Tu abuela sigue allí.", "alarma"),
    ("19_final", 1.0, 1.06, .5, .5, "", "decision"),
]
