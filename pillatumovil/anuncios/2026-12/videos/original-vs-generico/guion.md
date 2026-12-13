# ¿Cable genérico u original? — Reel 9:16 para pillatumovil

v1 · 13/12/2026 · Guion y guion gráfico. Nada está publicado ni subido.

## La idea en una frase

Tomamos la estructura y el estilo del reel de referencia (pregunta fuerte, conectores dibujados sobre fondo oscuro, despieces con recuadros de color, «!» rojos, subtítulo palabra a palabra arriba, un cambio visual cada 1-2 s), pero con lo que dice Apple y nada más, y lo cerramos con nuestro precio: **elija el original, pero no al precio de Apple**.

Diferencias con la referencia, a propósito:

- No recomendamos ninguna otra marca ni hablamos de «certificado» de terceros: solo original frente a falso o sin certificar.
- No hay chip, funda de acero, resina ni capas internas: Apple no lo dice. El despiece enseña lo que Apple dice que se ve por fuera (una pieza o varias, liso o áspero, contactos redondeados o cuadrados).
- Todo lo negativo va en condicional y atribuido a Apple: «se podría estropear», «podría calentarse», «puede que no cargue», «puede no funcionar».
- Los «!» rojos solo salen con Lightning (artículo 111103). En USB-C la insignia es un «?» marfil, porque Apple ahí no habla de daños.
- El acento naranja de la referencia es nuestro oro. Trato de usted.

## Ficha técnica

- Formato: 1080x1920, 30 fps, H.264 + AAC. Codificar con ffmpeg -threads 2 / taskset (máx. 2 hilos).
- Zona segura de Reels: texto y visuales clave dentro de x 90-990, y 280-1240; nada importante en x≥853 cuando y≥1152.
- Duración de la voz: unos **44,0 s** (objetivo 38-48 s). Vídeo total: unos 45,4 s.
- Voz: voz masculina tranquila, español de España, trato de usted; ritmo vivo pero claro (≈6,5 sílabas/s, p. ej. TTS a +8-10 %).
- Si la voz pasa de 48 s: subir la velocidad del TTS hasta +12 %; comprimir las pausas entre frases a 0,20-0,25 s; si aún pasa de 48 s, quitar la línea L08 (adaptador) entera y su escena; nunca quitar la fecha del precio de Apple de la pantalla ni el «podría/puede».
- Pronunciación: Pillatumóvil → pi-lla-tu-MÓ-vil (en pantalla se escribe «pillatumovil»); u ese be ce → así se escribe en la voz para que el TTS diga «USB-C»; en pantalla «USB-C»; Lightning → «láitnin», como se dice en España; iPhone → «áifon».

Texto completo de la voz (tal cual para el TTS):

> ¿Cable genérico u original? Por fuera se parecen. Pero no son iguales. Apple recomienda solo accesorios certificados por Apple. Y avisa: con un Lightning falso o sin certificar, su iPhone se podría estropear. O no cargar. Fíjese. Original: una sola pieza, liso, contactos redondeados. Falso: más de una pieza, áspero, contactos cuadrados. ¿Y en u ese be ce? Si no cumple el estándar, puede no funcionar según lo previsto. El adaptador de Apple cumple los estándares de seguridad. Por eso, elija el original. Pero no al precio de Apple. En Apple, adaptador más cable: treinta y ocho euros. En Pillatumóvil: diecinueve noventa y nueve. Originales, nuevos y en caja sellada. Con dos o tres packs, cable de regalo hasta el seis de enero. Envío gratis. Toque Comprar.

## Estilo

- Colores: noche #0B0F1A (fondo); foco #1A1F2B (centro del degradado radial); oro #C9A86A (recuadros, checks); oro_texto #D9BB7C (texto dorado sobre oscuro); oro_oscuro #7D5F28 (sombras del dorado); marfil #F4F1EA (texto principal y conector original); gris_texto #8C909A (palabras ya dichas, fuentes); gris_claro #B8BCC6; tinta #141824 (fondo de fichas); rojo_aviso #E5484D (solo para los «!» de Lightning, L04); brillo_calor #FF6A3D (solo L04).
- Letras: titulares en pillatumovil/tools/fuentes/Unbounded.ttf (Bold/ExtraBold, mayúsculas); texto en pillatumovil/tools/fuentes/Archivo.ttf (Regular/SemiBold/Bold).
- Subtítulos: Subtítulo palabra a palabra arriba, en y 300-430 (máx. 2 líneas, 6-7 palabras por página, página nueva en cada frase). Archivo 52 px. Palabra actual en marfil Bold; palabras ya dichas en gris #8C909A Medium. Las palabras de caption_highlight llevan un recuadro dorado redondeado (trazo 2 px #C9A86A, radio 10) como el recuadro azul de la referencia. Los números se muestran en cifras (caption_map enlaza cada cifra con sus palabras de la voz).
- Zonas de pantalla: subtitulos y 300-430; rotulo de seccion y 455-600 (Unbounded, mayúsculas); escena y 600-1180, x 90-990; fuente y 1190-1235, x 90-840 (Archivo 24 px gris; máx. ≈740 px de ancho, una línea); debajo de 1240 solo fondo y la cola decorativa de los cables.
- Dibujo: Estilo de la referencia, no sus dibujos: conectores semi-3D limpios, de pie, degradados suaves, sombras suaves, foco radial. Todo dibujado por nosotros, sin logotipos. El acento naranja de la referencia aquí es el oro. Un cambio visual cada 1-2 s (ver beats).
- Transiciones: empujes de cámara, barridos con desenfoque de 6 fotogramas, muelles cortos (rebote ≤ 5 %); nada de transiciones de plantilla.
- Música: opcional: colchón suave generado en local a -28 dB bajo la voz; si no, solo efectos. Nada con derechos de terceros.
- Efectos: efectos cortos generados en local (clics, soplidos, golpe grave, campanita), a -18/-22 dB.

## Guion escena a escena

Los tiempos son aproximados (≈6,5 sílabas/s). Al montar, cada golpe se ajusta a las marcas de tiempo reales de las palabras.

### L01_gancho · 0,0-1,7 s (1,7 s)

**Voz:** «¿Cable genérico u original?»

**Subtítulo en pantalla:** ¿Cable genérico u original?  
Palabras con recuadro dorado: genérico, original?

**Rótulo:** ¿GENÉRICO U ORIGINAL?

**Escena:** FOTOGRAMA 1 YA LEGIBLE (sirve de miniatura). Fondo noche #0B0F1A con foco radial #1A1F2B centrado en (540, 820). Dos cables Lightning dibujados, de pie, con la punta hacia arriba, sin ningún logotipo: el de la izquierda en x≈350 («GENÉRICO», blanco frío #DCDDE0, mate) y el de la derecha en x≈730 («ORIGINAL», marfil #F4F1EA, brillo suave). Puntas metálicas arriba (y≈640-760), carcasa del conector y≈760-960, el cable baja hasta salir por abajo (lo que pase de y=1240 es solo decorado). Sombras suaves debajo de cada carcasa. Rótulo grande en y 460-540: «¿GENÉRICO U ORIGINAL?» (Unbounded ExtraBold 52 px, una línea de ≈813 px, marfil; «ORIGINAL» en oro #D9BB7C). Rótulos pequeños encima de cada punta (y≈595): «GENÉRICO» (Archivo Bold 30 px, gris #8C909A) y «ORIGINAL» (Archivo Bold 30 px, oro). Animación: 0,0-0,35 s los dos conectores suben 60 px con muelle (rebote 4 %). Al decir «genérico» el de la izquierda se eleva 10 px y su rótulo pasa a marfil; al decir «original» el de la derecha se eleva 10 px y recibe un filo de luz dorado.

**Golpes visuales:** +0,0 s conectores suben, rótulo ya visible · +0,5 s «genérico»: se eleva el izquierdo · +1,1 s «original»: se eleva el derecho con filo dorado

**Efectos:** clic suave al aparecer cada conector

**Afirmaciones usadas:** ninguna (pregunta o transición)

### L02_se_parecen · 1,9-4,2 s (2,3 s)

**Voz:** «Por fuera se parecen. Pero no son iguales.»

**Subtítulo en pantalla:** Por fuera se parecen. Pero no son iguales.  
Palabras con recuadro dorado: iguales.

**Rótulo:** POR FUERA SE PARECEN → PERO NO SON IGUALES

**Escena:** Empuje de cámara (escala 1,00→1,12). Los dos conectores se deslizan al centro y se superponen como siluetas semitransparentes (contorno marfil al 60 %): por fuera casi coinciden. Rótulo «POR FUERA SE PARECEN». En «Pero no son iguales» se separan de golpe (muelle) a x≈330 y x≈750; una línea vertical dorada de 2 px se dibuja de arriba abajo entre ellos (y 600-1180) y aparece un «≠» dorado (Unbounded 90 px) en el centro. El rótulo cambia a «PERO NO SON IGUALES» («IGUALES» en oro).

**Golpes visuales:** +0,0 s siluetas superpuestas · +1,3 s se separan, línea dorada y ≠

**Efectos:** soplido corto al separarse

**Afirmaciones usadas:** ninguna (pregunta o transición)

### L03_apple_recomienda · 4,5-7,5 s (3,1 s)

**Voz:** «Apple recomienda solo accesorios certificados por Apple.»

**Subtítulo en pantalla:** Apple recomienda solo accesorios certificados por Apple.  
Palabras con recuadro dorado: certificados

**Rótulo:** LO QUE DICE APPLE

**Escena:** Corte a una tarjeta marfil #F4F1EA (x 110-970, y 600-980, radio 28, sombra suave) que sube 40 px con fundido. Encima, rótulo «LO QUE DICE APPLE» (Unbounded 34 px, oro). Dentro, cita textual en tinta #141824 (Archivo 40 px, interlineado 1,3): «Apple recomienda el uso exclusivo de accesorios certificados por Apple…» (los puntos suspensivos sustituyen al final de la frase; NO escribir «MFi»). Al decir «certificados» un subrayado dorado #C9A86A de 6 px se dibuja de izquierda a derecha bajo «accesorios certificados por Apple». En el último tercio la tarjeta se encoge (0,85) y sube un poco para dejar paso a la escena siguiente. Línea de fuente en y 1195-1230, x 90-840: «Fuente: soporte de Apple, artículo 111103 (consultado el 13/12/2026)» (Archivo 24 px, gris #8C909A). Sin sello ni check: no dar a entender que Apple nos certifica.

**Golpes visuales:** +0,0 s tarjeta con la cita · +1,6 s subrayado dorado en «certificados» · +2,6 s tarjeta se encoge

**Efectos:** tic de papel al entrar la tarjeta

**Afirmaciones usadas:** C04_apple_recomienda_certificados

### L04_lightning_podria_estropear · 7,8-13,0 s (5,3 s)

**Voz:** «Y avisa: con un Lightning falso o sin certificar, su iPhone se podría estropear. O no cargar.»

**Subtítulo en pantalla:** Y avisa: con un Lightning falso o sin certificar, su iPhone se podría estropear. O no cargar.  
Palabras con recuadro dorado: falso, podría

**Rótulo:** SEGÚN APPLE · LIGHTNING FALSO O SIN CERTIFICAR

**Escena:** Rótulo pequeño «SEGÚN APPLE» (Archivo Bold 28 px, oro, y≈455) y debajo «LIGHTNING FALSO / O SIN CERTIFICAR» (Unbounded Bold 44 px, marfil, 2 líneas cortadas en «/», y 480-590). El conector blanco frío (el antiguo «GENÉRICO») en el centro; pastilla gris «Lightning · iPhone 14 y anteriores» (Archivo 28 px, borde gris) bajo el rótulo. (b) Al decir «su iPhone»: baja desde arriba un contorno de iPhone genérico dibujado (rectángulo redondeado oscuro #121722, borde marfil al 25 %, SIN logotipo ni botones reconocibles), visto de frente, en x 330-750, y 610-930 (solo la mitad inferior del teléfono); en su pantalla, icono de batería con rayo dorado. El conector sube y se enchufa por abajo (como en la referencia: teléfono arriba, cable abajo). (c) «se podría estropear»: círculo rojo #E5484D de 64 px con «!» blanco a la derecha del conector (x≈720, y≈990) con sacudida de 2 fotogramas, y pastilla «Su iPhone se podría estropear» (Archivo SemiBold 34 px, marfil sobre #2A1416, borde rojo 2 px) en y 1050-1110, x 180-900. (d) Justo después, sin voz (0,8 s): zoom ×1,5 a la carcasa del conector, brillo cálido radial (#FF6A3D→transparente) que late de 0,2 a 0,6 de opacidad (equivale al brillo rojo de la referencia) y la pastilla cambia a «El conector podría calentarse más de la cuenta». (e) «O no cargar»: alejamiento al teléfono; el rayo dorado parpadea dos veces y se apaga, la batería pasa a gris #5A5F6A, nuevo «!» rojo y pastilla «Puede que no cargue». Nada de humo, chispas ni roturas: solo lo que dice Apple, siempre en condicional. Línea de fuente en y 1195-1230: «Fuente: soporte de Apple, artículo 111103 (consultado el 13/12/2026)».

**Golpes visuales:** +0,0 s rótulo SEGÚN APPLE + conector · +1,7 s baja el teléfono y se enchufa · +3,1 s «!» rojo + «Su iPhone se podría estropear» · +3,9 s zoom + brillo cálido + «El conector podría calentarse más de la cuenta» · +4,7 s batería se apaga + «Puede que no cargue»

**Efectos:** golpe grave suave con el «!»; zumbido muy leve durante el brillo; clic seco cuando se apaga la batería

**Afirmaciones usadas:** C01_lightning_puede_estropear, C02_lightning_calienta_desprende, C03_lightning_no_carga

### L05_como_reconocer_original · 13,3-17,2 s (3,9 s)

**Voz:** «Fíjese. Original: una sola pieza, liso, contactos redondeados.»

**Subtítulo en pantalla:** Fíjese. Original: una sola pieza, liso, contactos redondeados.  
Palabras con recuadro dorado: Original:

**Rótulo:** CÓMO RECONOCERLO → ORIGINAL

**Escena:** Barrido horizontal (desenfoque de movimiento 6 fotogramas) a un primer plano grande de la punta Lightning ORIGINAL dibujada: lámina metálica plateada (x 400-680, y 620-900) con 8 contactos dorados en forma de píldora de extremos redondeados e inserto gris metálico; carcasa marfil debajo (y 900-1150). Sin logotipo. Rótulo «CÓMO RECONOCERLO» (Unbounded 52 px, marfil) + «Según Apple» (Archivo 28 px, oro). Al decir «Original» el rótulo pasa a «ORIGINAL» en oro y el conector recibe filo de luz dorado. Recuadro dorado (trazo 2,5 px #C9A86A, radio 14, resplandor exterior 12 px al 35 %) que salta de una zona a otra, como los recuadros naranjas de la referencia: «una sola pieza» → recuadro alrededor de toda la lámina + ficha a la derecha «Una sola pieza» (Archivo SemiBold 32 px, marfil sobre #141824 con borde dorado, unida por línea guía dorada de 2 px); «liso» → el recuadro se encoge a la superficie y un reflejo recorre la lámina + ficha «Liso»; «contactos redondeados» → zoom ×1,4 a los contactos, recuadro sobre ellos + ficha «Contactos redondeados». Etiqueta fija pequeña junto al inserto: «Inserto gris/metálico» (Archivo 26 px, gris). Las fichas quedan dentro de x 110-970. Línea de fuente: «Fuente: soporte de Apple, artículo 111103 (consultado el 13/12/2026)» (es la descripción de Apple del extremo Lightning de su cable).

**Golpes visuales:** +0,0 s barrido al primer plano + «CÓMO RECONOCERLO» · +0,6 s rótulo ORIGINAL · +1,3 s recuadro «Una sola pieza» · +2,2 s recuadro «Liso» · +2,7 s recuadro «Contactos redondeados»

**Efectos:** tic suave en cada salto del recuadro

**Afirmaciones usadas:** C05_como_reconocer_conector

### L06_como_reconocer_falso · 17,4-20,2 s (2,8 s)

**Voz:** «Falso: más de una pieza, áspero, contactos cuadrados.»

**Subtítulo en pantalla:** Falso: más de una pieza, áspero, contactos cuadrados.  
Palabras con recuadro dorado: Falso:

**Rótulo:** FALSO O SIN CERTIFICAR

**Escena:** Deslizamiento a la izquierda: mismo encuadre con la punta FALSA (blanca fría). Rótulo «FALSO O SIN CERTIFICAR» (Unbounded 46 px, marfil) con una pequeña ✕ roja al lado. «más de una pieza» → VISTA DESPIEZADA: la lámina y el collar se separan 18 px (como el despiece de la referencia, pero solo con lo que Apple dice que se ve por fuera); recuadro dorado en la junta + ficha «Más de una pieza». «áspero» → la superficie gana textura granulada irregular; recuadro + ficha «Acabado áspero o irregular». «contactos cuadrados» → contactos dibujados como bloques cuadrados de borde irregular; recuadro + ficha «Contactos cuadrados». Etiqueta pequeña: «Inserto blanco o negro». Último 0,3 s: las dos puntas pequeñas lado a lado, check dorado sobre la original y ✕ roja sobre la falsa.

**Golpes visuales:** +0,0 s punta falsa · +0,4 s despiece: «Más de una pieza» · +1,4 s textura: «Acabado áspero o irregular» · +2,0 s «Contactos cuadrados» · +2,6 s comparación ✓ / ✕

**Efectos:** tic en cada recuadro; separación con un «clac» metálico suave

**Afirmaciones usadas:** C05_como_reconocer_conector

### L07_usb_c · 20,4-24,7 s (4,3 s)

**Voz:** «¿Y en u ese be ce? Si no cumple el estándar, puede no funcionar según lo previsto.»

**Subtítulo en pantalla:** ¿Y en USB-C? Si no cumple el estándar, puede no funcionar según lo previsto.  
Cifras: «USB-C?» = «u ese be ce?»  
Palabras con recuadro dorado: USB-C?, estándar,

**Rótulo:** ¿Y EN USB-C?

**Escena:** Las dos puntas giran 90° sobre su eje vertical y se transforman en conectores USB-C (punta ovalada). Rótulo «¿Y EN USB-C?» (Unbounded 54 px) + pastilla «iPhone 15 y posteriores». Izquierda: USB-C blanco frío con contorno discontinuo gris #8C909A y etiqueta «Fuera del estándar USB-C»; derecha: USB-C marfil con etiqueta «ORIGINAL» en oro. Al decir «puede no funcionar»: junto al izquierdo, insignia «?» con borde marfil (NO roja: Apple aquí no habla de daños) y un mini icono de teléfono cuya batería titubea (rayo intermitente). Pastilla «Puede no funcionar según lo previsto» (borde marfil, no rojo) + «Según Apple». Línea de fuente: «Fuente: soporte de Apple, artículo 105099 (consultado el 13/12/2026)». No decir ni dar a entender que solo funcionan los de Apple.

**Golpes visuales:** +0,0 s giro Lightning→USB-C · +1,3 s contorno discontinuo «Fuera del estándar USB-C» · +2,4 s «?» + batería titubea + pastilla

**Efectos:** giro: soplido corto

**Afirmaciones usadas:** C07_usbc_estandar

### L08_adaptador_seguridad · 24,9-28,0 s (3,1 s)

**Voz:** «El adaptador de Apple cumple los estándares de seguridad.»

**Subtítulo en pantalla:** El adaptador de Apple cumple los estándares de seguridad.  
Palabras con recuadro dorado: seguridad.

**Rótulo:** EL ADAPTADOR ORIGINAL

**Escena:** Corte: adaptador de 20 W dibujado en vista 3/4 (cubo blanco marfil de esquinas redondeadas, clavijas europeas redondas arriba, puerto USB-C de frente; SIN logotipo; se admite «20 W» grabado en gris claro), centrado en x 540, y 650-1040, sombra suave. Rótulo «EL ADAPTADOR ORIGINAL» (Unbounded 46 px). Al decir «cumple»: insignia circular dorada de 72 px con check color noche en la esquina superior derecha del adaptador. Al decir «estándares de seguridad»: recuadro dorado alrededor del adaptador + ficha «Cumple los estándares de seguridad»; 0,5 s después, segunda ficha debajo: «y los límites de temperatura de superficie» (sin voz). Encima de las fichas, «Según Apple». Línea de fuente: «Fuente: Apple, Guía de uso del iPhone, información de seguridad». No ponerlo al lado del «!» del conector: no comparar calor de cable con adaptador.

**Golpes visuales:** +0,0 s adaptador · +1,1 s check dorado · +1,8 s recuadro + «Cumple los estándares de seguridad» · +2,4 s «y los límites de temperatura de superficie»

**Efectos:** «ding» suave con el check

**Afirmaciones usadas:** C13_adaptadores_apple_cumplen

### L09_elija_original · 28,2-31,5 s (3,3 s)

**Voz:** «Por eso, elija el original. Pero no al precio de Apple.»

**Subtítulo en pantalla:** Por eso, elija el original. Pero no al precio de Apple.  
Palabras con recuadro dorado: original., precio

**Rótulo:** ELIJA EL ORIGINAL → …PERO NO AL PRECIO DE APPLE

**Escena:** Conector USB-C ORIGINAL marfil y adaptador dibujado juntos en el centro (y 700-1050). Rótulo «POR ESO…». Al decir «elija el original»: «ELIJA EL ORIGINAL» (Unbounded ExtraBold 68 px, oro #D9BB7C) entra con golpe (escala 1,2→1,0 en 0,18 s) y un check dorado grande (140 px) se estampa encima de los productos; 8-10 puntitos dorados salen y se desvanecen. Al decir «Pero no al precio de Apple»: el check sale, el rótulo cambia a «…PERO NO AL / PRECIO DE APPLE» (Unbounded Bold 54 px, 2 líneas cortadas en «/», marfil; «PRECIO DE APPLE» en oro) y una etiqueta de precio vacía, solo contorno dorado, entra desde arriba balanceándose (dos vaivenes): tensión antes de enseñar precios.

**Golpes visuales:** +0,0 s productos + «POR ESO…» · +0,7 s «ELIJA EL ORIGINAL» + check grande · +2,1 s «…PERO NO AL PRECIO DE APPLE» + etiqueta vacía

**Efectos:** golpe con brillo en «elija el original»; tintineo leve de la etiqueta

**Afirmaciones usadas:** C04_apple_recomienda_certificados, C13_adaptadores_apple_cumplen

### L10_precio_apple · 31,7-34,5 s (2,8 s)

**Voz:** «En Apple, adaptador más cable: treinta y ocho euros.»

**Subtítulo en pantalla:** En Apple, adaptador + cable: 38,00 €  
Cifras: «+» = «más»; «38,00 €» = «treinta y ocho euros»  
Palabras con recuadro dorado: 38,00 €

**Rótulo:** EN LA WEB DE APPLE

**Escena:** Rótulo «EN LA WEB DE APPLE» (Unbounded 40 px, marfil, y 470). Adaptador dibujado a la izquierda (x 200-420) y rollo de cable dibujado a la derecha (x 660-880), y 640-860. «adaptador» → ficha «19,00 €» bajo el adaptador (Archivo Bold 44 px, marfil sobre #1E2330, radio 14). «cable» → ficha «19,00 €» bajo el cable y un «+» dorado entre los dos. «treinta y ocho euros» → los dos objetos suben un poco y aparece el total «38,00 €» (Unbounded Bold 120 px, marfil) contando de 0,00 a 38,00 en 0,5 s, en y 930-1060. Debajo, fija: «Precio del 12/12/2026 en la web de Apple · se venden por separado» (Archivo 28 px, #B8BCC6, y 1090-1130). Nunca tachado, nunca en rojo, sin palabra «antes».

**Golpes visuales:** +0,0 s rótulo y objetos · +0,6 s 19,00 € adaptador · +1,2 s 19,00 € cable y + · +1,8 s total 38,00 € con contador + fecha

**Efectos:** tic por cada ficha; contador con tictac rápido

**Afirmaciones usadas:** C21_precio_apple

### L11_precio_pillatumovil · 34,8-39,1 s (4,4 s)

**Voz:** «En Pillatumóvil: diecinueve noventa y nueve. Originales, nuevos y en caja sellada.»

**Subtítulo en pantalla:** En pillatumovil: 19,99 €. Originales, nuevos y en caja sellada.  
Cifras: «pillatumovil:» = «Pillatumóvil:»; «19,99 €.» = «diecinueve noventa y nueve.»  
Palabras con recuadro dorado: 19,99 €.

**Rótulo:** EN PILLATUMOVIL · MÁS BARATO QUE EN APPLE

**Escena:** EL PAGO DEL VÍDEO. (a) «En Pillatumóvil» (~0,7 s): rótulo «EN PILLATUMOVIL» (Unbounded 40 px, marfil, y 470); el bloque 38,00 € se convierte en una barra horizontal gris #3A4050 de 700 px (x 190-890, y 660-720) con texto «En Apple · 38,00 €»; debajo crece una barra dorada #C9A86A hasta 368 px (= 700 × 19,99/38,00, proporción real) con «pillatumovil · 19,99 €». (b) «diecinueve noventa y nueve»: destello dorado y entra la FOTO REAL: las dos cajas recortadas de fotos reales del dueño (fotos/recortes/caja_adaptador.png y caja_cable.png, proporciones reales) centrada en x 190-890, y 660-985, sobre un foco dorado suave y sombra. Encima, «19,99 €» enorme (Unbounded ExtraBold 150 px, oro #D9BB7C) entra con golpe (escala 1,25→1,0) y un brillo lo recorre, en y 455-610; justo debajo, en y 615-650, «MÁS BARATO QUE EN APPLE» (Archivo Bold 30 px, oro). (c) «Originales, nuevos y en caja sellada»: tres fichas aparecen una a una, cada una con su palabra en y 995-1045: «Originales de Apple» · «Nuevos» · «En caja sellada» (Archivo SemiBold 28 px, marfil sobre #141824, borde dorado, check dorado). Fija en y 1065-1105 durante toda la escena: «En la web de Apple: 38,00 € · precio del 12/12/2026» (Archivo 28 px, #B8BCC6). Ni tachado ni rojo.

**Golpes visuales:** +0,0 s barras proporcionales · +0,7 s FOTO REAL + 19,99 € con golpe · +1,4 s brillo + «MÁS BARATO QUE EN APPLE» · +2,8 s fichas Originales / Nuevos / Caja sellada

**Fotos reales:** fotos/recortes/caja_adaptador.png y caja_cable.png (recortes de fotos reales)

**Efectos:** subida tonal corta antes del precio; golpe grave + brillo en «19,99 €»

**Afirmaciones usadas:** C21_precio_apple, C22_precio_pillatumovil

### L12_regalo · 39,3-42,2 s (2,9 s)

**Voz:** «Con dos o tres packs, cable de regalo hasta el seis de enero.»

**Subtítulo en pantalla:** Con 2 o 3 packs, cable de regalo hasta el 6 de enero.  
Cifras: «2» = «dos»; «3» = «tres»; «6» = «seis»  
Palabras con recuadro dorado: regalo

**Rótulo:** CON 2 O 3 PACKS

**Escena:** FOTO REAL fotos/recortes/cable.png (el cable trenzado real enrollado) entra deslizando al centro (x 240-840, y 640-990) con sombra suave; un lazo dorado dibujado (vectorial, sencillo) en la esquina superior izquierda del rollo. Rótulo «CON 2 O 3 PACKS» (Unbounded 46 px, marfil, y 470). «cable de regalo» → etiqueta «CABLE DE REGALO» (Unbounded 44 px, texto noche sobre pastilla oro) cae balanceándose en y 560-620. «hasta el seis de enero» → ficha «Hasta el 6 de enero» (Archivo Bold 34 px, marfil sobre #141824, borde dorado) en y 1010-1060; debajo, línea pequeña «1 cable por pedido de 2 o 3 packs · 2 packs 33,99 € · 3 packs 45,99 €» (Archivo 26 px, gris, y 1080-1115). Sin cuenta atrás ni «últimas unidades».

**Golpes visuales:** +0,0 s FOTO REAL del cable + lazo · +1,0 s etiqueta «CABLE DE REGALO» · +2,0 s «Hasta el 6 de enero» + precios 2 y 3 packs

**Fotos reales:** fotos/recortes/cable.png

**Efectos:** campanita suave

**Afirmaciones usadas:** C23_regalo_envio, C22_precio_pillatumovil

### L13_cta · 42,5-44,0 s (1,6 s)

**Voz:** «Envío gratis. Toque Comprar.»

**Subtítulo en pantalla:** Envío gratis. Toque Comprar.  
Palabras con recuadro dorado: Comprar.

**Rótulo:** (tarjeta final)

**Escena:** Tarjeta final con FOTO REAL (ver end_card). En «Toque Comprar» el botón «Comprar» late dos veces (1,00→1,06→1,00) y la flecha bota hacia abajo, hacia el botón de Meta.

**Golpes visuales:** +0,0 s tarjeta final · +0,7 s botón late + flecha

**Fotos reales:** fotos/reales/cajas-frente-usb-c.jpg (recorte)

**Efectos:** clic de botón

**Afirmaciones usadas:** C23_regalo_envio

## Tarjeta final

Empieza hacia 42,5 s y se mantiene 1,4 s después de la voz.

- **logo** — asset: pillatumovil/marca/v3/movil-p_logo-horizontal-oscuro-transparente.png (versión de texto claro para fondo oscuro) — box: ancho 360 px, centrado, y 450-530
- **foto real** — asset: pillatumovil/fotos/reales/cajas-frente-usb-c.jpg — crop px original: x 440-1790, y 560-2220 (deja fuera la bolsa con el logotipo grande de arriba y la caja del iPhone de la izquierda) — box: tarjeta x 190-890, y 545-965, radio 24, recorte tipo cover centrado en adaptador y cable trenzado, sombra suave
- **precio** — text: 19,99 € — style: Unbounded ExtraBold 96 px, oro #D9BB7C — box: y 975-1070, centrado; «el pack» en Archivo 28 px marfil a la derecha
- **fichas** — text: Envío gratis · USB-C o Lightning — style: Archivo SemiBold 28 px, marfil sobre #141824, borde dorado — box: y 1080-1125, centradas
- **botón** — text: Comprar — style: pastilla oro #C9A86A, texto noche Unbounded Bold 40 px, flecha ↓ debajo — box: x 340-740, y 1135-1205 (fuera de la columna de iconos x≥853)
- **legal** — text: Tienda online independiente, no afiliada a Apple Inc. — style: Archivo 22 px, gris #8C909A — box: x 90-840, y 1212-1238
- **Foto Lightning (alternativa)** — pillatumovil/fotos/reales/cajas-frente-lightning.jpg, recorte x 205-940, y 715-1200 (solo las dos cajas; deja fuera el logotipo de la bolsa, que está en y≈320-440); para una versión Lightning del final o como segunda tarjeta.
- Nunca: fotos/estudio, fotos/estudio-ia, fotos/estudio-pro, fotos/cine (hechas con IA), plazos de entrega, etiqueta de IA, logotipo de Apple dibujado por nosotros.

## Textos para Meta

Botón: **Comprar**. Enlace (solo en el campo de URL, nunca en el texto): `https://pillatumovil.com/collections/packs`

**Texto principal 1**

```
¿Cable genérico u original? Apple recomienda usar solo accesorios certificados por Apple. Y avisa: con un accesorio Lightning falso o sin certificar, su iPhone se podría estropear.
Elija el original, pero no al precio de Apple: adaptador de 20 W + cable de 1 m, originales de Apple, nuevos y en su caja precintada, por 19,99 €.
En Apple, adaptador + cable: 38,00 € (precio del 12/12/2026 en la web de Apple; se venden por separado).
2 packs: 33,99 € · 3 packs: 45,99 €. Puede combinar USB-C y Lightning.
Con 2 o 3 packs, 1 cable de regalo por pedido hasta el 06/01/2027 a las 23:59 (hora peninsular).
Envío gratis. Tienda online independiente, no afiliada a Apple Inc.
```

**Texto principal 2 (corto)**

```
Por fuera se parecen. Pero no son iguales. Elija el original: adaptador de 20 W + cable, originales de Apple, nuevos y en su caja precintada, por 19,99 €.
En Apple, 38,00 € (precio del 12/12/2026 en la web de Apple). Con 2 o 3 packs, cable de regalo hasta el 6 de enero.
Envío gratis. Tienda online independiente, no afiliada a Apple Inc.
```

**Titulares**

1. `¿Cable genérico u original?`
2. `Adaptador + cable originales · 19,99 €`

**Descripción:** `Envío gratis · Cable de regalo con 2 o 3 packs hasta el 6 de enero`

- Sin enlaces en el texto: el enlace va solo en el campo de URL.
- El precio de Apple va siempre con su fecha; revisarlo antes de publicar y en cada revisión semanal. Si cambia, pausar y rehacer.
- La casilla de contenido hecho con IA de Meta (la voz es sintética) la decide el dueño; el vídeo no lleva etiqueta de IA encima.
- Pendiente del dueño: qué cable se regala en un pedido que mezcla USB-C y Lightning; el vídeo dice solo «cable de regalo» y la foto es la del cable USB-C trenzado.

## Todos los rótulos que salen en pantalla

- ¿GENÉRICO U ORIGINAL?
- GENÉRICO
- ORIGINAL
- POR FUERA SE PARECEN
- PERO NO SON IGUALES
- ≠
- LO QUE DICE APPLE
- «Apple recomienda el uso exclusivo de accesorios certificados por Apple…»
- Fuente: soporte de Apple, artículo 111103 (consultado el 13/12/2026)
- SEGÚN APPLE
- LIGHTNING FALSO O SIN CERTIFICAR
- Lightning · iPhone 14 y anteriores
- Su iPhone se podría estropear
- El conector podría calentarse más de la cuenta
- Puede que no cargue
- !
- CÓMO RECONOCERLO
- Según Apple
- Una sola pieza
- Liso
- Contactos redondeados
- Inserto gris/metálico
- FALSO O SIN CERTIFICAR
- Más de una pieza
- Acabado áspero o irregular
- Contactos cuadrados
- Inserto blanco o negro
- ✓
- ✕
- ¿Y EN USB-C?
- iPhone 15 y posteriores
- Fuera del estándar USB-C
- ?
- Puede no funcionar según lo previsto
- Fuente: soporte de Apple, artículo 105099 (consultado el 13/12/2026)
- EL ADAPTADOR ORIGINAL
- 20 W
- Cumple los estándares de seguridad
- y los límites de temperatura de superficie
- Fuente: Apple, Guía de uso del iPhone, información de seguridad
- POR ESO…
- ELIJA EL ORIGINAL
- …PERO NO AL PRECIO DE APPLE
- EN LA WEB DE APPLE
- 19,00 €
- +
- 38,00 €
- Precio del 12/12/2026 en la web de Apple · se venden por separado
- EN PILLATUMOVIL
- En Apple · 38,00 €
- pillatumovil · 19,99 €
- 19,99 €
- MÁS BARATO QUE EN APPLE
- Originales de Apple
- Nuevos
- En su caja precintada
- En la web de Apple: 38,00 € · precio del 12/12/2026
- CON 2 O 3 PACKS
- CABLE DE REGALO
- Hasta el 6 de enero
- 1 cable por pedido de 2 o 3 packs · 2 packs 33,99 € · 3 packs 45,99 €
- pillatumovil (logo)
- el pack
- Envío gratis
- USB-C o Lightning
- Comprar
- Tienda online independiente, no afiliada a Apple Inc.

Además, los subtítulos de la voz (columna «Subtítulo en pantalla» de cada escena).

## Comprobación de reglas

- usted: sí (elija, toque, su iPhone)
- precio apple con fecha: sí, en L10, L11 y textos de Meta; nunca tachado ni en rojo
- unica fecha fin: «hasta el 6 de enero» (regalo)
- plazo de entrega: ninguno
- etiqueta IA en video: ninguna
- MFi distribuidor garantia: no aparecen
- otras marcas: ninguna
- dano seguro: no: solo «se podría estropear», «podría calentarse» (rótulo), «puede que no cargue», «puede no funcionar»
- chip o capas internas: no: el despiece muestra solo lo que Apple dice que se ve por fuera (C05)
- solo apple funciona: no se dice ni se insinúa
- logotipo apple dibujado: no; solo el impreso en las cajas de las fotos reales
- fotos: solo reales (fotos/reales y fotos/recortes), desde ~35,5 s («diecinueve noventa y nueve») hasta el final (~10 s)

Afirmaciones de claims.json usadas: C01_lightning_puede_estropear, C02_lightning_calienta_desprende, C03_lightning_no_carga, C04_apple_recomienda_certificados, C05_como_reconocer_conector, C07_usbc_estandar, C13_adaptadores_apple_cumplen, C21_precio_apple, C22_precio_pillatumovil, C23_regalo_envio. Precios propios (19,99 / 33,99 / 45,99 €, envío gratis, regalo) tomados del encargo; la web de pillatumovil respondió 429 y no se pudieron volver a comprobar.

## Variantes de gancho para una prueba A/B (opcionales)

- «Su iPhone nuevo trae el cable… pero no trae cargador.» (C15_caja_sin_cargador): gancho alternativo; seguir con «¿Genérico u original?».
- «¿Su cable está deshilachado? Apple dice que deje de usarlo.» (C11_cable_deshilachado): gancho alternativo; no mezclarlo con «genérico»: habla de cables dañados.

## Pendiente del dueño

- Qué cable se regala en un pedido que mezcla USB-C y Lightning. El vídeo dice solo «cable de regalo» y enseña la foto real del cable USB-C trenzado.
- Revisar el precio de Apple justo antes de publicar; si ya no es 19,00 € + 19,00 €, se cambia el rótulo y la fecha.
