# Make

Cuenta en la región us2, plan Free. Los dos escenarios usan el mismo data store.

## Escenarios

### "ASMR Shorts · Publicar pendientes ahora" (a pedido)

`publicar_pendientes.blueprint.json`. Sin horario: se activa, se corre una vez y se apaga.

1. Busca hasta 4 filas con `estado = pendiente`.
2. Pregunta a Kie por la tarea de la fruta 1 (`task1`; si está vacío, la clave de la fila) y por la de la fruta 2 (`task2`; si no hay, repite la 1).
3. **Clips listos** (las dos tareas con `successFlag = 1`): llama al normalizador con `u1/t1` y `u2/t2`, sube el MP4 a YouTube en **privado** y marca la fila `publicado` con su `youtube_id`.
4. **Algún clip falló** (`successFlag` mayor que 1): marca la fila `fallido`.
5. Si un clip todavía se está generando (`successFlag = 0`), no hace nada y la fila sigue `pendiente`.

Usa 7 operaciones por Short.

### "ASMR Shorts · Publicar y encargar" (diario 18:00, APAGADO)

`publicar_y_encargar.blueprint.json`. La versión automática anterior:

- **Ruta 1:** sube los pendientes de un solo clip.
- **Ruta 2:** Claude lee los últimos 12 videos, escribe 2 Shorts nuevos (uno jugoso y uno joya) con su SEO, los encarga a Kie y guarda las filas `pendiente`.

**Antes de volver a encenderlo hay que actualizarlo:**

- su prompt maestro (v2.4) todavía usa "honey" y líquido que "streams down", que provoca el chorro desde arriba;
- no tiene la firma de cristal opaco con aspecto de fruta real;
- sube un solo clip, cuando los Shorts de dos frutas rinden mucho mejor;
- usa "Download a file" (corta a los 40 s) y separa las etiquetas con `", "` (ver los trucos de abajo).

También tiene ejecuciones incompletas guardadas: revisarlas en Make antes de encenderlo.

## Data store: una fila por Short

La clave de la fila es el `taskId` de Kie de la fruta 1.

| Campo | Contenido |
|---|---|
| `estado` | `pendiente` → `publicado` / `fallido`. También `en-espera` y `archivado`, que el escenario ignora. |
| `titulo` | Título de YouTube (se corta en 100 caracteres). |
| `descripcion` | Descripción. El escenario le agrega los hashtags y `#Shorts`. |
| `tags` | Etiquetas **separadas solo por coma, sin espacio**: `glass fruit asmr,black apple,...` |
| `hashtags` | `#ASMR #GlassFruit ...` |
| `fruta1`, `fruta2` | Nombres que el normalizador escribe en dorado (máximo 24 caracteres). |
| `task1` | `taskId` de Kie de la fruta 1. Hace falta porque el conector de Make ahora genera la clave de cada fila nueva. |
| `task2` | `taskId` de Kie de la fruta 2. Vacío = Short de un solo clip. |
| `prompt`, `prompt2` | Prompts usados (sirven de historial). |
| `video_url` | URLs de los clips de Kie, separadas por un espacio. Son temporales. |
| `fecha` | Fecha de creación (ISO). |
| `youtube_id` | ID del video, una vez subido. |

Filas especiales: `guia-creativa` (reglas creativas) y `nota-manana` (estado del trabajo y pendientes).

## Importar un escenario

1. Completa los marcadores con `armar_blueprint.py`; las claves se pasan como variables de entorno y nunca se escriben en el repo:

   ```bash
   KIE_API_KEY=... NORM_TOKEN=... DATA_STORE_ID=... YOUTUBE_CONNECTION_ID=... python3 armar_blueprint.py publicar_pendientes.blueprint.json publicar_pendientes.listo.json
   ```

2. En Make: Create a new scenario → menú `...` → **Import Blueprint** → elige el archivo `.listo.json`.
3. Revisa las conexiones de YouTube y Claude y bórrate el `.listo.json`.

## Trucos de Make aprendidos

- En las fórmulas, el texto va **sin comillas**: `split(3.data.tags; ,)`. Si escribes `", "`, las comillas cuentan como parte del texto. Para un espacio o un texto vacío se usan las palabras `space` y `emptystring`.
- "HTTP › Download a file" corta a los 40 s y no se puede cambiar. Para el normalizador usa "Make a request" con `timeout` 300 y "Parse response" en No; su salida `data` es el archivo.
- En "Make a request", `timeout` es un número, no un texto.
- Las ejecuciones con error quedan como incompletas y Make las reintenta solo (3 veces, cada 15 min). Antes de volver a correr a mano, revisa que no se hayan subido ya, para no duplicar videos.
