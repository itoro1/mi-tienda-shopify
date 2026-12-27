# Vídeo con dependienta · «¿Qué cable necesita su iPhone?» (guion listo para generar)

Escrito el 25/12/2026 y revisado por otro agente el mismo día (cambios en el apartado 10). Puesto al día el 27/12/2026
en la revisión del lote de dependienta (apartado 11): misma mesa de envíos que los otros tres vídeos, sin neón, la voz
acaba con «Toque «Comprar».», ficha `montaje.json` para `tools/montaje_dependienta_lote.py` y hechos vueltos a comprobar
hoy (`fuentes-apple-2026-12-27.json`). **Nada generado, nada publicado, nada subido.** No se ha gastado ningún crédito
de Higgsfield (los precios de abajo son presupuestos, que no cobran).

## Resumen para el dueño

Es un vídeo nuevo con la misma dependienta del anuncio que más vendió, pero con otro tema: «¿Qué cable necesita su
iPhone?». En 15 segundos, en la mesa de envíos de la tienda online y con las cajas reales en la mano, explica que el
iPhone 15 o posterior lleva cable USB-C, que del 8 al 14 lleva Lightning, que el adaptador de 20 W sirve para los dos y
que quien necesite los dos puede elegir un pack de cada uno (opción «1 pack»), y acaba con «Toque «Comprar»», como el
anuncio que vendió; todo está comprobado en apple.com/es (la última vez, el 27/12). Se puede generar en Higgsfield cuando haya créditos: cuesta entre 42 y 69 (ahora quedan 1,2, que no
llegan ni para un intento de 15; con unos 80 hay margen). Los precios, el cable de regalo hasta el 6 de enero y la
línea legal se ponen después, en el montaje: así la voz no dice ningún precio ni ninguna fecha, y el vídeo sigue
sirviendo cuando acabe la promoción.

---

## 1. Idea

- **Quién habla:** la vendedora de Pillatumovil, la misma chica del vídeo que vendió en noviembre
  (`anuncios/2026-11/video-persona/fotograma-dependienta-real-v7.png`). Es la vendedora, **no** una clienta: no cuenta
  que lo haya comprado ni da su opinión. Así no es una reseña inventada.
- **Dónde:** la mesa de envíos de la tienda online, la misma de los otros tres vídeos del lote: mesa de roble claro,
  cajas de envío de cartón sin marcas, una impresora de etiquetas, cinta, papel kraft. Detrás, pared azul noche lisa con
  una balda de cajas de envío y una tira de luz cálida debajo. **Sin neón ni letrero con el nombre** (revisión del
  27/12): la IA tendría que escribirlo (en el A1 salió con una «a» mal hecha); la marca la pone el sello
  «pillatumovil.com · tienda online» del montaje desde el fotograma 0. Nada de tienda a pie de calle: la tienda es solo
  online.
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
| 10,2–12,7 s | «¿Necesita los dos? Elija un pack de cada.» | Toca la caja del cable USB-C y luego la del Lightning («uno de cada») y sonríe. Las tres cajas quedan en fila (USB-C · adaptador · Lightning). |
| 12,8–13,5 s | «Toque «Comprar».» | Mira al objetivo, pequeño gesto con la cabeza; la boca bien sincronizada. |
| 13,5–15,0 s | (no habla) | Sonrisa con la boca cerrada, casi quieta. A los 13,75 s entra la tarjeta final con un fundido de 6 fotogramas. |

Texto seguido (para la voz o los subtítulos): «¿Qué cable necesita su iPhone? ¿iPhone 15 o posterior? Este: USB-C.
¿Del iPhone 8 al 14? Este: Lightning. El adaptador de 20 W sirve para los dos. ¿Necesita los dos? Elija un pack de
cada. Toque «Comprar».» Son unas 74 sílabas en 13,5 s, un ritmo tranquilo (la frase más rápida, la del adaptador:
16 sílabas en 2,8 s, unas 5,7 por segundo).

Por qué «Toque «Comprar».» (revisión del lote, 27/12): el guion terminaba sin hablar, con ella señalando un botón
«Toque «Comprar»» dibujado en la tarjeta final. La herramienta del lote (`tools/montaje_dependienta_lote.py`) no dibuja
ese botón, así que el vídeo se quedaba sin la llamada a comprar. Ahora la dice ella, como en el A1 (12,70–13,38 s) y en
los otros tres vídeos del lote, y la tarjeta entra a los 13,75 s, como en el A1.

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
| 6 | (fotograma inicial del paso A) | Solo en el paso B, siempre el último, cuando exista y pase el control. `muse_video_2_0` no tiene «primer fotograma» (solo `image_references`): guía el encuadre, la luz y los objetos, pero el vídeo no tiene por qué empezar exactamente en ella. |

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
small gold hoop earrings, plain black crew-neck t-shirt). Use reference 1 ONLY for her identity and clothes
(its plain grey background is not part of the scene).

She is the shop's own salesperson, the person who packs the orders: she stands behind the tidy packing desk
of a small ONLINE shop (a back-room workspace, not a store) and smiles at the camera. In her right hand (left of frame) she holds the
"USB-C 60W Charge Cable (1 m)" box from reference 4; in her left hand (right of frame) the "USB-C to Lightning
Cable (1 m)" box from reference 5; both at chest height, fronts square to the camera, fingers only on the box
edges, never covering the printing. The "USB-C 20W Power Adapter" box from
reference 3 stands upright on the desk in front of her, front to camera.

Boxes: copy references 2-5 exactly - white sealed retail boxes, rounded hanging tab with a euro slot,
same proportions, same printed text and artwork. Reference 2 shows the true relative size: the adapter box is
the largest and slightly taller than wide; both cable boxes are almost square and smaller, each about the
width of her palm.

Setting: light oak worktop; a neat stack of small plain kraft shipping boxes with no print; a compact white
thermal label printer with a blank label; a tape dispenser; a roll of kraft paper. Behind her a plain matte deep
night-blue wall with an open shelf of more plain kraft boxes and a soft warm ivory LED light strip under the
shelf. Soft daylight from a window out of frame on the left, shallow depth of field; face and boxes sharp.

Do not add: any written word, letter, number, sign, neon lettering, caption or printed label anywhere in the
scene (the only printing in the whole picture is what is already on the three boxes of references 2-5); any logo
or brand mark on the wall, shelf, desk, clothes, printer or shipping boxes; phones, laptops, screens, posters,
price tags, a card terminal, a shop window, street or shop counter, extra boxes or products, opened boxes or
unboxing, shopping bags, a customer or influencer look, extra fingers or deformed hands.
```

### Paso B · vídeo principal (muse_video_2_0, generate, 15 s, 9:16, con audio)

```
Vertical 9:16 video ad filmed on a smartphone, natural and unpolished, 15 seconds, one continuous handheld take
(no cuts), native audio.
Spanish from Spain (Castilian accent), formal "usted". NOT Latin-American Spanish.

CHARACTER: the young woman from reference image 1 - same face, dark-brown hair loosely tied back, natural
make-up, small gold hoop earrings, plain black crew-neck t-shirt. Use reference 1 only for her identity and
clothes (its plain grey background is not part of the scene). She is the shop's own salesperson, the person who
packs the orders, standing behind the packing desk and talking straight to the camera: warm, confident and
relaxed. She is NOT a customer: she never unboxes, reviews or shows off a purchase, and never says she bought or
tried anything.

SETTING: the tidy packing and shipping desk of a small ONLINE shop, a back-room workspace (not a high-street
store, no shop window, no street). Light oak worktop with a neat stack of small plain kraft shipping boxes (no
print), a compact white thermal label printer with a blank label, a tape dispenser and a roll of kraft paper.
Behind her: a plain matte deep night-blue wall with an open shelf of more plain kraft boxes and a soft warm
ivory LED light strip under the shelf; no sign, no neon lettering, no poster. Soft daylight from a window out of
frame on the left. Real, clean and bright, like a real small business filmed on a new phone.
If reference 6 (the opening frame from step A) is attached, it shows the opening composition: match its
framing, lighting, props and the way she holds the boxes.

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
10.2-12.7s She touches the USB-C cable box, then the Lightning cable box (one of each), small smile; the three
          boxes stay in a row on the desk (USB-C cable, adapter, Lightning cable), fronts to camera:
          "¿Necesita los dos? Elija un pack de cada."
12.8-13.5s She looks into the lens, small nod, lips clearly in sync:
          "Toque «Comprar»."
13.5-15.0s No speech. Warm closed-mouth smile, looking at the camera, almost still. Hold the last pose steady.

PRONUNCIATION: "iPhone" = "ái-fon"; "USB-C" = "u, ese, be, ce"; "Lightning" = "láit-nin";
"un pack" = "un pak"; "Comprar" = "com-PRAR". Say every word; do not add words.

CAMERA: handheld phone, natural micro-movement, eye level, crisp focus on her face and the boxes, gentle
push-ins only, no cuts, no zoom jumps.
AUDIO: clear close-mic female voice, warm and friendly; quiet room tone and faint paper/packing sounds;
no music.

DO NOT: no on-screen text, subtitles, captions, watermarks or text overlays of any kind (added later); no written
words, letters, numbers, signs or neon lettering anywhere in the scene - the only printing in the video is what is
already on the three boxes; no logos or brand marks on the wall, shelves, desk, clothes, printer or shipping
boxes; no phones, laptops or screens; no card terminal, shop window, street, shop counter, display wall or
retail-store look; no fake reviews, no "I bought it", no testimonials; she is never a customer (no unboxing, the
retail boxes never open, no shopping bags, no haul or influencer-review feel); no prices or dates spoken, and the
only numbers she says are the words of the script ("quince", "ocho", "catorce", "veinte"); no distorted hands or
extra fingers; the boxes must not change shape, size, text or artwork between frames; no fourth box; no music.
```

Audio de referencia (solo si en el intento 1 la voz no suena de España): añadir como `audio_references`
`anuncios/2026-11/video-persona/voz-dic.mp3` (la voz «Elena» del vídeo que vendió) y sumar al prompt:
`The audio reference is ONLY for the voice timbre and accent; do not reuse any of its words.`

### Paso C · planos de recurso (muse_video_2_0, 5 s, 9:16, sin voz)

Sirven para tapar un fallo puntual del plano principal (una mano, una caja que se tuerce) o para la versión 4:5.
Llevan las mismas referencias 1 a 5 y el mismo bloque «DO NOT».

- **B1 · Preparar el pedido (5 s).** `Close-up from 45 degrees above the oak packing desk: the same woman's hands
  (black t-shirt sleeves) place one adapter box and one USB-C cable box, fronts up and readable, into a small open
  plain kraft shipping box and close the flaps. The two white retail boxes stay sealed; only the plain kraft
  shipping box is open. Only these two boxes go in. Room tone only, no speech.`
  Uso: 1,5 s para tapar un fallo entre 0 y 10,2 s, con la voz del plano principal debajo. Nunca encima de
  «¿Necesita los dos?…»: un adaptador con dos cables en la misma caja haría pensar que un pack trae los dos cables
  (cada pack es adaptador + 1 cable).
- **B2 · La etiqueta (5 s).** `The compact white thermal label printer feeds out a blank white label; her hand
  sticks it on a closed plain kraft box and puts the box on a small stack; the warm light strip under the shelf
  glows out of focus behind (no sign, no letters). Room tone only.` Uso: arranque de una versión B (la tarjeta final
  de la herramienta ya usa de fondo el último fotograma del plano principal, desenfocado).
- **B3 · Las tres cajas (opcional).** Mejor en local y sin créditos: las tres cajas reales (`ref-2`, sin fondo) sobre
  un fotograma de la mesa, con un acercamiento lento. Si se hace con IA, las letras de las cajas suelen fallar.

## 5. Textos en pantalla (los pone `tools/montaje_dependienta_lote.py` con `montaje.json`)

Puesto al día el 27/12/2026: antes este apartado pedía un script nuevo (`tools/video_que_cable.py`). Ya no hace falta:
todo lo dibuja la herramienta del lote con la ficha `montaje.json` (al lado de este guion), igual que en los otros tres
vídeos de dependienta. Medidas en 1080 × 1920. Zona segura de la herramienta: x 90–990, y 280–1240 y nada en la columna
de iconos de Reels (x ≥ 853 e y ≥ 1152); el recorte 4:5 empieza en y 220. Letras Unbounded 800 y Archivo; colores noche
`#0B0F1A`, marfil `#F4F1EA` y oro `(214, 180, 112)`. Los precios los escribe la herramienta desde su constante `PRECIOS`,
nunca a mano. Nunca «hecho con IA»: la casilla de IA de Meta la marca el dueño.

| Tiempo | Dónde | Qué | Final |
|---|---|---|---|
| 0,00–13,75 s | arriba a la izquierda, x 100, y 296 (chip `pack`) | «19,99 €» (oro) / «el pack · envío gratis». Opaco desde el fotograma 0. | los dos |
| 0,00–13,75 s | arriba a la derecha, hasta x 980, y 296 (chip `originales`) | «Adaptador 20 W + cable 1 m» / «originales de Apple»: así se ve qué trae cada pack aunque haya tres cajas en la mesa. | los dos |
| 0,00–13,75 s | a la derecha de la cabeza, x 720–980, y 440 (sello del A1) | «regalo»: «Cable de regalo / con 2 o 3 packs» + «pillatumovil.com / tienda online». «sin regalo»: solo la web. | los dos |
| 2,05–4,75 s | a la izquierda, x 100, y 450 (rótulo) | «iPhone 15 o posterior → USB-C» / «también 16e, 17e, Air y Duo» (fuente: página de comparar de apple.com/es) | los dos |
| 4,90–7,35 s | el mismo sitio | «Del iPhone 8 al 14 → Lightning» / «también SE (2.ª y 3.ª gen.)» (fuente: página de comparar) | los dos |
| 7,50–10,10 s | el mismo sitio | «Adaptador USB-C de 20 W» / «el mismo para los dos» (fuente: ficha del MD3J4ZM/A) | los dos |
| 10,25–12,70 s | el mismo sitio (chip `combinar`) | «Puede combinar» / «USB-C y Lightning» | los dos |
| 10,25–12,70 s | columna derecha, bajo el sello (y 712 en «regalo», y 548 en «sin regalo»; chip `packs`) | «2 packs · 33,99 €» / «3 packs · 45,99 €» | los dos |

**Subtítulos** (estilo del A1: Unbounded 800 blanco con borde negro, 58 px, bajo la barbilla, y 830). Tiempos del
guion, a rehacer sobre la voz real (apartado 7, paso 7):

«¿Qué cable necesita» 0,05–1,10 · «su iPhone?» 1,10–1,90 · «¿iPhone 15» 2,05–2,85 · «o posterior?» 2,85–3,60 ·
«Este: USB-C.» 3,75–4,70 · «¿Del iPhone 8» 4,90–5,75 · «al 14?» 5,75–6,35 · «Este: Lightning.» 6,45–7,30 ·
«El adaptador de 20 W» 7,50–8,85 · «sirve para los dos.» 8,85–10,05 · «¿Necesita los dos?» 10,25–11,30 ·
«Elija un pack de cada.» 11,30–12,60 · «Toque «Comprar».» 12,80–13,50

Si las cajas que dibuja la IA se ven raras en algún tramo, se tapa con el recurso B1 o con el B3 (las cajas reales, en
local), nunca escribiendo encima.

**Tarjeta final** (de 13,75 a 15,0 s, fundido de 6 fotogramas sin negro sobre el último fotograma desenfocado y
oscurecido; la dibuja la herramienta, en 9:16 y en 4:5):

1. Logo.
2. Las dos cajas reales de un pack (adaptador + cable USB-C), con sombra (`pack_real()` vía `pack_sprite()`).
3. «19,99 € el pack · envío gratis» (el precio grande en oro).
4. «Adaptador 20 W + cable 1 m · originales de Apple».
5. «2 packs 33,99 € · 3 packs 45,99 €».
6. Solo «regalo»: «En Apple, adaptador + cable: 38,00 € (precio del 27/12/2026)», en marfil, sin tachar y nunca en
   rojo; y la pastilla oro «1 cable de regalo con 2 o 3 packs · hasta el 6 de enero».
7. Botón «pillatumovil.com».
8. «Tienda online independiente, no afiliada a Apple Inc.»

«sin regalo»: la misma tarjeta sin fecha, sin regalo y sin precio de Apple; el sello de los planos con ella se queda
solo con la web.

Ningún plazo de entrega, ningún precio «antes», ningún tachado, ni «quedan pocas».

**Diferencias con el plan del 25/12 que vienen de la herramienta** (no se ha tocado; decide el dueño si se cambia): la
tarjeta enseña un pack (adaptador + cable USB-C) y no las tres cajas en fila, y no lleva «Cada pack: adaptador + 1 cable
(USB-C o Lightning)», «Puede combinar USB-C y Lightning…», «Toque «Comprar»» ni «Precios con IVA». Lo de combinar sale
antes, en el chip de los 10,25–12,70 s, y «Toque «Comprar»» lo dice ella. El audio sale a -14 LUFS (el A1 iba a -12) y
el 4:5 a 1080 × 1350 (el A1 subió 1440 × 1800); no hay salida 4K. Meta acepta las dos medidas.

**Probado el 27/12/2026** con un clip de sustitución (`anuncios/2026-11/video-persona/clip-seedance.mp4`, tienda física,
no publicable; salidas fuera del repositorio): la orden `fotos` en 0; 3; 6; 8,5; 11,5; 13,2 y 14,5 s no dio ningún
FALLO en los dos finales (zona segura, recorte 4:5, textos prohibidos, fuentes de cada rótulo y línea legal). Con el
clip de sustitución, el rótulo de la izquierda roza el pelo: se recoloca con el clip real (apartado 7, paso 7).

## 6. Coste (presupuestos gratuitos pedidos en Higgsfield, sin gastar nada)

| Paso | Modelo y ajustes | Precio | Presupuesto del 27/12 | Intentos | Créditos |
|---|---|---|---|---|---|
| A · fotograma inicial | gpt_image_2_6, 9:16, `batch_size` 2 | 2 | `quote:sdpsWZTc_8HaGIIjroTKaA` | 1–2 | 2–4 |
| B · vídeo principal | muse_video_2_0, `mode` generate, 15 s, 9:16 (720p, con audio) | 15 | `quote:xs2B4cLx0jI20KJtc07bGw` | 2–3 | 30–45 |
| C · recursos B1 y B2 (y un repetido) | muse_video_2_0, `mode` generate, 5 s, 9:16 | 5 cada uno | `quote:1ie9wEyy3bub54VdN9IiHw` | 2–4 | 10–20 |
| **Total** | | | | | **42–69** |

- Los precios son los mismos que el 25/12; los presupuestos se volvieron a pedir el 27/12/2026 (01:20 hora peninsular)
  en la revisión del lote. Saldo leído ese mismo momento con `balance`: 1,2 créditos.
- Quedan 1,2 créditos: no llegan ni para un intento del paso B (15). Hay que recargar. Lo mínimo para probar es
  15 (un intento de B, sin fotograma A ni recursos); el plan completo, de 42 a 69; con unos 80 hay margen para el peor
  caso.
- Los presupuestos se pidieron sin las imágenes adjuntas: antes de generar se vuelve a pedir con las referencias puestas
  (`estimate_video_cost` / `estimate_image_cost`) y se comprueba que da lo mismo.
- La mejora de imagen, el montaje, los textos y la tarjeta final se hacen en local y no cuestan créditos.
- No conviene repetir lo de noviembre (Intone con boca sincronizada, 203 créditos): Muse ya genera la voz con la boca.

## 7. Pasos para hacerlo

Todo con `taskset -c 2,3` y `ffmpeg -threads 2`. El clip generado y los brutos no entran en el repositorio (es público
y pesan mucho): van en `brutos/`, junto a este guion, o se pasan con `--clip`.

0. **Antes de empezar:** saldo de 70 créditos o más (15 para un solo intento de prueba); fecha de hoy (desde el
   07/01/2027, solo el final «sinregalo» y los textos de Meta sin regalo); que el dueño haya visto
   `referencias/ref-5-caja-cable-lightning.png`. Precio de Apple con 7 días o menos: si no, `taskset -c 2,3 python3
   tools/montaje_dependienta_lote.py apple anuncios/2026-12/nuevo-tema/dependienta-que-cable/precio-apple/` (en la
   subcarpeta `precio-apple/`, **no** en esta: el mismo día pisaría `fuentes-apple-2026-12-27.json`, que guarda también
   las compatibilidades) y cambiar solo `"apple"` de `montaje.json`; si el precio cambia, cambiar también el texto de
   Meta. Si han pasado semanas, volver a mirar también las compatibilidades (apartado 9).
1. Subir `ref-1` … `ref-5` a Higgsfield (`media_upload`, `curl -X PUT`, `media_confirm`).
2. **Paso A:** presupuesto (2) y `generate_image` con `gpt_image_2_6`, 9:16, `batch_size` 2, el prompt A y las
   referencias en el orden del apartado 3. Control a tamaño completo: textos de las tres cajas tal cual, pestaña con
   ojal, proporciones (el adaptador, la más grande), manos con cinco dedos, nada escrito fuera de las cajas (ni
   letrero, ni neón con letras, ni etiqueta impresa), ningún logotipo en la pared, la ropa o las cajas de envío, ningún
   móvil. Si ninguna pasa, una ronda más. Si tampoco, se sigue sin fotograma inicial.
3. **Paso B:** presupuesto (15), y `generate_video` con `muse_video_2_0`, `mode` generate, `duration` 15,
   `aspect_ratio` 9:16, `image_references` [ref-1, ref-2, ref-3, ref-4, ref-5 y, al final, el fotograma A si lo hay]
   y el prompt B.
4. **Control del vídeo** (`taskset -c 2,3 ffmpeg -threads 2 -i clip.mp4 -vf fps=4 qc/%03d.png` y verlo con sonido):
   - dice exactamente las seis frases, con acento de España, y no añade nada (ni precios, ni fechas, ni plazos);
     «Toque «Comprar».» acaba antes de 13,75 s;
   - «iPhone», «USB-C» y «Lightning» se entienden;
   - la boca va con la voz;
   - las cajas no cambian de forma ni de texto; la USB-C en su mano derecha y la Lightning en la izquierda;
   - manos sin deformar; sin texto en pantalla, sin letreros ni neón con letras, sin logotipos dibujados (fuera de lo
     impreso en las cajas), sin pantallas, datáfono ni escaparate;
   - parece la vendedora, no una clienta: no abre cajas, no hay bolsas, no enseña «lo que se ha comprado»;
   - es la misma chica de la referencia 1 en todo el vídeo.
   Si falla, otro intento añadiendo al prompt el arreglo concreto (por ejemplo, «the Lightning box text is on two
   lines: "USB-C to Lightning" / "Cable (1 m)"» o «speak a little slower»). Tres intentos como máximo.
5. **Paso C:** B1 y B2 (5 créditos cada uno), solo si hace falta, con el mismo control de cajas y manos. Se meten
   cortando el clip principal con ffmpeg en una pausa de la voz, **antes** de montar (la herramienta trabaja con un solo
   clip), con la voz del plano principal debajo; en ese tramo se cortan los subtítulos (no hay boca).
6. **Mejora de imagen (opcional, en local):** `taskset -c 2,3 python3 tools/mejorar_4k.py clip.mp4 clip-4k.mp4 MODELOS
   --cara gfpgan` (antes, `--prueba` con un fotograma). Dejar el resultado, con su audio, en
   `brutos/clip_principal_9x16.mp4`.
7. **Tiempos reales y sitio de los textos:** transcribir la voz con faster-whisper «small» (int8, CPU):
   `taskset -c 2,3 ffmpeg -threads 2 -loglevel error -i clip.mp4 -ac 1 -ar 16000 -f f32le voz16k.f32` y
   `taskset -c 2,3 python3 -c "import numpy as n,faster_whisper as f;m=f.WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2);s,_=m.transcribe(n.fromfile('voz16k.f32',n.float32),language='es',word_timestamps=True);[print(f'{w.start:6.2f} {w.end:6.2f} {w.word}') for x in s for w in x.words]"`.
   Poner los tiempos en `subtitulos` de `montaje.json` (cada trozo entra con su primera palabra), y los de los rótulos
   y chips en el mismo sitio. Después:
   `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py fotos anuncios/2026-12/nuevo-tema/dependienta-que-cable/montaje.json 0 3 6 8.5 11.5 13.2 --final regalo --guias`
   (y lo mismo con `--final sinregalo`) y mirar las fotos: los rótulos de la izquierda (x 100–570, y 450–560) y los
   chips de la derecha no pueden tapar los ojos, la boca ni las letras de las cajas; si pasa, mover sus `y` o
   `recorte_4x5`.
8. **Montaje:** `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py montar anuncios/2026-12/nuevo-tema/dependienta-que-cable/montaje.json`.
   Deja en `anuncios/2026-12/dependienta-lote/dependienta-que-cable/`, para cada final, el 9:16 (1080 × 1920, Reels e
   Historias), el 4:5 (1080 × 1350, feeds), las dos portadas y `textos_dependienta-que-cable.json`, y se comprueba sola
   (sale con código 1 si algo falla). Mirar las hojas de contactos que deja en la carpeta de trabajo.
9. **Revisión de otra persona o agente:** las frases del guion, la boca, la cara, las letras de las cajas, la fecha del
   precio de Apple, la línea legal, nada de «hecho con IA», ningún plazo de entrega y ninguna otra marca.
10. Se le enseña al dueño. Solo con su visto bueno se sube a Meta (apartado 8). Se anota en `anuncios/2026-11/LEEME.md`.

## 8. Texto para Meta

- Botón **Comprar** (SHOP_NOW). Enlace: `https://pillatumovil.com/collections/packs`. **Ningún enlace en el texto
  principal.**
- Ubicaciones: el 9:16 en Historias y Reels, el 4:5 en el resto (el pedido #1031 del A1 vino del feed de Facebook en el
  móvil). Mejoras automáticas de Advantage+ apagadas (la «optimización del texto» puede quitar la fecha del precio de
  Apple).
- La casilla de contenido hecho con IA la marca el dueño. No se toca.
- Mismo conjunto y mismo presupuesto (no se cambia sin permiso del dueño). El final «regalo» termina el 06/01/2027 a
  las 23:59; el «sin regalo» empieza el 07/01/2027.
- Código del anuncio: **DQC** (Dependienta · Qué Cable). Portadas: `portada_dependienta-que-cable_<final>_9x16.jpg` y
  `_4x5.jpg`.
- Parámetros de URL (mismo patrón que el resto del lote):
  - regalo: `utm_source=meta&utm_medium=paid&utm_campaign=dependienta-que-cable-2026-12&utm_content=DQC-regalo&utm_term={{placement}}&utm_id={{ad.id}}`
  - sin regalo: `utm_source=meta&utm_medium=paid&utm_campaign=dependienta-que-cable-2026-12&utm_content=DQC-sinregalo&utm_term={{placement}}&utm_id={{ad.id}}`

### Final «regalo» (hasta el 06/01/2027)

**Texto principal 1**

```
¿Qué cable necesita su iPhone?
iPhone 15 o posterior: cable USB-C. Del iPhone 8 al 14: cable Lightning. El adaptador de 20 W sirve para los dos.
Adaptador + cable, originales de Apple y nuevos, cada uno en su caja original, precintada.
1 pack: 19,99 € · 2 packs: 33,99 € · 3 packs: 45,99 €. Puede combinar USB-C y Lightning con la opción «1 pack».
Con 2 o 3 packs, 1 cable de regalo por pedido, hasta el 6 de enero (pedidos hasta las 23:59, hora peninsular).
En Apple, adaptador + cable: 38,00 € (precio del 27/12/2026 en la web de Apple).
Envío gratis. Tienda online independiente, no afiliada a Apple Inc.
```

**Texto principal 2** (más corto)

```
iPhone 15 o posterior: USB-C. Del iPhone 8 al 14: Lightning. El mismo adaptador de 20 W para los dos.
Originales de Apple, nuevos y precintados: 19,99 € el pack. Con 2 o 3 packs, 1 cable de regalo por pedido hasta el 6 de enero.
En Apple, adaptador + cable: 38,00 € (precio del 27/12/2026). Envío gratis.
Tienda online independiente, no afiliada a Apple Inc.
```

**Titulares:** 1. `¿Qué cable necesita su iPhone?` · 2. `USB-C o Lightning, con adaptador de 20 W` ·
3. `Puede combinar USB-C y Lightning`

**Descripción:** `Envío gratis · 1 cable de regalo con 2 o 3 packs hasta el 6 de enero`

### Final «sin regalo» (desde el 07/01/2027)

**Texto principal 1**

```
¿Qué cable necesita su iPhone?
iPhone 15 o posterior: cable USB-C. Del iPhone 8 al 14: cable Lightning. El adaptador de 20 W sirve para los dos.
Adaptador + cable, originales de Apple y nuevos, cada uno en su caja original, precintada.
1 pack: 19,99 € · 2 packs: 33,99 € · 3 packs: 45,99 € (15,33 € cada uno). Puede combinar USB-C y Lightning con la opción «1 pack».
Envío gratis. Tienda online independiente, no afiliada a Apple Inc.
```

**Texto principal 2** (más corto)

```
iPhone 15 o posterior: USB-C. Del iPhone 8 al 14: Lightning. El mismo adaptador de 20 W para los dos.
Originales de Apple, nuevos y precintados: 19,99 € el pack. 2 packs: 33,99 € · 3 packs: 45,99 €. Envío gratis.
Tienda online independiente, no afiliada a Apple Inc.
```

**Titulares:** 1. `¿Qué cable necesita su iPhone?` · 2. `USB-C o Lightning, con adaptador de 20 W` ·
3. `Puede combinar USB-C y Lightning`

**Descripción:** `Envío gratis`

El «sin regalo» no lleva precio de Apple ni ninguna fecha. Antes de publicar el «regalo», la fecha del precio de Apple
se cambia por la del día en que se compruebe (apartado 7, paso 0), en el vídeo y en el texto.

## 9. Comprobado en apple.com/es (25/12/2026 y otra vez el 27/12/2026)

**27/12/2026, 01:15 hora peninsular (revisión del lote):** las cinco páginas de abajo vueltas a bajar con `curl`
(agente por defecto, sin cabeceras añadidas); todas respondieron 200. Mismas listas de compatibilidad, mismas frases,
19,00 € cada pieza (`"taxInclusivePrice":19.00`), y en la fila «Conectividad» de la página de comparar, 42 modelos:
USB-C del iPhone 15 en adelante (16e, 17e, Air y Duo incluidos) y Lightning del iPhone 7 al 14 Pro Max y en los SE de
2.ª y 3.ª generación. Lista completa, con las citas de hoy, en `fuentes-apple-2026-12-27.json` (junto a este archivo;
es la que usa `montaje.json`). El archivo del 25/12 se queda como historial.

**25/12/2026:** Páginas descargadas con `curl` (agente por defecto). Lista completa, con las citas, en `fuentes-apple-2026-12-25.json`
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
| En Apple, adaptador + cable: 38,00 € (precio del 27/12/2026; antes, del 25/12) | las tres páginas de producto | `"taxInclusivePrice":19.00` en MD3J4ZM/A, MW493ZM/A y MUQ93ZM/A (el 25/12, `"currentPrice":{"amount":"19,00 €"}`) |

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

Los precios y la promoción de Pillatumovil son los del encargo: 1 pack 19,99 €, 2 packs 33,99 €,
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

## 11. Revisión del lote de dependienta (27/12/2026, 01:00–01:45 hora peninsular)

Revisado junto con los otros tres guiones del lote (`anuncios/2026-12/dependienta-lote/`), para que los cuatro vídeos
parezcan una serie y se puedan montar con la misma herramienta. Sin créditos, sin publicar y sin commit. Cambios:

- **Misma mesa y misma chica que el resto del lote.** Los cuatro guiones usan la misma referencia de identidad
  (`referencias/ref-1-dependienta.png`, de esta carpeta), la misma descripción de la chica (con los aros dorados
  pequeños que se ven en la ref-1) y el mismo bloque de escena, palabra por palabra: mesa de roble claro, cajas de envío
  lisas, impresora de etiquetas, cinta, papel kraft, pared azul noche lisa con una balda de cajas y una tira de luz
  cálida, ventana fuera de plano.
- **Fuera el neón «pillatumovil».** Como en los otros tres: la IA tendría que escribirlo (en el A1 salió con una «a» mal
  hecha) y la marca ya sale desde el fotograma 0 en el sello del montaje. Los «no» ya no nombran el logotipo de Apple
  (nombrarlo invita a dibujarlo): prohíben cualquier letrero, letra o logotipo fuera de lo impreso en las cajas. El
  recurso B2 ya no habla del neón y el B1 dice que las cajas de Apple siguen cerradas (solo está abierta la de envío).
- **«behind the packing desk»** en vez de «on the staff side» (los dos lados de un mostrador empujan a una tienda), y
  «a back-room workspace, not a store».
- **Referencia 6:** `muse_video_2_0` no tiene «primer fotograma» (comprobado hoy con `models_explore`: solo
  `image_references`, `video_references` y `audio_references`); el prompt ya no promete que el vídeo empiece en esa
  imagen, solo que la siga.
- **«Toque «Comprar».» al final de la voz** (12,8–13,5 s) y tarjeta a los 13,75 s: la herramienta del lote no dibuja el
  botón «Toque «Comprar»» que pedía el apartado 5, y el vídeo se quedaba sin llamada a comprar. La frase 5 pasa a
  10,2–12,7 s (14 sílabas en 2,5 s, unas 5,6 por segundo).
- **Ficha `montaje.json` nueva** para `tools/montaje_dependienta_lote.py` (antes el paso 8 pedía escribir un script
  nuevo). Probada con un clip de sustitución: `fotos` sin ningún FALLO y `montar` completo con «comprobación: OK» en
  los dos finales (15,0 s, 9:16 1080 × 1920 y 4:5 1080 × 1350, -14,1 LUFS, -2,2 dBTP; salidas fuera del repositorio).
- **Hechos vueltos a comprobar hoy** (apartado 9) en `fuentes-apple-2026-12-27.json`, que es el que usa la ficha; el del
  25/12 queda como historial (no tenía `precio_total` ni `fecha_es`, que la herramienta necesita, y la herramienta no
  monta el «regalo» con un precio de hace más de 7 días).
- **Texto para Meta:** final «sin regalo» completo, aparte; «1 cable de regalo por pedido» también en el texto corto y
  en la descripción; «cada uno en su caja original, precintada» (como la ficha de la web) en vez de «en su caja
  precintada»; precio de Apple del 27/12; código DQC y parámetros de URL con el patrón del lote.
- **Coste:** presupuestos pedidos otra vez hoy (15, 5 y 2 créditos, apartado 6): el plan sigue en 42–69. Saldo: 1,2.

Sigue pendiente: que el dueño mire `referencias/ref-5-caja-cable-lightning.png`; recargar créditos; con el clip de
verdad, medir los subtítulos y colocar rótulos, chips y sello con `fotos --guias`; el día de publicar, precio de Apple
del día y su visto bueno.
