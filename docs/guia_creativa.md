# Guía creativa y aprendizajes

Actualizada al 14/12. La misma guía vive en el data store de Make, en la fila `guia-creativa`.

## Identidad

- Canal de ASMR surrealista de cortes perfectos, con estética de lujo y una recompensa visual inesperada.
- Negro, dorado y brillo: guante de satén negro, cuchillo de acero pulido, tabla de nogal oscuro y fondo negro.
- Atemporal: sin fechas festivas ni temporadas.
- Competimos con la consistencia y la calidad de la recompensa, no con ser cada vez más raros.
- Un solo nicho por canal. Otros temas, como autoayuda, irían en otro canal.

## La promesa de cada video

1. **El exterior despierta curiosidad:** la fruta entera, brillante y de color intenso.
2. **El corte da satisfacción:** el cuchillo ya está apoyado en el primer cuadro y corta despacio, con crujido de cristal.
3. **El interior supera las expectativas:** las dos mitades se abren hacia los costados y **quedan a la vista hasta el final**. Nunca desaparece una mitad.

## Firma visual (13/12)

- Cristal **opaco y de color intenso**, tipo Murano, que sigue opaco durante todo el corte.
- La fruta tiene que **parecer la fruta real** con una capa de cristal: se tiene que notar que es un durazno, una manzana o una naranja.

## Recompensa (14/12)

- El líquido sale **siempre de adentro** de la fruta: brota del centro y de las caras del corte, y queda en un charco.
- **Nunca cae desde arriba** ni parece que alguien lo vierte. Pasó en el durazno, la cereza y otros cortos de 8 s.
- En el prompt:
  - describirlo como el jugo de la propia fruta, en cristal líquido dorado o del color de la fruta;
  - **no usar la palabra "honey"**, que provoca chorros desde arriba;
  - no pedir que siga saliendo hasta el final;
  - cerrar con un final quieto: *"Then the juice settles into a still, glossy puddle around the two halves. All of the juice comes out of the fruit itself. In the final seconds nothing else moves..."*.
- Al unir dos clips, el normalizador corta cada uno a 7 s, y eso también saca una gota tardía.

## Regla del primer segundo (17/12)

- La fruta que abre el video se tiene que **reconocer al instante** (durazno, frutilla, naranja, kiwi, carambola) o verse **claramente extraña** (frutilla blanca, kiwano).
- Una fruta rara sin forma clara en el primer cuadro hace que la gente deslice antes de que pase algo. El Mango Miyazaki abrió como una bola roja: 34 % se quedaron a mirar contra 71 % del Durazno y Kiwi, con el mismo % reproducido (109 %). El contenido gustó; el arranque no se entendió.
- Las frutas raras difíciles de reconocer (Miyazaki, Mangostán, Sandía negra, Manzana negra) van **segundas**, cuando el espectador ya se quedó.

## Qué frutas funcionan

| Funcionaron con aspecto real | Evitar |
|---|---|
| Durazno, manzana negra (Black Diamond), kiwi, mango Miyazaki | Frutas chicas y redondas (cereza, arándano): salen bolas de cristal transparentes |
| Naranja acostada y cortada al medio: muestra la rueda de gajos y se ve real (16/12) | Banana: sale de juguete o como una cápsula (16/12). No usarla más |
| Pera y frutilla (el más visto, con las mitades a la vista y jugo de la propia fruta) | Cristal que se vuelve transparente al entrar el cuchillo (pera de prueba del 13/12) |
| | Fruta que parece un jarrón (higo) |
| | Cítricos sin la plantilla r10: Veo los convertía en fruta real |

Por ahora no repetir cereza ni pera; variar las frutas.

La plantilla de prompt que funciona hoy está en `prompts/plantilla_r10.py`. Cambias solo la fruta, su aspecto, el corte, el interior y el color del jugo.

## Métricas (exportación de YouTube Studio, 28 días al 14/12)

| | Dos frutas (14–17 s) | Una fruta (8–9 s) |
|---|---|---|
| Shorts | 7 | 5 |
| Vistas interesadas | 4.037 | 405 |
| Se quedaron para mirar | 60 % | 33 % |
| Porcentaje reproducido | 86 % | 110 % |
| Horas de reproducción | 17,0 | 1,55 |
| Suscriptores | 10 | 1 |

- **Formato elegido: dos frutas por Short.**
- "Vistas" cuenta cada inicio o repetición. Para comparar, usa **vistas interesadas** y **se quedaron para mirar**. En Shorts de 8 s, las vistas engañan: el mango mostraba 745 vistas, pero solo 201 interesadas.
- Cada Short recibe su empujón en unos 2 días.

## Regla a las 48 h de publicar

| Si... | Entonces |
|---|---|
| Se quedaron para mirar **menos del 45 %** | Cambiar el arranque (primer cuadro y primer segundo). |
| Porcentaje reproducido **menos del 70 %** (en 14–16 s) | Cambiar el medio o la recompensa. |
| Los dos números bien, pero pocas vistas | Fue suerte de distribución: no cambiar el formato. |

Cambia **una sola cosa por Short** y anota antes qué esperas que pase. Así cada video enseña algo.

## Historial de Shorts recientes

| Fecha | Short | YouTube | Nota |
|---|---|---|---|
| 13/12 | Glass Peach ASMR 🍑 What's Inside? | `CeQ6veRJuBU` | Arranque nuevo: 75 % se quedaron. Gota desde arriba. |
| 13/12 | Cherry Made of Glass ✨ Crunchy ASMR Cut | `U2ToaCRsSeU` | La cereza no parece cereza. 55 % se quedaron. |
| 14/12 | Glass Fruit ASMR \| Black Diamond Apple & Banana 🍎🍌 | `7hHVqEl2PHk` | Primera con firma opaca y final quieto. Subida en privado. |
| 16/12 | Glass Fruit ASMR \| Peach & Kiwi 🍑🥝 | `wauUVRg3-oc` | Día 1. 914 vistas y +4 suscriptores en la primera hora. |
| 17/12 | Glass Fruit ASMR \| Miyazaki Mango & Orange 🥭🍊 | `BuljKMRS6Dc` | Día 2. Primera naranja; reemplazó a una banana que se veía de juguete. |
| 18/12 | Glass Fruit ASMR \| White Strawberry & Plum 🍓💜 | `acUEIKJbfdY` | Día 3. Escribir en el prompt "nada desde arriba" provocó hilos desde arriba: no nombrar el problema. |
| 19/12 | Glass Fruit ASMR \| Star Fruit & Orange ⭐🍊 | `5ep9FWpEfC8` | Día 4. El durazno falló 5 de 6 veces con el prompt actual: sale del calendario. La naranja salió limpia 2 de 3. |

## Prueba imagen → video (19/12, durazno)
- Imagen inicial hecha en Higgsfield (Nano Banana, 9:16), marca recortada, alojada en el proyecto Vercel `asmr-inicio` y pasada a Veo 3 Lite en Kie con `imageUrls`.
- **El arranque sale perfecto:** fruta reconocible, cristal opaco, cuchillo ya hundido. Resuelve el primer segundo.
- **El interior sale como fruta real**, no cristal: la imagen solo muestra la cáscara.
- **El durazno sigue goteando desde arriba** (3 de 3 clips: A, B y C). Pedir que la mano apoye el cuchillo en la tabla (C) lo empeoró: un hilo desde arriba durante 3 s. Con el durazno el sesgo de Veo es fuerte (8 de 9 fallos en total). **Durazno descartado** hasta nuevo aviso, también con imagen inicial.
- Próximo uso del método: frutas difíciles de reconocer (mangostán, sandía negra), no frutas que gotean.
