# Scripts de trabajo

Necesitan Python 3. `sheet.py` además usa `numpy`, `ffmpeg` y `ffprobe`.

## `kie_run.py`: generar clips en Kie

```bash
python3 kie_run.py submit prompts.json salida/ banana_A10 banana_B10   # encarga los clips y guarda salida/tasks.json
python3 kie_run.py poll salida/                                       # repetir hasta que no queden pendientes
```

Al terminar, cada clip queda como `salida/<nombre>.mp4`, con su URL en `<nombre>.url`.
El script manda `Authorization: Bearer placeholder`, porque en la sesión de trabajo un proxy agrega la clave real. Para usarlo en tu computadora, cambia `placeholder` por una variable de entorno; nunca escribas la clave en el archivo.

## `sheet.py`: revisar un clip sin mirarlo en tiempo real

```bash
python3 sheet.py salida/banana_A10.mp4
```

Genera `<clip>_sheet.jpg` con 16 cuadros, uno cada 0,5 s. También muestra:

- el volumen (LUFS y pico);
- el movimiento por medio segundo;
- los saltos bruscos de imagen.

Con la hoja de cuadros se ve rápido si el cristal se vuelve transparente, si desaparece una mitad o si cae líquido desde arriba.
