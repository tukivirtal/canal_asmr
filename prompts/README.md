# Prompts

- `plantilla_r10.py`: **la plantilla que funciona hoy** (14/12). Dio la manzana negra y la banana aprobadas.
  Fija todo el plano y cambia solo cinco cosas por fruta: `fruit`, `look` (aspecto real), `cut` (cómo se corta), `inside` (interior) y `juice` (color del jugo).
  Al ejecutarla, escribe un `prompts.json` y avisa si algún prompt contiene "honey", "above" o "pour", las palabras que provocan el chorro desde arriba.

  ```bash
  python3 plantilla_r10.py prompts.json
  ```

  Para una fruta nueva, agrega una entrada al diccionario `F` (conviene probar dos variantes, A y B) y luego envíala con `scripts/kie_run.py`.

- `maestro_produccion_v2.4.txt`: el prompt maestro que Claude usa dentro del escenario diario de Make. **Está desactualizado** respecto de la guía creativa:
  - pide "honey" y jugo que "streams down";
  - no pide cristal opaco con aspecto de fruta real;
  - arma Shorts de una sola fruta.

  Hay que reescribirlo antes de volver a encender el escenario diario.
