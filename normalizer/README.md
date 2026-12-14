# Normalizador (Vercel)

Función en Python que termina cada Short. Está publicada en Vercel como `https://surreal-asmr-audio.vercel.app/api/norm`.

## Qué hace

`GET /api/norm?k=<clave>&u1=<url clip 1>&t1=<etiqueta 1>[&u2=<url clip 2>&t2=<etiqueta 2> ... hasta 4]`

1. Descarga cada clip. Solo acepta URLs de Kie: `*.aiquickdraw.com`, `*.kie.ai` y `*.redpandaai.co`.
2. Recorta cada clip:
   - saca el arranque quieto, como máximo 1,2 s;
   - con varios clips, además saca la cola quieta y deja como máximo **7 s** de cada uno. Ese corte también elimina las gotas tardías que a veces caen desde arriba;
   - con un solo clip, lo deja hasta el final, porque la recompensa está ahí.
3. Escribe el nombre de la fruta en dorado (fuente Cinzel) arriba a la izquierda, como máximo 24 caracteres.
4. Une los clips en 1080×1920 a 24 fps, con H.264 `veryfast`.
5. Nivela el audio en dos pasadas: −14 LUFS y pico −1,5 dB.
6. Responde el MP4 (como máximo 4,3 MB, por el límite de Vercel de 4,5 MB). Agrega los encabezados `X-Trim` (segundos usados de cada clip) y `X-Loudness`.

Un parámetro vacío se ignora: si `u2` llega en blanco, sale un Short de un solo clip.

## Clave

La función compara `k` con la variable de entorno `NORM_TOKEN` del proyecto en Vercel. La clave **no** está en el código.
Para cambiarla, entra a Vercel → proyecto `surreal-asmr-audio` → Settings → Environment Variables, cambia `NORM_TOKEN`, vuelve a publicar la función y actualiza el parámetro `k` en los escenarios de Make.

## Configuración (`vercel.json`)

- `maxDuration: 300` y `memory: 2048`. Unir dos clips tarda unos 45 s; uno solo, unos 25 s.
- `includeFiles: fonts/**` para la fuente de la etiqueta.

En Make, el paso que llama al normalizador tiene que ser **"HTTP › Make a request"** con timeout 300. "Download a file" corta a los 40 s y falla al unir dos clips.

## Publicar una versión nueva

Desde esta carpeta, con la CLI de Vercel:

```bash
npx vercel deploy --prod
```

Dependencias: `imageio-ffmpeg` (trae el binario de ffmpeg) y `Pillow`.
