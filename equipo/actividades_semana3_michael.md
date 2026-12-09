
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

## 6. Conclusión

La segunda regla permite detectar anticipadamente distribuciones parciales que no pueden conducir a una solución debido a que dos invitados dependen de una misma silla.

Su implementación y las pruebas realizadas muestran que es posible reducir la exploración de ramas sin solución, conservando las soluciones encontradas por la generación 2.
