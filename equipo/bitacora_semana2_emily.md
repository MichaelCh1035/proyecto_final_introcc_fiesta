# Semana 2 – El hilo: leer el agente y ponerlo a correr en su mundo

- Integrante: Emily Sofía Céspedes Quintero
- Usuario de GitHub: ecespedes
- Fecha: 25/11/2026
- Prueba en mi computador: Windows / CMD + Obsidian
## Qué hice

1. **Lectura estructural de la generación 2 (Paso 1):** Analicé línea por línea el archivo `g2_con_hilo.py` para comprender cómo el agente recorre cualquier mundo usando únicamente las funciones del contrato (`inicio`, `completo`, `opciones`, `aplicar`, `viola`, `decir` y `respuesta`). Identifiqué el caso base de la recursión, el ciclo de exploración de decisiones, el punto exacto de validación temprana,  y las cuatro únicas instrucciones `bit.registrar(...)` que construyen la bitácora de eventos.
2. **Trazado completo del nivel 1 en `fiesta` (Paso 2):** Ejecuté `semana2/trazar.py` sobre nuestro mundo para observar el árbol de búsqueda completo en consola, verificando la correspondencia entre la sangría de barras verticales (`|`), la profundidad de la pila de llamadas recursivas y los totales de referencia establecidos en el apéndice de la guía, 169 eventos, pila máxima de 5, 59 nodos de avance y 50 rechazos.
3. **Predicción controlada de eventos sin mirar la salida completa (Paso 3):** Detuve la ejecución de `trazar.py` en tres puntos de corte específicos (8, 11 y 44). En cada pausa reconstruí manualmente el estado parcial de las sillas ocupadas en la pila de recursión para predecir tanto el texto exacto del evento siguiente como la línea de código de `g2_con_hilo.py` que lo produciría, documentando dos aciertos y un error de predicción con su respectivo análisis técnico.
4. **Generación y validación de la película del nivel 2 (Paso 11 – Responsabilidad de visualización):** Tras sincronizar mi rama personal Emily, con los cambios integrados en `main` por Maicol (configuración de `correr.py`, `guion.py` y `g3_fiesta.py`), ejecuté `python3 equipo/correr.py` para compilar la animación interactiva `equipo/fiesta_sala_nivel2.html`. Abrí el archivo en el navegador para auditar la reproducción de los tres capítulos (G1, G2 y G3), validar la igualdad de métricas entre G2 y G3, y ejercitar la sustentación usando el botón **Al azar**.
## Comandos y resultados que observé

```powershell
# 1. Lectura del código fuente del agente G2 y traza completa del nivel 1
python3 semana2/leer.py g2
python3 semana2/trazar.py fiesta

# 2. Cortes de ejecución para el ejercicio de predicción (Paso 3)
python3 semana2/trazar.py fiesta 1 g2 8
python3 semana2/trazar.py fiesta 1 g2 9
python3 semana2/trazar.py fiesta 1 g2 11
python3 semana2/trazar.py fiesta 1 g2 12
python3 semana2/trazar.py fiesta 1 g2 44
python3 semana2/trazar.py fiesta 1 g2 45

# 3. Sincronización de rama personal y generación de la película del nivel 2 (Paso 11)
git status
git fetch origin
git switch emily
git merge origin/main
python3 equipo/correr.py
```

### 1. Análisis de la traza completa en `fiesta` (nivel 1)
Al finalizar la ejecución de `python3 semana2/trazar.py fiesta`, la consola entregó el siguiente resumen:
`169 eventos: 59 avanza, 50 tropieza, 59 retrocede, 1 solucion. Pila maxima: 5.`

* **Justificación de los contadores:** El número de eventos `avanza` (59) es idéntico al de eventos `retrocede` (59) porque cada llamada recursiva exitosa en la línea 24 (`total = total + buscar(...)`) abre un marco en la pila de ejecución que, sin excepción, debe cerrarse ejecutando `bit.registrar("retroceder", estado)` en la línea 25 una vez agotado su subárbol. Por su parte, la pila máxima de 5 corresponde exactamente a los cinco invitados del nivel 1 (Amparo, Benicio, Clemencia, Dámaso y Eulalia), ya que la recursión profundiza un nivel por cada persona ubicada hasta alcanzar la condición `mundo.completo(caso, estado)` en la línea 15.

### 2. Registro argumentado de las tres predicciones (Paso 3)

* **Predicción 1 — Corte en el evento 8 para anticipar el evento 9 (Acertada):**
  * Estado de la pila en el evento 8: En el evento 8 (`| | | retrocede`, **línea 25**), el agente acaba de deshacer la ubicación de Dámaso en la cabecera tras comprobar en el evento 7 que la única silla restante (`primera silla del lado de la puerta`) violaba la restricción individual de Eulalia (`Eulalia pidió la cabecera y no quedó ahí`). Al desapilar ese marco, la ejecución queda en el nivel 3 de profundidad con tres decisiones fijas: Amparo en la primera silla de la pared, Benicio en la segunda de la puerta y Clemencia en la segunda de la pared.
  * Predicción formulada: `| | | avanza Dámaso en la primera silla del lado de la puerta` — **línea 23**.
  * Comprobación y justificación: Al ejecutar hasta el evento 9, la salida coincidió exactamente. Al retomar el ciclo `for decision in mundo.opciones(caso, estado)` en la **línea 19** para Dámaso, el contrato del mundo entrega la siguiente silla desocupada (`primera silla del lado de la puerta`). Al aplicar esa decisión en la línea 20 y consultar `mundo.viola(caso, nuevo)` en la línea 21, el mundo devuelve cadena vacía (`falla == ""` en la **línea 22**) porque Dámaso no tiene restricciones propias ni entra en conflicto con los tres invitados ya sentados. En consecuencia, el flujo entra al bloque `if` y ejecuta `bit.registrar("avanzar", ...)` en la línea 23.

* **Predicción 2 — Corte en el evento 11 para anticipar el evento 12 (Fallida):**
  * Estado de la pila en el evento 11: En el evento 11 (`| | | retrocede`, **línea 25**), el agente acaba de revertir la asignación de Dámaso en la primera silla de la puerta porque, al quedar la cabecera libre para Eulalia, ambas quedaron adyacentes y se rompió la regla de enemistad (`Clemencia y Eulalia quedaron juntos y se pelean`, evento 10).
  * Predicción formulada: `| | | avanza Dámaso en la segunda silla del lado de la puerta` — línea 23.
  * Resultado real obtenido: `| | retrocede` — línea 25.
  * Por qué falló mi predicción: Mi error consistió en asumir que la segunda silla del lado de la puerta seguía disponible para Dámaso sin rastrear los marcos activos en la parte superior de la pila. Al revisar las líneas previas con menor sangría, confirmé que Benicio ya había ocupado esa misma silla desde el evento 4 (`| avanza Benicio en la segunda silla del lado de la puerta`). Dado que las cinco sillas de la mesa ya estaban o bien ocupadas en niveles superiores (`pared 1`, `puerta 2`, `pared 2`) o bien recién evaluadas y descartadas en ese subárbol (`cabecera` en el evento 6 y `puerta 1` en el evento 9), el iterador de `mundo.opciones(caso, estado)` en la línea 19 no tenía más elementos que entregar para Dámaso. Al terminar el ciclo `for`, la función ejecutó `return total` en la línea 28, devolviendo el control al nivel 2 de la pila (donde estaba ubicada Clemencia), lo que disparó inmediatamente la línea 25 (`| | retrocede`) para deshacer el asiento de Clemencia.

* **Predicción 3 — Corte en el evento 44 para anticipar el evento 45 (Acertada):**
  * Estado de la pila en el evento 44: La traza muestra cuatro niveles activos de profundidad (`| | | |`): Amparo en la segunda silla de la pared (evento 36), Benicio en la segunda de la puerta (evento 39), Clemencia en la primera de la pared (evento 40) y Dámaso recién ubicado en la primera silla del lado de la puerta (evento 44).
  * Predicción formulada: `| | | | avanza Eulalia en la cabecera` — línea 23.
  * Comprobación y justificación: Al avanzar al evento 45, la predicción se cumplió exactamente. Con cuatro sillas ocupadas, `mundo.opciones` solo ofrece la `cabecera` para Eulalia. Al evaluarla con `mundo.viola`, se satisface su requisito de sentarse en la cabecera y, a diferencia de la rama del evento 10, esta vez Clemencia está en la primera silla de la pared, en el extremo opuesto a la cabecera, evitando cualquier adyacencia conflictiva con Eulalia o Dámaso. Por ello `falla == ""` se cumple y se registra el avance en la **línea 23**, dejando todo listo para que en la siguiente llamada recursiva `mundo.completo` sea verdadero y emita la `SOLUCION` en el evento 46.

### 3. Resultados de la película del nivel 2 (`python3 equipo/correr.py`)
* Archivo generado: `equipo/fiesta_sala_nivel2.html`, estructurado en tres capítulos secuenciales: Generación 1 a ciegas, Generación 2 con hilo y Generación 3 sin nombre.
* Validación de métricas en consola y escena: Se comprobó que las tres generaciones encuentran exactamente la misma cantidad de soluciones en el nivel 2 y que los contadores de pasos y tropiezos de G2 y G3 son idénticos, con `deduce 0, poda 0`, lo cual confirma que `equipo/g3_fiesta.py` funciona correctamente como copia base de `g2_con_hilo.py` antes de incorporar reglas de poda en la Semana 3.
* Comportamiento visual y límites observados: La consola emitió el aviso esperado indicando que del capítulo de la Generación 1 solo se renderizan los primeros 1300 eventos, dado que su exploración a ciegas genera miles de pasos que harían interminable la animación, aunque los contadores de pantalla sí reflejan el total real. Al abrir el HTML en el navegador y usar los controles de reproducción y pausa con el botón **Al azar**, se verificó que los tres capítulos corren sin errores de renderizado y que la película aún no reproduce voz porque `equipo/guion.py` fue vaciado intencionalmente durante la preparación de `fiesta`.

## Cómo interpreto el resultado

El contraste entre la Generación 1 (`g1_a_ciegas.py`) y la Generación 2 (`g2_con_hilo.py`) demuestra el impacto algorítmico de mover la verificación de restricciones desde el caso base hacia el interior del ciclo de decisiones. Mientras que G1 asigna sillas a todos los invitados sin validar compatibilidad y solo llama a `mundo.viola` cuando `mundo.completo` es verdadero, desperdiciando miles de pasos en ramas que ya estaban condenadas desde el primer invitado, G2 ejecuta `falla = mundo.viola(caso, nuevo)` en la línea 21 inmediatamente después de cada `aplicar`. Cuando ocurre un conflicto parcial, G2 emite un `tropieza` sin aumentar la sangría de la pila (`|`), podando de raíz todo el subárbol descendiente. En el mundo fiesta, esta diferencia explica por qué en el nivel 3 G1 requiere 13 699 pasos mientras que G2 resuelve el mismo problema en apenas 887 pasos.

Asimismo, la visualización en `fiesta_sala_nivel2.html` permite observar físicamente el concepto de *backtracking* («el hilo»): cada vez que el personaje avanza en la sala corresponde a una llamada recursiva en la línea 24, y cada vez que retrocede sobre sus pasos corresponde a la liberación de un marco de pila en la línea 25 tras agotar las opciones de un invitado.

* **Regla propuesta para la Semana 3 (`g3_fiesta.py`):**
  > **Si** el invitado que se va a ubicar en el turno actual es Benicio y la silla candidata pertenece al lado de la pared o a la cabecera, **entonces** se debe descartar esa opción inmediatamente sin aplicarla ni evaluarla en profundidad, ya que Benicio exige sentarse exclusivamente en el lado de la puerta.

  Justificación de la regla: En la traza del nivel 1 se observa que cada vez que se ubica a Amparo en una silla (eventos 1, 36, 73, 115 y 146), G2 intenta sentar a Benicio en las sillas de la pared o de la cabecera, generando múltiples eventos `tropieza` repetitivos (por ejemplo, eventos 2-3, 37-38, 74-75, 116-118 y 147-149). Filtrar de antemano las sillas que no pertenecen al lado de la puerta para Benicio eliminará decenas de rechazos redundantes sin alterar el conjunto de soluciones válidas.

## Evidencia adjunta o dificultad encontrada

* **Evidencia generada y control de versiones:** Se construyó y verificó en navegador el entregable `equipo/fiesta_sala_nivel2.html` junto con esta bitácora personal `equipo/ia_emily.md`. Antes de realizar el *commit* en la rama `Emily` y abrir el Pull Request hacia `main`, se auditó el área de preparación mediante `git status` y `git diff --cached --stat` para garantizar que no se incluyeran archivos temporales ni modificaciones fuera de la carpeta `equipo/`.
* **Dificultad encontrada y cómo se resolvió:** La principal dificultad técnica ocurrió durante el ejercicio de predicción en cortes intermedios, especialmente en el evento 11, donde es fácil perder de vista qué sillas ya quedaron bloqueadas por invitados fijados en niveles superiores de la recursión. Para resolverlo, utilicé las barras verticales de sangría (`|`) como guía visual de la pila: identificando el último evento `avanza` activo en cada nivel de profundidad (0, 1 y 2 barras) pude reconstruir con exactitud el diccionario de sillas ocupadas antes de deducir qué opciones le quedaban disponibles al ciclo `for` de la línea 19.