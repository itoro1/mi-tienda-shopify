# Anuncios de Meta, noviembre 2026 (02/11/2026)

Pack USB-C a 18,99 €. Foto propia de estudio (ps-estudio-portada), fondo noche, Unbounded + Archivo.
Generadas con `tools/anuncio_meta.py`.

- **A** «El cargador que su iPhone ya no trae.»: creative 1761630894923060.
- **B** «Lo mismo que en Apple. La mitad.»: creative 1727772112198515.
- Formatos: feed 4:5 (1080x1350) y stories 9:16 (1080x1920). En Meta van con la 4:5. Este acceso no deja poner una imagen por ubicación; las 9:16 se pueden subir a mano en el Administrador de anuncios.
- Enlace: ficha del pack USB-C con utm_source=meta, utm_campaign=pack-usbc-2026-11, utm_content=A/B.
- Comparación: «En Apple, 38,00 € (precio del 01/11/2026)», el mismo PVP que la web. Si cambia el precio de Apple, hay que rehacer la imagen.
- **Publicados el 02/11/2026** (con permiso del dueño) en el conjunto «Nuevo conjunto de anuncios de Ventas» (120250314921150622), junto al anuncio de catálogo que ya había. Mismo presupuesto, sin tocar.
  - A: anuncio 120250353950680622, creative 1160007503350022.
  - B: anuncio 120250353951690622, creative 1280144227746676.
  - Los primeros creativos (1761630894923060 y 1727772112198515) llevaban la imagen dos veces (enlace y hash) y Meta no los publicaba. Quedan dos borradores con ese error en el Administrador de anuncios: se pueden descartar.
- Regla del dueño: puedo crear, publicar y pausar anuncios; **el presupuesto no se cambia sin su permiso**.

## Anuncio de la tienda: «¿Qué cargador necesita su iPhone?» (02/11/2026)

- Foto propia de la mesilla (ps-mesilla-v2) con dos teselas: iPhone 8 al 14 → cable Lightning; iPhone 15 al 18 → cable USB-C; pack 18,99 € cada uno. Generada con `tools/anuncio_tienda.py`.
- Enlace: portada, directo al selector «¿Qué iPhone tiene?» (`#su-iphone`), utm_campaign=tienda-2026-11.
- **Publicado**: anuncio 120250354025830622, creative 1113019388368373 (con la cuenta de Instagram 17841437289404273).
- Borrador sin publicar 120250354022660622: le faltaba la cuenta de Instagram. Se puede descartar.

## v2 (02/11/2026): la web en grande abajo y enlace a los packs

Petición del dueño: «poner el link abajo de la web directo, en grande» y «que la lleve directamente al producto de los packs».

- Las tres imágenes llevan abajo una franja dorada con «pillatumovil.com» en grande (Unbounded, noche sobre oro).
- Tienda: el enlace va a `/collections/packs` (los dos packs). A y B van a la ficha del pack USB-C.
- Publicados: tienda 120250354076460622 (creative 1752210195854821), A 120250354076720622 (2343264039792813), B 120250354077040622 (1681377504028642). Todos con la cuenta de Instagram.
- Pausados los anteriores (sin la franja): 120250354025830622, 120250353950680622, 120250353951690622.

## v3 (02/11/2026): el enlace escrito en el texto

Petición del dueño: «que la gente simplemente tenga que clicar, no buscar el nombre en Google».

- Primera línea del texto de los tres anuncios: «Compre aquí 👉 https://pillatumovil.com/collections/packs» (en Facebook se puede tocar). La imagen y el botón «Comprar» ya llevaban directo a la tienda.
- Publicados: tienda 120250354135760622, A 120250354136280622, B 120250354137560622.
- Pausados los v2: 120250354076460622, 120250354076720622, 120250354077040622.
- **Regla para todos los anuncios**: web en grande abajo en la imagen + enlace escrito en la primera línea + botón «Comprar» a los packs.

## v4 (02/11/2026): precio de lanzamiento y por qué es barato

Petición del dueño: «hasta fin de existencias» para enganchar y explicar por qué es tan económico.

- Imagen: el sello pasa a «Precio de lanzamiento · hasta fin de existencias» (es verdad mientras `ps_lanzamiento` esté activo en la web; cuando se acaben las unidades hay que quitarlo de los anuncios también).
- Texto: «¿Por qué tan barato? Es el mismo producto que vende Apple: compramos por cantidad y ganamos menos en cada pack.»
- Publicados: tienda 120250354421120622, A 120250354422090622, B 120250354423020622. Pausados los v3.
- Las revisiones automáticas (diaria 19:47 y lunes 10:13) ya no dependen de los IDs: miran todos los anuncios activos.

## Vídeo «problema → solución» (02/11/2026)

Hecho con `tools/video_anuncio.py` (ffmpeg + Pillow), con fotos y vídeos propios de la tienda (mesilla, estudio, unboxing). Sin IA ni música. 15,8 s.
Higgsfield tenía 0 créditos (plan gratis), por eso no se usó.

1. «Su iPhone ya no trae cargador.» (mesilla) 2. «En Apple: 38,00 €» con fecha (estudio) 3. «El mismo. Original y precintado.» (unboxing) 4. «Aquí, el pack: 18,99 €» + lanzamiento + por qué es barato 5. Cierre con «pillatumovil.com».

- `pillatumovil_video_problema-solucion_4x5.mp4` (el del anuncio) y `_9x16.mp4` (stories/reels, para subir a mano).
- Vídeo en Meta: 1140870675096291, portada hash f282c0782081e7b2071f0358268d5f0e.
- **Publicado**: anuncio 120250354553120622 (creative 944862398478057), enlace a /collections/packs, utm_campaign=video-2026-11.

## 03/11/2026 · Vídeo en pausa

- Pausado «Vídeo · problema-solución» (120250354553120622). Lo pidió el dueño: «Prefiero mover el dinero al pack».
- Datos del día: 5,37 € de gasto, 24 clics, 15 visitas y 0 carritos. Pack A, con 0,71 €, consiguió 3 carritos.
- El presupuesto del conjunto no se ha tocado. El dinero se reparte entre los anuncios que siguen activos: Pack A, Pack B, Tienda y Catálogo.

## 06/11/2026 · Anuncio de recordatorio (carritos sin compra)

- El dueño aceptó las condiciones de públicos personalizados de Meta.
- Público «Carrito sin compra · 30 días» (120250440862930622): personas que añadieron al carrito o empezaron el pago en 30 días, sin las que ya compraron.
- Conjunto «Recordatorio · carrito sin compra 30 días» (120250440870340622) dentro de «primera campaña». Busca compras y solo se muestra a ese público. El presupuesto es de campaña (6 €/día) y no cambia.
- Anuncio «Recordatorio · Su pack sigue esperándole» (120250440883070622), creatividad 1782456869537318, con la imagen de Pack A. Enlace a /collections/packs con utm `recordatorio-carrito`.
- Publicado y en revisión (IN_PROCESS).

## 09/11/2026 · Anuncios nuevos desde cero: producto real con fondo de estudio

Por qué: casi no había carritos. Meta contaba unos 12 del 05/11 al 09/11, pero parece que los cuenta dos veces. Los clics eran baratos, así que el anuncio no convencía. Lo que más frena en este producto es el miedo a que sea una imitación (ver `estudio/competencia-2026-11.md`), y las imágenes de estudio hechas con IA no daban confianza.

1. Primera versión, R1/R2 (`tools/anuncio_real.py`): fotos reales del stock, con la terraza de fondo. El dueño no la quiso («tiene que verse profesional»). Anuncios 120250485469710622 y 120250485469920622 en **pausa**.
2. Versión buena, E1/E2 (`tools/anuncio_estudio.py`): las mismas fotos reales, recortadas (`fotos/recortes/`, con rembg) y puestas sobre un fondo de estudio azul noche con luz y sombra. Sigue siendo su producto de verdad; solo cambia el fondo.
   - E1 «Cargador + cable originales de Apple»: anuncio **120250486270030622**, creatividad 1124799337104554.
   - E2 «¿Original o imitación? Caja de Apple y sello CE»: anuncio **120250486271850622**, creatividad 2202763110597465.
   - Enlace a la ficha del pack USB-C con utm `estudio-2026-11`, E1/E2. Texto con la comparación con Apple y su fecha, «¿Por qué tan barato?» y «Compre aquí 👉 /collections/packs».
   - Solo se ha subido la imagen 4:5: Meta no deja poner aquí una imagen distinta por ubicación. Las de 9:16 quedan para subirlas a mano en stories si se quiere.
3. En pausa: Pack B, Tienda y «Nuevo anuncio de Ventas» (catálogo).
4. Siguen activos: E1, E2, Pack A (como referencia, era el mejor) y el anuncio de recordatorio.
5. Presupuesto: sin cambios (6 €/día de campaña). Los 3 borradores rotos siguen sin publicar.

## 09/11/2026 (tarde) · Versión estilo Apple (A1/A2)

- El dueño no veía profesionales las E1/E2 («quiero algo a nivel de estudio, al estilo Apple»).
- Higgsfield tiene 0 créditos, así que no se pudo generar con IA.
- `tools/anuncio_apple.py`: caras limpias de las cajas (`fotos/cine/`) montadas en 3D (lateral, tapa, sombra de contacto y reflejo) sobre fondo gris claro sin costuras. Titular sobrio, precio, comparación con Apple con fecha, ventajas y la web en grande abajo.
  - A1 «Carga original.»: anuncio **120250488394170622**, creatividad 951034024528049.
  - A2 «Original. Se nota.» (trasera con sello CE): anuncio **120250488394460622**, creatividad 4056920461270010.
  - utm `apple-2026-11`, A1/A2. Publicados; Meta los está revisando.
- En pausa: E1 (120250486270030622) y E2 (120250486271850622).
- Activos: A1, A2, Pack A y el recordatorio. Presupuesto sin cambios.

## 09/11/2026 · Informe semanal (últimos 7 días, datos de Meta)

| Anuncio | Gasto | Clics | Visitas | Carritos* | Pagos iniciados | Compras |
|---|---|---|---|---|---|---|
| Pack A v4 (activo) | 16,09 € | 77 | 48 | 26 | 5 | 0 |
| Tienda v4 (pausado hoy) | 13,04 € | 65 | 49 | 4 | 3 | 1 (13,04 €/compra) |
| Vídeo (pausado 03/11) | 6,51 € | 37 | 25 | 0 | 0 | 0 |
| Catálogo (pausado hoy) | 5,99 € | 15 | 7 | 2 | 2 | 0 |
| Pack B v4 (pausado hoy) | 1,63 € | 4 | 2 | 0 | 0 | 0 |
| A1/A2 estilo Apple | 0 € | publicados hoy, en revisión | | | | |
| Recordatorio | 0 € | el público es aún muy pequeño | | | | |

*Meta parece contar cada carrito dos veces.

- Total: 43,26 €. Pedidos reales en la tienda esta semana: 2 (#1002 y #1003). Unos 21,6 € de anuncios por venta, por encima de los 7 € a partir de los que se pierde dinero.
- Pack A: CTR 3,7 %, frecuencia 1,4. No está cansado. Muchos carritos, pero pocos pagos y ninguna compra.
- Cambios: ninguno más que los de hoy. A1/A2 tienen menos de 7 días; no se tocan. Presupuesto sin cambios.

## 09/11/2026 (noche) · Recordatorio ampliado y A1/A2 en pausa

- Con el «sí» del dueño: nuevo público «Visitantes web sin compra · 30 días» (120250488459900622). Lo forman todos los que visitaron la web, sin los que compraron.
- El conjunto de recordatorio (120250440870340622) usa ahora ese público más «Carrito sin compra · 30 días». Se llama «Recordatorio · visitantes y carritos sin compra 30 días». El presupuesto no cambia.
- A1 y A2 en pausa: al dueño le parecen hechas con IA y malas («tiene que verse reales»). Sigue activo Pack A.
- No se usan fotos de Apple ni de Pinterest: tienen derechos de autor y no son nuestras. Hacen falta fotos propias hechas en estudio.

## 09/11/2026 (noche) · Anuncios P1/P2 con fotos de estudio retocadas

- Al dueño le gustaba el de Pack A («se ve bien el cargador y el cable, pero faltaban retoques profesionales»). También pidió enganchar en el primer segundo y un botón claro a la web.
- `tools/anuncio_pro.py` usa las fotos de estudio de Pack A (`fotos/estudio/`). Les da contraste, nitidez, un tono cálido y viñeta. Añade un gancho grande arriba y un panel noche con precio, comparación con Apple y su fecha, 3 ventajas y un botón dorado «pillatumovil.com →».
  - P1 «¿Su iPhone vino sin cargador?» (cargador con el cable puesto): anuncio **120250488549080622**, creatividad 1837527177399951.
  - P2 «Original de Apple. A mitad de precio.» (cajas en el pedestal): anuncio **120250488549310622**, creatividad 1118701940780845. El texto empieza con «Compre aquí 👉 …/collections/packs». El botón de Meta es «Comprar» y lleva a la ficha del pack (utm `pro-2026-11`).
- Activos: P1, P2, Pack A y el recordatorio. Presupuesto sin cambios.

## 09/11/2026 (tarde) · Anuncios de tienda T1/T2 (fondo Higgsfield + producto real)

- Fondo de tienda vacío, sin marcas ni producto, creado con Higgsfield (gpt_image_2_6, 2 imágenes, 5,5 créditos): `fotos/fondos/tienda-ia-1.png` y `fotos/fondos/tienda-ia-2.png`.
- Encima va el producto real, recortado de la foto de estudio (`fotos/recortes/pro_cajas.png`), con sombra y tono cálido. Lo monta `tools/anuncio_boutique.py`.
  - T1 «¿Su iPhone vino sin cargador?»: anuncio **120250494972430622**, creatividad 29442277175460279.
  - T2 «Original de Apple. A mitad de precio.»: anuncio **120250494972800622**, creatividad 2231144557450238. utm `boutique-2026-11`.
- P1 y P2 en pausa: T1 y T2 llevan el mismo mensaje con mejor imagen.
- Pedido #1004 (09/11, Málaga, 18,99 €, pack Lightning): llegó por Google (búsqueda gratis) y luego entró directo. No viene de Meta.

## 09/11/2026 (noche) · Anuncio «Escena E»: tienda con letrero LED y los dos packs

- El dueño pidió un letrero LED «Pillatumovil» de fondo, las cajas apoyadas en la mesa con el logo de Apple a la vista, los dos packs (USB‑C y Lightning) y algún iPhone al fondo.
- Higgsfield (gpt_image_2_6):
  1. Fondo con el letrero: `fotos/fondos/tienda-led-1.png` y `tienda-led-2.png`.
  2. Escena montada con ese fondo y las caras reales de las cajas (`fotos/cine/*.png`) como referencia: `fotos/fondos/escena-packs-1.png` (la elegida) y `-2.png`. Los textos de las cajas se revisaron a mano y son correctos.
- `tools/anuncio_escena.py` añade el precio, la comparación con Apple y su fecha, y un botón «pillatumovil.com →».
- Anuncio **120250495087240622**, creatividad 1317300623855058. Enlace a /collections/packs con utm `escena-2026-11`. ACTIVO.
- T1 y T2 en pausa (al dueño no le convencían).
- Activos: Escena E, Pack A y el recordatorio. Presupuesto sin cambios.
- Créditos de Higgsfield usados hoy: unos 20 de 600.

## 10/11/2026 · Anuncio «Escena Premium»: fondo de tienda de más categoría

- El dueño: «el fondo se sigue viendo irreal; tiene que verse de más categoría, con varios modelos de iPhone, incluido el 18 Pro Max».
- Higgsfield: edición de `escena-packs-1` en la que las cajas del mostrador no cambian. Se cambió el fondo por una tienda premium con pared de madera oscura, el letrero LED «pillatumovil» y una vitrina iluminada. Las referencias de iPhone son las fotos de producto de la propia tienda: 18 Pro Max burdeos y plata, 18 Pro negro y 17. Resultado en `fotos/fondos/escena-premium-1.png` y `-2.png`; se eligió la 2. Las cajas se revisaron de cerca y siguen correctas.
- Montaje con `tools/anuncio_escena.py fotos FUENTES anuncios/2026-11 escena-premium-2.png PREMIUM`.
- Anuncio **120250504942170622**, creatividad 1661274328980699. Enlace a /collections/packs con utm `escena-2026-11/PREMIUM`.
- Escena E (120250495087240622) en pausa.
- Activos: Escena Premium, Pack A y el recordatorio. Presupuesto sin cambios.
- Ubicación de Shopify: el dueño quiere quitar el «1B». El token no tiene permiso `write_locations`, así que se le dieron los pasos para hacerlo él.

## 10/11/2026 · Urgencia real: precio de lanzamiento hasta el jueves 12/11 a las 18:00

- Lo pidió el dueño: 48 horas a 18,99 € y después el pack sube a 19,99 €. Al cliente solo se le enseña el plazo, no el precio futuro. Es urgencia verdadera porque el precio sube de verdad.
- Web: `ps_lanzamiento_texto` = «Precio de lanzamiento: solo hasta el jueves 12/11 a las 18:00» (tema 207877767516, settings_data comparado con el publicado antes de subir).
- Anuncio **Urgencia U** 120250512815050622, creatividad 2588966644941883 (`tools/anuncio_urgencia.py`). Lleva una franja roja con el plazo y «Envío gratis · llega a su casa en 24-48 h». Termina solo el 12/11 a las 18:00 (ad_schedule_end_time). Enlace a /collections/packs con utm `urgencia-2026-11`.
- Escena Premium (120250504942170622) en pausa.
- Routine **trig_0173LcPnve9rC4M41Z8hn1hh**, el 12/11 a las 18:00 (hora de Madrid):
  - sube a 19,99 € las dos variantes «1 pack» (59637591474524 y 59637591605596);
  - apaga `ps_lanzamiento`;
  - pausa Pack A y el recordatorio (muestran 18,99 €);
  - avisa al dueño.
- Los packs de 2 y 3 unidades (33,99 € y 45,99 €) no cambian.
- 10/11: contador en directo en la web (`theme/snippets/ps-cuenta-atras.liquid`, cargado desde `layout/theme.liquid`). Es una barra roja arriba: «Precio de lanzamiento · termina en 2 d 00:02:57». Cuenta cada segundo hasta el 12/11 a las 17:00 UTC y se oculta sola. Solo aparece si `ps_lanzamiento` está activo. Probado en un iPhone 13 simulado. En el anuncio no cabe un contador real: Meta no lo permite en imagen ni en vídeo.
- 10/11: fotos nuevas de los packs en la tienda. Son de estudio, hechas con Higgsfield a partir de las caras reales de las cajas: `fotos/estudio-pro/pack-usbc.png` y `pack-lightning.png`. Ahora son la foto principal (MediaImage 73072086024540 y 73072086057308); las fotos antiguas siguen detrás, no se ha borrado nada.
- 10/11: vídeo pro en marcha. Fotograma vertical `fotos/fondos/escena-premium-9x16.png` (job 9941f75a). Vídeo Kling 3.0 Pro de 10 s (job d1625821, 25 créditos).
- 10/11: anuncio **Vídeo pro** 120250513055960622 (creatividad 1556820797503598, vídeo Meta 4554601834815513), publicado en el conjunto de prospección. Montaje con `tools/video_pro.py`: 12,6 s en 9:16. Guion:
  - 0-2,6 s: «¿Su iPhone vino sin cargador?»
  - 2,6-6 s: «Originales de Apple · precintados en su caja»
  - 6-10 s: 18,99 € y «En Apple, 38,00 € (precio del 01/11/2026)», con envío gratis en 24-48 h
  - cierre: tarjeta con el plazo del jueves y el botón pillatumovil.com
  - Enlace a /collections/packs con utm `video-pro-2026-11`. Termina solo el 12/11 a las 18:00 (ad_schedule_end_time).
  - La escena está hecha con IA: el dueño debe marcar en el Administrador de anuncios la casilla de contenido hecho con IA.
  - El clip sin montar es `clip-kling.mp4` (19 MB, job d1625821 de Higgsfield).
- 11/11: **vídeo con dependienta v2** (`anuncios/2026-11/video-persona/pillatumovil_video_dependienta_v2_9x16.mp4`, 31,5 s). Todavía sin publicar; espera el visto bueno del dueño.
  - Voz ElevenLabs «Elena» (`voz-final-elena.mp3`). Dice «en su caja sin abrir» en vez de «precintada», que se entendía «presentada». Urgencia real: «este precio acaba el jueves». No dice «se agotan» porque hay unas 200 unidades.
  - Vídeo Higgsfield Intone (job 5630c05b, 720p, 203 créditos) a partir de `fotograma-dependienta-real-v7.png`. La boca va sincronizada con la voz y hay 5 planos.
  - El plano de las manos (4,9-11,8 s) traía el texto de las cajas deformado. Se cambió por las fotos de estudio de los packs (`tools/insertar_broll.py`).
  - El plano del precio (11,8-14,9 s) se recortó a primer plano para sacar las cajas deformadas.
  - Subtítulos, precio y cierre añadidos con `tools/video_persona.py ... v2`.
- 11/11: **el precio de lanzamiento se amplía hasta el 30/11 a las 23:59**, porque lo pidió el dueño («hasta final de mes para tener más margen»).
  - La Routine trig_0173LcPnve9rC4M41Z8hn1hh pasa al 30/11 a las 23:59 (Madrid).
  - Web: `ps-cuenta-atras.liquid` cambia su data-fin a 2026-11-30T22:59:00Z, y `ps_lanzamiento_texto` dice «Precio de lanzamiento: solo hasta el 30/11». Se comparó con el tema publicado antes de subirlo.
  - Urgencia U y Vídeo pro llevan «hasta el jueves 12/11» en la imagen, así que se dejan acabar solos el 12/11 a las 18:00.
  - El vídeo con dependienta pasa a la versión 30/11 (`pillatumovil_video_dependienta_30nov_9x16.mp4`). La frase final se cambió por la voz nueva (`voz-frase-30nov.mp3`) sobre un plano de los dos packs (`fotos/estudio-pro/dos-packs-9x16.png`), así no se nota que la boca no coincide. Subtítulos v3.
  - Anuncio **Vídeo dependienta · tienda real · oferta hasta 30/11**: ID 120250535868370622, creatividad 1774846063806047, vídeo Meta 1826881621787791. Está en el conjunto de prospección 120250314921150622, enlaza a /collections/packs con utm `dependienta-2026-11` / V2 y lleva el botón «Comprar». Termina solo el 30/11 a las 23:59. Publicado; Meta lo estaba revisando (IN_PROCESS) al anotarlo.
  - La Routine del 30/11 ya incluye este anuncio en su lista de pausas.
- 11/11: **vídeo con dependienta 30/11 en 4K** (`pillatumovil_video_dependienta_30nov_4k.mp4`, 2160x3840, 32 s, 31 MB). Todavía sin publicar; espera el visto bueno del dueño.
  - El tramo de 4,9 a 11,8 s (antes fotos de los packs sobre fondo gris) es ahora un plano de la chica detrás del mostrador señalando las cajas (Intone, job 83934977, 70 créditos), acelerado ×1,38 para que encaje con la voz.
  - Intone cambió la voz de ese tramo por palabras sin sentido, así que se dejó la voz original de Elena por encima. En ese tramo la boca no va exacta, aunque en plano abierto casi no se nota.
  - El primer intento (job 6bb1dd7f, 70 créditos) salió mal por un error de recorte: la voz quedó muda a partir de 2,4 s.
  - El 4K se hizo con Topaz 2160p (job 055ddbaa, unos 27 créditos) y luego se recomprimió con crf 21. Quedan 51 créditos.
- 12/11: **origen de las últimas ventas** (Shopify, `customerJourneySummary`).
  - #1006 (Ibiza, 11/11 21:11, 18,99 €): vino del vídeo con dependienta (Facebook, utm `dependienta-2026-11` / V2). Compró 5 minutos después de entrar.
  - #1007 (Marbella, 12/11 08:24, 18,99 €): origen desconocido. Shopify no guardó ninguna visita previa.
  - Últimos 7 días en Meta: vídeo dependienta 0,69 € gastados, 9 clics, 2 carritos y 1 compra; Vídeo pro 6,42 €, 38 clics, 8 carritos y 1 compra.
- 12/11: **prueba A/B hasta el 30/11** porque lo pidió el dueño («pon en circulación el vídeo que ya estaba generando click y este último para ver cuál funciona mejor»).
  - **Vídeo pro · tienda premium · oferta hasta 30/11**: anuncio 120250547516480622, creatividad 3503495793171923, vídeo Meta 1747312976333535 (`video-pro/pillatumovil_video_pro_30nov_9x16.mp4`, hecho con `tools/video_pro.py` y el plazo nuevo). utm `video-pro-2026-11` / V2. Termina solo el 30/11 a las 23:59. Activo.
  - Urgencia U y el Vídeo pro antiguo acaban solos el 12/11 a las 18:00.
- 12/11: **vídeo con dependienta v4** (`video-persona/pillatumovil_video_dependienta_v4_9x16.mp4`, 1080x1920, 32 s). El dueño no quería cajas sobre fondo vacío: «tiene que estar todo el tiempo que se vea a la chica», enseñando la caja y dándole la vuelta, y cambiando de sitio.
  - Planos nuevos con Kling 3.0 Pro (5 s, sin sonido, 8,75 créditos cada uno), siempre a partir de una imagen con el texto de las cajas correcto. Kling mantiene las letras nítidas.
    - `broll/clipA.mp4` (job 217c32f0): junto al escaparate, enseña las dos cajas. Imagen inicial `broll/frameA.png` (job e814d40b).
    - `broll/clipB.mp4` (job d93567a7): primer plano, gira la caja del cargador y enseña la parte de atrás. Va de `broll/frameB_cerca.png` a `broll/frameB_trasera_cerca.png`.
    - `broll/clipC.mp4` (job 70bef678): entrega las dos cajas sobre el mostrador. Imagen inicial `broll/frameC.png` (job 77b0d162).
  - La parte de atrás de la caja es la foto real (`fotos/cine/caja-cargador-trasera.png`) pegada sobre la caja con `tools/caja_trasera_en_mano.py`. Así las letras son las de verdad y no las inventa la IA.
  - Montaje con `tools/montaje_dependienta_v4.sh` (24 fps, 1080x1920) y subtítulos v3 con `tools/video_persona.py`. El audio no cambia.
  - En los planos nuevos la chica no habla (sonríe y enseña) y su voz sigue de fondo.
  - Anuncio **Vídeo dependienta v4 · enseña la caja · oferta hasta 30/11**: ID 120250547806320622, creatividad 1137902302322366, vídeo Meta 1462843802614567. Conjunto de prospección 120250314921150622, utm `dependienta-2026-11` / V3, botón «Comprar», termina solo el 30/11 a las 23:59. Publicado; Meta lo estaba revisando (IN_PROCESS) al anotarlo.
  - El anuncio dependienta anterior (120250535868370622, con el plano de packs sobre fondo vacío) queda en pausa.
  - La Routine del 30/11 (trig_0173LcPnve9rC4M41Z8hn1hh) ya lleva los dos anuncios nuevos en su lista.
  - Estudio de anuncios parecidos: `estudio-anuncios.md`.
  - Quedan 24,2 créditos de Higgsfield.
  - Pendiente del dueño: marcar en Meta la casilla de contenido hecho con IA en los dos anuncios de vídeo.
- 12/11 (tarde): **4K real en todo el vídeo**. El dueño vio que los planos nuevos (Kling) salían nítidos pero los planos donde habla la chica (Intone, 720x1280) seguían blandos.
  - `tools/mejorar_4k.py`: superresolución x4 de toda la imagen (SPAN «clear_reality») y restauración de la cara (GFPGAN 1.4), en local con onnxruntime. No gasta créditos. Tarda unos 5 s por fotograma. Los modelos no están en el repositorio; la cabecera del script dice de dónde bajarlos.
  - `tools/montaje_dependienta_v4.sh CARPETA_4K` monta a 2160x3840 y `tools/video_persona.py ... v3 0 2` dibuja los textos directamente en 4K.
- 12/11 (tarde): Urgencia U (120250512815050622) y el Vídeo pro antiguo (120250513055960622) seguían en «activo» a las 19:50, pasada su hora de fin (18:00). Se pusieron en pausa a mano, porque su imagen dice «hasta el jueves 12/11».
- 12/11 (tarde): **código de descuento de un solo uso para un cable suelto**, porque lo pidió el dueño. Descuenta 10,99 € (el 100 % de un cable) en los dos cables sueltos, con límite de 1 uso. El código no se escribe aquí; está en Shopify → Descuentos, «Cable suelto gratis (un solo uso)».
- 12/11: **revisión diaria**. Gasto del día 4,50 €, 36 clics y 4 carritos. Del 05/11 al 12/11: 45,29 € y 5 pedidos pagados (#1003 a #1007), 9,06 € por venta (11,32 € sin contar el #1003). En los tres últimos días: 18,30 € y 3 ventas, 6,10 € por venta. Sin pagos abandonados en los últimos 3 días. Propuesta (sin aplicar): no subir el presupuesto todavía y dejar solo los dos vídeos hasta el 16/11.
- 12/11 (tarde): **Pack A (120250354422090622) en pausa**, con el visto bueno del dueño. Llevaba 11,28 € en 7 días, 9 carritos y ninguna compra. Quedan activos los dos vídeos (dependienta v4 y Vídeo pro 30/11) y el Recordatorio.
- 12/11 (noche): **vídeo con dependienta v4 en 4K real, terminado**.
  - `video-persona/pillatumovil_video_dependienta_v4_4k.mp4` (2160x3840, 32 s, 40 MB, crf 22). El máster (80 MB, crf 18) se le envió al dueño por el chat; no está en el repositorio por tamaño.
  - `video-persona/pillatumovil_video_dependienta_v4_9x16.mp4` (1080x1920, 25 MB) se rehízo a partir del máster 4K, así que también lleva los planos mejorados.
  - Planos mejorados con `tools/mejorar_4k.py`: fotogramas 0-117, 283-358 (recorte 472:840:124:0), 358-584 y 659-fin de `clip-intone.mp4`. 456 fotogramas, unos 38 minutos en 4 núcleos.
  - Los planos de Kling (1080 px) se ampliaron con lanczos; el dueño ya los veía bien.
  - Meta: el anuncio 120250547806320622 cambia de creatividad a la 1646196076983493 (vídeo Meta 3284166515118042, el nítido). Mismo texto, mismo enlace y mismo fin (30/11). Meta lo vuelve a revisar (IN_PROCESS al anotarlo).
- 12/11 (noche): el código del cable no funcionaba porque no se podía combinar con el descuento automático «Envío gratis» de la tienda. Se activó «combinar con descuentos de envío» (igual que PACK1799). Comprobado en la web con un carrito de prueba, sin hacer pedido: un cable sale a 0,00 €. Para otra vez: todo código nuevo debe llevar `combinesWith.shippingDiscounts: true`.
- 12/11 (noche): **selector de 1, 2 o 3 packs en la página de packs**, porque lo pidió el dueño. `snippets/ps-tarjeta.liquid` acepta `selector: true` (solo lo pasa `sections/ps-coleccion.liquid`). Subido al tema publicado 207877767516 y probado en móvil: «2 packs» añade 33,99 € al carrito.
- 13/11: **anuncio nuevo «problema → solución»** (`video-problema/`, ver su LEEME). El dueño quiso cambiar el mensaje: batería que dura menos, cargador de mala calidad, la solución a 18,99 €, plazo «30/11 o fin de existencias» y cierre con pillatumovil.com en grande.
  - Anuncio **Vídeo problema-solución · batería · oferta hasta 30/11**: ID 120250574619790622, creatividad 2397871784314936, vídeo Meta 1500309608626734. Conjunto 120250314921150622, utm `problema-2026-11` / V1, botón «Comprar», termina solo el 30/11 a las 23:59. Meta lo aprobó y empezó a entregar el mismo día.
  - Créditos de Higgsfield: voz 1,5; tres imágenes 1,5 (una se pidió tres veces porque el servicio no devolvió la referencia las dos primeras); dos vídeos Kling 17,5. Quedan 3,2.
  - La Routine del 30/11 ya incluye este anuncio.
- 13/11 (16:17, hora de España): **el dominio pillatumovil.com quedó suspendido por el registrador** (estado «client hold» en Tucows, que es quien registra los dominios comprados en Shopify). La web no abre en ningún sitio; Shopify y el tema están bien. El dominio se compró el 27/10, así que lo más probable es que falte verificar el correo del titular (hay 15 días). Lo tiene que resolver el dueño desde Shopify → Configuración → Dominios.
  - A las 23:35 se puso **en pausa la campaña entera** (120250314921130622) para no pagar clics a una web caída. Hay que reactivarla cuando el dominio vuelva.
  - Pendiente al reactivar: pausar el anuncio dependienta v4 (120250547806320622), porque el dueño ya no quiere ese mensaje, y dejar el anuncio nuevo y el Vídeo pro.
- 13/11: **revisión diaria**. Gasto del día 6,33 €, 49 clics y 7 carritos (Vídeo pro 5,27 €; anuncio nuevo 1,06 €). Parte de esos clics llegó con la web ya caída. Sin pedidos nuevos desde el #1007. Del 05/11 al 13/11: 52,34 € y 5 pedidos pagados, 10,47 € por venta.
- 13/11 (23:40): **dominio reactivado**. El dueño pulsó el enlace del correo de verificación del titular (approve.domainadmin.com, el registrador de Shopify) y el «client hold» se levantó a las 23:40. La web estuvo caída de 16:17 a 23:40. Comprobado con un navegador: la página de packs carga con el selector.
  - Campaña 120250314921130622 reactivada. Activos: anuncio problema-solución 120250574619790622, Vídeo pro 120250547516480622 y Recordatorio. El anuncio dependienta v4 120250547806320622 queda en pausa (el dueño cambió de mensaje).
  - Para otra vez: un «403» a curl en pillatumovil.com es el filtro antirrobots de Shopify, no una caída. Comprobar con Playwright.
- 14/11: **anuncio «problema → solución» v2**. El dueño vio que en el plano de la tienda la boca de la chica no coincidía con la voz (era una toma antigua en la que decía otra frase). Se quitó ese plano y entraron dos detalles de la caja, por delante y por detrás. Ahora nadie mueve la boca. Montaje: `tools/montaje_problema.sh` (v2).
  - Meta: el anuncio 120250574619790622 cambia a la creatividad 4701122163496473 (vídeo Meta 1151116860748473, utm `problema-2026-11` / V2). Meta lo revisa otra vez (IN_PROCESS al anotarlo).
- 14/11: **anuncio dependienta v4 reactivado** (120250547806320622), con el visto bueno del dueño, que preguntó si convenía activar alguno que ya funcionaba. Es el que trajo la venta #1006 y en él la chica habla con la boca sincronizada. Hoy a mediodía: 1,87 €, 25 clics y 6 carritos. Activos: problema-solución, dependienta v4, Vídeo pro y Recordatorio.
- 14/11 (tarde): **anuncio «problema → solución» v3**. El dueño: «el enchufe y el cable no se ve real». El detalle del cargador barato era un recorte ampliado; ahora es una foto propia hecha de cerca (`video-problema/frameD.png`, job 2e9bb0c1, 0,5 créditos).
  - Meta: el anuncio 120250574619790622 pasa a la creatividad 1787350619228488 (vídeo Meta 1449863973919992, utm `problema-2026-11` / V3). Publicado el 15/11.
  - Quedan 1,65 créditos de Higgsfield.
- 14/11: **revisión diaria**. Gasto del día 4,27 € (dependienta v4 3,29 €, 33 clics y 6 carritos; Vídeo pro 0,54 €; problema-solución 0,44 €; Recordatorio 0 €). Sin pedidos ese día.
- 15/11 (09:03, hora de España): **pedido #1008**, 18,99 €, San Ginés. Viene de Instagram, del anuncio dependienta v4 (utm `dependienta-2026-11` / V3). Del 05/11 al 15/11 por la mañana: 60,59 € y 6 pedidos pagados (#1003 a #1008), 10,10 € por venta. Los dos anuncios de la dependienta juntos: 10,32 € y 2 ventas, 5,16 € por venta.
  - Pago abandonado nuevo: 15/11 a las 04:09, L'Alcúdia, 18,99 €. Le toca el primer aviso el 15/11 y el segundo el 16/11.
- 15/11: **cajas reales en los planos de la chica, primer intento (v4, rechazado)**. El dueño: «cuando la chica coge nuestros cargadores se ven las cajas mal hechas, no se ve un producto real». Se pegó, fotograma a fotograma, la foto plana de `fotos/cine/` sobre la caja dibujada y se rellenó lo de detrás con un degradado. No se publicó: al dueño no le gustó («no se ve real y arriba genera algo borrado»). Creatividad 1667389248099255 y vídeo Meta 1026136490502725, sin usar.
- 14/11: **prueba de «fábrica de reels»** (`tools/reel.py`, `reels/2026-11-14-que-cable/`). El dueño pegó el texto de un reel sobre una «máquina» que hace reels sola cada día y dijo «dale». `reel.py` monta un reel 9:16 a partir de un guion JSON: voz, escenas (clips, fichas de producto con las cajas reales, cierre) y subtítulos palabra a palabra sacados de la voz con faster-whisper. Reel piloto: «¿Qué cable lleva su iPhone?» (23 s, voz Elena, job 15d9f494).
  - Lo que falta para que funcione sola: un conector que publique en Instagram (Metricool) y otro que busque reels del nicho (vidIQ); los instala el dueño en claude.ai. Y créditos: 1 por reel solo de voz; 9 más por cada escena nueva. La rutina diaria no se ha creado.
  - Fuentes del rótulo en `tools/fuentes/` (Unbounded y Archivo, licencia OFL).
  - Ojo: las fichas de producto del reel piloto usan todavía las caras de `fotos/cine/`, que son recreaciones con errores (ver 16/11). Antes de enseñarlo o publicarlo hay que rehacerlo con `fotos/caja3d/`.
- 15/11: **revisión diaria**. Gasto del día 7,00 € (dependienta v4 6,24 €, 55 clics, 13 carritos y la compra #1008; Vídeo pro 0,71 €; problema-solución 0,05 €). Del 05/11 al 15/11: 63,61 € y 6 pedidos pagados, 10,60 € por venta.
- 16/11: **informe semanal (09/11 a 15/11)**. Gasto 41,54 € y 5 pedidos pagados (#1004 a #1008), 8,31 € por venta; tres vienen seguro de anuncios (#1005, #1006 y #1008).
  - Dependienta v4 (120250547806320622): 11,07 €, 94 clics a 0,12 €, CTR 5,81 %, 66 visitas, 21 carritos, 7 pagos iniciados, 1 compra. Con el dependienta anterior (1,91 € y 1 compra): 12,98 € y 2 ventas, 6,49 € por venta. Es el que mejor va.
  - Vídeo pro 30/11 (120250547516480622): 7,01 €, 54 clics, 18 visitas, 8 carritos, 4 pagos iniciados, ninguna compra. El Vídeo pro anterior trajo la #1005 con 8,42 €.
  - Problema-solución (120250574619790622): 1,62 €, 6 clics, 1 visita, sin carritos. Meta apenas lo enseña.
  - Recordatorio (120250440883070622): 0 impresiones; el público «Carrito sin compra · 30 días» sigue siendo pequeño.
  - Frecuencia entre 1,1 y 1,2 en todos: ninguno está cansado.
  - Propuestas (sin aplicar): 1) no subir el presupuesto todavía: a 8,31 € por venta se pierde dinero; 2) cuando el dueño apruebe el vídeo con la caja real, ponerlo en el anuncio problema-solución y, si le gusta, llevar la misma caja al vídeo de la dependienta, que es el que vende; 3) dejar de gastar en el Vídeo pro si el 20/11 sigue sin compras (lleva 7,01 €; el corte del informe es 15 € sin carritos, y carritos sí tiene).
  - Pago abandonado: L'Alcúdia (15/11, 18,99 €), segundo aviso el 16/11.
- 16/11: **código de descuento del 100 % para los packs**, porque lo pidió el dueño: «válido para el apartado de pack cargadores y cable, del 100 %, sin fecha límite pero de un solo uso». Descuento «Pack gratis · 100 % (un solo uso)» (DiscountCodeNode 2392865603932): 100 % en los dos productos de pack (cualquier tamaño: 1, 2 o 3 packs), 1 uso en total, sin fecha de fin, combinable con el envío gratis. El código no se escribe aquí; está en Shopify → Descuentos.
  - No se pudo probar en la web: tras varias pruebas seguidas, el filtro antirrobots de Shopify devolvía 429 al carrito. Tiene la misma configuración que el del cable, que sí se probó. Pendiente: que el dueño lo pruebe en su móvil (añadir un pack, poner el código y ver 0,00 € sin llegar a pagar).
- 16/11: **la caja real en 3D** (anuncio problema-solución v5). El dueño, de la v4: «no quiero que me hagas más diseños genéricos, quiero que estudies los 360 grados que tiene la caja del cargador y la caja del cable de las imágenes que te pasé o de la propia Apple, y me pones el diseño tal cual, real, en 4K».
  - Lo que estaba mal: las caras de `fotos/cine/` eran recreaciones, no sus fotos. La pestaña de colgar no era la real (la real tiene esquinas redondas y un ojal «euro»: ranura con un círculo en el centro), la caja salía más alta de lo que es y el texto de detrás no coincidía (ponía «© 2026» y «602-05566-A»; el real dice «© 2025 Apple Inc.» y «602-06556-A»). **`fotos/cine/` no debe usarse más para enseñar la caja.**
  - `tools/caja3d_texturas.py` saca las cuatro caras (delante y detrás de cada caja) de las fotos del dueño (`fotos/reales/cajas-frente-usb-c.jpg` y `cajas-traseras-1.jpg`): las endereza, iguala la luz y las amplía. Quedan en `fotos/caja3d/`, con las medidas en `medidas.json`. La proporción sale de la perspectiva de las fotos: la caja del cargador mide 0,923 de ancho por 1 de alto (igual por delante y por detrás); la del cable, 1,03. Medidas usadas: cargador 79 x 85,6 x 33 mm; cable 67 x 65 x 24 mm (ancho y fondo, de fichas de tienda).
  - `tools/caja3d.py`: la caja como prisma con sus seis caras y la pestaña, que se pinta desde cualquier ángulo. Los lados, la tapa y la base son cartón blanco liso, como en las fotos.
  - `tools/cajas3d_video.py` la pone en las manos de la chica: sigue la caja dibujada por la IA (posición, tamaño, inclinación y cuánto ha girado), la borra, reconstruye la camiseta de detrás copiando tela de verdad de otra zona (mezcla de Poisson; así no queda mancha) y pinta la caja real con el mismo ancho y la misma base. La dibujada por la IA era un 35 % más alta que la real.
  - `tools/caja3d_giro.py`: plano de producto nuevo, las dos cajas reales girando 360 grados sobre fondo azul noche. Sustituye al plano de la entrega en el mostrador.
  - Montaje: `tools/montaje_problema.sh` (v5). Detalle en `video-problema/LEEME.md`.
  - **No publicado**: se le envía al dueño para que lo vea primero. En Meta sigue la v3 (creatividad 1787350619228488).
  - Sin créditos de Higgsfield (quedan 1,65).
- 16/11 (14:20, hora de España): **pedido #1009**, 18,99 €, Teba (Málaga). Shopify dice que la primera visita vino de Google, sin etiqueta de anuncio. Meta cuenta ese día una compra para el anuncio dependienta v4: lo más probable es que sea el mismo pedido (vio el anuncio y luego buscó la tienda).
- 16/11: **revisión diaria** (a las 19:48). Gasto del día hasta esa hora 3,13 € (dependienta v4 2,65 €, 23 clics y 7 carritos; Vídeo pro 0,39 €; problema-solución 0,09 € con solo 20 impresiones; Recordatorio 0 €). Del 05/11 al 16/11: 66,87 € y 7 pedidos pagados (#1003 a #1009), 9,55 € por venta. Los dos códigos de un solo uso (cable y pack) siguen sin usarse. Pago abandonado de L'Alcúdia (15/11): segundo aviso el 16/11.
- 18/11 (17:04, hora de España): **pedido #1010, 33,99 € (2 packs)**, San Roque. Viene de Facebook, del anuncio dependienta v4 (utm `dependienta-2026-11` / V3). Es el primer pedido de 2 packs (deja unos 11 € frente a unos 7 € de 1 pack).
- 19/11: pedido #1011, 0,00 €: un cargador suelto con un código de descuento. No cuenta como venta de anuncio.
- 19/11: al editar los anuncios en el Administrador de anuncios, Meta rehízo las creatividades con las mejoras automáticas de Advantage+ activadas (optimización del texto, recorte y relleno del vídeo, filtros). Dependienta v4 pasa a la creatividad 2212585126019133. Ojo: «optimización del texto» puede reescribir el texto del anuncio y quitar, por ejemplo, «(precio del 01/11/2026)». En el anuncio nuevo del 20/11 se dejó apagada.
- 20/11 (13:27): **el dueño subió el presupuesto de la campaña a 10 €/día** (lo cambió él).
- 20/11: **estudio de la competencia y prompt de mejora**, porque lo pidió el dueño: «genérame un prompt para autoaplicártelo, para mejorar el anuncio que tenemos en Meta; estudia la competencia, los reels y anuncios con más visitas y más compras, por qué funcionan, y aplícalo para un anuncio que me genere muchas ventas».
  - El prompt está en `prompt-mejora-anuncio.md` y se puede volver a usar tal cual.
  - Lo principal de nuestros datos: el vídeo de la chica es el que vende (CTR del enlace 3,9 %, 60 carritos, 3 compras), pero la media de visionado es de 6 s, solo el 25,7 % llega al segundo 8 y el precio salía en el 12,4. Unas 8 de cada 10 personas no veían el precio. Y casi todo se pierde después del carrito.
  - De la competencia (Biblioteca de anuncios de Meta y vídeos públicos): las compras de otro anunciante no se pueden ver; sí se ve cuánto tiempo lleva activo un anuncio y las visualizaciones públicas. Los temas con más visualizaciones del nicho son «Apple ya no trae cargador» y «cargador original o falso» (con la prueba en primer plano). En España, quien lleva más tiempo anunciándose pone el precio o la prueba social en el titular; las grandes marcas solo tienen Black Friday. Meta recomienda marca y mensaje en los 3 primeros segundos, vídeos cortos y subtítulos grabados.
  - Se diseñaron tres ideas y las puntuaron dos jueces. Ganó una mezcla: el gancho que ya vende y el precio desde el primer fotograma.
- 20/11: **anuncio nuevo «corto v1 · precio primero»** (`video-corto/`, ver su LEEME). Vídeo de 18 s hecho con lo que ya había, sin gastar créditos:
  - Gancho de la chica («¿Su iPhone vino sin cargador?»).
  - En el segundo 2, «En Apple, 38 €. Aquí, 18,99 €».
  - Pruebas reales: el grabado del cargador (foto del dueño) y la caja real en 3D.
  - «Compramos por cantidad y ganamos menos», el envío gratis y «Toque Comprar».
  - Los precios están en pantalla desde el primer fotograma. Sin «Dese prisa».
  - Anuncio 120250709680720622, creatividad 1925359448838679, vídeo Meta 3834039123411569. Conjunto 120250314921150622 (gente nueva), al lado de la dependienta v4, sin tocar el presupuesto. Utm `corto-2026-11` / V1, botón «Comprar», termina solo el 30/11 a las 23:59. Mejoras automáticas de texto y recorte apagadas. Publicado activo; Meta lo estaba revisando (IN_PROCESS) al anotarlo.
  - La tarea programada del 30/11 ya incluye este anuncio en la lista de pausa.
  - Pendiente del dueño: marcar en Meta la casilla de contenido hecho con IA (la chica es IA).
  - Cómo juzgarlo: 3-4 días sin tocar (unos 30-40 €). Subir el presupuesto solo si cada compra sale por menos de unos 7 € de publicidad (unos 11 € si son pedidos de 2 packs).
- 20/11: **vídeo de la dependienta con la caja real en 3D (v5 larga, 32 s)**. Montaje con `tools/montaje_dependienta_v5.sh`: las cajas que dibujó la IA en las manos de la chica se cambian por la caja real en 3D. No se ha publicado: lo que se publica es el corto. El máster está fuera del repositorio por tamaño.
- 21/11: **correo de contacto**. El dueño: «para los contactos es pillatumovil@gmail.com, antes estaba con B». En Shopify el correo de contacto de la tienda era «Pillatumobil@gmail.com» (con b). La API no deja cambiarlo; se le explicó dónde hacerlo: Configuración → Datos de la tienda (contacto), Notificaciones (remitente) y la Política de privacidad, que mostraba su correo personal. En el tema (412 archivos), las páginas y el repositorio no estaba escrito en ningún sitio.
- 21/11: el dueño **no quiere el anuncio corto «precio primero»** del 20/11 («no me gusta para nada»). Anuncio 120250709680720622 en pausa. Pidió uno nuevo desde cero, basado en el anuncio de la competencia que más tiempo lleva, sin sus fotos y con las cajas totalmente reales (en marcha: película 3D hecha con Blender, ver `tools/producto3d.py` y `tools/peli_cajas.py`).
- 22/11: **anuncio de imagen «un pack, tres precios»** (`imagen-packs/`), porque el dueño pidió una imagen que venda y que remarque que con 2 o 3 packs sale más barato. Todavía sin publicar; espera su visto bueno.
  - Tres ideas hechas a la vez y un jurado de tres (dueño, marketing y legal). Ganó la del pack grande con «3 packs: 15,33 € cada uno». Al dueño no le convencía ver tres cargadores y tres cables: ahora sale **un solo pack** y la idea se cuenta con números.
  - Precios de la web: 1 pack 18,99 €; 2 packs 33,99 € (17,00 € cada uno, ahorra 3,99 €); 3 packs 45,99 € (15,33 € cada uno, ahorra 10,98 €). Apple, con fecha y sin tachar.
  - Las cajas salen de la foto de estudio `fotos/estudio/ps-estudio-portada.jpg`, pero esa foto tiene la caja del cable tan alta como la del cargador. Se rehízo con las medidas reales (`fotos/caja3d/medidas.json`) y el frontal real (`fotos/caja3d/*-frente.png`): la del cable es cuadrada y más baja. Las pestañas también, a su tamaño real. Comprobado contra `fotos/reales/cajas-frente-usb-c.jpg`.
  - Formatos: `anuncio_4x5.png` (Feed), `anuncio_9x16.png` (solo Stories) y `anuncio_9x16_reels.png` (solo Reels, todo por encima de y 1240). Versiones `_dic` con el pack suelto a 19,99 € para el 01/12.
  - `hacer.py` (precios como parámetros) y `recorte.py` (recorte de las cajas). Textos para Meta y calendario en `texto_meta.txt`.
  - El dueño: «está mucho mejor… le quite un pelín de oscuridad a las cajas… le veo mucha sombra». Se aclaró la luz de las cajas sin tocar la tinta (`ACLARAR_GAMMA` en `hacer.py`): frontales de 218 a 230 y lateral del cargador de 95 a 135.
  - 23/11, el dueño: «la caja del cable… veo tonalidades negras oscuras en los laterales… un poquito de sombra como la caja del enchufe, vale, pero no esos colores negros». El lateral del cable es ahora cartón liso en sombra suave (sin las vetas de la foto) y la sombra del cargador sobre el cable queda al 35 % (`LATERAL_CABLE_LISO`, `SOMBRA_CABLE` en `recorte.py`).
- 23/11: **informe semanal** (tarea programada; Meta, últimos 7 días, y pedidos de Shopify del 16 al 22/11).
  - Gasto en 7 días: 51,56 €. Dependienta v4 47,56 € (319 clics, CTR 4,16 %, 74 carritos, 33 pagos iniciados, 5 compras según Meta, 9,51 € por compra); Vídeo pro 3,25 € (19 clics, 1 carrito); problema-solución batería 0,75 € (7 clics, CTR 10,5 %); Recordatorio 0 € (no entrega).
  - Acumulado de los activos: dependienta v4 59,97 €, 422 clics, 97 carritos, 6 compras según Meta (10,00 € por compra); Vídeo pro 10,46 €, 73 clics, 9 carritos; batería 2,41 €, 13 clics.
  - Pedidos pagados del 16 al 22/11: 6 (#1009, #1010, #1012, #1013, #1014, #1015; el #1011 es de 0 €), 143,94 €. Dos son de 2 packs (#1010 y #1015). Con etiqueta de anuncio: #1010 (dependienta), #1013 (batería) y #1014 (Vídeo pro). Gasto / pedidos pagados: 8,59 € por pedido (cálculo propio).
  - Tendencia de Meta: la dependienta v4 baja (CTR −22 %, coste por carrito +211 %, conversión −77 %): se está cansando. El conjunto paga 0,98 € por carrito frente a 1,59 € de mediana del sector (38 % mejor).
  - Sin pausas: ningún activo pasa de 15 € sin carritos. Presupuesto sin tocar.
- 23/11: **vídeo de la dependienta v6 terminado** (`video-persona/pillatumovil_video_dependienta_v6_9x16.mp4`, 1080x1920, 32 s, 17 MB; miniatura `miniatura-dependienta-v6.jpg`). El dueño pidió perfeccionar el dependienta v4, que es el que vende: «mires lo que puede fallar o lo que no se ve totalmente real». Todavía sin publicar; espera su visto bueno.
  - Montaje con `tools/montaje_dependienta_v6.sh` y textos con `tools/video_persona.py ... v6` (plan en `rotulos-v6/`). Scripts de cajas, comprobaciones y notas en `video-persona/scripts-v6/` (`LEEME_v6.txt` explica cómo rehacerlo). El máster 4K está fuera del repositorio por tamaño.
  - Arreglado: sin «Dese prisa» («Este precio acaba el 30 de noviembre»); «en 24-48 h laborables»; boca y voz a la par en todos los planos donde habla; no sale la cara de otra chica (los planos de la caja son de manos y producto); escaparate de día; cajas del mostrador con la forma y el frontal reales; manos mejor pegadas a la caja; nombres de caja sin cortar; cierre en movimiento; textos dentro de la zona segura de Reels, Stories y Feed.
  - Comprobado: 766 fotogramas a 24 fps, -14 LUFS, pico -3,6 dBTP, voz a +23 ms en las 13 frases, ningún texto sobre la cara, la boca ni las cajas en la mano.
  - Lo que queda (visible solo en pausa o con zoom): las cajas del mostrador son algo más grandes que las de la mano; unas sombras grises en las yemas de los dedos durante el giro rápido (24,9-25,1 s); una franja fina entre dos cajas del mostrador (solo en 4K).
  - Dice en voz «18,99 €»: sirve hasta el 30/11. Para diciembre solo pueden cambiar los textos (`--precio 19,99 --plazo '' --acaba ''`), no la voz.
  - Al publicar: anuncio nuevo (no editar el v4), mejoras de Advantage+ apagadas, miniatura propia, sin tocar el presupuesto y añadirlo a la lista de pausa del 30/11. La casilla de contenido hecho con IA la marca el dueño.
- 23/11: el dueño **no quiere el v6**: «no lo veo mejor… dejémoslo como el que tenía yo antes, que se ve mucho mejor». No se publica. Sigue activo el anuncio dependienta v4 (120250547806320622, sin cambios). Cuando tenga crédito en Higgsfield se hará un vídeo nuevo, con más calidad. Ojo: el v4 dice en voz «18,99 €» y la tarea del 30/11 lo pausa; el vídeo nuevo debería estar listo para diciembre con el precio de 19,99 €.
- 26/11 (17:30): **diagnóstico «llevo días sin vender»**. Última venta #1016 el 23/11 a las 17:08; ninguna el 24, 25 ni 26/11 hasta esa hora. Revisión en paralelo de anuncios, tienda, web y mercado, y cruce final (datos en el diario del flujo `wf_3891c603-a03`).
  - Anuncios: todo activo, sin errores ni cambios desde el 21/11, cobros normales y los 10 €/día gastados. Más clics que antes (75 y 64 el 24 y 25/11, frente a 51 al día del 16 al 23/11) con el mismo coste por clic.
  - Lo que bajó es lo que pasa después del clic: añadir al carrito pasó del 21,6 % de los clics (16-23/11, una semana muy buena) al 12 %, cerca del 15 % de principios de noviembre. Hubo 9-13 pagos iniciados y ninguno terminado.
  - Tienda y web: nada roto ni cambiado. Las 6 variantes llegan a la página de pago con su precio, hay 191-200 unidades de cada una, el envío es gratis (también a Canarias) y el tema no cambia desde el 12/11. Sin probar: el paso de pago, Apple Pay y el navegador de Instagram en un iPhone real desde España.
  - Ya hubo dos rachas de unas 72 h sin ventas en noviembre (06-09/11 y 12-15/11). Con unas 0,7 ventas al día, la probabilidad de 3 días sin vender es de aproximadamente 1 entre 8 a 1 entre 20: es raro, pero no prueba ningún fallo. Si el sábado 28/11 a las 23:59 sigue sin ventas, se trata como fallo.
  - Mercado: Black Friday el 27/11, con las grandes tiendas de ofertas desde el 19-22/11. Nadie vende el adaptador y el cable originales por 18,99 € o menos (Apple pide 38 €), y en la biblioteca de anuncios de España solo anuncia Pillatumovil. El anuncio dice «hasta el 30/11», así que no da motivo para comprar antes del Black Friday.
  - Detalles: el 22,6 % de los clics del 24 al 26/11 vino de anuncios dentro de aplicaciones (Audience Network), con 0 carritos. El evento AddToCart se dispara dos veces por cada añadido, y el conjunto optimiza para añadir al carrito. El Recordatorio no entrega (público de unas 20 personas). La casilla de publicidad del pago sigue marcada de serie.
  - Riesgo del 30/11: la tarea programada pausa los anuncios que muestran 18,99 €. Si todos lo muestran, desde el 01/12 no queda ningún anuncio. Hacen falta anuncios con 19,99 € aprobados antes (la imagen de los packs ya tiene la versión `_dic`).
  - Las pruebas de la web del 26/11, de 17:35 a 17:49, dejaron carritos y pagos iniciados anónimos y eventos de prueba en el píxel. No cuentan.
- 29/11 (15:30): **«añaden al carrito pero no compran»**. Sigue sin ventas desde #1016 (23/11 17:08), 5,9 días. Con el ritmo de antes (0,69-0,91 al día), la probabilidad de que sea mala suerte está entre 1 de 60 y 1 de 220. Revisión en paralelo del embudo del píxel, la página de pago y la configuración (flujo `wf_03085cea-99c`).
  - El embudo es igual hasta la página de pago: ~0,74 pagos iniciados por cada carrito real (el AddToCart sale doble). Lo que se hunde es el final. 16-23/11: 40 pagos iniciados, 12 AddPaymentInfo, 7 compras. 24-29/11: 25 pagos iniciados, 2 AddPaymentInfo, 0 compras. Antes, la mitad de las ventas eran con Apple Pay o Shop Pay; desde el 23/11, ninguna.
  - Seis compradores escribieron su dirección y se fueron: Barcelona, Tenerife, Badajoz, Bizkaia, Jaén y un pago del 29/10 reabierto el 24/11. Solo Badajoz (28/11, sobre las 09:48) pulsó pagar con tarjeta, PayPal o Klarna, y no salió pedido.
  - Prueba de la página de pago (29/11, 15:28-15:45, datos «Prueba Tienda» y correos @example.com; los pagos abandonados que dejó no son clientes): 9 recorridos hasta «Pagar ahora» sin ningún fallo. Precio correcto, envío Exprés gratis, sin impuestos ni sorpresas (también Tenerife), los campos de tarjeta funcionan y aparecen todas las formas de pago. No se pudo probar el pago real, Apple Pay ni el navegador de Instagram.
  - Shopify tuvo una caída del pago el 23/11, de 18:40 a 18:57 hora de Madrid. Desde entonces no ha publicado más incidencias.
  - No se puede ver desde aquí: el estado de la cuenta de Shopify Payments (verificaciones, retenciones), los pagos rechazados ni las aplicaciones instaladas. Lo ve el dueño en Configuración → Pagos.
  - En el pago faltan las políticas de devolución, condiciones y envío (dan 404). La casilla de publicidad sigue marcada de serie y el teléfono es obligatorio.
  - Pendiente del dueño: hacer una compra real con Apple Pay en su iPhone (y reembolsarla) y mirar los avisos de Configuración → Pagos. Si falla, hablar con el soporte de Shopify.
- 29/11 (16:15): **compra de prueba del dueño: el pago funciona**. Pedido #1017 (18,99 €, Apple Pay con Visa, Shopify Payments, venta SUCCESS), hecho desde Safari en modo incógnito. La cuenta de cobros y el pago con Apple Pay funcionan, así que no hace falta escribir al soporte de Shopify. Hay que cancelarlo y reembolsarlo (lo hace el dueño; el token no tiene write_orders). Falta probar el navegador de Instagram, que es por donde entra la gente de los anuncios: si sale Apple Pay y si funciona la tarjeta con la confirmación del banco.
- 29/11 (19:25): **plan de publicidad aprobado por el dueño** («Sí, hazlo así el martes»).
  - Hasta el 30/11 los anuncios siguen igual. El 30/11 a las 23:59 la tarea trig_0173LcPnve9rC4M41Z8hn1hh sube el pack de 1 a 19,99 € y pausa los anuncios que muestran 18,99 €.
  - Martes 01/12 a las 09:07, tarea trig_01NpMfu5CQGkxbbv2aNQfgk1. Antes de publicar comprueba los precios y el de Apple. Después crea un conjunto nuevo dentro de la misma campaña: optimiza para COMPRAS (el viejo optimizaba para añadir al carrito), solo Facebook e Instagram (sin Audience Network) y sin tocar el presupuesto (10 €/día de campaña). Lleva dos anuncios: la imagen de los packs `_dic` y el Vídeo pro de diciembre.
  - `tools/video_pro.py` acepta ahora variables de entorno: PRECIO, APPLE_PRECIO, APPLE_FECHA, PILDORA, PILDORA_FONDO, ENVIO y ENVIO_CORTO. Sin ellas sale exactamente el vídeo de noviembre (PSNR infinito contra `pillatumovil_video_pro_30nov_9x16.mp4`). El 29/11 se hizo una prueba de diciembre: 19,99 €, la franja «2 packs: 33,99 € · 3 packs: 45,99 €» en marfil y el envío con «laborables».
- 30/11 (10:15): **informe semanal** (tarea programada; Meta, últimos 7 días = 23-29/11, y pedidos de Shopify).
  - Gasto 71,44 €. Dependienta v4: 61,30 €, 380 clics (CTR 4,76 %, 0,16 €/clic), 232 visitas, 65 carritos según Meta (unos 32 reales, porque el AddToCart sale doble), 26 pagos iniciados y 2 compras: 30,65 € por compra, ROAS 0,62. Vídeo pro: 7,24 €, 30 clics, 6 carritos y 0 compras. Problema-solución: 2,90 €, 12 clics y 0 carritos. Recordatorio: 0 € (no entrega).
  - Pedidos reales de anuncios: #1016 (23/11, dependienta) y **#1018 (29/11 20:46, dependienta, Instagram)**, la primera venta después de 6 días. El #1017 fue la compra de prueba del dueño, ya cancelada y con el reembolso en curso. Gasto entre pedidos: ~35,72 € por venta (cálculo propio), frente a 8,59 € la semana anterior.
  - Acumulado: dependienta v4 122,33 €, 803 clics, 8 compras según Meta (15,29 € cada una, ROAS 1,49). Vídeo pro 17,74 €, 0 compras según Meta (Shopify atribuye el #1014 a su utm). Problema-solución 5,43 €.
  - Cansancio: no hay cansancio clásico, porque la frecuencia es de 1,16 y el CTR se mantiene estable. Lo que empeora es la venta después del clic (Meta: coste por resultado +123 %, conversión -52 %). El conjunto paga 0,99 € por carrito, frente a 1,64 € de mediana del sector, pero optimiza para carritos, no para compras.
  - Sin cambios: ningún anuncio pasa de 15 € sin carritos. Los tres terminan solos hoy a las 23:59. El presupuesto no se toca. Sigue en pie el plan aprobado para el 01/12 a las 09:07.
  - Las políticas siguen sin publicar (refund, shipping, terms, contact y legal-notice dan 404 a las 10:15); el dueño tiene los textos desde el 29/11.
- 30/11 (12:30): **pedido #1019**, 18,99 €, Madrid, pagado con PayPal. Su primera visita fue hace 16 días desde el anuncio de la dependienta y la última desde el Vídeo pro (utm `video-pro-2026-11` / V2). El pago está en AUTHORIZED, todavía sin cobrar. El #1018 (29/11) también entró como autorización y se cobró al marcarlo enviado, mientras que el #1017 (29/11 15:15) y los anteriores se cobraron al momento. Parece que la captura del pago cambió el 29/11 por la tarde (sin confirmar: el token no puede leer los ajustes de pagos).
- 30/11 (23:59): **fin del precio de lanzamiento** (tarea trig_0173LcPnve9rC4M41Z8hn1hh).
  - Las variantes «1 pack» 59637591474524 y 59637591605596 pasan de 18,99 a 19,99 €; las de 2 y 3 packs no cambian (33,99 y 45,99 €). Comprobado en la web: 19,99 / 33,99 / 45,99.
  - Tema 207877767516: `ps_lanzamiento` a false en `config/settings_data.json`, con un diff de una sola línea; en el tema publicado desde las 23:00:15 UTC. Al volver a bajar el archivo justo después salía la versión vieja: era caché. La lectura directa del archivo confirma el cambio.
  - Meta: dependienta v4, Vídeo pro 30/11 y problema-solución terminaron solos a su hora (entrega «completed»). El corto v1 ya estaba en pausa. El Recordatorio (120250440883070622), que muestra 18,99 €, se pausó el 01/12 a las 09:10, porque el proceso se reinició antes de pausarlo la noche del 30/11. No llegó a gastar nada.
  - Al dueño no le llegó el aviso del 30/11 por ese reinicio; se le avisa con el resumen del 01/12.
- 01/12 (09:08-09:30): **anuncios de diciembre publicados** (tarea trig_01NpMfu5CQGkxbbv2aNQfgk1, aprobada por el dueño el 29/11).
  - Comprobaciones previas: el pack de 1 a 19,99 € y Apple a 38,00 € hoy (adaptador MD3J4ZM/A y los dos cables MUQ93ZM/A y MW493ZM/A, a 19,00 € cada uno). Fecha de Apple en los textos: 01/12/2026.
  - Conjunto nuevo **«Compras · diciembre · sin Audience Network»** 120250934413170622, en la campaña 120250314921130622. Optimiza para COMPRAS (píxel 2244940036237691, PURCHASE), solo en Facebook e Instagram (sin Audience Network ni Threads), España, 18-65, Advantage+ audience y 7 días clic + 1 día visualización. No tiene presupuesto propio: usa el de la campaña, 10 €/día, que no se ha tocado.
  - **Imagen packs · diciembre · 19,99 €**: anuncio 120250934479690622, creatividad 1462487838788719 (PAC: `anuncio_4x5_dic.png` en Feed y como recurso por defecto, `anuncio_9x16_dic.png` solo en Stories y `anuncio_9x16_reels_dic.png` solo en Reels). Texto de `imagen-packs/texto_meta.txt` (diciembre) más «¿Por qué tan barato? Compramos por cantidad y ganamos menos.» y «Compre aquí 👉 …/collections/packs». Utm `packs-imagen-2026-12` / V1.
  - **Vídeo pro · diciembre · 19,99 €**: anuncio 120250934481430622, creatividad 2200821960560837, vídeo Meta 2456673038201571 (`video-pro/pillatumovil_video_pro_dic_9x16.mp4`, miniatura `portada_video_pro_dic.jpg`). Utm `video-pro-2026-12` / V1.
  - Los dos anuncios: botón Comprar, todas las mejoras de Advantage+ apagadas (OPT_OUT) y sin self_ai_disclosure. A las 09:30 estaban ACTIVE y en revisión (IN_PROCESS).
  - Subida de archivos: `ads_create_upload_url` todavía no está disponible para esta cuenta («gradually rolled out»). Se subieron a Shopify → Archivos (`ptm.py medios`) y desde ahí a Meta por URL. El vídeo se subió en calidad original (`originalSource`).
  - Pendiente del dueño: marcar en el Administrador de anuncios la casilla de contenido hecho con IA en el Vídeo pro, porque la tienda del vídeo es IA.
- 07/12 (10:15): **informe semanal** (tarea programada; Meta, últimos 7 días = 30/11-06/12, y pedidos de Shopify hasta el 07/12 a las 06:52).
  - Gasto: 71,34 €. El 30/11 fueron 9,57 € de los anuncios de noviembre; del 01/12 al 06/12, 61,77 € del conjunto nuevo «Compras · diciembre». El 01/12 casi no gastó (0,01 €, en revisión) y del 02/12 al 06/12 gastó 10,88-14,05 € al día: Meta compensa ese día. El tope semanal sigue siendo de 70 € con 10 €/día, que no se ha tocado.
  - Vídeo pro · diciembre (120250934481430622): 56,96 €, 117 clics (CTR 2,65 %, 0,49 €/clic), 66 visitas, 13 carritos según Meta, 4 pagos iniciados y 2 compras según Meta (28,48 € cada una, ROAS 0,70). Imagen packs · diciembre (120250934479690622): 4,81 €, 8 clics, 4 carritos y 2 pagos iniciados; Meta casi no lo muestra.
  - Shopify, diciembre: 6 pedidos (#1020-#1025), 147,94 €. Cuatro tienen utm `video-pro-2026-12` (#1022, #1023 Canarias, #1024 de 2 packs y #1025), con 93,96 €; Meta todavía no cuenta los dos últimos. #1020 y #1021 (2 packs) no tienen utm. Publicidad por pedido (cálculo propio): 61,77 € / 4 = 15,44 € con los pedidos del Vídeo pro, o 10,30 € con los 6. La semana anterior fueron ~35,72 €.
  - No hay cansancio: frecuencia 1,35 y fatigue_score 0,08. Coste por compra según Meta: 30,89 €, frente a 24,40 € de mediana del sector (optimizando para compra). Puntuación de oportunidad: 95/100, sin recomendaciones.
  - Sin cambios: el conjunto lleva menos de 7 días y ningún anuncio pasa de 15 € sin carritos. El presupuesto no se toca.
  - Pendiente del dueño: las políticas siguen dando 404; enviar el #1023 a Canarias por Correos a mano. #1023 y #1025 están autorizados y se cobran al marcarlos como preparados.
- 07/12 (18:35; revisado a las 18:55): **cable de regalo con 2 o 3 packs: preparado, SIN PUBLICAR y guardado fuera de `theme/`.**
  - **Se publica a la vez que el vídeo de diciembre.** El vídeo dependienta de diciembre (commit db6d09c) ya anuncia el regalo: en la voz («Y con 2 o 3 packs, le regalamos un cable. Hasta el 6 de enero»), en la tarjeta «Cable de regalo» y en el cierre «Con 2 o 3 packs, cable de regalo · hasta el 06/01». El dueño aprobó la promoción en el chat el 07/12 («Regalemos un cable si elige comprar 2 packs o 3 packs», hasta el 6 de enero); falta que diga cuándo se publica y la regla de cantidades. Si el vídeo sale en Meta y la web no dice nada, el anuncio y la tienda se contradicen, y el cable que promete el anuncio hay que darlo igual. Por eso: o se publican el vídeo y el regalo en la web el mismo día, o, si el dueño no quiere el regalo, se quitan del vídeo la frase y las dos tarjetas del regalo antes de subirlo a Meta.
  - Regla propuesta (que la confirme el dueño): 1 cable por cada unidad de la opción «2 packs» o «3 packs» (2 × «2 packs» = 2 cables); «1 pack» no lleva regalo aunque se compren varias unidades. La ficha tiene selector de cantidad, y «Con 2 o 3 packs» a secas también podía leerse como «1 pack» × 2; en caso de duda vale lo más favorable al cliente (TRLGDCU art. 80.2). Si alguien compra «1 pack» × 2 y pide el cable porque lo dice el vídeo, lo prudente es dárselo. Si el dueño prefiere 1 cable por pedido, hay que cambiar las condiciones y la línea del carrito.
  - Qué se vería: «+ cable de regalo» junto a «2 packs» y «3 packs», en la ficha y en las tarjetas de la colección (nada en «1 pack»). Bajo los packs de la ficha: «Por cada «2 packs» o «3 packs» que compre le regalamos 1 cable USB‑C a Lightning (o USB‑C a USB‑C, según el pack) de 1 m, original de Apple. La opción «1 pack» no lleva regalo, aunque compre varias unidades. Pedidos hasta el 6 de enero de 2027 a las 23:59 (hora peninsular). Si devuelve los packs, devuelva también el cable.» En el carrito lateral y en la página del carrito, bajo cada línea de 2 o 3 packs: «+ 1 cable de regalo», o «+ 2 cables de regalo» (etc.) según la cantidad. «Original de Apple» porque así se llaman los cables sueltos de la tienda («Cable USB-C a Lightning 1m — Apple Original» y «Cable USB-C a USB-C 1m — Apple Original»).
  - Dónde está: en `anuncios/2026-11/regalo-cable/regalo-cable.patch`, no en `theme/`. `theme/` vuelve a ser igual que el tema publicado 207877767516 (comprobado byte a byte a las 18:55). Así, si más adelante se sube `theme.liquid`, la ficha, las tarjetas o los carritos por otro motivo, no se publica el regalo sin querer ni sale «Liquid error … snippets/ps-regalo.liquid» en la web (`ptm.py subir` sube los archivos de uno en uno y `ps-regalo.liquid` no está en el tema publicado).
  - El parche crea `snippets/ps-regalo.liquid` y toca `config/settings_schema.json`, `layout/theme.liquid`, `sections/ps-ficha.liquid`, `snippets/ps-tarjeta.liquid`, `snippets/cart-drawer.liquid` y `sections/main-cart-items.liquid`. Todo lo del regalo sale del snippet, y la fecha de fin solo está ahí: 1799276399 = 06/01/2027 23:59:59 hora peninsular, con el texto de la fecha en la línea de al lado. Pasada esa hora no se pinta nada, y el navegador lo oculta también en las páginas que Shopify tenga en caché. Para apagarlo antes: Personalizar > Ajustes del tema > Pillatumovil > «Cable de regalo» (`ps_regalo`, encendido de serie). `settings_data.json` no se toca.
  - Para publicarlo, solo cuando el dueño diga que sí: 1) comprobar que el tema publicado sigue igual que `theme/` (lectura con `ptm.gql`; si el dueño cambió algo en el editor, manda lo publicado); 2) desde la raíz del repositorio, `git apply pillatumovil/anuncios/2026-11/regalo-cable/regalo-cable.patch` (se niega si esos archivos han cambiado); 3) desde `pillatumovil/tools/shopify`: `python3 ptm.py subir 207877767516 snippets/ps-regalo.liquid config/settings_schema.json layout/theme.liquid sections/ps-ficha.liquid snippets/ps-tarjeta.liquid snippets/cart-drawer.liquid sections/main-cart-items.liquid` (el snippet primero, porque los demás lo usan); 4) esperar unos 20 s y mirar la colección, las dos fichas y el carrito.
  - Es solo texto: no cambia precios, productos, variantes, descuentos, envío ni pago, y el cable no entra en el pedido. Hay que meterlo a mano en el paquete: tantos cables como unidades de «2 packs» o «3 packs».
  - Comprobado sin publicar: theme check sin avisos nuevos (83 antes y después); la lógica con datos de prueba (también apagado, con la fecha pasada y con cantidades 1, 2 y 3); y una simulación a 390 px sobre las páginas reales, sin desbordes propios ni errores JS (a 360 px tampoco). Las pruebas dejaron carritos anónimos de prueba en la tienda (packs de 2), sin pasar al pago y con la analítica y los píxeles bloqueados.
  - Visto de paso, sin relación con esto: a 360 px la web ya se mueve 13 px hacia los lados por el carrito lateral cerrado.
- 07/12 (19:15): **vídeo con dependienta de diciembre** (`video-persona/pillatumovil_video_dependienta_dic_9x16.mp4`, 1080x1920, 33 s; 4K en `pillatumovil_video_dependienta_dic_4k.mp4`; miniatura `miniatura-dependienta-dic.jpg`). Todavía sin publicar; espera el visto bueno del dueño.
  - Es el v4 (el que más vendió en noviembre) con el precio y la oferta de diciembre. Mismos planos, misma chica y misma voz. Cambian dos frases, hechas con la misma voz Elena (`voz-dic.mp3`, job d57a507b, 0,45 créditos): «Aquí, diecinueve noventa y nueve» y «Y con dos o tres packs, le regalamos un cable. Hasta el seis de enero».
  - Mientras dice el precio nuevo sale la chica enseñando las cajas (sin hablar), para que no se note que la boca no coincide. El plano de la entrega en el mostrador dura 1 s más para que quepa la frase del regalo.
  - Textos: «19,99 €» con «En Apple, 38,00 € (precio del 01/12/2026)», tarjeta «Cable de regalo · 2 packs: 33,99 € · 3 packs: 45,99 € · mismo tipo que el pack · pedidos hasta el 06/01», subtítulo «en 24-48 h laborables» y cierre con el regalo. El 08/12 el dueño pidió quitar el rótulo «Vídeo hecho con IA» («queda fatal»): ya no sale. El aviso de IA queda en la casilla de Meta, que marca él.
  - Planos donde habla la chica pasados a 4K en local con `tools/mejorar_4k.py` (SPAN + GFPGAN 1.4), sin créditos. Montaje con `tools/montaje_dependienta_dic.sh` y textos con `tools/video_persona.py ... dic 0 2`. El máster crf 18 y el clip sin textos están fuera del repositorio por tamaño.
  - Antes de publicarlo: publicar a la vez el cable de regalo en la web (`regalo-cable/regalo-cable.patch`), porque el vídeo lo anuncia.
- 08/12 (13:05): **vídeo con dependienta de diciembre, versión revisada** (mismos archivos: `video-persona/pillatumovil_video_dependienta_dic_4k.mp4` 2160x3840 para subir, `..._dic_9x16.mp4` 1080x1920 y, nuevo, `..._dic_4x5.mp4` 1440x1800 para el feed de Facebook; miniatura `miniatura-dependienta-dic.jpg` = fotograma 0). Todavía sin publicar; espera el visto bueno del dueño.
  - El dueño pidió que el regalo se vea «desde el primer segundo» y un vídeo «de nivel, profesional». Revisión independiente en 4 frentes (zonas de Meta, oferta, imagen y sonido, textos y ley) y una lista de 17 cambios; se aplicaron todos los que no dependen del dueño.
  - Regalo desde el fotograma 0: sello «🎁 Cable de regalo · con 2 o 3 packs» en la pared, a la derecha de la cabeza (planos 1, 2a, 2b y 4 abierto). En el plano 5 crece a tarjeta en el mismo sitio («con 2 packs · 33,99 € / o 3 packs · 45,99 € / del mismo tipo que su pack / hasta el 6 de enero») y en el cierre va en la pastilla. No se pone junto a «19,99 €», que es el precio de 1 pack (sin regalo).
  - Todo el texto está ahora en la parte que no tapan Reels, Historias ni el feed 4:5 (x 100-980, y 297-1151 en 1080x1920). Antes los subtítulos iban a y 1720, bajo el texto y el botón de Reels, y el precio y el regalo en la franja de arriba.
  - Precio: en el plano 3, tira de una línea sobre el neón desenfocado (así no se ve la «a» mal hecha del neón); en el 3b, tarjeta pequeña junto a la cara. Apple: «En Apple, 38,00 € (precio del 08/12/2026)»: adaptador MD3J4ZM/A + cable 19,00 € cada uno, comprobado en apple.com/es el 08/12. Hay que volver a mirarlo el 15/12, 22/12, 29/12 y 05/01; si cambia, se para el anuncio y se rehace.
  - Montaje: cortes en los fotogramas 117/166/283/358/433/497/584/694 (el 2a ya no acaba en el giro borroso de la caja; el plano 4 ya no empieza con la boca moviéndose en silencio). Acercamiento lento del 6 % en el 2b. Fundido cruzado a la tarjeta final, sin el negro de antes, y la tarjeta se acerca un 2,5 %. Los rótulos cambian justo en los cortes (antes iban 1 fotograma tarde).
  - Voz: las dos frases nuevas ecualizadas como la grabación de v4 (antes sonaban a otra grabación con auriculares), la «Y» de «Y con dos o tres packs» entera, ambiente de la tienda en los huecos y bajo la tarjeta final, voz del plano 4 80 ms antes (sincronía medida: de +4 a +2 fotogramas; los planos 1 y 6, +1). -12,0 LUFS, pico -2,2 dBFS. Subtítulos a 58 px con el estilo de siempre, bajo la barbilla, con los tiempos de la voz.
  - Herramientas: `tools/montaje_dependienta_dic.sh CARPETA_4K 0.08`, `tools/video_dependienta_dic.py` (rótulos fotograma a fotograma) y `tools/salidas_dependienta_dic.sh` (4K, 1080, 4:5 y miniatura). El máster crf 16 y el montaje sin textos están fuera del repositorio por tamaño.
  - Web: coma en las condiciones del regalo del parche («…que compre, le regalamos…»).
  - Al publicar: 4K 9:16 para Reels, Historias y feed de Instagram, y el 4:5 para el feed de Facebook (no admite 9:16); ubicaciones manuales (sin Audience Network, Messenger, Threads, columna derecha ni Marketplace); botón Comprar; fin del anuncio el 06/01/2027 a las 23:59 y comprobación para pausarlo el 07/01. Antes, publicar el regalo en la web.
  - Preguntas al dueño: si el envío llega en 24-48 h laborables también a Canarias, Ceuta y Melilla (si no, el cierre dirá «(península)»); y confirmar la regla de 1 cable por cada «2 packs» o «3 packs».
- 08/12 (14:15): **vídeo con dependienta de diciembre, repaso final** tras una segunda revisión independiente (4 revisores: cumplimiento de los 17 cambios, imagen, sonido, Meta y textos; cada fallo lo volvió a medir otro agente). Los 17 cambios estaban bien hechos, al fotograma y al píxel. Se corrigió lo que confirmaron:
  - Imagen: el sello del regalo es opaco (se transparentaba el borde de la balda); se quitó la sombra de la «p» del neón que asomaba bajo la tira del precio; tarjetas, bordes e icono dibujados al doble y reducidos (sin escalones en 4K); el icono tiene una raya entre tapa y caja; márgenes iguales en el sello, la tarjeta del 3b y la del regalo; 8 px más entre palabras en los subtítulos; la pastilla del regalo del cierre, del mismo ancho que el botón; el acercamiento final centrado más abajo (el botón no llega a la columna de iconos de Reels); grano muy fino en el fondo del cierre para que Meta no lo convierta en escalones.
  - Tiempos: «sin cargador?» y «y cable,» entran con la palabra (fotogramas 26 y 192); «Toque «Comprar».» sale 4 fotogramas antes (701-720).
  - Sonido: no queda ningún hueco de silencio total (había 27 ms antes del último plano); el ambiente del cierre está hecho con tres pausas distintas, para que no se note la repetición.
  - Archivos: la miniatura ya tiene el mismo color que el vídeo (estaba pasada como BT.601); nueva portada `miniatura-dependienta-dic-4x5.jpg` para el feed de Facebook; en el 4:5, el último plano y la tarjeta final van centrados.
  - Vistos y dejados así a propósito: el subtítulo del plano 1 roza la barbilla unos fotogramas (bajarlo taparía el móvil). Las letras de las cajas de los planos 1 y 4 abierto (hechas por la IA) tienen erratas que se leen si se para el vídeo en 1080 (también en noviembre); si Meta lo rechaza o el dueño quiere, se corrigen esas etiquetas. El vídeo muestra una tienda física y la tienda es solo online. La IA se avisa con la casilla de Meta en cada anuncio (9:16 y 4:5).
  - Al publicar: cada vez que se compruebe el precio de Apple con otra fecha, cambiar `--apple` y volver a sacar los archivos (`video_dependienta_dic.py` + `salidas_dependienta_dic.sh`).
- 12/12 (21:15): **packs mezclados al precio de 2 o 3 packs**, a petición del dueño («si pones un pack tipo C y también otro pack Lightning, también tenga ese tipo de descuento»). Motivo: había 3 pagos abandonados con 1 pack USB-C + 1 Lightning, que costaban 39,98 € en vez de 33,99 €.
  - Dos descuentos automáticos (sin código), activos desde el 12/12 a las 21:12 y sin fecha de fin: «Precio de 2 packs» (2405145543004: 5,99 € menos una vez por pedido si hay 2 o más unidades de «1 pack», de cualquiera de los dos packs) y «Precio de 3 packs» (2405145575772: 13,98 € menos con 3 o más). Solo cuentan las variantes «1 pack» (PACK-USBC-1U y PACK-LTN-1U). Se combinan con el envío gratis y no entre sí: Shopify aplica el mejor.
  - Probado con carritos reales sin pagar: 1 USB-C + 1 Lightning = 33,99 €; 2 × «1 pack» USB-C = 33,99 €; 2 USB-C + 1 Lightning sueltos = 45,99 €; 4 sueltos = 65,98 € (= 45,99 + 19,99); 1 pack + cable suelto = 30,98 € (sin descuento); «2 packs» + «1 pack» = 53,98 € (sin descuento: para 3 mezclados hay que poner 3 × «1 pack»); 1 pack = 19,99 €. En el carrito sale la etiqueta «Precio de 2 packs» en cada línea.
  - Límite: con 5 o más packs sueltos solo descuenta 13,98 € (casi nunca pasa).
  - Pendiente del dueño: decir en la ficha que se pueden mezclar, y si los packs mezclados también llevan el cable de regalo cuando se publique la promoción (el parche de `regalo-cable/` solo lo pone en «2 packs» y «3 packs»).
- 12/12 (21:15): el aviso de cookies que ve un visitante de España sigue igual: ventana de 476 de 844 px que tapa el precio y el botón. Quien ya pulsó «Aceptar» ya no lo ve.
- 12/12 (23:00): **anuncios nuevos de Navidad y Reyes, hechos y sin publicar** (plan en `anuncios/2026-12/plan-diciembre.md`). Cada pieza la revisó otro agente y corrigió lo que encontró.
  - `anuncios/2026-12/estaticos/`: 7 anuncios en 3 tamaños (4:5, Historias, Reels), solo con fotos reales de las cajas y del cable. A2/A2b «Uno para el iPhone que regala»; A3 «Si regala un iPhone» sin fecha; A3n y A3r con fechas de entrega (solo si el dueño lleva los paquetes a Correos cada día laborable); A4p «¿Estrena iPhone?» del 25/12 al 06/01; A4e desde el 07/01, sin regalo. Textos en `textos_meta.md`. Herramienta: `tools/anuncio_regalo_dic.py`.
  - `anuncios/2026-12/videos/`: dependienta con el regalo en 15 s (sin la frase de 24-48 h, con «pillatumovil.com · tienda online» desde el primer fotograma) y Vídeo pro V2 sin plazo de entrega. Textos en `textos_videos.md`. Herramientas: `tools/corte_dependienta_15s.sh`, `tools/video_dependienta_dic.py --sello-web`, `tools/video_pro.py` (arreglado: dos rótulos se pisaban en el segundo 6).
  - `anuncios/2026-12/web/`: parche del tema (sin subir): cable de regalo también en packs mezclados, línea «Puede combinar USB-C y Lightning», oferta del 2.º pack en el carrito, el texto del envío en un solo ajuste («Envío gratis», sin 24-48 h) y la carga rápida sin la cifra del 50 % en 30 minutos. README con los pasos, cómo deshacerlo y borradores para la página de envíos.
  - Pendiente del dueño: Correos cada día laborable, qué cable se regala en pedidos mezclados, cables en stock, costes, Canarias, y su visto bueno antes de publicar.
- 13/12 (15:10): **web de diciembre publicada** con el visto bueno del dueño («Sí»). Se aplicaron `regalo-cable.patch` y `anuncios/2026-12/web/web-diciembre.patch` y se subieron los 23 archivos al tema publicado 207877767516: cable de regalo con 2 o más packs (también mezclados; en los mezclados, cable USB-C a USB-C), «Puede combinar USB-C y Lightning con la opción «1 pack»», oferta del 2.º pack en el carrito, envío en un solo ajuste («Envío gratis», sin 24-48 h) y la carga rápida sin «50 % en 30 minutos» en el tema. Antes, prueba en la copia 211038732636 («Prueba web diciembre 13-12», sin publicar): la ficha se ve en Shopify sin errores y con los textos nuevos. El carrito no se pudo probar en la tienda real (la tienda devolvía 429 a las pruebas automáticas); estaba probado en local (62/62 y 32/32). Pendiente: que el dueño pruebe en el móvil 1 USB-C + 1 Lightning (33,99 € y «+ 1 cable de regalo»). Siguen en las descripciones de producto «hasta el 50 % en unos 30 minutos» y en la página de envíos «24-48 horas» (contenido de Shopify, no del tema; borradores en el README de la web).
- 13/12: **Meta.** Creatividades hechas (con ubicaciones: 9:16 en historias y reels, 4:5 en el resto; mejoras de Advantage+ apagadas; sin casilla de IA): A1 dependienta 15 s 2202621340466706, A2 3214171525453789, A3 sin fecha 1966102441036094, V2 Vídeo pro sin plazo 1189650067015742. Crear los anuncios falla con un error de permiso de Meta (code 10, subcode 5258008, «restricted to MCP server access only») desde las 12:00; reintentos programados. Pausados: Imagen packs 120250934479690622 (decía «24–48 h» y «compramos por cantidad») y los 3 de noviembre (120250547806320622, 120250547516480622, 120250574619790622). Vídeo pro 120250934481430622 sigue activo hasta que existan los nuevos, para no dejar la campaña sin anuncios. Presupuesto sin tocar (10 €/día).
- 13/12 (16:10): **vídeo «¿Cable genérico u original?»** (`anuncios/2026-12/videos/original-vs-generico/`, 47,5 s, 9:16 y 4:5), a petición del dueño: mismo estilo que un reel de referencia con 1 millón de visitas, pero eligiendo solo el original y con nuestro precio. Hecho sin créditos: dibujos por código (`tools/video_original_generico.py`), voz sintética local (Kokoro, voz em_alex), música y efectos por código. Todo lo que dice sale de páginas de Apple España descargadas el 13/12 (art. 111103 sobre accesorios Lightning falsos o sin certificar, 105099 sobre USB-C y la guía de seguridad del iPhone); nada de chips ni capas internas, porque Apple no lo dice. Final con la foto real de las cajas: 19,99 € frente a 38,00 € en Apple (precio del 12/12/2026), regalo hasta el 6 de enero. Revisado por otro agente (corrigió 9 fallos: textos que no se fundían, precio de Apple sin fecha unos segundos, foto de estudio cambiada por la real, «precintados» que la voz decía «presentados»). Sin publicar: falta que el dueño lo escuche y dé el visto bueno.
- 14/12 (10:15): **informe semanal** (tarea programada; Meta 07-13/12 y pedidos de Shopify hasta el 14/12 a las 10:00).
  - Vídeo pro 120250934481430622: 65,52 €, 4.703 personas, frecuencia 1,31, 133 clics (CTR 2,85 %, 0,49 €/clic), 82 visitas, 24 carritos, 8 pagos iniciados, 3 compras según Meta (21,84 € cada una, ROAS 0,78). CPM 10,61 € (+20 % según la tendencia de Meta); CTR +26 %. Sin cansancio (frecuencia 1,31; índice de fatiga 0,16).
  - Imagen packs 120250934479690622: 2,69 €, 5 clics, 1 visita, 0 carritos; pausado el 13/12.
  - Shopify: 3 pedidos de Meta en la semana (#1025 1 pack, #1026 cable suelto, #1027 1 pack) = 50,97 € → 22,74 € de anuncios por pedido (calculado). Ningún pedido del 11 al 13/12. Coste por compra del conjunto frente a tiendas parecidas: 22,74 € frente a 19,55 € de mediana (16 % peor; P75 28,54 €).
  - Diciembre (01-13/12): 129,99 €, 263 clics, 155 visitas, 41 carritos, 14 pagos iniciados, 5 compras (Meta). Shopify: 5 pedidos de Meta pagados, 104,95 € → 26,00 € por pedido, ROAS 0,81 (calculado).
  - Sin cambios hoy: los 4 anuncios nuevos siguen sin poder crearse (error de permiso de Meta 10/5258008). Presupuesto sin tocar.
  - Ojo: el texto guardado de esta tarea semanal es de noviembre (conjunto 120250314921150622, «Compre aquí 👉» en el texto, «compramos por cantidad»). Las reglas actuales del LEEME y de `anuncios/2026-12/plan-diciembre.md` lo sustituyen.
- 19/12: **Meta.** La campaña 120250314921130622 la pausó el dueño el 15/12 desde la app de Ads Manager; desde el 16/12 no se gasta nada. Creados y publicados (pedido «activo») en el conjunto 120250934413170622: V2 Vídeo pro sin plazo 120251327940650622 (sin fecha de fin), A1 dependienta 120251327941390622, A2 120251327941480622 y A3 120251327941630622 (los tres terminan el 06/01/2027 a las 23:59). Vídeo pro viejo 120250934481430622 (dice «24-48 h») sigue activo: pausarlo antes de encender la campaña. Precio de Apple comprobado: 19,00 € cada pieza. Carrito real probado: 1 USB-C + 1 Lightning = 33,99 € con «+ 1 cable de regalo (USB‑C a USB‑C)».
- 21/12: **pedido #1028** (1 pack USB-C, 19,99 €, Valencia, cliente nuevo). No vino de anuncios (campaña en pausa). Shopify no sabe de dónde vino: el cliente no aceptó las cookies, así que no hay origen ni evento del píxel.
- 21/12 (19:30): **3 piezas nuevas, sin publicar** (`anuncios/2026-12/navidad-top/`). Cada una la revisó otro agente y corrigió lo que encontró. Precio de Apple comprobado el 21/12: 38,00 € adaptador + cable.
  - `video-generico-viral/`: «¿Cuál es el original?» con más ritmo y sin la foto del final. `organico_9x16.mp4` (25 s) para Instagram y TikTok, termina con «¿Ha acertado? Dígamelo en comentarios»; `anuncio_9x16.mp4` y `anuncio_4x5.mp4` (27 s) para Meta, terminan con 19,99 €, el precio de Apple con fecha y el regalo. Herramienta: `tools/video_original_generico_v2.py`.
  - `video-estrena-iphone/`: «¿Le han regalado un iPhone?» (20 s, 9:16 y 4:5), del 25/12 al 06/01. Herramienta: `tools/video_estrena_iphone.py`.
  - `imagen-original-generico/`: «¿Original o genérico?» en 4:5 y 9:16. Herramienta: `tools/anuncio_original_generico.py`.
  - Pendiente del dueño: escucharlos (nadie los ha oído, solo medido), su visto bueno, y si se enciende la campaña.
- 25/12: **campaña encendida con los anuncios nuevos**, a petición del dueño («Enciende la campaña con los anuncios nuevos», 22/12; hecho el 25/12). Precio de Apple comprobado hoy: 19,00 € cada pieza (38,00 € adaptador + cable).
  - Pausado Vídeo pro viejo 120250934481430622 (decía «24-48 h»).
  - Creados y publicados (pedido «activo») en el conjunto 120250934413170622, todos con fin el 06/01/2027 a las 23:59 (mencionan el regalo): VGV «¿Cuál es el original?» vídeo 120251428605560622 (creatividad 1167862825862488), VEI «¿Le han regalado un iPhone?» vídeo 120251428605950622 (2262108414725167), IOG «¿Original o genérico?» imagen 120251428606000622 (2595089334301802), A4p «¿Estrena iPhone?» imagen 120251428606020622 (1475818497971381). Ubicaciones: 9:16 en historias y reels, 4:5 en el resto; mejoras de Advantage+ apagadas; sin casilla de IA (la marca el dueño).
  - Siguen activos los del 19/12: V2, A1, A2 y A3.
  - Campaña 120250314921130622 activada (respuesta de Meta: ACTIVE). Presupuesto sin tocar: 10 €/día.
  - Sin errores de entrega según Meta. No se pudo leer el estado final de cada anuncio: la herramienta de lectura del conector de Meta pide que el dueño lo actualice en Ajustes.
- 25/12 (22:30): **2 piezas nuevas de otro tema, sin publicar** (`anuncios/2026-12/nuevo-tema/`), a petición del dueño («créalo… con otra temática totalmente diferente»). Las revisó otro agente y corrigió lo que encontró.
  - `video-cable-roto/`: «¿Su cable está así?» (pelado, doblado, roto en la punta → Apple dice que hay que dejar de usarlo → pack original 19,99 € → uno para la mesilla, otro para el trabajo y otro para el salón: 3 packs 45,99 €). Voz de mujer (Kokoro ef_dora). Dos finales: `anuncio_regalo_*` (27,7 s, con el cable de regalo y el precio de Apple del 25/12, hasta el 06/01) y `anuncio_sinregalo_*` (25 s, sin fechas, desde el 07/01). 9:16 y 4:5. Herramienta: `tools/video_cable_roto.py`. La frase de Apple sale literal del manual de seguridad del iPhone (support.apple.com, comprobado el 25/12).
  - `dependienta-que-cable/`: guion, prompt e imágenes de referencia para un vídeo de dependienta en Higgsfield («¿Qué cable necesita su iPhone?»). No generado: hay 1,2 créditos; un intento cuesta unos 15 y el plan entero 42-69.
  - Pendiente del dueño: escuchar el vídeo (sobre todo cómo suena «pillatumovil.com»), su visto bueno, mirar `referencias/ref-5-caja-cable-lightning.png`, y recargar créditos si quiere la dependienta.
- 26/12: **primera venta de la campaña nueva.** Pedido #1031 (1 pack USB-C, 19,99 €, 23:12 hora peninsular). Según Shopify vino del anuncio A1 dependienta (utm_content A1, Facebook móvil, compró 2 minutos después de entrar). Meta se la apunta a la imagen IOG (su atribución cuenta distinto). El pedido #1030 del mismo día (2 cables USB-C, 21,98 €) vino de Google (búsqueda normal), no de anuncios.
  - Meta 25-26/12 (el conector ya lee bien): los 8 anuncios están ACTIVE. Gasto 21,04 €. A1 dependienta se lleva casi todo: 14,16 €, 1.171 impresiones, 23 clics (CTR 2,73 %), 9 carritos, 5 pagos iniciados. A2 3,54 € (9 clics, 1 carrito). VGV 2,64 € (CTR 0,63 %). IOG 0,32 € (1 clic, 1 compra según Meta). VEI, A4p, A3 y V2 casi sin gasto. Presupuesto sin tocar.
- 27/12: **lote de 4 vídeos de dependienta, listos para generar** (`anuncios/2026-12/dependienta-lote/PLAN.md`), a petición del dueño («sigamos creando vídeos como el de la dependiente»). Nada generado ni publicado; saldo de Higgsfield 1,2 créditos.
  - Estudio del A1 (lo que funciona: chica real hablando desde el fotograma 0, pregunta del problema del cliente, cajas en la mano, «Toque «Comprar»»; lo que mejorar: el precio llega tarde, la voz dice precio y fecha, tienda de calle hecha por IA, letras de las cajas borrosas).
  - Guiones nuevos, cada uno revisado por otro agente: `iphone-nuevo-sin-cargador/` (37-59 créditos), `asi-llega-su-pedido/` (42-69), `cable-roto-dependienta/` (42-69); más `nuevo-tema/dependienta-que-cable/` actualizado (42-69). Total 163-266; 15 por intento de 15 s. Misma chica (ref-1) y misma mesa de envíos en los cuatro. La voz no dice precios ni fechas.
  - Herramienta nueva `tools/montaje_dependienta_lote.py` (subtítulos, precios, sello, tarjeta final con línea legal, finales regalo y sin regalo, 9:16 y 4:5, comprobaciones). Probada con un clip viejo como sustituto, fuera del repositorio.
  - Pendiente del dueño: recargar créditos; mirar ref-1, la imagen del pack y ref-5 (Lightning); decir si envía en caja de cartón con papel kraft y si las cajas de Apple salen siempre sin abrir (vídeo 2).
- 28/12 (10:15): **informe semanal** (tarea programada; Meta 21-27/12, la campaña solo gastó desde el 25/12; Shopify hasta el 28/12 a las 09:15).
  - La lectura por anuncio de Meta volvió a fallar («Tool definitions have changed»: el dueño tiene que actualizar el conector). Datos del conjunto 120250934413170622 sacados de la comparativa de Meta con anunciantes parecidos (21-27/12): coste por compra 10,74 € (mediana del sector 15,26 €; mejor que el 90 %), ROAS 1,95 (mediana 2,96), CTR 2,21 % (mediana 3,94 %), CPM 9,88 € (mediana 7,69 €), visitas que añaden al carrito 70 % (mediana 11,76 %), carritos que empiezan a pagar 50 % (mediana 26,79 %), pagos empezados que se terminan 28,57 % (mediana 50 %). Sin cansancio ni otros avisos según Meta; sin errores de entrega; sin cambios de estado desde el 25/12.
  - Por anuncio, solo 25-26/12 (ver entrada del 26/12): A1 dependienta se lleva el 67 % del gasto.
  - Shopify: #1031 (19,99 €, A1, Facebook feed), #1032 (19,99 €, 27/12, A1, Facebook Reels), #1033 (3 packs, 45,99 €, 28/12 09:09, pago autorizado; origen todavía sin calcular). En #1033 va 1 cable de regalo (USB-C a USB-C): el pedido no lo apunta, hay que meterlo a mano. #1030 (21,98 €) vino de Google, sin anuncio.
  - Sin cambios: ningún anuncio cumple «más de 15 € sin carritos» y todos llevan menos de 7 días entregando. No se crean anuncios con las reglas viejas del texto de esta tarea («Compre aquí 👉» en el texto, «compramos por cantidad»); valen las del LEEME. Presupuesto sin tocar (10 €/día).
  - Propuestas al dueño: 1) recargar unos 60 créditos para el primer vídeo del lote de dependienta; 2) mirar en el móvil el paso de pago (sin pagar), porque 5 de cada 7 que empiezan a pagar no terminan; 3) presupuesto: dejar 10 €/día hasta tener una semana entera de datos; si el coste por compra sigue por debajo de unos 12 € y le compensa el margen, subir de 10 a 15 €/día (solo con su «sí»).
- 28/12 (10:30): #1033 (3 packs USB-C, 45,99 €) vino de A1 dependienta (Facebook Reels) y #1034 (2 packs USB-C, 33,99 €, 09:19) también de A1 (Instagram Reels). Ya son 4 pedidos de A1 desde el 25/12. Cada uno lleva 1 cable de regalo USB-C a USB-C (el pedido no lo apunta; se mete a mano). Los dos con el pago «autorizado», sin cobrar todavía.
- 29/12: **4 pedidos, todos de Meta** (109,95 €): #1036 2 packs USB-C 33,99 € (A1 Reels; primera visita el 26/12), #1037 2 cables USB-C 21,98 € (A4p «¿Estrena iPhone?» imagen, Reels; primera visita el 27/12; primer pedido de un anuncio que no es A1), #1038 2 packs USB-C 33,99 € (A1 Reels), #1039 1 pack Lightning 19,99 € (A1 Facebook feed). Desde el 25/12: 9 pedidos de Meta, 263,90 € (8 de A1, 1 de A4p). #1036 y #1038 llevan cable de regalo. #1035 resultó de A1 (Instagram feed). Los 3 pedidos de Zaragoza (#1034, #1035, #1038) son de direcciones distintas. Gasto de Meta sin leer: la herramienta de lectura sigue rota (hay que actualizar el conector).
- 30/12 (16:45): **gasto real de Meta leído** (la lectura falla en la sesión principal, pero funciona desde un subagente). Campaña 25-30/12: 61,61 € gastados, 9 compras, 263,90 € (igual que Shopify) → 6,85 € por compra, ROAS 4,3. Por día: 25/12 4,67 € · 26/12 16,81 € (2 compras) · 27/12 11,83 € (1) · 28/12 12,58 € (3) · 29/12 9,67 € (3) · 30/12 6,05 € hasta las 16:40, sin compras todavía (6 clics, 3 carritos, 2 pagos empezados). Por anuncio 25-30/12: A1 53,66 € y 8 compras; A2 4,11 € (10 clics, 2 carritos); VGV 2,67 € sin clics; IOG 0,43 € y 1 compra; el resto casi sin gasto. Semana 27/12-02/01 (tope 70 €): 40,13 € gastados. Presupuesto sin tocar.
