"""Arma un blueprint listo para importar en Make, completando los marcadores.

Los blueprints de esta carpeta no llevan claves. Antes de importarlos en Make
(Crear escenario > ... > Importar blueprint), este script reemplaza:

  __KIE_API_KEY__              clave de la API de Kie        (variable KIE_API_KEY)
  __NORM_TOKEN__               clave del normalizador        (variable NORM_TOKEN)
  __DATA_STORE_ID__            id del data store de Make     (variable DATA_STORE_ID)
  __YOUTUBE_CONNECTION_ID__    id de la conexión de YouTube  (variable YOUTUBE_CONNECTION_ID)
  __ANTHROPIC_CONNECTION_ID__  id de la conexión de Claude   (variable ANTHROPIC_CONNECTION_ID)
  __JSON_STRUCTURE_ID__        estructura del JSON de Claude (variable JSON_STRUCTURE_ID)
  __KIE_BODY_STRUCTURE_ID__    estructura del pedido a Kie   (variable KIE_BODY_STRUCTURE_ID)
  __PROMPT_MAESTRO__           texto de prompts/maestro_*.txt (opción --maestro)

Uso:
  KIE_API_KEY=... NORM_TOKEN=... DATA_STORE_ID=... python3 armar_blueprint.py \
      publicar_pendientes.blueprint.json salida.json [--maestro ../prompts/maestro_produccion_v2.4.txt]

El archivo de salida SÍ lleva las claves: no lo subas al repositorio
(el .gitignore ya ignora *.listo.json).
"""
import json
import os
import sys

TEXT = ["KIE_API_KEY", "NORM_TOKEN"]
NUMBERS = ["DATA_STORE_ID", "YOUTUBE_CONNECTION_ID", "ANTHROPIC_CONNECTION_ID",
           "JSON_STRUCTURE_ID", "KIE_BODY_STRUCTURE_ID"]


def fill(node, values):
    if isinstance(node, dict):
        return {k: fill(v, values) for k, v in node.items()}
    if isinstance(node, list):
        return [fill(v, values) for v in node]
    if isinstance(node, str):
        for name, value in values.items():
            mark = f"__{name}__"
            if node == mark and name in NUMBERS:
                return int(value)
            node = node.replace(mark, str(value))
    return node


def main():
    args = sys.argv[1:]
    maestro = None
    if "--maestro" in args:
        i = args.index("--maestro")
        maestro = open(args[i + 1], encoding="utf-8").read()
        del args[i:i + 2]
    src, dst = args
    values = {n: os.environ[n] for n in TEXT + NUMBERS if os.environ.get(n)}
    if maestro is not None:
        values["PROMPT_MAESTRO"] = maestro
    bp = fill(json.load(open(src, encoding="utf-8")), values)
    left = sorted({m for m in json.dumps(bp).split('"') if m.startswith("__") and m.endswith("__")
                   and m != "__IMTCONN__"})
    json.dump(bp, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("listo:", dst)
    if left:
        print("faltan completar:", ", ".join(left))


if __name__ == "__main__":
    main()
