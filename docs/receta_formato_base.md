# Receta del formato base (desde el 15/12)

El producto del canal. Todos los Shorts siguen esta receta salvo los días de prueba del calendario, donde cambia **una sola cosa**.
Si una prueba le gana a la receta en la revisión de 48 h, la receta se actualiza aquí, con fecha.

## 1. El Short

| Elemento | Regla |
|---|---|
| Duración | 14 s: dos frutas, 7 s cada una (el normalizador corta cada clip a 7 s). |
| Orden | Primero la fruta más llamativa o la de color más intenso, porque el primer segundo decide si la gente se queda. |
| Material | Cristal **opaco** y de color intenso, tipo Murano. La fruta tiene que **parecer la fruta real** con una capa de cristal. |
| Arranque | El cuchillo ya está apoyado sobre la fruta entera en el primer cuadro. |
| Corte | Uno solo, lento y hacia abajo, con crujido de cristal. |
| Mitades | Se abren a izquierda y derecha y quedan a la vista hasta el final. |
| Recompensa | Jugo de cristal líquido **dorado** que brota de adentro, desde el centro de las caras del corte, y queda en un charco. |
| Final | Quieto: el jugo se asienta, nada más se mueve y la cámara se acerca despacio. |
| Escena | Guante de satén negro, cuchillo de acero pulido, tabla de nogal oscuro, fondo negro y luz dorada lateral. |
| Etiqueta | El nombre de cada fruta en dorado, arriba a la izquierda (lo pone el normalizador). |
| Audio | Crujido de cristal, un "clink" cuando caen las mitades, el estallido del jugo y crujidos suaves al final. Sin música ni voz. |

## 2. El prompt (plantilla r10, fija)

Usa `prompts/plantilla_r10.py`. Por fruta solo cambian 5 variables:

| Variable | Qué es | Ejemplo (banana) |
|---|---|---|
| `fruit` | Nombre en inglés | `banana` |
| `look` | Aspecto real: forma, color de la piel, detalles | `a ripe banana lying on its side, gently curved, with a bright yellow peel, soft green tips...` |
| `cut` | Cómo se corta | `straight down through the middle` o `straight down along its whole length, splitting it lengthwise` |
| `inside` | Interior real, en cristal no transparente | `creamy pale-yellow crystal flesh with a fine sparkling grain like sugar glass, not transparent...` |
| `juice` | Jugo | `thick, slow, glossy golden liquid-glass juice` |

Palabras prohibidas en el prompt: **honey, pour, drizzle, above, from the top**. El script avisa si aparecen.

Se encargan **2 variantes (A y B) por fruta**, porque Veo no siempre obedece. Se queda la mejor y, si fallan las dos, se cambia la fruta.

## 3. Revisión de cada clip (antes de armar el Short)

Con la hoja de cuadros de `scripts/sheet.py`. **Se rechaza el clip** si pasa cualquiera de estas cosas en los primeros 7 s:

- [ ] El cristal se vuelve transparente o la fruta no se reconoce.
- [ ] Una mitad desaparece o sale de cuadro.
- [ ] Cae líquido desde arriba, o el jugo no sale de la fruta.
- [ ] El cuchillo no está apoyado en el primer cuadro.
- [ ] Aparece una segunda mano o un segundo cuchillo, o la mano aparece sin guante.
- [ ] Aparecen letras o deformaciones.
- [ ] El audio tiene silencios largos o golpes fuertes.

Después del segundo 7 puede pasar cualquier cosa, porque el normalizador lo corta.

## 4. Textos de YouTube

| Campo | Plantilla |
|---|---|
| Título | `Glass Fruit ASMR \| <Fruta 1> & <Fruta 2> <emojis>` (máximo 60 caracteres) |
| Descripción | `A <fruta 1> and a <fruta 2>, both made of glass, cut by a hand in a black satin glove with crisp, crunchy glass sounds. Watch the golden juice flow out from inside each one. Follow for a new glass fruit every day.` |
| Etiquetas | 12 a 15, separadas solo por coma: generales (`asmr,satisfying,oddly satisfying,asmr no talking`), del nicho (`glass fruit asmr,cutting glass fruit,glass cutting asmr,luxury asmr,black glove asmr,crunchy asmr`) y 2 a 4 de las frutas (`glass mango,mango asmr`). |
| Hashtags | `#ASMR #GlassFruit #<Fruta1> #<Fruta2>` (el escenario agrega `#Shorts`). |
| Ajustes | Privado al subir, contenido sintético declarado, no es para niños, categoría Entretenimiento. |

Emojis: solo el emoji exacto de cada fruta (🍑 🍎 🍏 🍐 🥭 🥝 🥑 🍌 🍓 🍇 🍒 🍋); si la fruta no tiene uno, ✨.

## 5. Publicación

- Make lo sube en **privado**. Tú lo revisas en Studio y lo **programas** para las **19:00** (hora de Uruguay y Argentina), el mismo horario todos los días.
- Programar la publicación en Studio no es automatizar la generación: cada video ya pasó por tu aprobación.

## 6. Costo por Short

- 2 frutas × 2 variantes = 4 clips = 120 créditos de Kie (≈ US$0,60).
- Si hay que repetir una fruta, hasta 6 clips (180 créditos).
- Make: 7 operaciones.
