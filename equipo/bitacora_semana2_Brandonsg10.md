# Bitácora Individual — Semana 2
**Estudiante:** Brandon Smith Gómez Gómez (`Brandonsg10`)  
**Asignatura:** Introducción a Ciencias de la Computación — Universidad Nacional de Colombia, Sede Manizales  
**Proyecto:** Mundo *La Fiesta* (`proyecto_final_introcc_fiesta`)  
**Rama de trabajo:** `Brandonsg10`  
**Fecha:** Diciembre de 2026  

---

## 1. Trabajo realizado en la Semana 2
Durante esta semana desarrollé el trazado y la representación completa del **árbol de búsqueda del Nivel 1 de *La Fiesta***:

1. **Ejecución de la traza (`semana2/trazar.py`):** Corrí `python semana2/trazar.py fiesta 1 g2` y obtuve el recorrido completo del Nivel 1. Partiendo del estado inicial (`{"silla": {}}`, la raíz, que no se cuenta como evento), la traza registra **169 eventos**: **59 avances**, **50 rechazos (`X`)**, **59 retrocesos** y **1 solución** en el evento 46 (59 + 50 + 59 + 1 = 169), con pila máxima 5.
2. **Elaboración del árbol de búsqueda en 3 hojas:** Dibujé y organicé la totalidad de los 169 eventos en tres hojas separadas para mantener la claridad de todas las bifurcaciones:
   * `equipo/arbol_nivel1_hoja1.jpeg`: Estado inicial, Rama 1 (12 nodos, 11 X) y Rama 2 (13 nodos, 10 X, 1 Solución en el evento 46).
   * `equipo/arbol_nivel1_hoja2.jpeg`: Rama 3 completa (eventos 73 al 114: 15 nodos de avance, 12 X).
   * `equipo/arbol_nivel1_hoja3.jpeg`: Ramas 4 y 5 completas (eventos 115 al 169: 19 nodos de avance, 17 X).


---

## 2. Predicciones y comprobación con `trazar.py`

Antes y durante la construcción del árbol, puse a prueba mi comprensión de la traza realizando tres predicciones sobre la secuencia de eventos:

### Predicción 1: Siguiente movimiento tras un retroceso (Eventos 8 $\rightarrow$ 9)
* **Contexto:** En el evento 6 se sentó a *Dámaso en la cabecera*. En el evento 7 se intentó ubicar a *Eulalia en la cabecera*, pero falló con `X`. En el evento 8 se ejecutó `retrocede`, quitando a Dámaso de la cabecera.
* **Predicción:** En el evento 9 se registrará `avanzar` ubicando a **Dámaso en la primera silla del lado de la puerta**, por ser la siguiente silla libre en el orden de recorrido.
* **Comprobación:** **Acertada.** El evento 9 registró `avanzar` con *Dámaso en la primera silla del lado de la puerta*.

### Predicción 2: Llegada al caso base y solución (Eventos 45 $\rightarrow$ 46)
* **Contexto:** En la Rama 2 (con *Amparo en la segunda silla del lado de la pared*), se logró ubicar sin romper reglas a *Benicio en la segunda silla del lado de la puerta* (ev. 39), *Clemencia en la primera silla del lado de la pared* (ev. 40), *Dámaso en la primera silla del lado de la puerta* (ev. 44) y *Eulalia en la cabecera* (ev. 45).
* **Predicción:** Como los 5 invitados ya tienen asiento y ninguna restricción fue violada, en el evento 46 se alcanzará el caso base (`mundo.completo`) y se registrará **`solucion`**.
* **Comprobación:** **Acertada.** En el evento 46 se halló la única solución del Nivel 1 (*Pared: Clemencia, Amparo; Puerta: Dámaso, Benicio; Cabecera: Eulalia*).

### Predicción 3: Rechazo inmediato por restricción de invitado (Eventos 73 $\rightarrow$ 74)
* **Contexto:** Al iniciar la Rama 3 (Hoja 2, evento 73), se ubicó a *Amparo en la cabecera* y se pasó a evaluar opciones para Benicio.
* **Predicción:** Al observar que las sillas del lado de la puerta estaban libres, supuse que en el evento 74 se avanzaría sentando a Benicio en una silla del lado de la puerta.
* **Comprobación:** **Fallida (`rechazar` / `X`).** En el evento 74 se registró rechazo (*"Benicio pidió el lado de la puerta y no quedó ahí"*). Esto confirmó que cada decisión se evalúa de inmediato con `mundo.viola(caso, nuevo)`: si el estado viola una regla, se marca rechazo y esa rama se detiene.

---

## 3. Aprendizajes clave sobre el árbol de búsqueda
Al analizar los 169 eventos y construir las tres hojas comprendí tres reglas que explican cada transición del diagrama:
1. **Orden fijo de recorrido:** Los invitados siempre se evalúan en orden alfabético.
2. **Corte en nodos de rechazo (`rechazar` / `X`):** Cada paso verifica las reglas del mundo (`if falla == ""`). Cuando ocurre un rechazo (`X`), esa rama se corta y **nunca genera hijos hacia abajo**.
3. **Retroceso (`retrocede`):** Cuando un camino se agota sin llegar a una solución, el recorrido se devuelve al último estado válido, deshace esa asignación y prueba la siguiente silla libre disponible para ese invitado.

---

## 4. Archivos entregados en la rama `Brandonsg10`
* `equipo/arbol_nivel1_hoja1.jpeg`
* `equipo/arbol_nivel1_hoja2.jpeg`
* `equipo/arbol_nivel1_hoja3.jpeg`
* `equipo/bitacora_semana2_Brandonsg10.md`