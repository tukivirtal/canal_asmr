# Surreal ASMR Lab: el sistema del canal

Canal de YouTube Shorts de frutas de cristal que se cortan. Firma visual: una mano con guante de satén negro, una tabla de nogal oscuro y fondo negro.
Este repositorio guarda todas las piezas del sistema, para poder entenderlo, arreglarlo o rearmarlo sin depender de una sesión en particular.

> **Este repositorio no guarda claves.** Las claves de Kie y del normalizador viven solo en Make y en Vercel.
> Los blueprints de `make/` las llevan como marcadores (`__KIE_API_KEY__`, `__NORM_TOKEN__`).

## Cómo funciona, de punta a punta

```
 1. Idea y prompt        2. Video            3. Terminación            4. Subida               5. Publicación
 (prompt de Veo,     →   Kie (Veo 3 Lite) →  Vercel /api/norm      →   Make → YouTube      →   a mano, por ti,
  título, SEO)           clip de 8 s,        recorta, une 1 a 4        en PRIVADO, con         en YouTube Studio
                         9:16                clips, etiqueta dorada,   título, descripción
                                             nivela el audio           y etiquetas
                                   ↑                                        ↑
                          el data store de Make guarda cada Short: estado, textos, tareas de Kie, ID de YouTube
```

| Pieza | Dónde vive | Qué hace | En este repo |
|---|---|---|---|
| Generador de video | Kie (API de Veo 3 Lite) | Genera cada clip de 8 s a partir del prompt. Unos 30 créditos por clip (≈ US$0,15). | `scripts/kie_run.py` |
| Normalizador | Vercel, proyecto `surreal-asmr-audio` | Recibe 1 a 4 URLs de clips y devuelve un MP4 final de 1080×1920. | `normalizer/` |
| Escenario "Publicar pendientes ahora" | Make, a pedido | Toma los Shorts `pendiente` del data store y los sube a YouTube en privado. | `make/publicar_pendientes.blueprint.json` |
| Escenario "Publicar y encargar" | Make, diario 18:00 (**apagado**) | Versión automática: Claude escribe 2 prompts por día y los encarga a Kie. | `make/publicar_y_encargar.blueprint.json` |
| Data store | Make | Una fila por Short, más dos notas: `guia-creativa` y `nota-manana`. | `make/README.md` |
| Reglas creativas | Este repo y la nota `guia-creativa` | Qué funciona y qué no en los videos. | `docs/guia_creativa.md` |

## Modo de trabajo actual: supervisado (desde el 12/12)

Hasta encontrar 1 o 2 formatos que el público elija, **nada corre solo**:

1. Pedir la generación de los clips (prompts con `prompts/plantilla_r10.py`, envío con `scripts/kie_run.py`).
2. Revisar cada clip de principio a fin con la hoja de cuadros (`scripts/sheet.py`), y descartar los que fallen las reglas de `docs/guia_creativa.md`.
3. Armar el Short con el normalizador y mostrarlo para aprobar.
4. Si se aprueba: crear la fila `pendiente` en el data store, activar "Publicar pendientes ahora", correrlo **una vez** y apagarlo.
5. Publicarlo a mano desde YouTube Studio.
6. A las 48 h de publicado, aplicar la regla de métricas (`docs/guia_creativa.md`).

## Carpetas

- `normalizer/`: la función de Vercel (Python + ffmpeg). Ver `normalizer/README.md`.
- `make/`: los dos escenarios de Make sin claves, y `armar_blueprint.py` para completarlos antes de importarlos.
- `prompts/`: la plantilla de prompt que funciona hoy (r10) y el prompt maestro del escenario diario (v2.4, **desactualizado**).
- `scripts/`: herramientas de trabajo: enviar prompts a Kie y revisar clips.
- `docs/`: la guía creativa, la receta del formato base y el calendario de 15 días.

## Costos de referencia

- Kie: 30 créditos por clip de 8 s (≈ US$0,15). Un Short de dos frutas aprobado suele costar 2 a 6 clips, porque se descartan los que fallan.
- Make (plan Free): 1.000 operaciones por mes; subir un Short usa 7. Archivos de hasta 5 MB (el normalizador entrega como máximo 4,3 MB).
- Vercel: dentro del plan gratuito; cada unión tarda 25 a 45 s.
