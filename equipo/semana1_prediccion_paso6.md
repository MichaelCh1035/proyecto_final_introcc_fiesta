## Paso 6. Predicción de los primeros eventos de la generación 2

Antes de ejecutar el programa, usé los resultados del paso 5 para
predecir los primeros cuatro eventos del agente.

| Evento | Acción prevista | ¿Qué creo que ocurrirá? |
| --- | --- | --- |
| 1 | Avanza | Amparo queda en la primera silla del lado de la pared. |
| 2 | Tropieza | El agente prueba a Benicio en la segunda silla del lado de la pared, pero él pidió sentarse del lado de la puerta. |
| 3 | Tropieza | El agente prueba a Benicio en la cabecera y su petición sigue sin cumplirse. |
| 4 | Avanza | Benicio queda en la segunda silla del lado de la puerta. |

### Justificación

Según el orden de las opciones del paso 5, el agente primero ubicaría
a Amparo en la primera silla del lado de la pared. Como esa asignación
cumple las reglas, el agente la mantendría y seguiría por esa rama para
ubicar a Benicio. Los dos primeros intentos con Benicio fallarían porque
las sillas están fuera del lado de la puerta. El tercer intento con
Benicio cumpliría su petición y sería el cuarto evento de la secuencia.