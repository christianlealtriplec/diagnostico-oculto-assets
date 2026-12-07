"""Parte 18 · La escalera (rama B ganadora en la 17: 0 votos en YT; <10 → la correcta, B)."""
CLOCK = "HORA 124 · SIN FECHA DE FIN"
HOOK_UI = "SE CAE DE LA ESCALERA.|Y EL BRAZO TIENE|UNA CURVA."
DECISION_UI = "DECIDES TÚ|A) TIRAR PARA ENDEREZARLO|B) INMOVILIZARLO COMO ESTÁ|COMENTA A o B"
CARD_UI = {3: "PASTILLAS CON RECETA:|SOLO PARA QUIEN|LAS RECIBE"}
SALUD = {"CARMEN": 3, "HUGO": 3, "LUIS": 3}
MOCHILA = ["+ GUARDIA CIVIL", "+ RADIO", "- BRAZO ROTO", "- CASI SIN COMIDA"]
SHOTS = [
    ("01_cura", 1.0, 1.12, .5, .5, "En el punto sanitario le limpian la herida,", "hook"),
    ("02_gasa", 1.0, 1.12, .5, .5, "le ponen la vacuna del tétanos", "sub"),
    ("03_tetanos", 1.0, 1.15, .5, .45, "y le dan su propio tratamiento.", "sub"),
    ("04_receta", 1.0, 1.12, .5, .45, "Las pastillas con receta son de quien las recibe.", "card"),
    ("05_guardia", 1.0, 1.12, .5, .55, "Allí, tu tío se lo cuenta todo a un guardia civil.", "sub"),
    ("06_iconos", 1.0, 1.12, .5, .5, "Furgoneta, lista, residencia.", "sub"),
    ("07_apunta", 1.0, 1.1, .5, .5, "El guardia apunta:", "sub"),
    ("07_apunta", 1.1, 1.22, .5, .45, "Esta noche les esperamos.", "dialogo:GUARDIA CIVIL"),
    ("08_hora", 1.0, 1.12, .3, .35, "Hora ciento veinticuatro.", "sub"),
    ("09_ramon", 1.0, 1.12, .5, .5, "Don Ramón acepta hacer de cebo.", "sub"),
    ("10_fachada", 1.0, 1.2, .5, .25, "Hay que tapar su ventana, que desde la calle no se vea a nadie más dentro.", "sub"),
    ("11_escalera", 1.0, 1.12, .5, .4, "Tu cuñado sube a la escalera de mano con un cartón.", "sub"),
    ("12_cruje", 1.0, 1.2, .5, .5, "Un escalón cruje.", "sub"),
    ("13_cae", 1.0, 1.12, .5, .55, "Cae de lado sobre el brazo. Grita.", "alarma"),
    ("14_curva", 1.0, 1.15, .5, .5, "El antebrazo tiene una curva que no debería tener.", "alarma"),
    ("15_tia", 1.0, 1.1, .5, .5, "Tu tía:", "sub"),
    ("15_tia", 1.1, 1.22, .5, .45, "¡Tira de él, que se coloca solo!", "dialogo:TÍA"),
    ("16_decision", 1.0, 1.08, .45, .5, "Decides tú. A: tirar del brazo para enderezarlo.", "sub"),
    ("17_ferula", 1.0, 1.1, .5, .5, "B: inmovilizarlo tal como está, con un cartón y un pañuelo. Comenta A o B.", "sub"),
    ("18_motor", 1.0, 1.12, .5, .7, "Medianoche. Un motor se para abajo.", "sub"),
    ("19_pasos", 1.0, 1.15, .5, .6, "Pasos en la escalera.", "sub"),
    ("20_llaman", 1.0, 1.2, .6, .55, "Llaman al cuarto.", "alarma"),
    ("21_final", 1.0, 1.06, .5, .5, "", "decision"),
]
