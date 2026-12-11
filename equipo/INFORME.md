# Informe del equipo: fiesta

Integrantes: 

|            Nombre             |    User GitHub    |
| :---------------------------: | :---------------: |
| Maicol Andres Chizabas Pulido |   MichaelCh1035   |
|   Sebastian Bedoya Cardenas   | sebastian-bedoyac |
| Emily Sofia Cespedes Quintero |   ecespedes-jpg   |
|   Brandon Smith Gomez Gomez   |    Brandonsg10    |



## 1. El mundo

**Estado:** registro de qué invitado está sentado en qué silla en ese momento de la búsqueda. Empieza vacío: `{"silla": {}}`.

**Decisión:** una pareja `(invitado, silla)`: se sienta al siguiente invitado de la lista que aún no tiene silla en una de las sillas libres (`mundo.sillas_libres`).

**Reglas del mundo:**

1. Cada silla puede ser ocupada como máximo por un solo invitado.
2. Todos los invitados deben quedar sentados al finalizar.
3. Se respetan las restricciones del nivel: quien pidió un lugar (el lado de la pared, el lado de la puerta o una cabecera) debe quedar ahí, y quienes se pelean no pueden quedar juntos.

**Ejemplo del nivel 1.** El estado inicial es `{"silla": {}}`. La decisión `("Amparo", 0)`, «Amparo en la primera silla del lado de la pared», da el estado `{"silla": {"Amparo": 0}}`, que no rompe ninguna regla (evento 1 de la traza de G2). Después le toca a Benicio. La decisión `("Benicio", 1)`, «Benicio en la segunda silla del lado de la pared», da `{"silla": {"Amparo": 0, "Benicio": 1}}` y se rechaza por la restricción «Benicio va del lado de la puerta»: `viola` responde «Benicio pidió el lado de la puerta y no quedó ahí» (tropiezo del evento 2). En cambio, `("Benicio", 3)`, «Benicio en la segunda silla del lado de la puerta», no rompe nada y avanza (evento 4). Otra restricción aplicable es la pelea entre Benicio y Clemencia: con Benicio en esa silla, la decisión «Clemencia en la primera silla del lado de la puerta» la deja junto a él y `viola` responde «Benicio y Clemencia quedaron juntos y se pelean».
## 2. El árbol a mano

![Árbol nivel 1, hoja 1](arbol_nivel1_hoja1.jpeg)

![Árbol nivel 1, hoja 2](arbol_nivel1_hoja2.jpeg)

![Árbol nivel 1, hoja 3](arbol_nivel1_hoja3.jpeg)

Nodos sin contar la raíz: 59. Pasos de la generación 2 en el nivel 1: 59. Equis (tropiezos): 50.


## 3. Las reglas

**Regla 1 (Invitado sin silla compatible).** Si después de aplicar una decisión queda al menos un invitado pendiente para el cual ninguna de las sillas libres cumple todas las reglas del mundo (`mundo.viola(caso, nuevo) != ""` en todas las sillas disponibles), entonces la rama se poda inmediatamente porque no puede llevar a ninguna solución.

**Por qué es verdadera:** La regla simula la decisión con `mundo.aplicar` y solo actúa si la decisión simulada es válida, es decir, si no rompe ninguna regla del mundo (si la rompe, no interviene y G2 la cuenta como tropiezo). Sobre ese estado, una silla libre es compatible con un invitado pendiente si sentarlo allí no rompe ninguna regla. Toda solución que continúe desde ese estado conserva las asignaciones ya hechas, y las restricciones activas no desaparecen al añadir asignaciones: si sentar a un invitado en una silla ya rompe una regla (por ejemplo, queda junto a alguien con quien se pelea), esa violación seguirá presente en el estado completo. Además, las sillas libres solo disminuyen. Por lo tanto, un invitado que hoy no tiene ninguna silla compatible no tendrá ninguna después, y ninguna solución puede completarse desde ahí.

**Regla 2 (Dos invitados con la misma única silla compatible).** Si después de aplicar una decisión existen dos invitados pendientes distintos cuya única silla libre válida es exactamente la misma (`len(sillas_posibles) == 1` y coinciden en la misma silla), entonces la rama se poda inmediatamente.

**Por qué es verdadera:** La regla parte del mismo estado simulado (una decisión válida) y de la misma noción de silla compatible que la regla 1. Como las restricciones activas no desaparecen al añadir asignaciones y las sillas libres solo disminuyen, en cualquier solución que continúe desde ese estado cada invitado pendiente tendrá que ocupar una silla que hoy ya le es compatible. Si dos invitados distintos tienen hoy una sola silla compatible y es la misma, ambos tendrían que sentarse en ella, y una silla admite a una sola persona. Por lo tanto, ninguna solución puede completarse desde ahí.

**Resultados del probador en el nivel 3** (`python semana3/probar_regla.py fiesta 3`):

```
Reglas de equipo/g3_fiesta.py:
  Regla 1: un invitado pendiente queda sin ninguna silla libre compatible.
  Regla 2: dos invitados pendientes tienen la misma silla como unica opcion.

Nivel 3. La generacion 2 da 887 pasos y 1354 tropiezos, y halla 1 solucion(es).
                  podas  pasos que evita tropiezos que evita   veredicto
  regla 1            29              873               1338   bien
  regla 2             0                0                  0   no se uso
  todas juntas       29              873               1338   bien

Ninguna regla descarto una solucion en los niveles probados.
Con todas juntas, la generacion 3 deberia dar en la tabla: pasos y tropiezos de la
generacion 2 menos los que evita, y tantas podas como las de la ultima fila.
```
## 4. La tabla

| Nivel | Generación | Soluciones | Pasos | Tropiezos | Deduce | Poda |
|---|---|---|---|---|---|---|
| 1 | Generación 1 · a ciegas | 1 | 325 | 119 | 0 | 0 |
| 1 | Generación 2 · con hilo | 1 | 59 | 50 | 0 | 0 |
| 1 | Generación 3 · detective | 1 | 16 | 17 | 0 | 15 |
| 2 | Generación 1 · a ciegas | 1 | 1956 | 719 | 0 | 0 |
| 2 | Generación 2 · con hilo | 1 | 289 | 479 | 0 | 0 |
| 2 | Generación 3 · detective | 1 | 44 | 44 | 0 | 62 |
| 3 | Generación 1 · a ciegas | 1 | 13699 | 5039 | 0 | 0 |
| 3 | Generación 2 · con hilo | 1 | 887 | 1354 | 0 | 0 |
| 3 | Generación 3 · detective | 1 | 14 | 16 | 0 | 29 |
| 4 | Generación 1 · a ciegas | 1 | 109600 | 40319 | 0 | 0 |
| 4 | Generación 2 · con hilo | 1 | 2237 | 4563 | 0 | 0 |
| 4 | Generación 3 · detective | 1 | 161 | 355 | 0 | 231 |

En los cuatro niveles evaluados, las tres generaciones conservan una solución. Las pruebas respaldan las reglas; su corrección general se justifica mediante los argumentos anteriores. En el nivel 3, G3 baja de 887 pasos y 1354 tropiezos (G2) a 14 y 16, con 29 podas, todas de la regla 1; la regla 2 no produjo podas en ese nivel, ni siquiera evaluada por separado. En los niveles 2 y 4 la regla 2 sí produce podas por separado (13 y 35 según el probador) y, combinada con la regla 1, evita algunos pasos y tropiezos adicionales.

## 5. Lo que salió mal

En la primera versión de la hoja 2 del árbol del nivel 1 (la rama que empieza en el evento 73, «Amparo en la cabecera»), los nodos 76 («Benicio en la segunda silla del lado de la puerta») y 95 («Benicio en la primera silla del lado de la puerta») estaban dibujados colgando de las equis 74 y 75 («Benicio pidió el lado de la puerta y no quedó ahí»), como si una decisión rechazada tuviera hijos. Michael lo notó al revisar la foto: en `g2_con_hilo.py`, cuando `viola` devuelve una regla rota, el agente solo registra `rechazar` y pasa a la siguiente opción sin llamar a `buscar`, así que una equis nunca tiene hijos; las ramas solo salen de los nodos que avanzan. Brandon volvió a dibujar la hoja con 74 y 75 como hojas y con 76 y 95 colgando directamente de 73, y subió la corrección (commit `4b570bd`). En la traza de `python semana2/trazar.py fiesta 1 g2`, los eventos 74, 75, 76 y 95 aparecen con la misma sangría, un nivel debajo del 73, lo que confirma la versión corregida.
