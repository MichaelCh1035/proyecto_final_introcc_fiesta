# Regla 1: Invitado sin silla (Emily)

## 1. Implicación general
**Si** después de aplicar una decisión válida queda al menos un invitado pendiente sin ninguna silla libre compatible con las pistas del caso que ya se pueden evaluar, entonces la rama actual no tiene solución y debe podarse.

## 2. Justificación
En el mundo `fiesta`, toda solución válida exige sentar a la totalidad de los invitados respetando simultáneamente las restricciones de ubicación (lado de la pared, lado de la puerta o cabecera) y las restricciones de vecindad (evitar que dos invitados que se pelean queden en sillas vecinas).

Cuando el agente evalúa sentar a un invitado en una silla libre y esa decisión no viola de inmediato ninguna pista (`mundo.viola(caso, estado_resultante) == ""`), el dominio de sillas disponibles se reduce para los demás invitados que aún faltan por ubicar. Si al revisar a cada invitado pendiente se comprueba que alguno tiene cero sillas libres compatibles con las restricciones ya activas, ninguna secuencia futura de decisiones podrá asignarle un asiento válido. Por lo tanto, podar esa rama de inmediato garantiza que nunca se descarta una solución real, a la vez que evita recorrer subárboles muertos y reduce drásticamente los pasos y tropiezos de la búsqueda.

## 3. Código propuesto (`regla_1`)
```python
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
```

## 4. Estados de prueba (Nivel 1)

* **Estado donde la búsqueda debe seguir (`regla_1` devuelve `False`):**
  * `ESTADO 1 (NO PODA): {'silla': {}} -> Decision: Amparo en la primera silla del lado de la pared -> Resultado: False`
  * **Explicación:** Partiendo de la mesa vacía (`{'silla': {}}`), sentar a Amparo en la primera silla del lado de la pared cumple sus propias restricciones y deja libres tanto la cabecera como las demás sillas de ambos lados. Al revisar a los demás invitados pendientes, todos conservan al menos una silla libre compatible con sus pistas, por lo que la búsqueda continúa.

* **Estado donde se aplica la poda (`regla_1` devuelve `True`):**
  * `ESTADO 2 (SI PODA): {'silla': {}} -> Decision: Amparo en la cabecera -> Resultado: True`
  * **Explicación:** Aunque Amparo no tiene ninguna pista que le prohíba sentarse en la cabecera (por lo que `viola()` no rechaza el movimiento directamente), la mesa solo tiene **una** cabecera y otro invitado pendiente del nivel exige ocupar precisamente ese lugar. Al asignarle la cabecera a Amparo desde el inicio, ese invitado pendiente queda con `0` sillas libres compatibles, por lo que `regla_1` detecta el bloqueo anticipado y poda toda la rama.

## 5. Mediciones obtenidas

### Salida de `py semana3/probar_regla.py fiesta 1 2 3 4`
```text
Reglas de equipo/g3_fiesta.py:
  Regla 1: un invitado pendiente queda sin ninguna silla libre compatible.
  Regla 2: dos invitados pendientes tienen la misma silla como unica opcion.

Nivel 1. La generacion 2 da 59 pasos y 50 tropiezos, y halla 1 solucion(es).
                  podas  pasos que evita tropiezos que evita   veredicto
  regla 1            15               43                 33   bien
  regla 2             0                0                  0   no se uso
  todas juntas       15               43                 33   bien

Nivel 2. La generacion 2 da 289 pasos y 479 tropiezos, y halla 1 solucion(es).
                  podas  pasos que evita tropiezos que evita   veredicto
  regla 1            62              238                424   bien
  regla 2            13               26                 45   bien
  todas juntas       62              245                435   bien

Nivel 3. La generacion 2 da 887 pasos y 1354 tropiezos, y halla 1 solucion(es).
                  podas  pasos que evita tropiezos que evita   veredicto
  regla 1            29              873               1338   bien
  regla 2             0                0                  0   no se uso
  todas juntas       29              873               1338   bien

Nivel 4. La generacion 2 da 2237 pasos y 4563 tropiezos, y halla 1 solucion(es).
                  podas  pasos que evita tropiezos que evita   veredicto
  regla 1           231             2041               4139   bien
  regla 2            35              122                138   bien
  todas juntas      231             2076               4208   bien

Ninguna regla descarto una solucion en los niveles probados.
Con todas juntas, la generacion 3 deberia dar en la tabla: pasos y tropiezos de la
generacion 2 menos los que evita, y tantas podas como las de la ultima fila.
```

### Salida de `py equipo/correr.py tabla`
```text
nivel  generacion                   soluciones    pasos  tropiezos   deduce   poda
1      Generación 1 · a ciegas               1      325        119        0      0
1      Generación 2 · con hilo               1       59         50        0      0
1      Generación 3 · sin nombre             1       16         17        0     15
2      Generación 1 · a ciegas               1     1956        719        0      0
2      Generación 2 · con hilo               1      289        479        0      0
2      Generación 3 · sin nombre             1       44         44        0     62
3      Generación 1 · a ciegas               1    13699       5039        0      0
3      Generación 2 · con hilo               1      887       1354        0      0
3      Generación 3 · sin nombre             1       14         16        0     29
4      Generación 1 · a ciegas               1   109600      40319        0      0
4      Generación 2 · con hilo               1     2237       4563        0      0
4      Generación 3 · sin nombre             1      161        355        0    231
```