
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
| Que me ayudara a integrar la primera regla con la segunda. | Me orientó sobre la incorporación de `regla_1` en `g3_fiesta.py`, conservando `regla_2` y la lista `REGLAS`. | Revisé los cambios con `git diff` y ejecuté el probador con ambas reglas. |
| Que me ayudara a interpretar los resultados conjuntos. | Me explicó que los efectos de las reglas no se suman directamente y calculó los valores esperados de G3. | Comparé las predicciones con la tabla obtenida en los cuatro niveles. |
| Que me indicara cómo generar la tabla de resultados. | Inicialmente sugirió `--help`, pero ese argumento generó una película. Después de revisar `correr.py`, identificó el argumento `tabla`. | Ejecuté `python equipo/correr.py tabla` y comprobé que los resultados coincidían con el probador. |
| Que me ayudara a identificar los archivos que debía conservar. | Me orientó sobre cómo restaurar el HTML generado durante la prueba sin modificar el código de las reglas. | Ejecuté `git restore` sobre la película y comprobé con `git status --short` que solo quedaba modificado `g3_fiesta.py` antes de actualizar la documentación. |
| Que me ayudara a documentar la integración. | Me ayudó a organizar las nuevas secciones, las tablas comparativas y el análisis de los resultados, conservando el trabajo individual. | Revisé los resultados frente a las salidas de la terminal e incorporé las referencias a las nuevas capturas en el documento de actividades. |

### Validación experimental de la segunda regla

Comandos ejecutados:

```powershell
python semana3/probar_regla.py fiesta 1 2 3 4
python equipo/correr.py tabla
```

La segunda regla conservó una solución en cada uno de los cuatro niveles y permitió evitar 148 pasos y 183 tropiezos mediante 48 podas.

### Validación experimental de ambas reglas

Después de incorporar la primera regla desarrollada por Emily, se ejecutaron nuevamente los siguientes comandos:

```powershell
python semana3/probar_regla.py fiesta 1 2 3 4
python equipo/correr.py tabla
```

La combinación de ambas reglas conservó una solución en cada nivel y realizó 337 podas. Respecto a G2, se evitaron 3237 pasos y 6014 tropiezos, lo que corresponde a reducciones del 93,23 % y del 93,30 %, respectivamente.

Los resultados de G3 coincidieron con las predicciones del probador en los cuatro niveles. Esta comprobación corresponde a los casos evaluados y no constituye por sí sola una demostración general de la corrección de las reglas.

### Poda seleccionada de la película

Seleccioné el evento 49 de la generación 3 del nivel 2. En la traza obtenida con `python semana2/trazar.py fiesta 2 g3` aparece una poda de la segunda regla. Esta regla detecta que, después de simular una decisión válida, dos invitados pendientes tienen la misma silla libre como única opción compatible. Como una silla solo admite a una persona y las asignaciones de la rama se conservan, no es posible completar la distribución. Por eso se descarta la rama antes de avanzar. La traza confirma la regla aplicada, aunque no identifica directamente los dos invitados ni la silla concreta.

La evidencia de este evento se encuentra en `imagenes/semana4_traza_regla2.png`.

### Experimento de la regla falsa

Pendiente de comprobar y registrar la ejecución del experimento del paso 8. No se da por realizado sin su evidencia.

## Semanas 4 y 5 — Guion, película e informe final

| Qué le pedí | Qué me respondió | Cómo comprobé que era correcto |
| --- | --- | --- |
| Que me ayudara a organizar las responsabilidades de la última etapa. | Propuso dividir el trabajo entre el guion y la película, por una parte, y el informe y la validación, por otra. | Revisé la distribución de tareas y las guías del profesor antes de organizar el trabajo del equipo. |
| Que me orientara en la actualización de mi rama antes de empezar el guion. | Me explicó cómo interpretar la diferencia `0 3` entre mi rama y `origin/semana3` y cómo actualizarla mediante `git merge --ff-only`. | Revisé la salida de `git fetch origin`, el conteo de commits y el estado limpio de mi rama antes de ejecutar las herramientas de la semana 4. |
| Que me indicara cómo identificar los momentos de la película. | Me indicó utilizar `python semana4/momentos.py fiesta` para obtener los números reales de los eventos de las tres generaciones. | Ejecuté el programa y registré los avances, tropiezos, retrocesos, podas y soluciones que mostró para el nivel 2. |
| Que me ayudara a analizar la traza de G3. | Me explicó la relación entre los 195 eventos, los avances, tropiezos, retrocesos, podas y la solución. | Ejecuté `python semana2/trazar.py fiesta 2 g3` y comprobé que los 44 avances, 44 tropiezos, 44 retrocesos, 62 podas y una solución suman 195 eventos. |
| Que me ayudara a localizar la segunda regla de poda dentro de la ejecución conjunta. | Identificó los eventos 49, 53, 76, 124, 126, 155 y 191 y explicó por qué las podas individuales no se suman directamente. | Revisé la traza y comprobé que siete eventos corresponden a la segunda regla y que las otras 55 podas corresponden a la primera. |
| Que me ayudara a comparar las generaciones y seleccionar los momentos del guion. | Propuso diez intervenciones distribuidas en tres capítulos, utilizando eventos reales y evitando eventos de G1 que no aparecen en la película. | Contrasté los números de los eventos con `momentos.py` y la traza de G3. Comprobé que G1 muestra 1300 de sus 4632 eventos y que G2 y G3 encuentran la misma solución en los eventos 368 y 86, respectivamente. |
| Que me ayudara a redactar e implementar el guion del narrador. | Propuso las diez frases en segunda persona y el código de `guion.py`, conservando `NIVEL = 2` y la estructura de tuplas del profesor. | Guardé el código, ejecuté `python semana4/revisar_guion.py fiesta` y comprobé que reconocía las diez intervenciones sin advertencias `OJO`. Revisé también la modificación con `git diff -- equipo/guion.py`. |
| Que me explicara por qué el revisor encontraba tres audios antes de que Emily generara las voces. | Me indicó que el programa comprueba la existencia de archivos con nombres coincidentes, pero no verifica el contenido de los audios. Señaló que podrían ser voces anteriores de la cueva. | Revisé la salida del revisor: tres archivos de inicio aparecían como existentes y siete como faltantes. El contenido de esos tres audios todavía no se ha comprobado; se deberán reemplazar con la narración definitiva. |
| Que me indicara los comandos para obtener las evidencias de los eventos 49 y 86. | Me propuso filtrar la traza con `Select-String` y mostrar ocho eventos anteriores y posteriores a cada coincidencia. | Guardé las cuatro capturas de las ejecuciones y comprobé sus nombres con `Get-ChildItem equipo/imagenes/semana4* -Name`. |
| Que me ayudara a documentar las actividades de las semanas 4 y 5. | Organizó los comandos, resultados, selección del guion, validación y referencias relativas a las imágenes en un documento Markdown. | Revisé el documento `actividades_semana4y5_michael.md` y confirmé los nombres de las evidencias guardadas en la carpeta `imagenes`. |

### Validación del guion

Comandos ejecutados:

```powershell
python semana4/momentos.py fiesta
python semana2/trazar.py fiesta 2 g3
python semana4/revisar_guion.py fiesta
```

El guion contiene diez intervenciones: tres para G1, tres para G2 y cuatro para G3. Los eventos seleccionados existen y el revisor no mostró advertencias. Las dos reglas de poda se explican en los eventos 2 y 49 de G3, respectivamente. La validación del guion escrito no equivale a la validación de la narración sonora: los audios definitivos y la reproducción de la película todavía están pendientes.

Las evidencias se encuentran en `imagenes/semana4_momentos.png`, `imagenes/semana4_traza_regla2.png`, `imagenes/semana4_traza_solucion.png` e `imagenes/semana4_validacion_guion.png`.

### Actividades pendientes de cierre

Queda pendiente publicar e integrar el guion y sus evidencias, entregarlo a Emily, comprobar los audios y la película definitiva, revisar la entrega consolidada y participar en el ensayo de sustentación. Estos registros se completarán cuando se realicen las actividades.

## Reflexión sobre el uso de inteligencia artificial

La inteligencia artificial se utilizó como herramienta de apoyo para comprender el código, analizar el funcionamiento de las generaciones del agente, formular una regla de poda, orientar
su implementación y revisar los resultados.

Las explicaciones y recomendaciones se contrastaron con el código proporcionado por el profesor, las trazas del agente y las pruebas ejecutadas durante el proyecto.

La implementación de la segunda regla se realizó progresivamente, comprendiendo cada instrucción y corrigiendo los errores identificados durante su construcción.

Durante la integración, la inteligencia artificial también sirvió de apoyo para interpretar las pruebas conjuntas, revisar los cambios del repositorio y organizar la documentación. Las recomendaciones se verificaron mediante la ejecución de los programas y la revisión de sus resultados.

En las semanas 4 y 5 utilicé la IA para interpretar los eventos de la búsqueda, comparar las generaciones y elaborar el guion. Las frases propuestas se verificaron con las trazas y el revisor del profesor, en lugar de asumir que los números de los eventos eran correctos. También distinguí entre la comprobación automática de la existencia de audios y la revisión de su contenido, que todavía está pendiente.
