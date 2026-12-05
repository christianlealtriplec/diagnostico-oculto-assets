"""Parte 17 · La farmacia (rama B ganadora en la 16: 0 votos en YT; <10 → la correcta, B)."""
CLOCK = "HORA 118 · SIN FECHA DE FIN"
HOOK_UI = "LA FARMACIA, CERRADA.|LA VECINA OFRECE|SUS PASTILLAS."
DECISION_UI = "DECIDES TÚ|A) ACEPTAR SUS PASTILLAS|B) IR AL PUNTO SANITARIO|COMENTA A o B"
CARD_UI = {4: "ICTUS: CARA, BRAZO,|HABLA. APUNTA LA HORA|Y PIDE AYUDA YA"}
SALUD = {"CARMEN": 3, "HUGO": 3, "LUIS": 3}
MOCHILA = ["+ TU TÍO", "+ RADIO", "- BRAZO INFECTADO", "- CASI SIN COMIDA"]
SHOTS = [
    ("01_hora", 1.0, 1.12, .45, .45, "Apuntas la hora: once y diez.", "hook"),
    ("02_ramon", 1.0, 1.12, .5, .5, "Don Ramón pide una ambulancia:", "sub"),
    ("02_ramon", 1.12, 1.25, .5, .45, "Posible ictus, empezó a las once y diez.", "dialogo:DON RAMÓN"),
    ("03_reloj_hospital", 1.0, 1.12, .5, .45, "Esa hora ayuda al hospital", "sub"),
    ("03_reloj_hospital", 1.12, 1.25, .6, .55, "a decidir el tratamiento.", "card"),
    ("04_luces_azules", 1.0, 1.12, .7, .6, "Las luces azules doblan la esquina.", "sub"),
    ("05_arrancan", 1.0, 1.12, .4, .8, "Los dos hombres se meten en la furgoneta y arrancan.", "sub"),
    ("06_ambulancia", 1.0, 1.12, .4, .65, "Se llevan a tu abuela al hospital.", "sub"),
    ("07_amanecer", 1.0, 1.12, .7, .35, "Hora ciento dieciocho. Amanece.", "sub"),
    ("08_tio_brazo", 1.0, 1.15, .5, .5, "A tu tío le arde el brazo:", "sub"),
    ("09_herida", 1.0, 1.15, .5, .5, "la herida está roja e hinchada.", "alarma"),
    ("10_farmacia", 1.0, 1.15, .5, .6, "La farmacia, cerrada.", "alarma"),
    ("11_vecina", 1.0, 1.12, .5, .45, "La vecina del bajo baja la voz:", "sub"),
    ("11_vecina", 1.12, 1.25, .5, .42, "A mi vecino se lo llevó la furgoneta de la residencia.", "dialogo:VECINA"),
    ("12_vecina_sobre", 1.0, 1.15, .5, .6, "Nos cobraron quinientos euros.", "dialogo:VECINA"),
    ("13_caja", 1.0, 1.1, .55, .5, "Y te ofrece una caja:", "sub"),
    ("13_caja", 1.1, 1.22, .65, .45, "Son mis antibióticos. Me sobraron. Que se tome estos.", "dialogo:VECINA"),
    ("14_cunado", 1.0, 1.12, .5, .5, "Tu cuñado:", "sub"),
    ("14_cunado", 1.12, 1.25, .55, .45, "Mejor eso que nada.", "dialogo:CUÑADO"),
    ("15_decision", 1.0, 1.08, .3, .5, "Decides tú. A: aceptar sus pastillas.", "sub"),
    ("16_punto_sanitario", 1.0, 1.12, .5, .5, "B: ir al punto sanitario a que le vean. Comenta A o B.", "sub"),
    ("17_susurro", 1.0, 1.12, .5, .45, "Antes de cerrar la puerta, la vecina susurra:", "sub"),
    ("17_susurro", 1.12, 1.25, .45, .42, "Esta noche vuelven. A por el del cuarto.", "dialogo:VECINA"),
    ("18_puerta_4a", 1.0, 1.2, .5, .6, "Don Ramón.", "alarma"),
    ("19_final", 1.0, 1.06, .5, .5, "", "decision"),
]
