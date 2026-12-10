# Bitácora Individual — Semana 3
**Estudiante:** Brandon Smith Gómez Gómez (`Brandonsg10`)  
**Asignatura:** Introducción a Ciencias de la Computación — Universidad Nacional de Colombia, Sede Manizales  
**Proyecto:** Mundo *La Fiesta* (`proyecto_final_introcc_fiesta`)  
**Rama de trabajo:** `Brandonsg10`  
**Fecha:** Diciembre de 2026  

---

## 1. Trabajo realizado en la Semana 3
En esta semana cumplí con el rol de **Película e Informe** para integrar el agente **Generación 3 · detective (`g3_fiesta.py`)** dentro de la entrega del equipo:

1. **Actualización de rama:** Sincronicé mi rama personal `Brandonsg10` con los avances de `origin/semana3` donde ya estaban integradas las dos reglas de poda de Emily y Michael.
2. **Verificación de `equipo/correr.py` y generación de la película:** Revisé que la etiqueta (`Generación 3 · detective`) y la descripción del nuevo agente estuvieran listas en `correr.py`, ejecuté el script y generé `equipo/fiesta_sala_nivel2.html`. En el navegador comprobé los 3 capítulos, que cada generación encontrara 1 solución, el contador de podas y el texto de la regla en cada evento de poda.
3. **Pruebas y mediciones:** Ejecuté `python semana3/probar_regla.py fiesta 3` y `python equipo/correr.py tabla` para verificar el ahorro de pasos y tropiezos en los cuatro niveles.
4. **Redacción de `equipo/INFORME.md`:** Completé las secciones del informe del equipo explicando qué es el mundo (estados, decisiones como parejas `(invitado, silla)` y reglas), integrando las 3 hojas de mi árbol del Nivel 1, documentando las dos reglas de poda con sus justificaciones, pegando los resultados del Nivel 3 y la tabla general, y describiendo el error de conexiones en nodos `X` que detectamos y corregimos en equipo.
5. **Publicación en GitHub:** Subí `equipo/INFORME.md` y `equipo/fiesta_sala_nivel2.html` a mi rama `Brandonsg10`.

---

## 2. Resultados comprobados en las pruebas
Al ejecutar el probador y la tabla comparativa confirmé que las dos reglas de poda funcionan sin perder soluciones:

* **Conservación de soluciones:** G3 mantiene exactamente **1 solución** en los 4 niveles del mundo.
* **Nivel 2 (Película):** G3 baja de 289 pasos y 479 tropiezos (G2) a **44 pasos** y **44 tropiezos** gracias a **62 podas**.
* **Nivel 3 (Referencia de la guía):** G2 hacía 887 pasos y 1354 tropiezos; con **29 podas** de la Regla 1 se evitan 873 pasos y 1338 tropiezos, dejando solo **14 pasos** y **16 tropiezos**.
* **Nivel 4:** Pasa de 2237 pasos y 4563 tropiezos (G2) a **161 pasos** y **355 tropiezos** con **231 podas**.

---

## 3. Registros del trabajo común (para la sustentación)
* **Explicación de las reglas:**
  * *Regla 1:* Si tras sentar a alguien queda otro invitado pendiente sin ninguna silla libre donde pueda sentarse sin romper reglas, la rama se poda de inmediato.
  * *Regla 2:* Si dos invitados pendientes quedan con exactamente la misma única silla libre como opción válida, la rama se poda porque una silla solo admite a una persona.
* **Poda elegida en `equipo/fiesta_sala_nivel2.html`:** [COMPLETAR: anota aquí una poda que viste en el capítulo 3 de la película, qué regla la produjo y por qué esa rama era imposible].
* **Revisión del manual (sección 6) y `python ejemplo_cueva/correr.py`:**
  * *Tropiezo:* [COMPLETAR: un momento de tropiezo que viste en ejemplo_cueva].
  * *Retroceso:* [COMPLETAR: un momento de retroceso en ejemplo_cueva].
  * *Poda:* [COMPLETAR: un momento de poda en ejemplo_cueva].

---

## 4. Uso de IA y verificación propia
* **Cómo usé la IA (Google Gemini):** La utilicé para organizar paso a paso las tareas de la guía operativa de la Semana 3, aclarar términos técnicos y revisar los estados de `git status` antes de subir los archivos a mi rama. y tambien generar esta bitacora.

---

## 5. Archivos entregados en la rama `Brandonsg10`
* `equipo/correr.py`
* `equipo/fiesta_sala_nivel2.html`
* `equipo/INFORME.md`
* `equipo/bitacora_semana3_brandon.md`