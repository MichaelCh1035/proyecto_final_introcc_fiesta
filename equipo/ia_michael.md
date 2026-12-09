
# Bitácora de uso de inteligencia artificial — La Fiesta

## Información general

- **Asignatura:** Introducción a las Ciencias de la Computación.
- **Proyecto:** La Fiesta.
- **Integrante:** Michael.
- **Herramienta de IA:** ChatGPT.

## Semana 1 — Conocer el mundo

| Qué le pedí | Qué me respondió | Cómo comprobé que era correcto |
| --- | --- | --- |
| Que me explicara el funcionamiento del mundo Fiesta. | Me explicó cómo se representan los invitados, las sillas, las decisiones y las restricciones. | Revisé las funciones del mundo y analicé las opciones disponibles en los estados iniciales. |
| Que me ayudara a organizar mi predicción de los primeros cuatro eventos de G2. | Me orientó en la organización de las acciones y la justificación de cada evento. | Comparé mi predicción con la secuencia de eventos presentada en la guía del profesor. |
| Que me explicara las diferencias entre G1 y G2. | Me explicó que G1 verifica las restricciones al completar una distribución, mientras que G2 las comprueba después de cada decisión. | Comparé las mediciones de ambas generaciones y observé cómo G2 evita continuar por ramas que incumplen restricciones. |

## Semana 2 — El hilo

| Qué le pedí | Qué me respondió | Cómo comprobé que era correcto |
| --- | --- | --- |
| Que me explicara el código de la generación 2. | Me explicó la función `resolver`, la búsqueda recursiva, el caso base y la acumulación de soluciones. | Revisé el código proporcionado por el profesor y su relación con los eventos observados durante la búsqueda. |
| Que me explicara la configuración del mundo Fiesta. | Me orientó sobre las modificaciones realizadas por `semana2/preparar.py` en los archivos del equipo. | Ejecuté el programa y revisé los cambios mediante `git diff`. |
| Que me ayudara a comprender las modificaciones del ejecutor y la creación de G3. | Me explicó cómo se reutiliza el agente de segunda generación y se adapta el ejecutor al mundo Fiesta. | Revisé los archivos `correr.py`, `g3_fiesta.py` y `guion.py`. |
| Que me ayudara a organizar la documentación de las actividades de la semana 2. | Me orientó en la redacción y organización del documento Markdown. | Contrasté las explicaciones con el código y las evidencias de ejecución. |
| Que me ayudara a revisar e integrar los aportes de los compañeros. | Me orientó sobre el uso de ramas, pull requests y la actualización de `main`. | Verifiqué los archivos integrados en GitHub y actualicé mi repositorio local. |

### Predicción fallida

Pendiente de registrar los tres números utilizados en el paso 3, la predicción que falló y la explicación del error.

## Semana 3 — El detective

| Qué le pedí | Qué me respondió | Cómo comprobé que era correcto |
| --- | --- | --- |
| Que me explicara cómo preparar la infraestructura de G3. | Me explicó cómo `agregar_reglas.py` incorpora las reglas de poda al agente. | Ejecuté el programa y revisé las modificaciones de `g3_fiesta.py` mediante `git diff`. |
| Que me ayudara a formular una segunda regla de poda. | Propuso descartar una rama cuando dos invitados pendientes tienen la misma silla como única opción. | Analicé la condición y posteriormente ejecuté el probador de reglas. |
| Que me explicara por qué la segunda regla era verdadera. | Me explicó que una silla solo puede ser ocupada por una persona y que las asignaciones posteriores no pueden resolver ese conflicto dentro de la misma rama. | Analicé el caso de Eulalia y Fermín y comprobé que el probador conservaba todas las soluciones. |
| Que me orientara en la implementación de `regla_2`. | Me guio paso a paso en el uso de `aplicar`, `sillas_libres`, `viola`, los ciclos anidados y las listas. | Escribí el código progresivamente y ejecuté las pruebas correspondientes. |
| Que revisara los argumentos utilizados en `sillas_libres`. | Identificó que debía pasar `caso` como primer argumento. | Revisé la definición de la función en `mundo.py` y corregí mi implementación. |
| Que revisara el estado utilizado para probar las asignaciones. | Me explicó que cada prueba debía partir de `estado_resultante`. | Corregí el código y comprobé su funcionamiento mediante el probador. |
| Que revisara la lista de sillas únicas. | Me explicó que debía registrar una silla únicamente cuando el invitado tuviera exactamente una opción compatible. | Modifiqué la indentación e incorporé la condición `len(sillas_posibles) == 1`. |
| Que me ayudara a identificar la silla que debía guardar. | Me explicó que la variable `s` conservaba el último valor recorrido y que debía utilizar `sillas_posibles[0]`. | Corregí la selección de la silla y ejecuté las pruebas de la segunda regla. |
| Que me ayudara a interpretar los resultados del probador. | Me explicó cómo calcular los pasos y tropiezos evitados por G3. | Ejecuté `correr.py tabla` y comprobé que los resultados coincidían con las predicciones del probador. |
| Que me ayudara a documentar la segunda regla de poda. | Me ayudó a organizar la justificación, el código, las tablas y el análisis en Markdown. | Contrasté el documento con mi implementación y las capturas de ejecución. |

### Validación experimental de la segunda regla

Comandos ejecutados:

```powershell
python semana3/probar_regla.py fiesta 1 2 3 4
python equipo/correr.py tabla
```

La segunda regla conservó una solución en cada uno de los cuatro niveles y permitió evitar 148 pasos y 183 tropiezos mediante 48 podas.

### Poda seleccionada de la película

Pendiente de seleccionar un evento de poda de la película, identificar la regla que lo produjo y justificar por qué la decisión descartada no conducía a una solución.

## Semanas 4 y 5 — Guion, película e informe final

Pendiente de completar conforme se desarrollen las actividades.

## Reflexión sobre el uso de inteligencia artificial

La inteligencia artificial se utilizó como herramienta de apoyo para comprender el código, analizar el funcionamiento de las generaciones del agente, formular una regla de poda, orientar
su implementación y revisar los resultados.

Las explicaciones y recomendaciones se contrastaron con el código proporcionado por el profesor, las trazas del agente y las pruebas ejecutadas durante el proyecto.

La implementación de la segunda regla se realizó progresivamente, comprendiendo cada instrucción y corrigiendo los errores identificados durante su construcción.
