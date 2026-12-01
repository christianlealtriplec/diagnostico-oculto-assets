"""Parte 15 · Carmen vuelve (rama B ganadora en la 14: 2 votos B en IG, 0 en YT; <10 → la correcta, B)."""
CLOCK = "HORA 106 · SIN FECHA DE FIN"
HOOK_UI = "HUGO ARDE DE FIEBRE.|Y EMPIEZA A CONVULSIONAR."
DECISION_UI = "DECIDES TÚ|A) SUJETAR + CUCHARA|B) CABEZA, RELOJ, DE LADO|COMENTA A o B"
CARD_UI = {5: "DOLOR EN EL PECHO:|TRÁTALO COMO INFARTO.|REPOSO Y PIDE|AYUDA YA"}
SALUD = {"CARMEN": 3, "HUGO": 3, "LUIS": 3}
MOCHILA = ["+ ABUELA", "+ RADIO", "- SECRETO", "- CASI SIN COMIDA"]
SHOTS = [
    ("01_sientas", 1.0, 1.12, .5, .55, "La sientas en el sofá, quieta.", "hook"),
    ("01_sientas", 1.12, 1.25, .5, .5, "Nada de bolsa, nada de andar.", "sub"),
    ("02_ramon_radio", 1.0, 1.15, .5, .5, "Don Ramón pide ayuda por la radio.", "sub"),
    ("03_ambulancia", 1.0, 1.1, .5, .7, "Veinte minutos después, una ambulancia de Protección Civil", "sub"),
    ("03_ambulancia", 1.1, 1.22, .4, .75, "se lleva a tu tía.", "sub"),
    ("04_abuela_baja", 1.0, 1.15, .3, .55, "Y de esa misma ambulancia baja alguien: tu abuela.", "sub"),
    ("05_alta", 1.0, 1.1, .5, .5, "Hora ciento seis.", "sub"),
    ("05_alta", 1.1, 1.25, .5, .45, "Me han dado el alta. No hay camas.", "dialogo:CARMEN"),
    ("06_bombona", 1.0, 1.15, .5, .4, "Le conectas la bombona", "sub"),
    ("07_mano", 1.0, 1.15, .5, .55, "y te agarra la mano:", "sub"),
    ("08_abuela_cerca", 1.0, 1.12, .5, .5, "En el hospital, un hombre me preguntó la dirección.", "dialogo:CARMEN"),
    ("09_hombre_hospital", 1.0, 1.18, .65, .45, "Para un traslado, dijo.", "dialogo:CARMEN"),
    ("10_tio_blanco", 1.0, 1.15, .5, .5, "Tu tío se queda blanco.", "sub"),
    ("11_hugo_fiebre", 1.0, 1.15, .65, .5, "Hugo, pegado a ella, arde de fiebre.", "sub"),
    ("12_rigido", 1.0, 1.12, .4, .5, "De repente, se pone rígido.", "alarma"),
    ("13_sacudidas", 1.0, 1.12, .4, .5, "Brazos y piernas dan sacudidas.", "alarma"),
    ("14_ojos", 1.0, 1.2, .5, .45, "Los ojos en blanco.", "sub"),
    ("15_cuchara", 1.0, 1.1, .5, .55, "Tu cuñado:", "sub"),
    ("15_cuchara", 1.1, 1.22, .5, .5, "¡Que se muerde la lengua! ¡Métele una cuchara!", "dialogo:CUÑADO"),
    ("16_decision", 1.0, 1.08, .3, .5, "Decides tú. A: sujetarle fuerte y meterle algo en la boca.", "sub"),
    ("16_decision", 1.0, 1.08, .7, .5, "B: apartar todo, protegerle la cabeza, nada en la boca,", "sub"),
    ("16b_opcion_b", 1.0, 1.12, .5, .45, "mirar el reloj y, cuando pare, ponerle de lado. Comenta A o B.", "sub"),
    ("17_faros", 1.0, 1.12, .5, .6, "Por la ventana, unos faros recorren la calle. Despacio.", "sub"),
    ("17_faros", 1.12, 1.25, .7, .6, "Como si buscaran un número.", "alarma"),
    ("18_final", 1.0, 1.06, .5, .5, "", "decision"),
]
