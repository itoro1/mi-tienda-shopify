# Guion — «¿Su cable está así?» (vídeo VCR)

9:16 (1080x1920) y 4:5 (1080x1350, recorte y 90-1440). Generado por `tools/video_cable_roto.py` el 25/12/2026. Final «regalo» 27,7 s; final «sin regalo» 25,0 s; el cuerpo (0 a 20,9 s) es idéntico.

Voz: Kokoro ef_dora (femenina), velocidad 1,27 (gancho y problemas a 1,24), de usted. Subtítulos palabra a palabra con «pop» (en el gancho y en los tres problemas, titular grande en lugar de subtítulo).

| # | Tiempo (regalo) | Voz | Qué se ve | Afirmaciones |
|---|---|---|---|---|
| 1 | 0,1-1,4 s | ¿Su cable está así? | Desde el fotograma 0: titular enorme «¿SU CABLE ESTÁ ASÍ?» (cada palabra late al decirse) y primer plano del cable con la funda rota al salir de la bota, la malla deshilachada y los cables de colores hinchados. Empuje de cámara lento; en «así?» se cierra un anillo dorado discontinuo sobre la rotura con un golpe de zoom. | — |
| 2 | 1,4-3,9 s | Pelado. Doblado. Roto en la punta. | Tres primeros planos, uno por palabra, cada uno con su rótulo grande: «PELADO.» (el rasgón aún más cerca, en horizontal), «DOBLADO.» (codo cerrado con arrugas y una grieta por fuera) y «ROTO EN LA PUNTA.» (la bota separada de la carcasa, con los cables a la vista). Corte seco con sacudida en cada palabra. | — |
| 3 | 3,9-6,9 s | Según Apple, si está deshilachado, hay que dejar de usarlo. | Rótulo «SEGÚN APPLE» y tarjeta: «Deje de usar el cable si:» + la cita literal de Apple entre comillas «El cable de carga está deshilachado o presenta algún otro desperfecto.» y la fuente «Fuente: Apple, Manual de uso del iPhone (seguridad)». Encima, el cable roto en pequeño con el anillo dorado en «deshilachado» (la palabra se resalta en la cita); en «usarlo.» el cable se apaga y sale la ficha «Deje de usarlo». | A1_cable_deshilachado |
| 4 | 6,9-11,4 s | Cámbielo por un pack original de Apple: adaptador y cable, diecinueve noventa y nueve. | «Cámbielo»: barrido dorado sobre el cable y la rotura se cierra (el mismo encuadre, cable sano). «pack original de Apple»: entran las dos cajas reales recortadas (pack_real) y la pastilla «ORIGINALES DE APPLE». «adaptador y cable»: etiquetas bajo cada caja. Precio «19,99 €» enorme con brillo. | P1_producto, P2_precios |
| 5 | 11,4-13,4 s | A ese precio, ponga uno en cada sitio: | Casa dibujada en línea dorada con tres habitaciones (dormitorio, despacho, salón); en «uno», «cada» y «sitio:» cae un adaptador en cada una con un destello. | — |
| 6 | 13,4-16,9 s | uno para la mesilla, otro para el trabajo y otro para el salón. | Tres escenas dibujadas, una por frase, con latigazo entre ellas: mesilla de noche con lámpara, despacho con portátil (sin logotipos) y salón con sofá. En cada una el adaptador se enchufa en la pared con un clic y el móvil se enciende con el rayo de carga. | — |
| 7 | 16,9-21,0 s | Tres packs: cuarenta y cinco noventa y nueve. A quince treinta y tres cada uno. | Tres tarjetas con iconos de línea de los tres sitios (1 mesilla, 2 trabajo, 3 salón, cada uno con su adaptador), pastilla «3 PACKS» y «45,99 €» enorme; en «quince treinta y tres» cada tarjeta recibe «15,33 €» y sale «15,33 € cada pack»; debajo, «1 pack: 19,99 € · 2 packs: 33,99 €». | P2_precios |
| 8 | 21,0-23,9 s | Con dos o tres packs, cable de regalo hasta el seis de enero. | Recorte real del cable (cable_real) con lazo dorado, pastilla «CABLE DE REGALO», ficha «Hasta el 6 de enero» y letra pequeña «1 cable por pedido de 2 o 3 packs». | P3_regalo |
| 9 | 23,9-27,7 s | Con envío gratis, en pillatumovil.com. | Tarjeta final: las dos cajas reales recortadas, «19,99 €» el pack (adaptador 20 W + cable, originales de Apple), «2 packs: 33,99 € · 3 packs: 45,99 €», envío gratis, (regalo: precio de Apple con fecha y cable de regalo hasta el 6 de enero), botón «pillatumovil.com» y la línea legal; el logo entra al acabar la voz. | P2_precios, P4_envio |

Final «sin regalo»: la línea 8 no está; la 9 va de 21,0 a 25,0 s y la tarjeta final no lleva regalo, fechas ni precio de Apple («Elija cable USB-C o Lightning» en su lugar).

## Tiempos de cada palabra (subtítulos)

Cada frase se sintetiza aparte, así que su inicio en la pista es exacto. Dentro de cada frase, el inicio de cada palabra es la frontera de fonemas que decide el propio Kokoro antes de generar el audio (duración de cada fonema en tramos de 25 ms, leída del modelo), menos 20 ms; el fotograma lo retrasa luego entre 0 y 33 ms. La medida anterior (DTW de log-mel contra la misma voz diciendo cada palabra suelta) queda como comprobación: adelantaba hasta 93 ms algunas palabras átonas («para el», «si»). Whisper también se usa solo para comprobar. Las imágenes `voz/onda_L0x.png` del directorio de trabajo enseñan cada marca sobre la forma de onda (verde: subtítulo; gris: DTW).

| Línea | Palabra | Inicio (s) | DTW (s) | Whisper (s) |
|---|---|---|---|---|
| L01_gancho | ¿Su | 0,147 | 0,120 | 0,120 |
| L01_gancho | cable | 0,347 | 0,340 | 0,260 |
| L01_gancho | está | 0,647 | 0,625 | 0,520 |
| L01_gancho | así? | 0,922 | 0,880 | 0,820 |
| L02_problemas | Pelado. | 1,378 | 1,351 | 1,351 |
| L02_problemas | Doblado. | 2,088 | 2,048 | 2,048 |
| L02_problemas | Roto | 2,860 | 2,808 | 2,808 |
| L02_problemas | en | 3,135 | 3,178 | 3,081 |
| L02_problemas | la | 3,210 | 3,333 | 3,181 |
| L02_problemas | punta. | 3,360 | 3,463 | 3,281 |
| L03_apple | Según | 3,912 | 3,906 | 3,906 |
| L03_apple | Apple, | 4,262 | 4,221 | 4,196 |
| L03_apple | si | 4,612 | 4,551 | 4,576 |
| L03_apple | está | 4,712 | 4,691 | 4,676 |
| L03_apple | deshilachado, | 4,912 | 4,911 | 4,876 |
| L03_apple | hay | 5,657 | 5,651 | 5,651 |
| L03_apple | que | 5,857 | 5,841 | 5,776 |
| L03_apple | dejar | 5,982 | 5,961 | 5,916 |
| L03_apple | de | 6,282 | 6,246 | 6,196 |
| L03_apple | usarlo. | 6,357 | 6,376 | 6,316 |
| L04_cambio | Cámbielo | 6,930 | 6,924 | 6,924 |
| L04_cambio | por | 7,430 | 7,419 | 7,354 |
| L04_cambio | un | 7,580 | 7,579 | 7,534 |
| L04_cambio | pack | 7,730 | 7,739 | 7,654 |
| L04_cambio | original | 7,955 | 7,939 | 7,834 |
| L04_cambio | de | 8,405 | 8,364 | 8,234 |
| L04_cambio | Apple: | 8,480 | 8,499 | 8,454 |
| L04_cambio | adaptador | 8,836 | 8,830 | 8,830 |
| L04_cambio | y | 9,336 | 9,310 | 9,254 |
| L04_cambio | cable, | 9,436 | 9,445 | 9,374 |
| L04_cambio | 19,99 €. | 9,913 | 9,907 | 9,907 |
| L05_sitio | A | 11,456 | 11,450 | 11,450 |
| L05_sitio | ese | 11,506 | 11,600 | 11,520 |
| L05_sitio | precio, | 11,731 | 11,795 | 11,620 |
| L05_sitio | ponga | 12,156 | 12,155 | 12,100 |
| L05_sitio | uno | 12,456 | 12,430 | 12,400 |
| L05_sitio | en | 12,631 | 12,585 | 12,540 |
| L05_sitio | cada | 12,731 | 12,715 | 12,680 |
| L05_sitio | sitio: | 13,006 | 12,970 | 12,860 |
| L06_sitios | uno | 13,430 | 13,425 | 13,425 |
| L06_sitios | para | 13,680 | 13,669 | 13,554 |
| L06_sitios | la | 13,855 | 13,825 | 13,774 |
| L06_sitios | mesilla, | 13,955 | 13,944 | 13,894 |
| L06_sitios | otro | 14,572 | 14,545 | 14,545 |
| L06_sitios | para | 14,898 | 14,860 | 14,754 |
| L06_sitios | el | 15,048 | 15,000 | 14,994 |
| L06_sitios | trabajo | 15,123 | 15,145 | 15,094 |
| L06_sitios | y | 15,774 | 15,747 | 15,747 |
| L06_sitios | otro | 15,874 | 15,867 | 15,787 |
| L06_sitios | para | 16,200 | 16,137 | 16,035 |
| L06_sitios | el | 16,349 | 16,277 | 16,295 |
| L06_sitios | salón. | 16,450 | 16,422 | 16,394 |
| L07_tres | 3 | 16,917 | 16,911 | 16,911 |
| L07_tres | packs: | 17,192 | 17,196 | 17,081 |
| L07_tres | 45,99 €. | 17,517 | 17,516 | 17,501 |
| L07_tres | A | 19,132 | 19,105 | 19,105 |
| L07_tres | 15,33 € | 19,232 | 19,230 | 19,221 |
| L07_tres | cada | 20,407 | 20,395 | 20,261 |
| L07_tres | uno. | 20,632 | 20,640 | 20,501 |
| L08_regalo | Con | 20,995 | 20,989 | 20,989 |
| L08_regalo | 2 | 21,145 | 21,149 | 21,079 |
| L08_regalo | o | 21,370 | 21,314 | 21,259 |
| L08_regalo | 3 | 21,470 | 21,434 | 21,379 |
| L08_regalo | packs, | 21,745 | 21,749 | 21,599 |
| L08_regalo | cable | 22,120 | 22,094 | 22,079 |
| L08_regalo | de | 22,395 | 22,354 | 22,299 |
| L08_regalo | regalo | 22,495 | 22,484 | 22,439 |
| L08_regalo | hasta | 22,870 | 22,834 | 22,799 |
| L08_regalo | el | 23,070 | 23,069 | 22,999 |
| L08_regalo | 6 | 23,170 | 23,214 | 23,119 |
| L08_regalo | de | 23,420 | 23,409 | 23,299 |
| L08_regalo | enero. | 23,495 | 23,549 | 23,499 |
| L09_cta | Con | 23,940 | 23,934 | 23,934 |
| L09_cta | envío | 24,090 | 24,109 | 24,044 |
| L09_cta | gratis, | 24,390 | 24,379 | 24,324 |
| L09_cta | en | 24,915 | 24,874 | 24,884 |
| L09_cta | pillatumovil.com. | 25,040 | 25,054 | 25,004 |

## Afirmaciones y fuentes

- **A1_cable_deshilachado** (Apple, verificado hoy 25/12/2026 a las 20:05 UTC): «Información de seguridad importante para el iPhone», Manual de uso del iPhone, https://support.apple.com/es-es/guide/iphone/iph301fc905/ios. Texto literal: «Deja de usar el adaptador de corriente y todos los cables en cualquiera de los siguientes casos: [...] El cable de carga está deshilachado o presenta algún otro desperfecto.» En pantalla: «Deje de usar el cable si: «El cable de carga está deshilachado o presenta algún otro desperfecto.»» con la fuente «Fuente: Apple, Manual de uso del iPhone (seguridad)»; en la voz: «Según Apple, si está deshilachado, hay que dejar de usarlo.» Condicional («si...»), atribuido a Apple y sin miedo añadido: no se habla de incendios ni de daños, aunque la página los menciona en otro párrafo.
- **C21_precio_apple** (solo en el final «regalo»): apple.com/es, adaptador USB-C de 20 W (MD3J4ZM/A) 19,00 €, cable de carga USB-C de 60 W 1 m (MW493ZM/A) 19,00 €, cable de USB-C a conector Lightning 1 m (MUQ93ZM/A) 19,00 €: 38,00 € por separado. Comprobado el 25/12/2026. En pantalla con «(precio del 25/12/2026)», sin tachar y sin rojo.
- **Cable 1 m / Adaptador 20 W**: los nombres de los productos en apple.com/es («Adaptador de corriente USB-C de 20 W», «Cable de carga USB-C de 60 W (1 metro)», «Cable de USB-C a conector Lightning (1 m)»).
- **P1_producto** (datos propios): adaptador de 20 W + cable originales de Apple, nuevos y en caja sellada.
- **P2_precios** (datos propios): 1 pack 19,99 €; 2 packs 33,99 €; 3 packs 45,99 € (45,99 / 3 = 15,33 € cada uno); USB-C y Lightning se pueden combinar con la opción «1 pack».
- **P3_regalo** (datos propios, solo final «regalo»): con 2 o 3 packs, 1 cable de regalo por pedido, pedidos hasta el 06/01/2027 a las 23:59 (hora peninsular).
- **P4_envio** (datos propios): envío gratis.

## Lo que no dice (a propósito)

- Ningún plazo de entrega; la única fecha es la del regalo, y solo en el final «regalo».
- No dice que el cable roto del cliente sea falso ni de otra marca: solo que está roto y que Apple aconseja dejar de usarlo.
- Nada de chips, certificaciones, «distribuidor» ni derechos legales; ninguna otra marca.
- Sin logotipo de Apple dibujado (solo el impreso en las cajas reales) y sin rótulos sobre cómo se ha hecho el vídeo.
