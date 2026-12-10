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

(Peguen aquí equipo/tabla.txt y escriban qué muestran los números.)

## 5. Lo que salió mal

Un error real del equipo, cómo lo detectaron y cómo lo corrigieron.
