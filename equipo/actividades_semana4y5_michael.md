# Actividades individuales — Semanas 4 y 5

**Proyecto:** Mundo Fiesta
**Integrante:** Maicol Andrés Chizabas Pulido (`MichaelCh1035`)
**Rama de trabajo:** `michael`
**Asignatura:** Introducción a las Ciencias de la Computación

## 1. Preparación del repositorio

Mi responsabilidad en esta etapa es analizar los eventos del agente, elaborar el guion de la película y coordinar la integración de las entregas del equipo. Se conservó el nivel 2 y la implementación de las dos reglas de poda de la generación 3, denominada Detective.

Antes de comenzar se consultó el estado de la rama y se descargaron las referencias remotas:

```powershell
git status
git fetch origin
git rev-list --left-right --count michael...origin/semana3
```

## 2. Identificación de los momentos de la película

Se ejecutó el programa proporcionado por el profesor:

```powershell
python semana4/momentos.py fiesta
```

![Momentos de las tres generaciones](imagenes/semana4_momentos.png)

| Momento | G1: A ciegas | G2: Con hilo | G3: Detective |
|---|---:|---:|---:|
| Inicio | 0 | 0 | 0 |
| Primer avance | 1 | 1 | 1 |
| Primer tropiezo | 7 | 5 | 7 |
| Primer retroceso | 8 | 7 | 10 |
| Primera poda | — | — | 2 |
| Primera pila máxima | 6 | 367 | 85 |
| Primera solución visible | — | 368 | 86 |
| Último evento visible | 1300 | 1058 | 195 |
| Eventos totales | 4632 | 1058 | 195 |

La película de G1 solo muestra los primeros 1300 eventos. Por esta razón, no se seleccionaron eventos posteriores a ese límite. La ausencia de una solución visible en ese capítulo no significa que G1 no encuentre solución.

G1 detecta el conflicto entre Dámaso y Eulalia en el evento 7, después de completar la mesa. G2 detecta el mismo tipo de conflicto en el evento 5, sin esperar a completar todas las asignaciones. G3 añade la evaluación anticipada de ramas imposibles mediante las reglas de poda.

## 3. Análisis de la traza de la generación 3

```powershell
python semana2/trazar.py fiesta 2 g3
```

La traza permite reconocer los eventos de avance, tropiezo, retroceso, poda y solución, además de la profundidad de la pila y la línea del código asociada.

| Tipo de evento | Cantidad |
|---|---:|
| Avances | 44 |
| Tropiezos | 44 |
| Retrocesos | 44 |
| Podas | 62 |
| Soluciones | 1 |
| **Total** | **195** |

La pila máxima es 6, correspondiente a los seis invitados asignados. El total se comprueba mediante `44 + 44 + 44 + 62 + 1 = 195`.

### 3.1. Primera regla de poda

En el evento 2 se registra la primera poda. La regla detecta que, después de simular una decisión válida, algún invitado pendiente quedaría sin ninguna silla libre compatible. Como las asignaciones se mantienen al avanzar por la rama, no es posible completar una solución desde ese estado.

### 3.2. Segunda regla de poda

Para estudiar la primera aparición de la segunda regla se utilizó:

```powershell
python semana2/trazar.py fiesta 2 g3 | Select-String -Pattern '^\s*49\s' -Context 8,8
```

![Traza de la segunda regla de poda](imagenes/semana4_traza_regla2.png)

El evento 49 corresponde a una poda de la regla 2. Si dos invitados pendientes tienen exactamente la misma silla como única opción compatible, no pueden ser ubicados simultáneamente, porque cada silla admite una sola persona. Se descarta la rama sin avanzar por ella.

En la traza conjunta se identificaron los eventos 49, 53, 76, 124, 126, 155 y 191 asociados a esta regla.

| Regla | Podas en la ejecución conjunta | Participación |
|---|---:|---:|
| Regla 1 | 55 | 88,71 % |
| Regla 2 | 7 | 11,29 % |
| Total | 62 | 100 % |

La segunda regla, evaluada por separado en el probador, realiza 13 podas en este nivel. El resultado conjunto no es una suma de los resultados individuales, porque las reglas modifican las ramas que llegan a explorarse. La traza confirma que ambas reglas intervienen en G3. No se atribuyen nombres ni sillas concretas a los invitados afectados en el evento 49, pues el mensaje mostrado no los identifica.

### 3.3. Solución del nivel 2

```powershell
python semana2/trazar.py fiesta 2 g3 | Select-String -Pattern '^\s*86\s' -Context 8,8
```

![Traza de la solución del nivel 2](imagenes/semana4_traza_solucion.png)

En el evento 85 se completa la asignación de los seis invitados y en el evento 86 se registra la solución:

- Pared: Fermín y Amparo.
- Puerta: Dámaso y Clemencia.
- Cabeceras: Eulalia y Benicio.

La distribución coincide con la encontrada por G2 en el evento 368. Después de encontrarla, el agente continúa explorando las alternativas restantes para determinar si existen otras soluciones.

## 4. Comparación de las generaciones

| Indicador del nivel 2 | G1 | G2 | G3 |
|---|---:|---:|---:|
| Soluciones | 1 | 1 | 1 |
| Pasos | 1956 | 289 | 44 |
| Tropiezos | 719 | 479 | 44 |
| Podas | 0 | 0 | 62 |
| Eventos totales | 4632 | 1058 | 195 |

G3 reduce los eventos totales respecto a G1 en aproximadamente 95,79 % y respecto a G2 en 81,57 %. La primera solución de G3 aparece en el evento 86 frente al 368 de G2, lo que representa una reducción del 76,63 % en el número de eventos hasta la primera solución, incluida esta.

Estas mediciones permiten comparar el esfuerzo registrado en la búsqueda, pero no equivalen directamente a una medición de tiempo de ejecución: evaluar las reglas también tiene un costo computacional.

## 5. Selección y elaboración del guion

Se seleccionaron diez intervenciones distribuidas en los tres capítulos. La narración se dirige al agente en segunda persona y explica las razones de sus decisiones, en lugar de limitarse a describir los movimientos.

| Capítulo | Evento | Justificación de la selección |
|---|---:|---|
| 1 | 0 | Presentar el problema y la verificación tardía. |
| 1 | 7 | Mostrar las consecuencias de detectar una violación al completar la mesa. |
| 1 | 1300 | Explicar el costo de la búsqueda y el límite de visualización. |
| 2 | 0 | Introducir la verificación después de cada decisión. |
| 2 | 5 | Comparar la detección temprana del conflicto con G1. |
| 2 | 368 | Explicar la solución y la continuación de la búsqueda. |
| 3 | 0 | Presentar Detective y sus dos reglas. |
| 3 | 2 | Explicar la primera regla de poda. |
| 3 | 49 | Explicar la segunda regla de poda mediante un evento real. |
| 3 | 86 | Comparar el momento en que G2 y G3 encuentran la solución. |

El guion se implementó en `equipo/guion.py`, conservando la estructura original del profesor: `NIVEL = 2` y una lista `GUION` de tuplas `(capitulo, evento, frase)`. No se modificaron las reglas ni el mecanismo de búsqueda.

## 6. Validación del guion

```powershell
python semana4/revisar_guion.py fiesta
```

![Validación del guion](imagenes/semana4_validacion_guion.png)

El revisor reconoció las diez intervenciones y sus eventos correspondientes, sin mostrar advertencias `OJO`. El guion cumple la cantidad de intervenciones solicitada, contiene intervenciones en todos los capítulos y explica ambas reglas de poda.

El programa informó que tres de las diez líneas tenían un archivo de audio asociado. Esto únicamente confirma la existencia de archivos con los nombres esperados, no que su contenido corresponda al guion nuevo. Los diez audios deberán prepararse o verificarse como parte del trabajo de Emily.
## 8. Conclusión y actividades pendientes

La elaboración técnica del guion quedó validada mediante los programas del profesor. La selección de los eventos permite explicar la evolución de G1 a G3, mostrar el rechazo temprano de G2 y distinguir las dos condiciones de poda de Detective.
