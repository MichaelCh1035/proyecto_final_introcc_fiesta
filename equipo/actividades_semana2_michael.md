# Semana 2 — Configuración del mundo La Fiesta

## Paso 7. Preparar el mundo fiesta

El profesor proporcionó el programa `semana2/preparar.py`, cuya finalidad es adaptar automáticamente la configuración inicial del equipo, que estaba basada en el ejemplo de la cueva, al mundo **fiesta**. De esta manera, se reutiliza la estructura creada durante la semana 1 sin tener que implementar nuevamente el ejecutor ni los agentes.

### Comando ejecutado

```powershel
python semana2/preparar.py fiesta
```


### Salida del paso 7

![Evidencia del paso 7](imagenes/michael_paso7_configuracion.png)

El programa llama a la función `abrir(sys.argv)`, importada de `semana2/comun.py`, para obtener el módulo del mundo y su nombre. A partir de este nombre construye las rutas de los archivos que debe modificar o crear dentro de `equipo/`

### 7.1. Adaptación del ejecutor `correr.py`

El programa abre el archivo existente mediante `open()` en modo lectura y obtiene su contenido con `read()`. Verifica si el ejecutor ya apunta al mundo solicitado o si conserva la configuración de la cueva. Si reconoce la configuración original, realiza sustituciones de texto mediante `replace()` y guarda el resultado con `write()`.

El cambio principal es la ruta que permite importar el módulo `mundo.py`.

**Antes:**

```python
sys.path.insert(0, os.path.join(AQUI, "..", "mundos", "cueva"))
```

**Después:**

```python
sys.path.insert(0, os.path.join(AQUI, "..", "mundos", "fiesta"))
```

La instrucción `sys.path.insert()` incorpora la carpeta correspondiente a las rutas de búsqueda de módulos de Python. Por ello, cuando el ejecutor realiza `import mundo`, carga las funciones de `mundos/fiesta/mundo.py` en lugar de las de la cueva. El mundo fiesta proporciona las operaciones del contrato, entre ellas `cargar()`, `inicio()`, `opciones()`, `aplicar()`, `viola()` y `completo()`.

También se sustituye la importación del agente de la tercera generación:

```python
# Antes
import g3_rastreador

# Después
import g3_fiesta
```

En la lista `GENERACIONES` se reemplaza la referencia a `g3_rastreador` por `g3_fiesta`. Se adaptan igualmente las descripciones de G1 y G2 para que expresen decisiones y retrocesos en términos generales, en lugar de acciones específicas de la cueva.

Finalmente, se cambia el patrón del nombre de la película y la pregunta que aparece en ella:

```python
# Patrón anterior
"cueva_%s_nivel%d.html"

# Nuevo patrón
"fiesta_%s_nivel%d.html"
```

La pregunta del mundo pasa a ser «¿Cómo se arma la mesa sin peleas?». Los agentes G1 y G2 siguen importándose desde `ejemplo_hacienda/`: no se modifica su implementación, pues utilizan las funciones comunes del contrato para resolver distintos mundos.

### 7.2. Creación de `g3_fiesta.py`

Para crear la tercera generación, `preparar.py` lee `ejemplo_hacienda/g2_con_hilo.py` con `readlines()`, localiza la línea que comienza con `def resolver` mediante `startswith()` y copia desde allí hasta el final del archivo, precediendo el código con un encabezado propio del mundo fiesta.

El programa comprueba mediante `os.path.exists()` si `equipo/g3_fiesta.py` ya existe. Si existe, no lo sobrescribe, lo que protege las modificaciones posteriores del equipo.

### 7.3. Actualización de `guion.py`

El guion original de la cueva estaba asociado al nivel 3 y contenía intervenciones del narrador sobre ese mundo. El programa verifica si reconoce dicho guion original y, en ese caso, lo reemplaza por una configuración inicial vacía:

```python
NIVEL = 2
GUION = []
```

`NIVEL` indica el nivel que se utilizará cuando se ejecute `correr.py` sin argumentos adicionales. `GUION` es la lista de intervenciones del narrador; al quedar vacía, la película de esta semana se genera sin narración. Los audios de la cueva se conservan temporalmente porque se reemplazarán en una etapa posterior.

## Paso 8. Revisión de los cambios con Git

Una vez ejecutado `preparar.py`, se revisaron las modificaciones para comprobar que la adaptación afectara solo los archivos previstos y que no se alteraran las implementaciones originales del profesor.

### Comandos utilizados

```powershell
git status
git --no-pager diff --cached equipo/correr.py
git --no-pager diff --cached equipo/guion.py
```



En las diferencias de `correr.py` se comprueba la sustitución del mundo importado, el agente G3, las descripciones de las generaciones, el nombre de salida de la película y la pregunta del escenario. En `guion.py` se observa la eliminación de las intervenciones originales y la configuración del nivel 2 con una lista vacía.

### Evidencias

![Parte 1](imagenes/paso_8_parte_1.png)

![Parte 2](imagenes/paso_8_parte_2.png)

![Parte 3](imagenes/paso_8_parte_3.png)

![Parte 4](imagenes/paso_8_parte_4.png)

## Paso 9. Eliminar los archivos de la cueva

Después de comprobar que el ejecutor importa `g3_fiesta.py`, se retiró el agente anterior mediante el comando indicado en la guía:

```powershell
git rm --ignore-unmatch equipo/g3_rastreador.py equipo/cueva_sala_nivel3.html
```

`git rm` elimina los archivos bajo seguimiento y registra su eliminación en el área de preparación. La opción `--ignore-unmatch` evita que el comando falle cuando alguna de las rutas indicadas no corresponde a un archivo bajo seguimiento.

En nuestro repositorio se registró la eliminación de `equipo/g3_rastreador.py`. Este archivo implementaba reglas particulares de la cueva y ya no era necesario para el nuevo ejecutor.

