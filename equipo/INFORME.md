# Informe del equipo: fiesta

Integrantes: 

|            Nombre             |    User GitHub    |
| :---------------------------: | :---------------: |
| Maicol Andres Chizabas Pulido |   MichaelCh1035   |
|   Sebastian Bedoya Cardenas   | sebastian-bedoyac |
| Emily Sofia Cespedes Quintero |   ecespedes-jpg   |
|   Brandon Smith Gomez Gomez   |    Brandonsg10    |


## 1. El mundo

Estado: Es un registro que almacena las asignaciones parciales o totales de qué invitado está sentado en qué silla hasta ese momento de la búsqueda. Inicia vacío (`{"silla": {}}`).
Decisión: Es una pareja `(invitado, silla)` que consiste en sentar a uno de los invitados que aún no tienen asiento en una de las sillas disponibles (`mundo.sillas_libres`).
Reglas del mundo:
  1. Cada silla puede ser ocupada como máximo por un solo invitado.
  2. Todos los invitados del caso deben quedar sentados al finalizar (ningún invitado puede quedarse sin silla).
  3. Se deben respetar las restricciones individuales y de convivencia definidas en cada nivel (por ejemplo, invitados que exigen un sector específico como lado de la pared, lado de la puerta o cabecera, e invitados que no pueden sentarse juntos porque se pelean).

## 2. El árbol a mano

![Árbol nivel 1, hoja 1](arbol_nivel1_hoja1.jpeg)

![Árbol nivel 1, hoja 2](arbol_nivel1_hoja2.jpeg)

![Árbol nivel 1, hoja 3](arbol_nivel1_hoja3.jpeg)

Nodos sin contar la raíz: 59. Pasos de la generación 2 en el nivel 1: 59. Equis (tropiezos): 50.

## 3. Las reglas

Regla 1 (Invitado sin silla compatible). Si después de aplicar una decisión queda al menos un invitado pendiente para el cual ninguna de las sillas libres cumple todas las reglas del mundo (`mundo.viola(caso, nuevo) != ""` en todas las sillas disponibles), entonces la rama se poda inmediatamente porque no puede llevar a ninguna solución.

Por qué es verdadera: En toda solución válida del mundo, todos los invitados deben quedar ubicados sin violar restricciones. Como las decisiones siguientes dentro de una rama solo ocupan más sillas y nunca deshacen asignaciones previas hacia adelante, un invitado que ya tiene cero sillas válidas jamás podrá ubicarse más adelante. Por lo tanto, descartar la rama no elimina ninguna solución real.

Regla 2 (Dos invitados con la misma única silla compatible). Si después de aplicar una decisión existen dos invitados pendientes distintos cuya única silla libre válida es exactamente la misma (`len(sillas_posibles) == 1` y coinciden en la misma silla), entonces la rama se poda inmediatamente.

Por qué es verdadera: Cada silla admite como máximo a una persona y ambos invitados pendientes están obligados a ocupar esa misma silla para no violar las reglas del mundo. Como no es posible sentar a dos invitados en la misma silla ni liberar sillas ya ocupadas sin retroceder, al menos uno de los dos quedará sin ubicación válida y la rama nunca alcanzará una solución.

Resultados del probador en el Nivel 3 (`python semana3/probar_regla.py fiesta 3`):

Reglas de equipo/g3_fiesta.py:
  Regla 1: un invitado pendiente queda sin ninguna silla libre compatible.
  Regla 2: dos invitados pendientes tienen la misma silla como unica opcion.

Nivel 3. La generacion 2 da 887 pasos y 1354 tropiezos, y halla 1 solucion(es).
            podas  pasos que evita  tropiezos que evita   veredicto
  regla 1      29              873                 1338   bien
  regla 2       0                0                    0   no se uso
  todas juntas 29              873                 1338   bien

Ninguna regla descarto una solucion en los niveles probados.
Con todas juntas, la generacion 3 deberia dar en la tabla: pasos y tropiezos de la
generacion 2 menos los que evita, y tantas podas como las de la ultima fila.

## 4. La tabla

nivel  generacion                   soluciones    pasos  tropiezos   deduce   poda
1      Generación 1 · a ciegas               1      325        119        0      0
1      Generación 2 · con hilo               1       59         50        0      0
1      Generación 3 · detective              1       16         17        0     15
2      Generación 1 · a ciegas               1     1956        719        0      0
2      Generación 2 · con hilo               1      289        479        0      0
2      Generación 3 · detective              1       44         44        0     62
3      Generación 1 · a ciegas               1    13699       5039        0      0
3      Generación 2 · con hilo               1      887       1354        0      0
3      Generación 3 · detective              1       14         16        0     29
4      Generación 1 · a ciegas               1   109600      40319        0      0
4      Generación 2 · con hilo               1     2237       4563        0      0
4      Generación 3 · detective              1      161        355        0    231

En los cuatro niveles del mundo, la Generación 3 · detective conserva exactamente 1 solución igual que G1 y G2, demostrando que las reglas de poda son verdaderas y nunca descartan ramas con solución.

En el Nivel 1, G3 baja de 59 pasos y 50 tropiezos (G2) a 16 pasos y 17 tropiezos mediante 15 podas.

En el Nivel 2 (nivel de la película), G3 baja de 289 pasos y 479 tropiezos (G2) a 44 pasos y 44 tropiezos gracias a 62 podas.

En el Nivel 3, G2 requería 887 pasos y 1354 tropiezos; con 29 podas de la Regla 1 se evitan 873 pasos y 1338 tropiezos, dejando apenas 14 pasos y 16 tropiezos. En este nivel particular la Regla 2 marca 0 podas porque la Regla 1 ya detecta y corta esas ramas imposibles en pasos anteriores antes de llegar al conflicto de silla única.

En el Nivel 4, el impacto es aún mayor: pasa de 2237 pasos y 4563 tropiezos (G2) a 161 pasos y 355 tropiezos con 231 podas.

## 5. Lo que salió mal

Un error real del equipo, cómo lo detectaron y cómo lo corrigieron.
