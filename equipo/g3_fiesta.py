# g3_fiesta.py  ---  generacion 3 del equipo
#
# Por ahora es una copia exacta de la generacion 2. En la semana 3 le
# agregan las reglas de su mundo, cada una escrita aqui como implicacion:
#   Regla 1. Si ..., entonces ...


# ----------------------------------------------------------------- las reglas
# Cada regla recibe el estado y una decision que TODAVIA NO se ha tomado.
# Devuelve True solo si puede asegurar que esa decision no lleva a ninguna
# solucion. Si no esta segura, devuelve False: en la duda, no se poda.
# La primera linea del docstring es la frase que sale en la pelicula.


def regla_1(mundo, caso, estado, decision):
    """Regla 1: un invitado pendiente queda sin ninguna silla libre compatible."""
    estado_resultante = mundo.aplicar(caso, estado, decision)

    if mundo.viola(caso, estado_resultante) != "":
        return False

    invitados_pendientes = []
    for p in caso["invitados"]:
        if p not in estado_resultante["silla"]:
            invitados_pendientes.append(p)

    sillas_disponibles = mundo.sillas_libres(caso, estado_resultante)

    for i in invitados_pendientes:
        sillas_posibles = []

        for s in sillas_disponibles:
            decision_prueba = (i, s)
            nuevo = mundo.aplicar(caso, estado_resultante, decision_prueba)

            if mundo.viola(caso, nuevo) == "":
                sillas_posibles.append(s)

        if len(sillas_posibles) == 0:
            return True

    return False

def regla_2(mundo, caso, estado, decision):
    """Regla 2: dos invitados pendientes tienen la misma silla como unica opcion."""

    estado_resultante=mundo.aplicar(caso,estado,decision)
    invitados_pendientes=[]

    for p in caso["invitados"]:
        if p not in estado_resultante["silla"]:
            invitados_pendientes.append(p)

    sillas_disponibles=mundo.sillas_libres(caso,estado_resultante)
    sillas_unicas=[]
    for i in invitados_pendientes:
        sillas_posibles=[]
        for s in sillas_disponibles:
            decision_prueba = (i, s)
            nuevo = mundo.aplicar(caso, estado_resultante, decision_prueba)
            falla = mundo.viola(caso, nuevo)

            if falla == "":
                sillas_posibles.append(s)
               
        if len(sillas_posibles) == 1:
            silla_unica = sillas_posibles[0]
            if silla_unica not in sillas_unicas:
                sillas_unicas.append(silla_unica)
            else:
                return True

    return False

REGLAS = [regla_1, regla_2]          # las reglas que usa el agente; para apagar una, quitenla de esta lista


def descartada(mundo, caso, estado, decision):
    """El texto de la primera regla que descarta la decision, o "" si ninguna la descarta."""
    for regla in REGLAS:
        if regla(mundo, caso, estado, decision):
            return regla.__doc__.strip().split("\n")[0]
    return ""


# ----------------------------------------------------------------- la busqueda (la de la generacion 2, con las reglas)
def resolver(mundo, caso, bit):
    """Busca todas las soluciones del caso. Devuelve cuantas hallo."""
    return buscar(mundo, caso, mundo.inicio(caso), bit)


def buscar(mundo, caso, estado, bit):
    if mundo.completo(caso, estado):                       # caso base: todo decidido y nada roto
        bit.registrar("solucion", estado, mundo.respuesta(caso, estado))
        return 1
    total = 0
    for decision in mundo.opciones(caso, estado):
        regla = descartada(mundo, caso, estado, decision)
        if regla != "":                                    # una regla asegura que por ahi no hay solucion
            bit.registrar("podar", estado, regla)
            continue
        nuevo = mundo.aplicar(caso, estado, decision)
        falla = mundo.viola(caso, nuevo)
        if falla == "":
            bit.registrar("avanzar", nuevo, mundo.decir(caso, decision))
            total = total + buscar(mundo, caso, nuevo, bit)
            bit.registrar("retroceder", estado)            # el hilo: volver a donde estaba
        else:
            bit.registrar("rechazar", nuevo, falla)
    return total
