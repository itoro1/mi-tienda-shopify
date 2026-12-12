# Web de diciembre: regalo con packs mezclados, «2.º pack» en el carrito y envío sin plazos

Preparado el 12/12/2026. **No está subido a Shopify.** Es un parche para el tema
`pillatumovil/theme` que usted aprueba y publica de una vez.

En resumen:

- (a) **Cable de regalo con packs mezclados.** El carrito pone «+ 1 cable de regalo» una sola vez cuando el
  pedido lleva 2 o más packs, sumando «1 pack» (USB-C o Lightning), «2 packs» y «3 packs». Regla nueva por
  defecto: **1 cable por pedido con 2 o más packs**. La regla antigua (por unidad) sigue disponible en un ajuste.
- (b) En las dos fichas de pack y en la colección: «Puede combinar USB-C y Lightning con la opción «1 pack»: 2 packs,
  33,99 €; 3 packs, 45,99 €.»
- (c) En el carrito, con 1 solo pack: «Añada un 2.º pack por 14,00 € más y llévese un cable de regalo (hasta el 6 de enero)»
  y un botón que añade ese mismo pack sin salir del carrito.
- (d) **Ningún «24-48 h» en la web.** El texto del envío está en un solo ajuste (`ps_texto_envio`, por defecto
  «Envío gratis»). Se cambiaron 18 apariciones.
- (e) Fecha del precio de Apple: **12/12/2026**.
- (f) **Carga rápida**: se quita «hasta el 50 % en unos 30 minutos» de las preguntas frecuentes (portada, ficha y guía)
  y del bloque del adaptador de la portada, porque Apple ya no lo dice así para todos los iPhone.

## 1. Comparación con el tema publicado (12/12/2026)

Tema publicado: **207877767516** («Pruebas — mejoras nov 2026», MAIN). Se bajó entero (411 archivos, solo lectura
con `tools/shopify/bajar_todo.py`) y se comparó con `theme/` (88 archivos):

- **No hay diferencias.** Los 14 `.json` (plantillas, grupos de cabecera y pie) solo cambian en el comentario que
  Shopify pone arriba («IMPORTANT: The contents of this file are auto-generated»). Como datos, son iguales.
- Los `.liquid`, `.css`, `.js` y `config/` (incluido `settings_data.json`) son idénticos byte a byte.
- El cable de regalo (`anuncios/2026-11/regalo-cable/regalo-cable.patch`) **no está publicado**:
  no existe `snippets/ps-regalo.liquid` en el tema.
- Solo están en el tema publicado los archivos de Dawn que no se han tocado, como los idiomas pt-BR y pt-PT.

Antes de aplicar, vuelva a comprobarlo, porque el editor de temas cambia los `.json`:

```
python3 pillatumovil/anuncios/2026-12/web/comprobar-tema.py          # debe decir «Sin diferencias»
```

## 2. Qué hay en esta carpeta

| Archivo | Qué es |
|---|---|
| `web-diciembre.patch` | El parche. **Se aplica después de** `anuncios/2026-11/regalo-cable/regalo-cable.patch` (no lo sustituye). |
| `comprobar-tema.py` | Compara el tema publicado con `theme/` sin cambiar nada. |
| `capturas/` | El carrito, la ficha y la colección a 390 px (móvil), pintados con los archivos reales del tema parcheado. |
| `pruebas/` | Las pruebas que se hicieron (ver el apartado 10). |

Los dos parches se aplican con **un solo comando**, en este orden: primero el regalo y después este.
Probado sobre una copia del tema publicado y sobre un clon limpio del repositorio. En los dos casos se aplica limpio.

## 3. Qué cambia

### (a) Cable de regalo con packs mezclados (`snippets/ps-regalo.liquid`)

Se cuentan los packs de todo el carrito: «1 pack» = 1, «2 packs» = 2, «3 packs» = 3, por la cantidad de cada línea
y mezclando USB-C (PACK-USBC-…) y Lightning (PACK-LTN-…).

Dos reglas, a elegir en *Personalizar > Ajustes del tema > Pillatumovil > Cable de regalo > Regla del regalo*:

- **«1 cable por pedido con 2 o más packs»** (por defecto, la que recomienda el plan).
- «1 por cada «2 packs» o «3 packs», y 1 por los «1 pack» juntos». Es la regla del 07/12, ampliada: los «1 pack»
  sueltos que suman 2 o más cuentan como un grupo, porque los descuentos automáticos «Precio de 2 packs» y
  «Precio de 3 packs» los cobran así (una vez por pedido).

| Carrito | Precio | Regla «por pedido» | Regla «por unidad» |
|---|---|---|---|
| 1 pack | 19,99 € | sin regalo; sale la oferta del 2.º pack | igual |
| 1 USB-C + 1 Lightning (dos «1 pack») | 33,99 € | + 1 cable | + 1 cable |
| «2 packs» | 33,99 € | + 1 cable | + 1 cable |
| «3 packs» | 45,99 € | + 1 cable | + 1 cable |
| 2 × «1 pack» del mismo tipo | 33,99 € | + 1 cable | + 1 cable |
| 2 × «2 packs» | 67,98 € | + 1 cable | + 2 cables |
| «1 pack» USB-C + «2 packs» Lightning | 53,98 € | + 1 cable | + 1 cable (Lightning, por el «2 packs») |

- El carrito (lateral y página) pone «+ 1 cable de regalo (USB-C a USB-C)» **una sola vez**, en la primera línea
  de packs. Con la regla por unidad pone «+ 2 cables…» en una línea de 2 × «2 packs».
- Tipo de cable: el del pack. Si el pedido mezcla USB-C y Lightning, el del ajuste **«Cable de regalo si mezcla
  USB-C y Lightning»** (por defecto USB-C a USB-C).
- Las condiciones bajo los packs de la ficha cambian solas según la regla y dicen que cuenta la mezcla. Con la
  regla por pedido:
  > Cable de regalo: con 2 o más packs en el mismo pedido le regalamos 1 cable original de Apple de 1 m (uno por
  > pedido). Cuenta cualquier combinación: «2 packs», «3 packs» o varios «1 pack», también mezclando USB-C y
  > Lightning. El cable es del mismo tipo que sus packs; si los mezcla, USB-C a USB-C. Pedidos hasta el 6 de enero
  > de 2027 a las 23:59 (hora peninsular). Si devuelve los packs, devuelva también el cable.
- Las etiquetas «+ cable de regalo» junto a «2 packs» y «3 packs» (ficha y tarjetas) no cambian.
- Todo se apaga solo el 6/1/2027 a las 23:59 (también en páginas guardadas en caché) o con la casilla «Mostrar el
  cable de regalo».
- Sigue siendo **solo texto**. El cable hay que meterlo en la caja: con la regla por pedido, **1 cable en cada
  pedido con 2 o más packs**.

### (b) «Puede combinar USB-C y Lightning» (`snippets/ps-mezcla.liquid`, nuevo)

Texto: «Puede combinar USB-C y Lightning con la opción «1 pack»: 2 packs, 33,99 €; 3 packs, 45,99 €.»

- Dice «con la opción «1 pack»» porque los descuentos automáticos solo cuentan las variantes «1 pack»
  (PACK-USBC-1U y PACK-LTN-1U). «2 packs» USB-C + «1 pack» Lightning cuesta 33,99 + 19,99 = 53,98 €, no 45,99 €:
  sin esas palabras, el texto prometería un precio que el carrito no cobra.
- Bajo las opciones de 1, 2 o 3 packs, en la ficha de los dos packs, y bajo el título de cualquier colección con
  packs (/collections/packs y /collections/cargadores-y-cables).
- Los precios salen de las opciones «2 packs» y «3 packs» del producto, así que siguen bien si cambia esos precios.
- **No depende del regalo.** Se apaga con *Ajustes del tema > Pillatumovil > Packs mezclados*. Apáguelo si desactiva
  los descuentos automáticos «Precio de 2 packs» o «Precio de 3 packs».

### (c) Oferta del 2.º pack en el carrito (`snippets/ps-regalo.liquid`, modo `oferta`)

- Sale solo si el carrito tiene **exactamente 1 pack** (una línea «1 pack» con cantidad 1), sola o con otros productos.
- Texto: «Añada un 2.º pack por **14,00 € más** y llévese un cable de regalo (hasta el 6 de enero).»
  - Los 14,00 € se calculan: el precio de «2 packs» menos el de «1 pack» (33,99 − 19,99).
  - El descuento automático «Precio de 2 packs» cobra los dos «1 pack» a 33,99 €.
- Botón principal «Añadir otro pack USB-C» (o Lightning): añade **la misma variante «1 pack»**.
  - En el carrito lateral, sin salir de la página (assets/ps-carrito.js, que ya está publicado) y vuelve a pintar el carrito.
  - En la página /cart, con un formulario normal que recarga la página. Ese formulario va aparte del de Dawn, porque
    un formulario no puede ir dentro de otro.
- Debajo, un enlace-botón más discreto: «O uno Lightning, para iPhone 8 al 14» (o al revés). Sale solo si el otro pack
  cuesta lo mismo.
- Accesible: grupo con nombre, botones de 48 y 44 px de alto, foco visible, contraste 17:1 (texto) y 8,5:1 (botón),
  sin animación si el sistema pide reducir el movimiento.
- Se apaga con la casilla «Oferta en el carrito con 1 pack», y sola con el regalo (6/1/2027 a las 23:59).

### (d) El envío, en un solo ajuste (`ps_texto_envio`)

*Personalizar > Ajustes del tema > Pillatumovil > Envío > «Texto del envío, el mismo en toda la web»*.
Por defecto: **«Envío gratis»**, sin punto final y sin dejarlo vacío.

Dónde sale:

- **Directamente**:
  - ficha de packs, cables y adaptador: «**Envío gratis.** Sin pedido mínimo.»;
  - ficha de iPhone: «**Envío gratis.**» más el plazo de iPhone de la sección, que ahora va vacío;
  - aviso del carrito lateral: «**Envío gratis.**»;
  - menú del móvil;
  - `ps-ficha-sellos` (hoy no se usa);
  - comentario del feed de idealo.
- **Con `[envio]`** dentro de un texto del editor. Funciona en:
  - la barra superior (cada mensaje);
  - la frase de la portada;
  - «Tres pasos» (título, texto y pasos);
  - las preguntas frecuentes (respuesta y JSON-LD de Google);
  - la página de texto (cifras y **cuerpo de la página**).

  Hoy lo llevan la frase de la portada, el texto de los pasos y la pregunta del envío de la portada, la ficha y la guía.

Si un día lleva los paquetes a Correos cada día laborable, basta con cambiar ese ajuste, por ejemplo a
«Envío gratis · sale en 24 h laborables por Correos» (texto del plan), y cambia en toda la web.

Las 18 apariciones de «24-48 h» que había en el tema, y por qué texto se cambiaron:

| Dónde | Antes | Ahora |
|---|---|---|
| `sections/ps-ficha.liquid` (packs, cables, adaptador) | **En su casa en 24-48 h.** Envío gratis. | **[ajuste].** Sin pedido mínimo. |
| `sections/ps-ficha.liquid`, ajuste `movil_plazo` (iPhone) | Si está en stock, sale en 24-48 h; si no, en 3-5 días hábiles. | vacío (el ajuste sigue, para poner un plazo que pueda cumplir) |
| `snippets/ps-carrito-extra.liquid` (aviso del carrito, 2 textos) | Lo recibe en casa en 24-48 h. / Los iPhone en stock salen en 24-48 h; si no, en 3-5 días hábiles. | **[ajuste].** |
| `snippets/ps-menu-extra.liquid` (menú del móvil) | En su casa en 24-48 h · Envío y devolución gratis | [ajuste] · Devolución gratis |
| `snippets/ps-ficha-sellos.liquid` (no se usa hoy) | Lo recibe en casa en 24-48 h | [ajuste] |
| `templates/collection.idealo.liquid` (feed) | Envío gratis. Entrega en 24-48 h laborables. | [ajuste]. |
| `templates/index.json` · portada, frase | … Para cualquier iPhone, con envío gratis en 24-48 h. | … Para cualquier iPhone. [envio]. |
| `templates/index.json` · «Tres pasos», título | En su casa en 24-48 h | Así le llega |
| `templates/index.json` · «Tres pasos», texto | Envío gratis en todos los pedidos, sin mínimo. | [envio]. Sin pedido mínimo. |
| `templates/index.json` · paso «Sale con Correos» | Gratis y sin pedido mínimo. Llega en 24-48 h laborables. | Lo preparamos y lo llevamos a Correos, sin coste para usted. |
| `templates/index.json`, `product.json`, `page.guia.json` · pregunta del envío (3) | ¿Cuánto tarda y cuánto cuesta el envío? / Lo recibe en casa en 24-48 horas laborables y el envío es gratis… | ¿Cuánto cuesta el envío? / [envio]. No hay pedido mínimo y la devolución también es gratis. Tiene los detalles en… |
| `templates/page.info.json` · cifra | «24-48 h · hasta su casa (iPhone sin stock: 3-5 días)» | quitada; quedan «0 € de envío», «14 días» y «3 años» |
| `templates/page.info.json` · entrada | …cuándo le llega, cómo devolverlo… | …cómo se lo enviamos, cómo devolverlo… |
| Valores por defecto de `ps-barra`, `ps-inicio`, `ps-pasos`, `ps-pagina` (4) | «24-48 h» en secciones nuevas | `[envio]`, «Así le llega» y «0 €» |

Fuera del tema siguen estos (ver los apartados 8 y 9):

- el cuerpo de la página «Envío, garantía y devoluciones»;
- la columna de plazo del feed de idealo;
- el Vídeo pro y la tarjeta final del vídeo.

### (e) Fecha del precio de Apple

`ps_fecha_apple` pasa de 01/11/2026 a **12/12/2026**, en `config/settings_data.json` y como valor por defecto.
Sale en «En Apple, 38,00 €, precio del 12/12/2026» (ficha, tarjetas, portada y tique). El PVP sigue en el metacampo
`custom.pvp_apple`: 38,00 € los packs y 19,00 € el adaptador y los cables, comprobado en apple.com/es hoy.

Los ajustes nuevos (`ps_texto_envio`, `ps_regalo`, `ps_regalo_regla`, `ps_regalo_cable_mixto`, `ps_regalo_oferta` y
`ps_mezcla`) también van escritos con su valor en `config/settings_data.json` («Envío gratis», sí, «pedido», USB-C, sí y sí),
para que el tema no dependa de los valores por defecto. Por eso `settings_data.json` se sube el último.

### (f) Carga rápida (preguntas frecuentes y portada)

Apple (support.apple.com/es-es/102574, publicado el 29/10/2026, leído el 12/12/2026) da «hasta el 50 % en unos
30 minutos» con 20 W solo para el iPhone 17e y el iPhone Air; el iPhone 17, 17 Pro y 17 Pro Max necesitan 40 W o más.
El tema lo decía para todos. Se cambia (mismo criterio que las descripciones del apartado 8.2):

| Dónde | Antes | Ahora |
|---|---|---|
| `index.json`, `product.json`, `page.guia.json` · «¿Carga rápido?» | Sí. Con el adaptador de 20 W, el iPhone 8 o posterior admite carga rápida: según Apple, hasta el 50 % en unos 30 minutos. | Sí. Apple indica la carga rápida del iPhone con un adaptador USB-C de Apple de 18 W o más, y el de nuestros packs es de 20 W. Se usa con cable USB-C en el iPhone 15 o posterior y con cable USB-C a Lightning en los anteriores. El tiempo de carga depende del modelo. |
| `index.json` · sección «Lo que llega a su casa», bloque «Adaptador de 20 W» | Enchufe europeo y carga rápida: hasta el 50 % en unos 30 minutos, según Apple. | Enchufe europeo y carga rápida: Apple la indica para el iPhone con adaptadores USB-C de 18 W o más. |

El JSON-LD de las preguntas (Google) cambia con ellas.

## 4. Lo que tiene que decidir antes (todo en el editor, sin tocar código)

1. **Regla del regalo**: por pedido (recomendada) o por unidad.
2. **Cable de los pedidos mezclados**: USB-C a USB-C (por defecto) o USB-C a Lightning.
3. **Texto del envío**: «Envío gratis» (por defecto). Ponga un plazo solo si lo va a cumplir siempre.
4. Si quiere el envío también en la barra superior desde el ajuste, cambie el mensaje «Envío gratis en todos los
   pedidos» por `[envio]`. Hoy no lleva plazo y no se ha tocado.

## 5. Cómo publicarlo

Desde la carpeta del repositorio (`mi-tienda-shopify`):

```
# 1) El tema publicado sigue igual que theme/
python3 pillatumovil/anuncios/2026-12/web/comprobar-tema.py

# 2) Aplicar los dos parches, en este orden y de una vez
git apply pillatumovil/anuncios/2026-11/regalo-cable/regalo-cable.patch pillatumovil/anuncios/2026-12/web/web-diciembre.patch
#    (No use «git apply --check» con los dos a la vez: comprueba el segundo sin el primero y da error aunque
#    esté bien. Si un parche no se aplica, git no cambia nada y dice qué archivo falla.)

# 3) Subir los 23 archivos que cambian los dos parches (primero los snippets, al final settings_data.json)
cd pillatumovil/tools/shopify
python3 ptm.py subir TEMA_ID \
  snippets/ps-regalo.liquid snippets/ps-mezcla.liquid snippets/ps-carrito-extra.liquid snippets/ps-menu-extra.liquid \
  snippets/ps-ficha-sellos.liquid snippets/ps-tarjeta.liquid snippets/cart-drawer.liquid \
  config/settings_schema.json layout/theme.liquid \
  sections/ps-ficha.liquid sections/ps-coleccion.liquid sections/main-cart-items.liquid sections/ps-barra.liquid \
  sections/ps-inicio.liquid sections/ps-pasos.liquid sections/ps-pagina.liquid sections/ps-faq.liquid \
  templates/collection.idealo.liquid templates/index.json templates/product.json templates/page.guia.json \
  templates/page.info.json config/settings_data.json
```

Hay dos maneras de elegir `TEMA_ID`:

- **Recomendada: probarlo antes.**
  1. En *Tienda online > Temas*, duplique «Pruebas — mejoras nov 2026».
  2. Vea el número de la copia con `python3 ptm.py temas`.
  3. Suba los archivos a la copia y mírela con «Vista previa».
  4. Cuando esté bien, publique la copia. Desde entonces el tema publicado tendrá ese número nuevo: úselo en
     `comprobar-tema.py NUMERO` y en los demás comandos.
- **Directo**: `TEMA_ID` = 207877767516. Cada archivo cambia en la tienda al subirlo (en un minuto está todo).

Cada línea de `ptm.py subir` debe decir «subido». Si una dice «ERROR», pare y mire el mensaje. Al terminar,
`theme/` vuelve a ser igual que el tema publicado: se guarda en git.

## 6. Qué mirar en la vista previa (móvil)

- [ ] Ficha del pack USB-C: «Puede combinar…», condiciones «uno por pedido», «Envío gratis. Sin pedido mínimo.» y «precio del 12/12/2026».
- [ ] Añadir 1 pack: en el carrito lateral, la oferta «Añada un 2.º pack por 14,00 € más…».
- [ ] Tocar «Añadir otro pack USB-C»: el carrito pasa a 33,99 €, sale «+ 1 cable de regalo (USB-C a USB-C)» una vez y la oferta desaparece.
- [ ] Vaciar y añadir 1 USB-C y 1 Lightning: 33,99 € y «+ 1 cable de regalo» una vez.
- [ ] «2 packs» y «3 packs»: «+ 1 cable de regalo» una vez.
- [ ] /cart con 1 pack: el botón de la oferta recarga la página con 2 packs.
- [ ] Portada, ficha y /pages/guia: la pregunta «¿Cuánto cuesta el envío?» y ningún «24-48 h» (busque «48» con el buscador del navegador).
- [ ] /pages/garantia-y-devoluciones: 3 cifras. El texto de la página se cambia aparte (apartado 8.1).
- [ ] Portada, ficha y /pages/guia: «¿Carga rápido?» sin «50 %» ni «30 minutos»; en la portada, el bloque «Adaptador de 20 W» igual.
- [ ] Colección /collections/packs y las dos fichas: «Puede combinar USB-C y Lightning con la opción «1 pack»…».

Capturas del resultado esperado: `capturas/1-…` a `capturas/6-…`.

## 7. Deshacer

```
git apply -R pillatumovil/anuncios/2026-12/web/web-diciembre.patch pillatumovil/anuncios/2026-11/regalo-cable/regalo-cable.patch
```

Después vuelva a subir los mismos archivos de la lista (sin los dos snippets nuevos, que pueden quedarse: sin nada que
los llame no hacen nada). Para quitar solo el regalo, la oferta o «Puede combinar», basta con su casilla en el editor.

## 8. Fuera del tema: borradores para que usted los cambie en Shopify (no se ha aplicado nada)

### 8.1 Página «Envío, garantía y devoluciones» (Tienda online > Páginas)

Antes (apartado «Envío» del texto de la página):

```html
<p><strong>El envío es gratuito en todos los pedidos.</strong></p>
<p><strong>Plazo de entrega: 24-48 horas.</strong> Lo recibe en casa en un plazo de 24 a 48 horas laborables (de lunes a viernes, sin contar festivos).</p>
<p>Si el pedido no le ha llegado en ese plazo, escríbanos por WhatsApp al <a href="https://wa.me/34641047539">+34 641 04 75 39</a> con su número de pedido y lo revisamos.</p>
```

Después, sin compromiso de llevar los paquetes a Correos cada día. `[envio]` sale como «Envío gratis»:

```html
<p><strong>[envio].</strong> En todos los pedidos, sin importe mínimo.</p>
<p>Enviamos los pedidos por Correos.</p>
<p>Si tiene cualquier duda sobre su envío, escríbanos por WhatsApp al <a href="https://wa.me/34641047539">+34 641 04 75 39</a> con su número de pedido y lo revisamos.</p>
```

Solo si se compromete a llevarlos cada día laborable (y cambia el ajuste del envío), añada después de la primera línea:

```html
<p>Lo llevamos a Correos en 24 horas laborables (de lunes a viernes, sin festivos). Correos suele entregarlo en 1-3 días laborables en la península; ese plazo depende de Correos.</p>
```

### 8.2 Descripciones de producto: la carga rápida (Apple, artículo 102574)

Leído hoy, 12/12/2026, en support.apple.com/es-es/102574 («Cargar rápidamente el iPhone», publicado el 29/10/2026):

- «hasta el 50 % en unos 30 minutos» con un adaptador de 20 W solo lo da Apple para el **iPhone 17e y el iPhone Air**;
- el iPhone 17, 17 Pro y 17 Pro Max llegan al 50 % en unos 20 minutos, **con 40 W o más**;
- el iPhone 18 Pro, en unos 15 minutos, con el adaptador dinámico de 40 W;
- para el iPhone 15 o posterior, Apple pide cable USB-C y un **adaptador USB-C de Apple de 18 W o más**; los modelos
  anteriores, cable USB-C a Lightning;
- para el iPhone 15 y 16, y para los de Lightning, Apple no da ninguna cifra.

Por eso la cifra se quita y queda lo que Apple dice para todos. Las preguntas frecuentes y el bloque del adaptador de la
portada, que son del tema, ya van corregidos en el parche (apartado 3 f); aquí quedan las descripciones, que son
contenido de Shopify. Se cambia en *Productos > (producto) > Descripción*,
con el botón «<>» para ver el HTML.

| Producto | Antes | Después |
|---|---|---|
| Pack USB-C (`pack-cargador-usb-c-20w-cable-usb-c-1m-apple-original`) | `<li>Carga rápida: según Apple, hasta el 50 % en unos 30 minutos.</li>` | `<li>Carga rápida: Apple la indica con un adaptador USB-C de Apple de 18 W o más (este es de 20 W) y cable USB-C.</li>` |
| Pack USB-C, misma lista | `<li>iPhone 15, 16, 17 y 18, en todas sus versiones, y cualquier dispositivo con USB-C.</li>` | `<li>iPhone 15 o posterior (conector USB-C).</li>` |
| Pack Lightning (`cargador-apple-usb-c`) | `<li>Carga rápida: según Apple, hasta el 50 % en unos 30 minutos.</li>` | `<li>Carga rápida: Apple la indica con un adaptador USB-C de Apple de 18 W o más (este es de 20 W) y cable USB-C a Lightning.</li>` |
| Adaptador 20 W (`cargador-usb-c-20w-apple-original`) | `<li>Carga rápida en iPhone 8 o posterior: según Apple, hasta el 50 % en unos 30 minutos.</li>` | `<li>Carga rápida: Apple la indica para el iPhone con adaptadores USB-C de Apple de 18 W o más, como este de 20 W.</li>` |
| Cable USB-C a Lightning (`cable-usb-c-a-lightning-1m-apple`) | `<li>Con un adaptador USB-C de 20 W, carga rápida: según Apple, hasta el 50 % en unos 30 minutos.</li>` | `<li>Carga rápida con un adaptador USB-C de Apple de 18 W o más (por ejemplo, el de 20 W).</li>` |
| Cable USB-C (`cable-usb-c-a-usb-c-1m-apple`), opcional | `<li>iPhone 15, 16, 17 y 18, y cualquier iPad o Mac con USB-C.</li>` | `<li>iPhone 15 o posterior (conector USB-C), y iPad o Mac con USB-C.</li>` |

Nunca ponga una cifra de tiempo para el iPhone 17: Apple la da con 40 W y el pack es de 20 W.

Opcional (plan, punto 5): en el bloque «Garantía» de los 5 productos, la garantía legal y los 14 días son derechos de
ley, no ventajas.

- Antes: `<h3>Garantía</h3><ul><li>Producto nuevo, en su caja original precintada.</li><li>Garantía legal de 3 años.</li><li>Envío gratis y 14 días para devolverlo, también gratis.</li></ul>`
- Después: `<h3>Estado y envío</h3><ul><li>Producto nuevo, en su caja original precintada.</li><li>Envío gratis. Devolución gratis.</li></ul>`

Los derechos siguen explicados en la página «Envío, garantía y devoluciones».

## 9. Lo que este parche no toca (avisos)

- **Feed de idealo**: la columna de plazo sigue en «1-2 días laborables» (es obligatoria en idealo). Desde el 23/11,
  0 de 7 pedidos llegaron en 2 días laborables. Póngala cuando sepa el plazo real, antes de darse de alta en idealo.
- **Pregunta «¿Por qué cuesta menos que en Apple?»** (portada, ficha y guía): dice «compramos por cantidad y nos
  quedamos un margen pequeño. Es el mismo producto de Apple…». Las reglas de los anuncios lo prohíben. Decida si lo
  quiere en la web. Lo mismo dice la página «Quiénes somos» (contenido de *Tienda online > Páginas*): «Una tienda
  pequeña, con margen pequeño» y «compramos por cantidad y nos quedamos una parte pequeña de cada venta».
- **Derechos de ley como ventajas** en la ficha, el pie del carrito, la barra y las tarjetas: «3 años de garantía» y
  «14 días para devolverlo». Es el punto 5 del plan, sin hacer.
- **Carrito con descuento automático**: Dawn tacha el precio de la línea (19,99 € → 16,99 €) en los «1 pack» mezclados.
  Es el precio real de esa línea antes del descuento del pedido, no un «antes». Lo hace Shopify desde que se activaron
  los descuentos.
- **4 o más «1 pack»**: el descuento se aplica una vez (13,98 €). 4 × «1 pack» = 65,98 €. La web no anuncia precio para 4.
- **Barra superior**: el plan propone empezar por el regalo y el envío, no por «Ahora también iPhone». Es el orden de
  los bloques en el editor y no se ha tocado.
- **Canarias, Ceuta y Melilla**: «Envío gratis» es verdad también allí (el pago no cobra envío), pero allí el cliente
  paga IGIC y aduana, y de 5 intentos desde Canarias no se pagó ninguno. Si deja de vender allí, cambie el ajuste del
  envío a «Envío gratis a península y Baleares» y toda la web cambia con él.
- **Primera pantalla de /collections/packs, aviso de cookies, políticas, Flow para etiquetar los pedidos con regalo y
  stock real de cables**: puntos 2, 4 y 6 del plan y preguntas al dueño, fuera de este parche.

## 10. Pruebas hechas (12/12/2026)

- **Comparación con el tema publicado**: sin diferencias (apartado 1).
- **Aplicación**: los dos parches se aplican limpios sobre `theme/` y sobre el tema publicado bajado (con su
  comentario en los `.json`). Deshacer con `git apply -R` deja `theme/` igual.
- **Ningún «24-48 h», «48 h» ni «3-5 días»** queda en el tema parcheado (búsqueda que tiene en cuenta los espacios
  especiales).
- **theme-check** (@shopify/theme-check-node) sobre el tema publicado completo con los dos parches: 35 avisos, los
  mismos 35 que ya tenía (2 errores y 33 advertencias antiguas de Dawn). **0 nuevos.**
- **Liquid** (`pruebas/pruebas.js`, liquidjs con datos como los de Shopify): **62 de 62** bien.
  - Cubre las dos reglas con 1 pack, 1+1 mezclado, «2 packs», «3 packs», 2 × «1 pack», 2 × «2 packs», 1 + «2 packs»,
    3 × «1 pack» mezclados, pack con cable e iPhone, y solo un cable.
  - También: el cable de los mezclados, las casillas apagadas, el fin del regalo (6/1/2027 23:59:59 sí; 7/1/2027 00:00 no),
    la ficha y la colección, `[envio]` en la portada, los pasos, las 3 preguntas (también el JSON-LD), la página de
    envío, la barra y los sellos.
  - Y que no queda «50 %» ni «30 minutos» en las 3 preguntas ni en el bloque del adaptador de la portada.
- **Navegador** (Playwright, 390 × 844, `pruebas/arnes.js` + `pruebas/capturas.js`): **32 de 32** bien.
  - Pinta el carrito lateral, la página /cart, las dos fichas y la colección con los archivos reales del tema y su CSS.
  - La oferta cabe en la primera pantalla del carrito.
  - Botones de 44 px o más y contraste de 4,5:1 o más.
  - Un toque manda por AJAX el mismo «1 pack» (id 59637591605596, cantidad 1).
  - En /cart, el botón manda id, cantidad y `return_to` a /cart/add sin mezclarse con el formulario de Dawn.
  - Sin scroll horizontal y sin errores de JavaScript.

Para repetir las pruebas (Node 22), desde una carpeta de trabajo con `npm install liquidjs@10 @shopify/theme-check-node`
y una copia del tema publicado entero (`tools/shopify/bajar_todo.py`, porque `theme/` no tiene todos los archivos de Dawn)
con los dos parches aplicados: `node pruebas.js TEMA SALIDA`, `node arnes.js TEMA SALIDA` y
`NODE_PATH=<módulos globales> node capturas.js SALIDA_ARNES CAPTURAS TEMA/assets`.
