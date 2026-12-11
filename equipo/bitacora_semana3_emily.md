
# Semana 3 - Primera regla de poda (Invitado sin silla) y análisis de G3

- Integrante: Emily Sofía Céspedes Quintero
- Usuario de GitHub: ecespedes
- Fecha: 9/12/2026
- Prueba en mi computador: Ejecutada en Windows PowerShell con `py` sobre el mundo `fiesta` (niveles 1 al 4) y sobre `ejemplo_cueva`.

## Qué hice
- Sincronicé mi rama personal `Emily` con `origin/semana3` para incorporar la base de `equipo/g3_fiesta.py` y las herramientas de validación de la semana 3.
- Analicé los tropiezos del nivel 1 de `fiesta` y diseñé la Regla 1 (*Invitado sin silla*), implementándola en `equipo/g3_fiesta.py` mediante un script de reemplazo en PowerShell.
- Verifiqué con `probar_regla.py` y `correr.py tabla` que la regla conservara la única solución en los 4 niveles y redujera pasos y tropiezos frente a la Generación 2.
- Extraje dos estados de prueba del nivel 1, un caso donde la búsqueda continúa y otro donde se ejecuta la poda, y documenté la implicación, justificación, código y mediciones en `equipo/regla1_emily.md`.
- Revisé la sección 6 de `MANUAL_PILOTO.md` y ejecuté `ejemplo_cueva/correr.py` para identificar los tres momentos clave que servirán para narrar el próximo guion.
- Restauré `equipo/g3_fiesta.py` y `equipo/tabla.txt` antes de subir mis cambios para no interferir con la integración oficial de Michael ni la tabla de Sebastián.

## Comandos y resultados que observé
- `git merge --no-edit origin/semana3`: actualizó mi rama local `Emily` con los archivos base de la semana 3 (`equipo/g3_fiesta.py` y `equipo/tabla.txt`).
- Reemplazo de `regla_1` en `equipo/g3_fiesta.py` vía PowerShell (`Get-Content` / `Set-Content` con codificación UTF-8): insertó la lógica de verificación de sillas libres compatibles por invitado pendiente.
- `py semana3/probar_regla.py fiesta 1 2 3 4`:
  - Nivel 1: `regla 1` realizó **15 podas**, evitando **43 pasos** y **33 tropiezos** (veredicto: `bien`).
  - Nivel 2: `regla 1` realizó **62 podas**, evitando **238 pasos** y **424 tropiezos**; combinada con `regla 2`, evitaron **245 pasos** y **435 tropiezos** (veredicto: `bien`).
  - Nivel 3: `regla 1` realizó **29 podas**, evitando **873 pasos** y **1338 tropiezos** (veredicto: `bien`).
  - Nivel 4: `regla 1` realizó **231 podas**, evitando **2041 pasos** y **4139 tropiezos**; combinada con `regla 2`, evitaron **2076 pasos** y **4208 tropiezos** (veredicto: `bien`).
  - Ninguna regla descartó soluciones en los cuatro niveles.
- `py equipo/correr.py tabla`: confirmó que G3 conserva **1 solución** en los 4 niveles y reduce los tropiezos de G2 de `50 -> 17` (nivel 1), `479 -> 44` (nivel 2), `1354 -> 16` (nivel 3) y `4563 -> 355` (nivel 4).
- `py -c "..."` sobre el nivel 1 de `fiesta`: permitió extraer un estado inicial donde `regla_1` devuelve `False` (no poda) y un estado intermedio donde devuelve `True` (sí poda).
- `py ejemplo_cueva/correr.py`: mostró en la película cómo se visualizan las decisiones, tropiezos, retrocesos y podas.

## Cómo interpreto el resultado
- **Funcionamiento de las dos reglas de G3:**
  - Regla 1 (Invitado sin silla): Comprueba si, después de sentar a un invitado en una silla válida, algún invitado pendiente queda con `0` sillas libres compatibles con las restricciones ya activas. Como todos los invitados deben ubicarse, esa rama no tiene salida y se poda.
  - Regla 2 (Dos invitados con la misma única silla): Comprueba si dos invitados pendientes tienen cada uno exactamente `1` silla libre válida, y ambos coinciden en la misma silla. Como dos personas no pueden ocupar el mismo puesto, esa rama también es imposible.
- **Contraejemplo de una regla falsa:** Una regla de poda es falsa cuando descarta ramas que sí conducían a una solución válida, por ejemplo, podar asumiendo que un invitado no puede sentarse en una silla par aunque ninguna pista lo prohíba. En `probar_regla.py` o `correr.py tabla`, una regla falsa se identifica de inmediato porque el conteo de soluciones cae por debajo del real (pasa de `1` a `0` en al menos un nivel).
- **Interpretación de `probar_regla.py`:** Evalúa cada regla por separado y en conjunto contra el comportamiento de G2. El criterio principal es que el veredicto sea `bien`, cero soluciones perdidas, mientras que las columnas de `podas`, `pasos que evita` y `tropiezos que evita` cuantifican cuánto trabajo innecesario ahorra cada regla y cuánto se complementan entre sí.
- **Tres momentos candidatos para el próximo guion (sección 6 de `MANUAL_PILOTO.md`):**
  1. Tropiezo (`rechazar`): Cuando el agente prueba sentar a un invitado en una silla que incumple directamente su pista de ubicación (pared, puerta o cabecera) o lo deja junto a alguien con quien se pelea, y debe rechazar esa opción al instante.
  2. Retroceso (`retroceder`): Cuando el agente agota todas las sillas válidas para el invitado actual sin poder completar la mesa y recoge el hilo para volver al invitado anterior y cambiar su asiento.
  3. Poda (`podar`): Cuando el agente evalúa sentar a un invitado en una silla que parece válida por sí sola, pero anticipa que dejaría a otro invitado pendiente sin sillas disponibles, cortando toda esa rama sin explorarla.

## Evidencia adjunta o dificultad encontrada
- **Evidencia:** El código completo de `regla_1`, su justificación, los dos estados de prueba del nivel 1 y las tablas completas de resultados quedaron guardados en `equipo/regla1_emily.md`.
- **Dificultades técnicas y solución:**
  1. En Windows PowerShell el comando `python` abría el acceso directo de Microsoft Store; se resolvió ejecutando todos los scripts con el lanzador `py`.
  2. Al editar `equipo/g3_fiesta.py` manualmente, los cambios no habían quedado guardados antes de la primera prueba; se resolvió actualizando el archivo directamente desde PowerShell con `Set-Content` y verificando que `probar_regla.py` reconociera el docstring de la Regla 1.
- **Uso de IA:** Se empleó asistencia de IA para verificar la sintaxis de los comandos en PowerShell,  y mejorar la redacción de los entregables en Markdown.