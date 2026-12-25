# Vídeo con dependienta · «¿Qué cable necesita su iPhone?» (guion listo para generar)

Escrito el 25/12/2026 y revisado por otro agente el mismo día (cambios en el apartado 10). **Nada generado, nada
publicado, nada subido.** No se ha gastado ningún crédito de Higgsfield (los precios de abajo son presupuestos pedidos
hoy, que no cobran).

## Resumen para el dueño

Es un vídeo nuevo con la misma dependienta del anuncio que más vendió, pero con otro tema: «¿Qué cable necesita su
iPhone?». En 15 segundos, en la mesa de envíos de la tienda online y con las cajas reales en la mano, explica que el
iPhone 15 o posterior lleva cable USB-C, que del 8 al 14 lleva Lightning, que el adaptador de 20 W sirve para los dos y
que quien necesite los dos puede elegir un pack de cada uno (opción «1 pack»); todo está comprobado hoy en
apple.com/es. Se puede generar en Higgsfield cuando haya créditos: cuesta entre 42 y 69 (ahora quedan 1,2, que no
llegan ni para un intento de 15; con unos 80 hay margen). Los precios, el cable de regalo hasta el 6 de enero y la
línea legal se ponen después, en el montaje: así la voz no dice ningún precio ni ninguna fecha, y el vídeo sigue
sirviendo cuando acabe la promoción.

---

## 1. Idea

- **Quién habla:** la vendedora de Pillatumovil, la misma chica del vídeo que vendió en noviembre
  (`anuncios/2026-11/video-persona/fotograma-dependienta-real-v7.png`). Es la vendedora, **no** una clienta: no cuenta
  que lo haya comprado ni da su opinión. Así no es una reseña inventada.
- **Dónde:** la mesa de envíos de una tienda online, ordenada: cajas de envío de cartón sin marcas, una impresora de
  etiquetas, cinta, papel kraft. Detrás, una pared azul noche con el neón «pillatumovil». Nada de tienda a pie de calle:
  la tienda es solo online.
- **Qué enseña:** las tres cajas reales. En las manos, las dos cajas de cable (USB-C y Lightning). En la mesa, la caja
  del adaptador, que vale para las dos.
- **Por qué este tema:** responde a la duda que frena la compra («¿cuál es el mío?»), es distinto de los anuncios activos
  (regalo, original o genérico, estrena iPhone) y no depende de ninguna fecha. Como mucha gente pasa el vídeo en los
  primeros segundos (no tenemos el dato medido), el precio y la web salen en pantalla desde el principio.

## 2. Guion hablado (15 s, español de España, de usted)

La voz no dice precios ni fechas: van en pantalla y se pueden cambiar sin rehacer el vídeo. Los números van escritos
en letra para que el generador los lea bien.

| Tiempo | Qué dice | Qué hace |
|---|---|---|
| 0,0–2,0 s | «¿Qué cable necesita su iPhone?» | Mira a cámara y sostiene las dos cajas de cable a la altura del pecho, una en cada mano, con el frente hacia la cámara. |
| 2,0–4,8 s | «¿iPhone quince o posterior? Este: USB-C.» | Levanta un poco la caja del cable USB-C (su mano derecha, a la izquierda de la imagen). Ligero acercamiento de cámara. |
| 4,8–7,4 s | «¿Del iPhone ocho al catorce? Este: Lightning.» | Baja la USB-C y levanta la caja del cable Lightning (su mano izquierda). |
| 7,4–10,2 s | «El adaptador de veinte vatios sirve para los dos.» | Deja las dos cajas de cable en la mesa, una a cada lado de la del adaptador, y toca la caja del adaptador. |
| 10,2–12,8 s | «¿Necesita los dos? Elija un pack de cada.» | Toca la caja del cable USB-C y luego la del Lightning («uno de cada») y sonríe. |
| 12,8–15,0 s | (no habla) | Deja las tres cajas en fila (USB-C · adaptador · Lightning), sonríe y señala hacia abajo, al botón «Comprar». Aquí entra la tarjeta final. |

Texto seguido (para la voz o los subtítulos): «¿Qué cable necesita su iPhone? ¿iPhone 15 o posterior? Este: USB-C.
¿Del iPhone 8 al 14? Este: Lightning. El adaptador de 20 W sirve para los dos. ¿Necesita los dos? Elija un pack de
cada.» Son unas 70 sílabas en 12,8 s, un ritmo tranquilo.

Por qué «Elija un pack de cada» y no «Combínelos con un pack» (revisión): dicho en voz alta, «combínelos con un pack»
se puede entender como que un solo pack trae los dos cables. Cada pack es adaptador + 1 cable; para tener los dos
cables hay que poner un «1 pack» USB-C y un «1 pack» Lightning (la tienda les aplica el precio de 2 packs).

Por qué «del 8 al 14» y no «14 o anterior»: en apple.com/es, el adaptador de 20 W solo aparece como compatible desde el
iPhone 8 (ver el apartado 9). Decir «14 o anterior» incluiría el iPhone 7 y anteriores, y eso Apple no lo dice.

## 3. Referencias para adjuntar (rutas del repositorio)

Todas están en `anuncios/2026-12/nuevo-tema/dependienta-que-cable/referencias/`. Se adjuntan en este orden, como
`image_references`:

| N.º | Archivo | Qué es |
|---|---|---|
| 1 | `ref-1-dependienta.png` | Cabeza, cuello y escote de la camiseta negra de la dependienta, de `video-persona/fotograma-dependienta-real-v7.png`, cortada por encima del móvil que tenía en la mano y con el fondo de tienda física (expositor de iPhones con logotipo de Apple, tarjetas de precio) cambiado por un gris liso. Solo sirve para la cara, el pelo y la ropa. |
| 2 | `ref-2-tres-cajas-escala-real.png` | Las tres cajas reales a escala, en la misma línea: cable USB-C, adaptador y cable Lightning. |
| 3 | `ref-3-caja-adaptador-20w.png` | Frontal real del adaptador, con la pestaña de colgar (sale de `caja_real('cargador')`, lo mismo que `pack_real()`). |
| 4 | `ref-4-caja-cable-usb-c.png` | Frontal real del cable USB-C de 60 W (sale de `caja_real('cable')`). |
| 5 | `ref-5-caja-cable-lightning.png` | Frontal real del cable USB-C a Lightning. **Nuevo:** sale de la foto del dueño `fotos/reales/cajas-frente-lightning.jpg`, enderezada como `caja_real()` y sin la ampliación x4 (se inventaba letras: «Cable» salía como «Cetble»); la pestaña y su ranura se miden en la foto. El dueño debe mirarlo antes de usarlo. |
| 6 | (fotograma inicial del paso A) | Solo en el paso B, siempre el último, cuando exista y pase el control. |

El número de la tabla es el que usan los prompts («reference 3», etc.): hay que adjuntarlas en este orden.

- Se rehacen con `taskset -c 2,3 python3 referencias/hacer_referencias.py CARPETA_SALIDA` (en local, sin créditos,
  unos 10 s). Ya no necesita ningún modelo: el fondo de la ref-1 se quita con GrabCut de OpenCV.
- **No usar** `fotos/cine/`: son recreaciones con errores (en la Lightning, por ejemplo, el texto va en una línea y en
  la real va en dos). Tampoco fotos en bruto con su fondo (la de la Lightning tiene una bolsa de Apple detrás).
- Lo que tiene que salir en cada caja, tal cual:
  - adaptador: «USB-C» / «20W Power Adapter» y el dibujo del enchufe europeo; es la más grande (79 × 86 mm), un poco
    más alta que ancha;
  - cable USB-C: «USB-C» / «60W Charge Cable (1 m)», dos conectores USB-C y el cable trenzado; casi cuadrada (67 × 65 mm);
  - cable Lightning: «USB-C to Lightning» / «Cable (1 m)» en dos líneas, un conector USB-C y otro Lightning, con el
    cable liso; casi cuadrada (67 × 65 mm);
  - las tres: blancas, cerradas, con pestaña de colgar de esquinas redondas y ojal «euro» (una ranura con un círculo
    en el centro).

## 4. Prompts de generación (en inglés)

### Paso A · fotograma inicial (gpt_image_2_6, 9:16, 2 variantes)

```
Photorealistic vertical 9:16 photo, shot on a recent smartphone, natural and unpolished, not a 3D render.

The same young woman as reference image 1 (same face, dark-brown hair loosely tied back, natural make-up,
plain black crew-neck t-shirt). Use reference 1 ONLY for her identity and clothes (its plain grey background
is not part of the scene).

She is the shop's own salesperson, the person who packs the orders: she stands on the staff side of the tidy
packing desk of a small ONLINE shop and smiles at the camera. In her right hand (left of frame) she holds the
"USB-C 60W Charge Cable (1 m)" box from reference 4; in her left hand (right of frame) the "USB-C to Lightning
Cable (1 m)" box from reference 5; both at chest height, fronts square to the camera, fingers only on the box
edges, never covering the printing. The "USB-C 20W Power Adapter" box from
reference 3 stands upright on the desk in front of her, front to camera.

Boxes: copy references 2-5 exactly - white sealed retail boxes, rounded hanging tab with a euro slot,
same proportions, same printed text and artwork. Reference 2 shows the true relative size: the adapter box is
the largest and slightly taller than wide; both cable boxes are almost square and smaller, each about the
width of her palm.

Setting: light oak worktop; a neat stack of small plain kraft shipping boxes with no print; a compact white
thermal label printer with a blank label; a tape dispenser; a roll of kraft paper. Behind her a matte deep
night-blue wall with a warm ivory neon sign in lowercase reading exactly "pillatumovil" (one word), and an
open shelf with more plain kraft boxes. Soft daylight from a window on the left, warm glow from the neon,
shallow depth of field, boxes and face sharp.

Do not add: any text or captions, any other logo or brand, any Apple logo other than the one already printed on
the reference boxes, phones, laptops, screens, posters, price tags, extra boxes or products, opened boxes or
unboxing, shopping bags, a customer or influencer look, extra fingers or deformed hands.
```

### Paso B · vídeo principal (muse_video_2_0, generate, 15 s, 9:16, con audio)

```
Vertical 9:16 video ad filmed on a smartphone, natural and unpolished, 15 seconds, one continuous handheld take
(no cuts), native audio.
Spanish from Spain (Castilian accent), formal "usted". NOT Latin-American Spanish.

CHARACTER: the young woman from reference image 1 - same face, dark-brown hair loosely tied back, natural
make-up, plain black crew-neck t-shirt. Use reference 1 only for her identity and clothes (its plain grey
background is not part of the scene). She is the shop's own salesperson, the person who packs the orders,
standing on the staff side of the packing desk and explaining the products: warm, confident and relaxed,
talking straight to the camera. She is NOT a customer: she never unboxes, reviews or shows off a purchase, and
never says she bought or tried anything.

SETTING: the tidy packing and shipping desk of a small ONLINE shop (not a high-street store). Light oak
worktop with a neat stack of small plain kraft shipping boxes (no print), a compact white thermal label
printer with a blank label, a tape dispenser and a roll of kraft paper. Behind her: a matte deep night-blue
wall with a warm ivory neon sign in lowercase reading exactly "pillatumovil" (one word, this spelling), and
an open shelf with more plain kraft boxes. Soft daylight from a window on the left plus the warm neon glow.
Real, clean and bright, like a real small business filmed on a new phone.
If reference 6 (the opening frame) is attached, the video starts exactly on that frame.

PRODUCT - copy references 2 to 5 exactly, do not redesign: three white, sealed retail boxes with a rounded
hanging tab that has a euro slot.
 - "USB-C / 20W Power Adapter" box (reference 3): the largest, slightly taller than wide.
 - "USB-C / 60W Charge Cable (1 m)" box (reference 4): almost square, smaller, two USB-C plugs, braided cable.
 - "USB-C to Lightning / Cable (1 m)" box (reference 5): almost square, same size as the USB-C cable box, text
   on two lines, one USB-C plug and one Lightning plug, smooth cable.
Reference 2 shows the true relative size: each cable box is about the width of her palm. The printed text and
artwork never change, the boxes never open, bend, melt, swap or float. Her fingers hold only the box edges and
never cover the printing.

BEATS (dialogue in Spanish exactly as written; she speaks clearly, natural pace, short pauses):
0.0-2.0s  Medium close-up, chest up. She holds the USB-C cable box in her right hand (left of frame) and the
          Lightning cable box in her left hand (right of frame), fronts to camera, and asks:
          "¿Qué cable necesita su iPhone?"
2.0-4.8s  Slight push-in. She lifts the USB-C cable box a little closer to the lens:
          "¿iPhone quince o posterior? Este: USB-C."
4.8-7.4s  She lowers it and lifts the Lightning cable box:
          "¿Del iPhone ocho al catorce? Este: Lightning."
7.4-10.2s She sets both cable boxes on the desk, one on each side of the adapter box, and taps the adapter box:
          "El adaptador de veinte vatios sirve para los dos."
10.2-12.8s She touches the USB-C cable box, then the Lightning cable box (one of each), small smile:
          "¿Necesita los dos? Elija un pack de cada."
12.8-15.0s No speech. She lines up the three boxes (USB-C cable, adapter, Lightning cable), fronts to camera,
          smiles and points down towards the bottom of the frame. Hold the last pose steady for one second.

PRONUNCIATION: "iPhone" = "ái-fon"; "USB-C" = "u, ese, be, ce"; "Lightning" = "láit-nin";
"un pack" = "un pak". Say every word; do not add words.

CAMERA: handheld phone, natural micro-movement, eye level, crisp focus on her face and the boxes, gentle
push-ins only, no cuts, no zoom jumps.
AUDIO: clear close-mic female voice, warm and friendly; quiet room tone and faint paper/packing sounds;
no music.

DO NOT: no on-screen text, subtitles, captions, watermarks or labels of any kind (added later); no other
brands or logos (no logos on clothes, shelves or shipping boxes; no extra Apple logos anywhere except the
artwork already printed on the three boxes); no phones, laptops or screens; no fake reviews, no "I bought
it", no testimonials; she is never a customer (no unboxing, no opened boxes, no shopping bags, no haul or
influencer-review feel); no prices or dates spoken; no distorted hands or extra fingers; the boxes must not
change shape, size, text or artwork between frames; no Apple Store look; no music.
```

Audio de referencia (solo si en el intento 1 la voz no suena de España): añadir como `audio_references`
`anuncios/2026-11/video-persona/voz-dic.mp3` (la voz «Elena» del vídeo que vendió) y sumar al prompt:
`The audio reference is ONLY for the voice timbre and accent; do not reuse any of its words.`

### Paso C · planos de recurso (muse_video_2_0, 5 s, 9:16, sin voz)

Sirven para tapar un fallo puntual del plano principal (una mano, una caja que se tuerce) o para la versión 4:5.
Llevan las mismas referencias 1 a 5 y el mismo bloque «DO NOT».

- **B1 · Preparar el pedido (5 s).** `Close-up from 45 degrees above the oak packing desk: the same woman's hands
  (black t-shirt sleeves) place one adapter box and one USB-C cable box, fronts up and readable, into a small open
  plain kraft shipping box and close the flaps. Only these two boxes go in. Room tone only, no speech.`
  Uso: 1,5 s para tapar un fallo entre 0 y 10,2 s, con la voz del plano principal debajo. Nunca encima de
  «¿Necesita los dos?…»: un adaptador con dos cables en la misma caja haría pensar que un pack trae los dos cables
  (cada pack es adaptador + 1 cable).
- **B2 · La etiqueta (5 s).** `The compact white thermal label printer feeds out a blank white label; her hand
  sticks it on a closed plain kraft box and puts the box on a small stack; the "pillatumovil" neon glows out of
  focus behind. Room tone only.` Uso: fondo desenfocado de la tarjeta final, o arranque de una versión B.
- **B3 · Las tres cajas (opcional).** Mejor en local y sin créditos: las tres cajas reales (`ref-2`, sin fondo) sobre
  un fotograma de la mesa, con un acercamiento lento. Si se hace con IA, las letras de las cajas suelen fallar.

## 5. Textos en pantalla (los ponemos en el montaje)

Medidas en coordenadas 1080 × 1920; a 4K se multiplica por 2. Todo dentro de la zona que se ve en Reels, Historias y el
recorte 4:5: x 100–980, y 297–1151 (la misma que `tools/video_dependienta_dic.py`). Colores de la marca: noche
`#0B0F1A`, marfil `#F4F1EA`, oro champán `#C9A86A` (en vídeo se ha usado `(214, 180, 112)` para que se lea mejor).
Letras de `tools/fuentes/`: Unbounded 800 para los subtítulos y Archivo para lo demás. Nunca «hecho con IA» ni
parecido: la casilla de IA de Meta la marca el dueño.

**Subtítulos** (Unbounded 800, blanco con borde negro, 58 px, bajo la barbilla, en trozos de 2 a 4 palabras, con los
tiempos medidos sobre la voz real):
«¿Qué cable necesita / su iPhone?» · «¿iPhone 15 / o posterior?» · «Este: USB-C.» · «¿Del iPhone 8 / al 14?» ·
«Este: Lightning.» · «El adaptador de 20 W / sirve para los dos.» · «¿Necesita los dos? / Elija un pack de cada.»

**Etiquetas:**

| Tiempo | Dónde | Texto |
|---|---|---|
| 0,0–13,0 s | arriba a la derecha, x 720–980, y 300–440 | Sello oro: «Cable de regalo · con 2 o 3 packs · hasta el 6 de enero». Debajo, en marfil: «pillatumovil.com · tienda online». Si se publica después del 06/01, solo la línea de la web. |
| 2,0–13,0 s | píldora abajo, y 1040–1140 | «Adaptador + cable, originales de Apple · 19,99 €» |
| 2,0–4,8 s | junto a la caja USB-C | «iPhone 15 o posterior → USB-C» y, en pequeño, «también 16e, 17e, Air y Duo» |
| 4,8–7,4 s | junto a la caja Lightning | «Del iPhone 8 al 14 → Lightning» y, en pequeño, «también SE (2.ª y 3.ª gen.)» |
| 7,4–10,2 s | junto a la caja del adaptador | «Adaptador USB-C de 20 W · el mismo para los dos» |
| 10,2–12,8 s | sobre la mesa | «Un «1 pack» de cada: puede combinar USB-C y Lightning» |

Si las cajas que dibuja la IA se ven raras en algún plano, las etiquetas de las cajas llevan además el recorte real
pequeño (`ref-4` USB-C, `ref-5` Lightning, `ref-3` adaptador), para que siempre se vea la caja de verdad.

**Tarjeta final** (de 13,0 a 15,0 s, con un fundido de 6 fotogramas, sin negro; fondo noche y acercamiento lento del
2,5 %, como en el vídeo de diciembre):

1. Logo `marca/v3/movil-p_logo-horizontal-oscuro-transparente.png`, arriba.
2. Las tres cajas reales en fila (las de `ref-2`, sin fondo), con sombra de contacto, y justo debajo «Cada pack:
   adaptador + 1 cable (USB-C o Lightning)», para que nadie entienda que las tres cajas van por 19,99 €.
3. «1 pack 19,99 € · 2 packs 33,99 € · 3 packs 45,99 €» (los precios en oro).
4. «Puede combinar USB-C y Lightning con la opción «1 pack»».
5. Píldora oro: «Con 2 o 3 packs, cable de regalo · hasta el 6 de enero» (fuera si se publica después del 06/01).
6. «En Apple, adaptador + cable: 38,00 € (precio del 25/12/2026)» en marfil, sin tachar y nunca en rojo. Antes de
   publicar se vuelve a mirar el precio en apple.com/es y se cambia la fecha (o el precio).
7. «Envío gratis» y, grande, «pillatumovil.com», con el botón dibujado «Toque «Comprar»».
8. Abajo, en pequeño (22 px como mínimo): «Precios con IVA. Tienda online independiente, no afiliada a Apple Inc.»

No se pone ningún plazo de entrega, ningún precio «antes», ningún tachado, ni «quedan pocas».

## 6. Coste (presupuestos pedidos hoy en Higgsfield, sin gastar nada)

| Paso | Modelo | Precio de hoy | Intentos | Créditos |
|---|---|---|---|---|
| A · fotograma inicial | gpt_image_2_6, 9:16, 2 variantes | 2 | 1–2 | 2–4 |
| B · vídeo principal | muse_video_2_0, 15 s, 9:16 (720p, con audio) | 15 | 2–3 | 30–45 |
| C · recursos B1 y B2 (y un repetido) | muse_video_2_0, 5 s, 9:16 | 5 cada uno | 2–4 | 10–20 |
| **Total** | | | | **42–69** |

- Quedan 1,2 créditos: no llegan ni para un intento del paso B (15). Hay que recargar. Lo mínimo para probar es
  15 (un intento de B, sin fotograma A ni recursos); el plan completo, de 42 a 69; con unos 80 hay margen para el peor
  caso.
- El paso al 4K, el montaje, los textos y la tarjeta final se hacen en local y no cuestan créditos.
- No conviene repetir lo de noviembre (Intone con boca sincronizada, 203 créditos): Muse ya genera la voz con la boca.
- Antes de cada generación hay que pedir el presupuesto (`estimate_video_cost`) y comprobar que coincide.

## 7. Pasos para hacerlo

Todo con `taskset -c 2,3` y `ffmpeg -threads 2`. Los brutos y el máster no entran en el repositorio por tamaño.

0. **Antes de empezar:** saldo de 70 créditos o más; fecha de hoy (si ya es 07/01/2027 o más tarde, fuera todo lo del
   regalo); precio de Apple de las tres piezas en apple.com/es (si cambia, se cambian la tarjeta final y el texto de
   Meta); que el dueño haya visto `ref-5-caja-cable-lightning.png`.
1. Subir `ref-1` … `ref-5` a Higgsfield (`media_upload`, `curl -X PUT`, `media_confirm`).
2. **Paso A:** `generate_image` con `gpt_image_2_6`, 9:16, `count` 2, el prompt A y las referencias en el orden del
   apartado 3. Control a tamaño completo: textos de las tres cajas tal cual, pestaña con ojal, proporciones (el
   adaptador, la más grande), manos con cinco dedos, el neón bien escrito y nada más escrito. Si ninguna pasa, una
   ronda más. Si tampoco, se sigue sin fotograma inicial.
3. **Paso B:** presupuesto (15), y `generate_video` con `muse_video_2_0`, `mode` generate, `duration` 15,
   `aspect_ratio` 9:16, `image_references` [ref-1, ref-2, ref-3, ref-4, ref-5 y, al final, el fotograma A si lo hay]
   y el prompt B.
4. **Control del vídeo** (`ffmpeg -threads 2 -i clip.mp4 -vf fps=4 qc/%03d.png` y verlo con sonido):
   - dice exactamente las cinco frases, con acento de España, y no añade nada (ni precios, ni fechas, ni plazos);
   - «iPhone», «USB-C» y «Lightning» se entienden;
   - la boca va con la voz;
   - las cajas no cambian de forma ni de texto; la USB-C en su mano derecha y la Lightning en la izquierda;
   - manos sin deformar; sin texto en pantalla, sin otras marcas, sin pantallas;
   - parece la vendedora, no una clienta: no abre cajas, no hay bolsas, no enseña «lo que se ha comprado»;
   - es la misma chica de la referencia 1.
   Si falla, otro intento añadiendo al prompt el arreglo concreto (por ejemplo, «the Lightning box text is on two
   lines: "USB-C to Lightning" / "Cable (1 m)"» o «speak a little slower»). Tres intentos como máximo.
5. **Paso C:** B1 y B2 (5 créditos cada uno), con el mismo control de cajas y manos.
6. **4K en local:** `python3 tools/mejorar_4k.py clip.mp4 clip-4k.mp4 MODELOS --cara gfpgan` (SPAN + GFPGAN, como los
   planos de Intone). Antes, `--prueba` con un fotograma para comparar.
7. **Montaje a 24 fps** (como `tools/montaje_dependienta_dic.sh`): el plano principal entero; B1 solo si hace falta
   tapar algo, con la voz del principal debajo; los cortes, en silencios; ambiente de la sala en los huecos.
8. **Textos y tarjeta:** un script nuevo, `tools/video_que_cable.py`, hecho a partir de `tools/video_dependienta_dic.py`
   (mismos márgenes, letras y colores, rótulos fotograma a fotograma). Lleva la tabla del apartado 5, la opción
   `--apple DD/MM/AAAA` para la fecha del precio de Apple y una opción para quitar el regalo. Las cajas de la tarjeta
   salen de `pack_real()` y de `referencias/hacer_referencias.py`.
9. **Salidas** (como `tools/corte_dependienta_15s.sh`): 2160 × 3840 (Reels, Historias, Instagram), 1080 × 1920 (para
   verlo en el móvil) y 1440 × 1800 en 4:5 (feed de Facebook, recortando por plano para que entren la cara y los
   textos). Miniatura: el fotograma 0, pasado de BT.709 a BT.601.
10. **Revisión de otra persona o agente:** las frases del guion, la fecha del precio de Apple, la línea legal, nada de
    «hecho con IA», ningún plazo de entrega, ninguna otra marca y las letras de las cajas.
11. Se le enseña al dueño. Solo con su visto bueno se sube a Meta (apartado 8). Se anota en `anuncios/2026-11/LEEME.md`.

## 8. Texto para Meta

- Botón **Comprar**. Enlace: `https://pillatumovil.com/collections/packs`. **Ningún enlace en el texto principal.**
- Ubicaciones: 9:16 en Historias y Reels, 4:5 en el resto. Mejoras automáticas de Advantage+ apagadas (la
  «optimización del texto» puede quitar la fecha del precio de Apple).
- La casilla de contenido hecho con IA la marca el dueño. No se toca.
- Mismo conjunto y mismo presupuesto (no se cambia sin permiso del dueño). Si lleva el regalo, fin del anuncio el
  06/01/2027 a las 23:59.
- Parámetros de URL (campo aparte, opcional): `utm_source=meta&utm_campaign=dependienta-que-cable&utm_content=V1`.

**Texto principal 1**

```
¿Qué cable necesita su iPhone?
iPhone 15 o posterior: cable USB-C. Del iPhone 8 al 14: cable Lightning. El adaptador de 20 W sirve para los dos.
Adaptador + cable, originales de Apple, nuevos y en su caja precintada.
1 pack: 19,99 € · 2 packs: 33,99 € · 3 packs: 45,99 €. Puede combinar USB-C y Lightning con la opción «1 pack».
Con 2 o 3 packs, 1 cable de regalo por pedido, hasta el 6 de enero (pedidos hasta las 23:59, hora peninsular).
En Apple, adaptador + cable: 38,00 € (precio del 25/12/2026 en la web de Apple).
Envío gratis. Tienda online independiente, no afiliada a Apple Inc.
```

**Texto principal 2** (más corto)

```
iPhone 15 o posterior: USB-C. Del iPhone 8 al 14: Lightning. El mismo adaptador de 20 W para los dos.
Originales de Apple, nuevos y precintados: 19,99 € el pack. Con 2 o 3 packs, cable de regalo hasta el 6 de enero.
En Apple, adaptador + cable: 38,00 € (precio del 25/12/2026). Envío gratis.
Tienda online independiente, no afiliada a Apple Inc.
```

**Titulares:** 1. `¿Qué cable necesita su iPhone?` · 2. `USB-C o Lightning, con adaptador de 20 W` ·
3. `Puede combinar USB-C y Lightning`

**Descripción:** `Envío gratis · cable de regalo con 2 o 3 packs hasta el 6 de enero`

Desde el 07/01/2027: quitar las líneas del regalo (texto 1, línea 5; texto 2, «Con 2 o 3 packs…»; la descripción
queda en `Envío gratis`) y usar la versión del vídeo sin regalo. Antes de publicar, la fecha del precio de Apple se
cambia por la del día en que se compruebe.

## 9. Comprobado hoy en apple.com/es (25/12/2026)

Páginas descargadas con `curl` (agente por defecto). Lista completa, con las citas, en `fuentes-apple-2026-12-25.json`
(junto a este archivo).

| Lo que decimos | Dónde lo dice Apple | Cita |
|---|---|---|
| iPhone 15 o posterior → USB-C (también 16e, 17e, Air, Duo) | https://www.apple.com/es/iphone/compare/?modelList=iphone-15,iphone-14 | Fila «Conectividad»: iPhone 15, 15 Plus, 15 Pro, 15 Pro Max, 16, 16e, 17, 17e, Air, 18 Pro, Duo… → «USB-C» |
| Del iPhone 8 al 14 → Lightning (también SE 2.ª y 3.ª gen.) | misma página | iPhone 14, 14 Plus, 14 Pro, 14 Pro Max, 13…, SE (3.ª y 2.ª gen.)…, 8, 7 → «Lightning» |
| El cable USB-C (MW493ZM/A) es para el iPhone 15 o posterior | https://www.apple.com/es/shop/product/mw493zm/a/cable-de-carga-usb-c-de-60-w-1-metro | Compatibilidad, modelos de iPhone: de «iPhone Duo» a «iPhone 15 Plus»; ningún iPhone 14 o anterior |
| El cable Lightning (MUQ93ZM/A) es para el iPhone 14 o anterior | https://www.apple.com/es/shop/product/muq93zm/a/cable-de-usb-c-a-conector-lightning-1-m | Compatibilidad, modelos de iPhone: de «iPhone 14 Pro» a «iPhone 5»; ningún iPhone 15 o posterior |
| El adaptador de 20 W (MD3J4ZM/A) vale para los dos, del iPhone 8 en adelante | https://www.apple.com/es/shop/product/md3j4zm/a/adaptador-de-corriente-usb-c-de-20-w | Compatibilidad, modelos de iPhone: de «iPhone Duo» a «iPhone 8 Plus»; no lista el iPhone 7 |
| El cable Lightning se usa con el adaptador de 20 W | página del MUQ93ZM/A | «También puedes usar este cable con el adaptador de corriente USB-C de 18, 20, 29, 30, 61, 87 o 96 W de Apple para cargar tu dispositivo iOS.» |
| El cable USB-C se usa con un adaptador USB-C | página del MW493ZM/A | «Usa el cable de carga USB‑C con un adaptador de corriente USB‑C compatible para cargar tus dispositivos a toda velocidad desde una toma de corriente.» |
| En Apple, 38,00 € (precio del 25/12/2026) | las tres páginas de producto | `"currentPrice":{"amount":"19,00 €"}` en MD3J4ZM/A, MW493ZM/A y MUQ93ZM/A |

Apoyo (soporte de Apple España, https://support.apple.com/es-es/105099): «El iPhone 15 y modelos posteriores tienen
un conector USB-C».

Revisión independiente (25/12/2026, por la tarde): se volvieron a descargar con `curl` (agente por defecto) las tres
fichas y la página de comparar. Las tres fichas responden 200 y dan las mismas listas de compatibilidad, la misma frase
del cable Lightning con el adaptador de 18, 20… W, la misma del cable USB-C y «19,00 €» en las tres. En la fila
«Conectividad», los 42 modelos dan lo mismo que `fuentes-apple-2026-12-25.json`: USB-C del iPhone 15 en adelante
(16e, 17e, Air y Duo incluidos) y Lightning del iPhone 7 al 14 Pro Max y en los SE de 2.ª y 3.ª generación.
Nada que corregir en las afirmaciones.

**Descartado:** «iPhone 14 o anterior» a secas (el adaptador empieza en el iPhone 8); la velocidad de carga («50 % en
30 o 35 minutos»), que depende del modelo y ya se quitó de la web; y cualquier frase sobre seguridad u originales, que
este vídeo no necesita.

Los precios y la promoción de Pillatumovil son los del encargo: 1 pack 19,99 €, 2 packs 33,99 € (17,00 € cada uno),
3 packs 45,99 € (15,33 € cada uno), USB-C y Lightning combinables con «1 pack», 1 cable de regalo por pedido con 2 o 3
packs hasta el 06/01/2027 a las 23:59 (hora peninsular) y envío gratis.

## 10. Revisión independiente (25/12/2026)

Revisado por otro agente: compatibilidades vueltas a comprobar en apple.com/es (apartado 9, todo correcto), reglas del
anuncio, referencias y coste. Sin Higgsfield, sin créditos, sin publicar y sin commit. Cambios:

- **Frase 5 de la voz:** «¿Necesita los dos? Combínelos con un pack» pasa a «¿Necesita los dos? Elija un pack de
  cada». Dicha en voz alta, la primera se podía entender como que un pack trae los dos cables. Cambiados también el
  gesto, el prompt B, el subtítulo y la etiqueta de ese tramo.
- **Tarjeta final:** bajo las tres cajas, «Cada pack: adaptador + 1 cable (USB-C o Lightning)», para que no parezca
  que las tres van por 19,99 €. El recurso B1 mete en la caja de envío un solo pack (adaptador + cable USB-C) y no va
  nunca encima de «¿Necesita los dos?».
- **Que no parezca una clienta:** fuera «UGC» y «like a video call» de los prompts (empujan al estilo de reseña o de
  influencer); ahora es «la persona que prepara los pedidos», al otro lado de la mesa, y el «DO NOT» prohíbe abrir
  cajas, bolsas y el aire de «mire lo que me he comprado». Una línea más en el control del vídeo.
- **Logotipos:** las cajas ya no se describen como «Apple retail boxes» (la palabra invitaba a dibujar logotipos o
  una Apple Store); el prompt A prohíbe cualquier logotipo de Apple que no sea el impreso en las cajas de referencia.
- **ref-1 (dependienta):** la anterior traía de fondo el expositor de iPhones con logotipo de Apple, tarjetas de precio
  y el móvil en su mano, justo lo que el prompt prohíbe (y una tienda física, cuando la tienda es solo online). Ahora
  es cabeza, cuello y camiseta negra sobre gris liso, cortada por encima del móvil (GrabCut, en local).
- **ref-5 (caja Lightning) y ref-2:** la ampliación x4 se inventaba letras («Cable» salía como «Cetble») y la ranura
  de la pestaña estaba descentrada, con una segunda ranura fantasma. Ahora se endereza sin ampliar (letras tal cual en
  la foto: «USB-C to Lightning» / «Cable (1 m)», en dos líneas) y la pestaña, sus esquinas y la ranura se miden en la
  foto. ref-3 y ref-4 no cambian (idénticas píxel a píxel). Las versiones anteriores quedaron fuera del
  repositorio, en la carpeta de trabajo de la sesión. **El dueño sigue teniendo que mirar `ref-5` antes de usarla.**
- **Textos de Meta:** en el texto 1, la fecha va pegada al regalo («…1 cable de regalo por pedido, hasta el 6 de
  enero…»); en el texto 2, «En Apple, adaptador + cable: 38,00 €» (antes decía solo «En Apple, 38,00 €»).
- **Coste:** las cuentas cuadran (15 por intento de 15 s; 42–69 en total). Se añade que con 1,2 créditos no hay ni
  para un intento y que lo mínimo para probar son 15.
- **Apartado 1:** quitado «según nuestros datos de noviembre, la mayoría deja de ver el vídeo hacia el segundo 6»:
  ese dato no está en el repositorio.
