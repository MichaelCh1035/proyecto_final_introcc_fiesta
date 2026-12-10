
# Semana 3 — El detective

## 1. Preparación de la generación 3

Se ejecutó el programa proporcionado por el profesor para incorporar la infraestructura necesaria para utilizar reglas de poda.

```powershell
python semana3/agregar_reglas.py fiesta
```

El programa modificó `equipo/g3_fiesta.py` y creó el archivo  `equipo/INFORME.md`.

La infraestructura permite evaluar las reglas antes de continuar explorando una decisión. Si alguna devuelve `True`, el agente registra una poda y continúa con la siguiente opción.
## 2. Formulación de la segunda regla

**Regla 2:** Si, después de tomar una decisión, dos invitados pendientes tienen la misma silla como única opción posible, entonces esa decisión no puede conducir a una solución.

### 2.1. Justificación

En el mundo Fiesta, cada silla puede ser ocupada por una sola persona.

Si dos invitados pendientes tienen como única opción la misma silla, al asignársela a cualquiera de ellos, el otro se quedará sin una silla compatible con las restricciones del problema.

Las decisiones posteriores pueden reducir las opciones disponibles, pero las asignaciones anteriores se mantienen mientras el agente permanezca en la misma rama. Por tanto, ninguna continuación de esa rama permite ubicar a todos los invitados.

En consecuencia, podemos podar esta rama sin descartar una solución válida.

### 2.2. Ejemplo en el nivel 2

Consideremos el siguiente estado parcial:

| Invitado | Silla asignada |
| --- | ---: |
| Amparo | 1 |
| Benicio | 0 |
| Clemencia | 4 |

Las sillas compatibles de los invitados pendientes son:

| Invitado | Sillas posibles |
| --- | --- |
| Dámaso | [3] |
| Eulalia | [2] |
| Fermín | [2] |

Eulalia y Fermín tienen la silla 2 como única opción.
Como ambos necesitan ocupar sillas diferentes, esta distribución parcial no puede completarse satisfactoriamente.

Por tanto, la segunda regla devuelve `True` y el agente poda la rama correspondiente.

## 3. Implementación de la segunda regla

La implementación se realizó en el archivo `equipo/g3_fiesta.py`, reutilizando las funciones `aplicar`, `sillas_libres` y `viola` del mundo Fiesta.

### 3.1. Código implementado

```python
def regla_2(mundo, caso, estado, decision):
    """Regla 2: dos invitados pendientes tienen la misma silla como única opción."""

    estado_resultante = mundo.aplicar(caso, estado, decision)
    invitados_pendientes = []

    for p in caso["invitados"]:
        if p not in estado_resultante["silla"]:
            invitados_pendientes.append(p)

    sillas_disponibles = mundo.sillas_libres(caso, estado_resultante)
    sillas_unicas = []

    for i in invitados_pendientes:
        sillas_posibles = []

        for s in sillas_disponibles:
            decision_prueba = (i, s)
            nuevo = mundo.aplicar(caso, estado_resultante, decision_prueba)
            falla = mundo.viola(caso, nuevo)

            if falla == "":
                sillas_posibles.append(s)

        if len(sillas_posibles) == 1:
            silla_unica = sillas_posibles[0]

            if silla_unica not in sillas_unicas:
                sillas_unicas.append(silla_unica)
            else:
                return True

    return False
```

### 3.2. Funcionamiento del algoritmo

1. Se simula la decisión recibida por la función.
2. Se identifican los invitados pendientes.
3. Se obtienen las sillas disponibles.
4. Se comprueba qué sillas son compatibles con cada invitado.
5. Si un invitado tiene exactamente una silla posible,
   se registra dicha silla en `sillas_unicas`.
6. Si la silla ya estaba registrada, se devuelve `True`.
7. Si se termina el recorrido sin detectar el conflicto,
   se devuelve `False`.

La regla se incorporó a la lista de reglas de poda:

```python
REGLAS = [regla_1, regla_2]
```

Durante este experimento, `regla_1` todavía devolvía `False`, por lo que las podas observadas corresponden a la segunda regla.

## 4. Validación de la segunda regla

Se ejecutó el probador proporcionado por el profesor:

```powershell
python semana3/probar_regla.py fiesta 1 2 3 4
```

![Resultados del probador de la segunda regla](imagenes/semana3_probador_regla2.png)
### 4.1. Resultados del probador

| Nivel | Podas | Pasos evitados | Tropiezos evitados | Veredicto |
| --- | ---: | ---: | ---: | --- |
| 1 | 0 | 0 | 0 | No se usó |
| 2 | 13 | 26 | 45 | Bien |
| 3 | 0 | 0 | 0 | No se usó |
| 4 | 35 | 122 | 138 | Bien |
| Total | 48 | 148 | 183 | |

El probador confirmó que ninguna regla descartó una solución en los niveles evaluados.

## 5. Comparación de las generaciones

Para comprobar los resultados del probador, se ejecutó:

```powershell
python equipo/correr.py tabla
```

![Tabla comparativa de las tres generaciones](imagenes/semana3_tabla_regla2.png)

| Nivel | Generación | Soluciones | Pasos | Tropiezos | Podas |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | G1 | 1 | 325 | 119 | 0 |
| 1 | G2 | 1 | 59 | 50 | 0 |
| 1 | G3 | 1 | 59 | 50 | 0 |
| 2 | G1 | 1 | 1956 | 719 | 0 |
| 2 | G2 | 1 | 289 | 479 | 0 |
| 2 | G3 | 1 | 263 | 434 | 13 |
| 3 | G1 | 1 | 13699 | 5039 | 0 |
| 3 | G2 | 1 | 887 | 1354 | 0 |
| 3 | G3 | 1 | 887 | 1354 | 0 |
| 4 | G1 | 1 | 109600 | 40319 | 0 |
| 4 | G2 | 1 | 2237 | 4563 | 0 |
| 4 | G3 | 1 | 2115 | 4425 | 35 |

### 5.1. Análisis de los resultados

La segunda regla redujo la cantidad de pasos y tropiezos en los niveles 2 y 4. En los niveles 1 y 3 no se registraron podas asociadas a esta regla.

En el nivel 2 se evitaron 26 pasos y 45 tropiezos mediante 13 podas.

En el nivel 4 se evitaron 122 pasos y 138 tropiezos mediante 35 podas.

En total, respecto a G2, la segunda regla permitió reducir 148 pasos y 183 tropiezos, conservando una solución en cada uno de los cuatro niveles.

Estos resultados coinciden con las predicciones del probador y corresponden exclusivamente al efecto de la segunda regla.

## 6. Integración de las reglas de poda

Después de revisar la entrega de Emily y fusionar el PR #14, se actualizó la rama `michael` y se incorporó la implementación de `regla_1` en `equipo/g3_fiesta.py`, conservando la segunda regla desarrollada anteriormente.

La primera regla detecta si, después de tomar una decisión, algún invitado pendiente queda sin ninguna silla libre compatible. La segunda regla detecta si dos invitados pendientes tienen la misma silla como única opción.

Ambas reglas quedaron disponibles en la lista:

```python
REGLAS = [regla_1, regla_2]
```

Las reglas se complementan: la primera identifica invitados sin opciones y la segunda identifica conflictos entre invitados que todavía tienen una opción.

## 7. Validación conjunta de las reglas

Se ejecutó nuevamente el probador:

```powershell
python semana3/probar_regla.py fiesta 1 2 3 4
```

![Resultados del probador de ambas reglas](imagenes/semana3_probador_integracion.png)
### 7.1. Resultados del probador

| Nivel | Regla | Podas | Pasos evitados | Tropiezos evitados | Veredicto |
| --- | --- | ---: | ---: | ---: | --- |
| 1 | Regla 1 | 15 | 43 | 33 | Bien |
| 1 | Regla 2 | 0 | 0 | 0 | No se usó |
| 1 | Ambas | 15 | 43 | 33 | Bien |
| 2 | Regla 1 | 62 | 238 | 424 | Bien |
| 2 | Regla 2 | 13 | 26 | 45 | Bien |
| 2 | Ambas | 62 | 245 | 435 | Bien |
| 3 | Regla 1 | 29 | 873 | 1338 | Bien |
| 3 | Regla 2 | 0 | 0 | 0 | No se usó |
| 3 | Ambas | 29 | 873 | 1338 | Bien |
| 4 | Regla 1 | 231 | 2041 | 4139 | Bien |
| 4 | Regla 2 | 35 | 122 | 138 | Bien |
| 4 | Ambas | 231 | 2076 | 4208 | Bien |

### 7.2. Análisis de los resultados

El probador confirmó que ninguna regla descartó una solución en los niveles evaluados.

Al utilizar ambas reglas, se realizaron 337 podas y se evitaron 3237 pasos y 6014 tropiezos respecto a la generación 2.

Los resultados conjuntos no corresponden a la suma de los resultados individuales, debido a que las reglas pueden evitar la exploración de ramas que contienen situaciones detectadas por la otra regla.

En los niveles 2 y 4, la combinación permitió evitar más pasos y tropiezos que la primera regla por separado. En los niveles 1 y 3, la segunda regla no se utilizó y los resultados conjuntos coincidieron con los de la primera regla.

## 8. Comparación de las generaciones después de la integración

Para comprobar los resultados obtenidos con el probador, se ejecutó:

```powershell
python equipo/correr.py tabla
```

![Tabla comparativa después de la integración](imagenes/semana3_tabla_integracion.png)

| Nivel | Generación | Soluciones | Pasos | Tropiezos | Podas |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | G1 | 1 | 325 | 119 | 0 |
| 1 | G2 | 1 | 59 | 50 | 0 |
| 1 | G3 | 1 | 16 | 17 | 15 |
| 2 | G1 | 1 | 1956 | 719 | 0 |
| 2 | G2 | 1 | 289 | 479 | 0 |
| 2 | G3 | 1 | 44 | 44 | 62 |
| 3 | G1 | 1 | 13699 | 5039 | 0 |
| 3 | G2 | 1 | 887 | 1354 | 0 |
| 3 | G3 | 1 | 14 | 16 | 29 |
| 4 | G1 | 1 | 109600 | 40319 | 0 |
| 4 | G2 | 1 | 2237 | 4563 | 0 |
| 4 | G3 | 1 | 161 | 355 | 231 |

No se registraron deducciones en ninguna de las tres generaciones.

### 8.1. Análisis de los resultados

Los pasos, tropiezos y podas de la generación 3 coincidieron con los valores esperados del probador en los cuatro niveles.

| Indicador | G2 | G3 | Reducción |
| --- | ---: | ---: | ---: |
| Pasos | 3472 | 235 | 93,23 % |
| Tropiezos | 6446 | 432 | 93,30 % |

En todos los niveles se conservó una solución. La incorporación de ambas reglas permitió reducir considerablemente la exploración de ramas sin solución.

## 9. Conclusión

La segunda regla permite detectar anticipadamente distribuciones parciales que no pueden conducir a una solución debido a que dos invitados dependen de una misma silla.

Su integración con la primera regla permite detectar tanto invitados sin sillas compatibles como conflictos por una única silla disponible.

Las pruebas individuales y conjuntas muestran que es posible reducir la exploración de ramas sin solución, conservando las soluciones encontradas por la generación 2 en los cuatro niveles evaluados. Los resultados conjuntos coinciden con las predicciones del probador.
