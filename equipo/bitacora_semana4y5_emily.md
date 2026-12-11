
# Semanas 4 y 5 - Producción de voces, película narrada y cierre

- Integrante: Emily Sofía Céspedes Quintero
- Usuario de GitHub: ecespedes
- Fecha: 10/12/2026
- Prueba en mi computador: Ejecutada en Windows PowerShell con `py` y verificada en el navegador con y sin conexión a internet.

## Qué hice
- Actualicé mi rama personal Emily fusionando los cambios de origin/semana4, donde Michael ya había integrado el guion validado (`equipo/guion.py`) con 10 intervenciones para el nivel 2 de fiesta.
- Revisé el contenido de `equipo/voces/` y eliminé todas las voces antiguas de `ejemplo_cueva` mediante `git rm -rq equipo/voces`.
- Ejecuté `py equipo/correr.py guion` para generar automáticamente `equipo/voces/guion.txt` con las 10 frases del narrador y sus nombres exactos de archivo, sin editarlo manualmente.
- Activé las extensiones de archivo en el Explorador de Windows para evitar nombres con doble extensión (`.mp3.mp3`) y configuré el navegador para guardar cada descarga directamente en `equipo/voces/`.
- En **ElevenLabs**, probé la primera frase (`g1_e000.mp3`) con tres voces en español (Mark, David y Fernanda) y seleccioné David por su claridad y naturalidad.
- Generé y guardé los 10 archivos `.mp3` individuales (`g1_e000.mp3`, `g1_e007.mp3`, `g1_e1300.mp3`, `g2_e000.mp3`, `g2_e005.mp3`, `g2_e368.mp3`, `g3_e000.mp3`, `g3_e002.mp3`, `g3_e049.mp3` y `g3_e086.mp3`) dentro de `equipo/voces/`.
- Validé que todas las intervenciones tuvieran su audio asignado con `py semana4/revisar_guion.py fiesta` y generé la película HTML definitiva (`equipo/fiesta_sala_nivel2.html`) con `py equipo/correr.py`.
- Verifiqué la película completa en el navegador, los 3 capítulos con audio sincronizado, y realicé la prueba sin conexión copiando únicamente el archivo HTML al Escritorio sin la carpeta `voces/`.

## Comandos y resultados que observé
- `git merge --no-edit origin/semana4`: sincronizó mi rama `Emily` con la rama compartida sin conflictos.
- `git rm -rq equipo/voces` y `git status --short`: mostró las 11 líneas marcadas con `D` en verde, confirmando la eliminación de los 10 audios antiguos de la cueva y el `guion.txt` anterior.
- `py equipo/correr.py guion`: recreó `equipo/voces/guion.txt` con las 10 intervenciones del guion (3 para G1, 3 para G2 y 4 para G3).
- `Get-ChildItem equipo/voces -Name` y `py semana4/revisar_guion.py fiesta`: confirmó que los 10 archivos `.mp3` estaban en la carpeta con el nombre exacto y que todas las intervenciones tenían audio, sin avisos `OJO`.
- `py equipo/correr.py`: generó `equipo/fiesta_sala_nivel2.html` incrustando los 10 audios dentro de la película.
- `Invoke-Item equipo/fiesta_sala_nivel2.html`: abrió la película en el navegador; comprobé que los capítulos G1, G2 y G3 reproducen la narración sincronizada en cada evento y que la copia aislada en el Escritorio sigue funcionando con sonido sin internet.

## Cómo interpreto el resultado
- **Evolución de los tres agentes narrada en la película (Nivel 2):**
  - Capítulo 1 (G1 · a ciegas): Llena toda la mesa antes de revisar restricciones, `g1_e007` muestra el choque tardío entre Dámaso y Eulalia, y genera 4.632 eventos en total (de los cuales la película muestra los primeros 1.300 en `g1_e1300`).
  - Capítulo 2 (G2 · con hilo): Evalúa las restricciones tras cada decisión, rechazando el conflicto de Dámaso y Eulalia en el evento 5 (`g2_e005`) y encontrando la solución válida en el evento 368 (`g2_e368`).
  - Capítulo 3 (G3 · con podas): Anticipa bloqueos antes de avanzar usando las dos reglas del equipo: la **Regla 1** (invitado sin silla compatible) poda en el evento 2 (`g3_e002`) y la **Regla 2** (dos invitados con la misma única silla) poda en el evento 49 (`g3_e049`), alcanzando la misma solución en el evento 86 (`g3_e086`) en lugar de 368.
- **Funcionamiento sin conexión (*offline*):** Al abrir una copia suelta de `equipo/fiesta_sala_nivel2.html` fuera del repositorio (sin la carpeta `voces/`), el audio sigue sonando porque `correr.py` codifica e incrusta los archivos `.mp3` directamente dentro del HTML, lo que garantiza que la película funcione en el computador de la sustentación sin depender de internet.

## Evidencia adjunta o dificultad encontrada
- **Entregables generados:** Carpeta `equipo/voces/` (con el borrado de los audios viejos, `guion.txt` y los 10 `.mp3` nuevos), `equipo/fiesta_sala_nivel2.html` y esta bitácora consolidada `equipo/bitacora_semana4y5_emily.md`.
- **Dificultades técnicas y solución:**
  1. Para evitar que Windows ocultara la extensión `.mp3` y se crearan archivos duplicados como `g1_e000.mp3.mp3`, activé la vista de extensiones de nombre de archivo en el Explorador.
  2. Como ElevenLabs descarga cada audio por separado, activé en el navegador la opción de preguntar dónde guardar cada archivo para descargarlos directamente en `equipo/voces/` con su nombre exacto.
  3. Mantuve intactos `equipo/guion.py`, `equipo/correr.py`, `equipo/g3_fiesta.py` y `equipo/INFORME.md` para respetar la regla de un único editor por archivo.

## Registro de uso de IA (Semanas 4 y 5)

| Qué le pedí | Qué me respondió | Cómo comprobé que era correcto |
| :--- | :--- | :--- |
| Cómo confirmar en `git status --short` si `git rm -rq equipo/voces` había eliminado bien las voces antiguas de la cueva. | Explicó que las líneas marcadas con `D` en verde indican que Git registró el borrado de cada archivo rastreado en esa carpeta sin tocar `equipo/.obsidian/`. | Revisé la salida de `git status --short` verificando las 11 líneas con `D` (los 10 `.mp3` viejos y el `guion.txt` anterior) antes de recrear el nuevo `guion.txt`. |
| Cómo activar las extensiones de archivo en el Explorador de Windows para no renombrar audios con doble extensión (`.mp3.mp3`). | Indicó abrir el Explorador de archivos, ir a **Ver > Mostrar** (Windows 11) o la pestaña **Vista** (Windows 10) y activar **Extensiones de nombre de archivo**. | Verifiqué en la carpeta `equipo\voces\` que cada archivo mostrara una única extensión `.mp3` y ejecuté `Get-ChildItem equipo/voces -Name`. |
| Qué modelo y configuración usar en ElevenLabs para que la voz en español pronunciara correctamente los nombres propios y tildes del guion. | Recomendó usar **Eleven Multilingual v2** o **Eleven Flash v2.5**, filtrar voces en español y probar una frase con tres voces distintas antes de generar todas. | Probé la frase `g1_e000.mp3` con tres voces, escuché la pronunciación de palabras con tilde como *Dámaso* y *misión*, y elegí la voz más clara. |
| Cómo configurar el navegador para descargar cada `.mp3` generado en ElevenLabs directamente en `equipo\voces\` con su nombre exacto. | Indicó activar la opción **Preguntar dónde se guardará cada archivo antes de descargar** en la configuración de descargas del navegador. | Al descargar cada audio, Windows abrió la ventana emergente permitiéndome guardarlo directo en `equipo\voces\` con el nombre exacto de `guion.txt`. |
| Cómo verificar que `equipo/fiesta_sala_nivel2.html` funcionara con sonido sin conexión a internet y fuera de la carpeta del proyecto. | Explicó que `correr.py` incrusta los `.mp3` dentro del HTML, por lo que basta copiar solo el archivo `.html` al Escritorio sin la carpeta `voces/` y abrirlo. | Copié únicamente `fiesta_sala_nivel2.html` al Escritorio, lo abrí en el navegador sin la carpeta `voces/` y reproduje los tres capítulos comprobando que todo sonara. |