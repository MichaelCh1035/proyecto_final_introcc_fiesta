# Bitácora Individual — Semana 3
**Estudiante:** Brandon Smith Gómez Gómez (`Brandonsg10`)  
**Asignatura:** Introducción a Ciencias de la Computación — Universidad Nacional de Colombia, Sede Manizales  
**Proyecto:** Mundo *La Fiesta* (`proyecto_final_introcc_fiesta`)  
**Rama de trabajo:** `Brandonsg10`  
**Fecha:** Diciembre de 2026  

---

## 1. Trabajo realizado en la Semana 3
En esta semana cumplí con el rol de **Película e Informe** para integrar el agente **Generación 3 · detective (`g3_fiesta.py`)** dentro de la entrega del equipo:

1. **Actualización de rama:** Sincronicé mi rama personal `Brandonsg10` con `origin/semana3` (`git fetch origin` y `git merge --no-edit origin/semana3`), donde ya estaban integradas las dos reglas de poda de Emily y Michael.
2. **Nombre de G3 y película:** Cambié en `equipo/correr.py` la etiqueta de la generación 3 a `Generación 3 · detective` y su descripción a «Deduce antes de decidir y descarta las ramas que ya no tienen salida.». Ejecuté `python equipo/correr.py`, generé `equipo/fiesta_sala_nivel2.html` y en el navegador comprobé los 3 capítulos, que cada generación encontrara 1 solución, el contador de podas y el texto de la regla en cada evento de poda.
3. **Pruebas y mediciones:** Ejecuté `python semana3/probar_regla.py fiesta 3` y `python equipo/correr.py tabla` para verificar el ahorro de pasos y tropiezos en los cuatro niveles.
4. **Redacción de `equipo/INFORME.md`:** Escribí la versión preliminar del informe: el mundo (estados, decisiones como parejas `(invitado, silla)` y reglas), las 3 hojas de mi árbol del Nivel 1 con los conteos (59 nodos y 50 equis), las dos reglas de poda con sus justificaciones, los resultados del probador en el Nivel 3 y la tabla general. Después, con la revisión de Michael, agregué un ejemplo concreto del Nivel 1 en la sección 1, precisé las justificaciones de las reglas, corregí la interpretación de la tabla (la regla 2 no produjo podas en el Nivel 3 ni siquiera evaluada por separado) y escribí la sección 5 con el error real de mi hoja 2.
5. **Publicación en GitHub:** Subí `equipo/correr.py`, `equipo/INFORME.md` y `equipo/fiesta_sala_nivel2.html` a mi rama `Brandonsg10`; se integraron con el PR #16.

---

## 2. Resultados comprobados en las pruebas
Al ejecutar el probador y la tabla comparativa confirmé que las dos reglas de poda funcionan sin perder soluciones:

* **Conservación de soluciones:** G3 mantiene exactamente **1 solución** en los 4 niveles del mundo.
* **Nivel 2 (Película):** G3 baja de 289 pasos y 479 tropiezos (G2) a **44 pasos** y **44 tropiezos** gracias a **62 podas**.
* **Nivel 3 (Referencia de la guía):** G2 hacía 887 pasos y 1354 tropiezos; con **29 podas** de la Regla 1 se evitan 873 pasos y 1338 tropiezos, dejando solo **14 pasos** y **16 tropiezos**. La Regla 2 no produjo podas en este nivel.
* **Nivel 4:** Pasa de 2237 pasos y 4563 tropiezos (G2) a **161 pasos** y **355 tropiezos** con **231 podas**.

---

## 3. Registros del trabajo común (para la sustentación)
* **Explicación de las reglas:**
  * *Regla 1:* Si tras sentar a alguien queda otro invitado pendiente sin ninguna silla libre donde pueda sentarse sin romper reglas, la rama se poda de inmediato.
  * *Regla 2:* Si dos invitados pendientes quedan con exactamente la misma única silla libre como opción válida, la rama se poda porque una silla solo admite a una persona.
* **Poda elegida en `equipo/fiesta_sala_nivel2.html`:** Capítulo 3 (Generación 3 · detective), evento 2: poda de la **Regla 1**. Amparo ya está en la primera silla del lado de la pared y el agente considera sentar a Benicio en la segunda silla del lado de la pared. Esa silla toca la cabecera derecha, que es la única donde puede ir Eulalia (pidió la cabecera derecha), y Benicio y Eulalia se pelean. Después de esa decisión Eulalia no tendría ninguna silla libre compatible, así que ninguna mesa completa puede salir de ahí y la rama se descarta sin recorrerla.
* **Revisión del manual (sección 6) y `python ejemplo_cueva/correr.py`** (película `ejemplo_cueva/cueva_sala_nivel3.html`, capítulo 3, generación 3 · rastreador):
  * *Tropiezo:* evento 6, «cayó en un pozo»: Pixie pisa una casilla con pozo y `viola` rechaza el paso.
  * *Retroceso:* evento 8: después de esa caída y de una poda por aceite, Pixie ya no tiene más pasos que probar desde ahí y se devuelve por el hilo a la casilla anterior.
  * *Poda:* evento 14, «ahí hay un pozo: no da ese paso»: Pixie vuelve a estar junto al pozo donde se cayó en el evento 6. Esa caída quedó anotada en la libreta (regla 4, la caída), y como la libreta no se borra al retroceder, esta vez no da el paso.

---

## 4. Uso de IA y verificación propia
* **Herramienta:** Claude.
* **Cómo la usé:** para organizar paso a paso las tareas de la guía de la Semana 3 y de la guía de Michael, entender los mensajes de `git status` y del `merge`, revisar que mis hojas del árbol sumaran 59 nodos y 50 equis, revisar el nombre y la descripción de G3 y corregir el informe y esta bitácora según las observaciones de Michael.
* **Cómo comprobé lo que me respondió:** comparé los conteos del árbol con la última línea de `python semana2/trazar.py fiesta 1 g2` (169 eventos: 59 avanza, 50 tropieza, 59 retrocede, 1 solución); revisé con `git diff equipo/correr.py` que solo cambiara la línea de la generación 3; comparé los números del informe con la salida de `probar_regla.py` y de `correr.py tabla`; y pausé las películas en los eventos citados en la sección 3.
* **Un error de la IA:** me recomendó subir el nombre y la descripción de G3 antes de que estuvieran integradas las reglas de Emily y Michael. La guía del equipo pedía ajustarlos cuando las dos reglas estuvieran en `semana3`, y Michael me lo señaló. Desde entonces confirmo con él antes de subir algo que dependa del orden del equipo.

---

## 5. Archivos entregados en la rama `Brandonsg10`
* `equipo/correr.py`
* `equipo/fiesta_sala_nivel2.html`
* `equipo/INFORME.md`
* `equipo/bitacora_semana3_Brandonsg10.md`