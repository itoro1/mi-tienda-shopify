# «¿Genérico u original?» v2 · versión viral (21/12/2026)

Un solo render con dos finales:

| Corte | Archivo | Duración | Para qué |
|---|---|---|---|
| Orgánico | `organico_9x16.mp4` (1080x1920) | 25,2 s | Reel de Instagram y TikTok, sin promoción |
| Anuncio | `anuncio_9x16.mp4` (1080x1920) | 27,4 s | Meta: Reels e Historias |
| Anuncio | `anuncio_4x5.mp4` (1080x1350) | 27,4 s | Meta: Feeds (recorte y 90-1440 del 9:16) |

Qué cambia frente a la v1 (la que le pareció «un poco aburrida»):

- **Gancho en el primer segundo:** dos cables, «A» y «B», y la pregunta enorme «¿CUÁL ES EL ORIGINAL?», ya legible en el
  primer fotograma. Los cables entran con un golpe desde abajo y cada palabra de la pregunta late al decirse.
- **Juego de adivinar:** «¡ADIVINE!» y una cuenta atrás 3-2-1 con tic-tac (en cada número se ilumina un cable).
  Después, la revelación con destello dorado: «¡Es el B!».
- **Ritmo:** frases cortas, voz más rápida y un cambio en pantalla cada 0,8-1,5 s. Golpes de zoom en las palabras clave.
- **Interrupción a mitad:** «¡CUIDADO!» enorme sobre fondo marfil, con sacudida, rayado de disco y la música parada en
  seco. (Se probó «¡Ojo!», pero la voz sintética lo decía poco claro: la transcripción oía «dojo».)
- **Final sin foto cruda:** las cajas reales recortadas y enderezadas sobre el fondo de la marca, como en los anuncios
  estáticos. Ya no sale la foto de las cajas encima de la mesa.
- **Cierre para comentarios (orgánico):** «¿HA ACERTADO? Dígamelo en comentarios», con los dos cables otra vez, para
  que el vídeo enlace con el principio cuando se repite.

## Guion palabra a palabra

Voz: Kokoro TTS en local, voz em_alex, español de España, velocidad 1,20. Subtítulos palabra a palabra arriba (las
palabras clave en una pastilla dorada que «salta»). Revisión del 21/12/2026: a «Tres», «Dos» y «Uno» se les quita la
cola que añade la voz sintética (antes «Dos» sonaba «dose» y se entendía «doce»); la «s» de «Según» se alarga (en la
frase del aviso se perdía), y «En Apple» lleva acento en «En». El arranque de cada palabra se ha medido a mano en la
forma de onda (campo `inicios` del guion), porque los tiempos de Whisper se iban hasta 0,2 s; los subtítulos van
a ±0,05 s de la voz.

| Tiempo | Voz | En pantalla |
|---|---|---|
| 0,1-1,3 | ¿Cuál es el original? | «¿CUÁL ES EL ORIGINAL?» enorme; cable A (izquierda) y cable B (derecha), dibujados, sin logotipos. |
| 1,6-3,2 | Tres. Dos. Uno. | «¡ADIVINE!» y la cuenta atrás 3-2-1 en un anillo dorado. Con el 3 se ilumina A; con el 2, B; con el 1, los dos. |
| 3,4-4,0 | ¡Es el B! | Destello dorado: B brilla y pasa a «ORIGINAL»; A se apaga y pasa a «FALSO». Chispas doradas. |
| 4,2-7,8 | Según Apple: original, una sola pieza. Falso: varias. | La cámara se acerca a las dos puntas. «SEGÚN APPLE · 1/3» y barra de progreso. Recuadro dorado en el original + «Una sola pieza»; el falso se desmonta en dos piezas + «Varias piezas». |
| 8,0-10,1 | Original: liso. Falso: áspero. | «2/3». Un reflejo cruza la punta del original + «Liso»; la del falso se vuelve áspera + «Áspero». |
| 10,3-13,3 | Original: contactos redondeados. Falso: cuadrados. | «3/3». Zoom a los contactos. «Contactos redondeados» / «Contactos cuadrados». |
| 13,6-14,2 | ¡Cuidado! | Interrupción: «¡CUIDADO!» enorme sobre marfil, con sacudida. |
| 14,5-17,6 | Según Apple, un Lightning falso podría estropear su iPhone. | «SEGÚN APPLE · LIGHTNING FALSO O SIN CERTIFICAR». El cable falso se enchufa a un teléfono dibujado; «Su iPhone se podría estropear» con «!» rojo; la batería parpadea y se apaga. «Lightning · iPhone 14 y anteriores». Fuente: soporte de Apple, art. 111103. |
| 17,8-20,9 | En pillatumovil, el original: diecinueve noventa y nueve. | «EN PILLATUMOVIL». Entran las dos cajas reales (recortes enderezados) con su reflejo; «19,99 €» con golpe y brillo; «Adaptador 20 W + cable · originales de Apple»; «Nuevos» y «En caja sellada». |

**Final del orgánico**

| Tiempo | Voz | En pantalla |
|---|---|---|
| 21,2-23,5 | ¿Ha acertado? Dígamelo en comentarios. | «¿HA ACERTADO?» con los cables A (FALSO) y B (ORIGINAL), un bocadillo de comentario escribiendo y «Dígamelo en comentarios». |
| 23,5-25,2 | — | Firma: «pillatumovil.com» y, en pequeño, «Tienda online independiente, no afiliada a Apple Inc.». |

**Final del anuncio**

| Tiempo | Voz | En pantalla |
|---|---|---|
| 21,0-22,5 | En Apple, treinta y ocho. | Sin subtítulo: en su lugar, grande y de una vez, «En Apple, adaptador + cable: 38,00 €» y debajo «(precio del 21/12/2026)». Así «38,00 €» nunca sale sin su fecha. |
| 22,7-25,7 | Con dos o tres packs, cable de regalo hasta el seis de enero. | La línea de Apple pasa a una sola línea pequeña, también con la fecha; las cajas se apartan y entra el cable de regalo real con lazo; pastilla dorada «Cable de regalo con 2 o 3 packs · hasta el 6 de enero»; «Envío gratis» y «USB-C o Lightning»; botón «pillatumovil.com»; «Tienda online independiente, no afiliada a Apple Inc.». |
| 25,7-27,4 | — | Tarjeta final quieta; el botón late dos veces. |

## Sonido

- Música hecha con código (numpy), sin derechos de terceros: 120 pulsaciones, La menor. Intro en tensión hasta la
  revelación, donde entra el ritmo entero; parada seca en el «¡Cuidado!»; vuelve en tensión y entra otra vez entera con el
  precio. Se baja sola bajo la voz.
- Efectos: golpe al empezar, tic-tac de la cuenta atrás, subida y golpe con campanilla en la revelación, «pop» en cada
  ficha, rayado de disco en el «¡Cuidado!», clic al enchufar, caja registradora suave en el precio.
- Volumen final: -14 LUFS, pico real por debajo de -1,5 dBTP.

## Afirmaciones y de dónde salen

- Cómo reconocer un conector Lightning original (una sola pieza, liso, contactos redondeados) y el falsificado (varias
  piezas, áspero, contactos cuadrados): soporte de Apple, artículo 111103 (claim C05).
- «Según Apple, un Lightning falso podría estropear su iPhone»: el mismo artículo (C01), en condicional y atribuido a Apple.
  Solo Lightning (iPhone 14 y anteriores), como se rotula en pantalla.
- Precios propios: 1 pack 19,99 €; 2 packs 33,99 €; 3 packs 45,99 €. Regalo: 1 cable por pedido con 2 o 3 packs, hasta el
  06/01/2027 a las 23:59. Envío gratis.
- Precio de Apple: 19,00 € el adaptador + 19,00 € el cable = 38,00 € (precio del 21/12/2026 en apple.com/es).

## Reglas

Trato de usted en todo. Nada de chips ni capas internas, ni sellos de certificación, ni presentarse como tienda de
Apple, ni otras marcas, ni afirmar que el genérico estropea seguro: solo lo que dice Apple, en condicional. El precio
de Apple siempre con su fecha, sin tachar y sin rojo. No se promete ningún plazo para el pedido. Sin rótulos de
cómo se ha hecho el vídeo. Sin logotipo de Apple dibujado (solo el que viene impreso en las cajas reales). Textos y
producto dentro de x 90-990, y 280-1240; nada en la columna de iconos (x ≥ 853 con y ≥ 1152).

## Cómo rehacerlo

```
cd pillatumovil/tools
export TRABAJO=/ruta/temporal/fuera/del/repo
python3 video_original_generico_v2.py voz       GUION.json SALIDA     # voz de los dos cortes + tiempos
python3 video_original_generico_v2.py tiempos   GUION.json SALIDA     # solo los tiempos (tras medir `inicios`)
python3 video_original_generico_v2.py video     GUION.json SALIDA     # vídeos, 4:5, portadas y hojas de contactos
python3 video_original_generico_v2.py comprobar GUION.json SALIDA     # zona segura, palabras prohibidas, voz, volumen
```

El guion (`guion.json`) tiene las frases de la voz, los subtítulos y la fecha del precio de Apple (`apple_fecha`).
Si Apple cambia su precio: actualice la fecha y el importe del guion y del código (`_linea_apple`) y vuelva a renderizar.
Si cambia una frase de la voz, sus `inicios` dejan de valer: la herramienta lo avisa y usa los tiempos de Whisper, que
pueden ir hasta 0,2 s desviados. Hay que volver a medir esa frase antes de publicar.
