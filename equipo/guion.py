
# guion.py --- lo que dice el narrador de la pelicula
# Mundo Fiesta - Semanas 4 y 5

NIVEL = 2

GUION = [
    # Capitulo 1: Generacion 1 - A ciegas

    (1, 0,
     "Bienvenido a la fiesta. Tu mision es sentar a los seis invitados "
     "respetando sus peticiones y evitando peleas. Por ahora, comprobaras "
     "las restricciones al terminar."),

    (1, 7,
     "Has sentado a todos, pero Damaso y Eulalia quedaron juntos y se "
     "pelean. Descubriste demasiado tarde que esta distribucion no sirve. "
     "Tendras que retroceder."),

    (1, 1300,
     "Tu busqueda genera cuatro mil seiscientos treinta y dos eventos. "
     "Aqui solo vemos los primeros mil trescientos. Necesitas descubrir "
     "los errores mucho antes."),

    # Capitulo 2: Generacion 2 - Con hilo

    (2, 0,
     "Ahora tienes un hilo. Comprueba las restricciones despues de cada "
     "decision y, cuando una opcion falle, vuelve atras para explorar "
     "otra posibilidad."),

    (2, 5,
     "Detectaste nuevamente el conflicto entre Damaso y Eulalia, pero "
     "esta vez sin completar la mesa. Rechazar temprano evita explorar "
     "todas las continuaciones de esa decision."),

    (2, 368,
     "Encontraste una distribucion valida. Todos tienen asiento y se "
     "respetan las peticiones. Tu hilo te permite continuar explorando "
     "para comprobar si existen otras soluciones."),

    # Capitulo 3: Generacion 3 - Detective

    (3, 0,
     "Ahora eres un detective. Ademas de comprobar las restricciones, "
     "puedes anticipar si una decision dejara una rama sin solucion. "
     "Para eso tienes dos reglas de poda."),

    (3, 2,
     "Antes de avanzar, descubriste que esta decision dejaria a un "
     "invitado sin ninguna silla compatible. Puedes descartar toda la "
     "rama porque nunca conseguiras sentarlos a todos."),

    (3, 49,
     "Detectaste que dos invitados pendientes necesitan la misma silla "
     "como unica opcion. Como no pueden compartirla, sabes que esta "
     "rama no tiene solucion y puedes podarla."),

    (3, 86,
     "Encontraste la misma solucion en el evento ochenta y seis, mientras "
     "que antes necesitaste trescientos sesenta y ocho. Tus reglas "
     "permiten evitar mucha exploracion innecesaria."),
]
