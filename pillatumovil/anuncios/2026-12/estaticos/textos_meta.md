# Textos para Meta · anuncios estáticos de Navidad y Reyes (conceptos 2, 3 y 4)

Hecho el 12/12/2026 a partir de `anuncios/2026-12/plan-diciembre.md` y del plan completo (`inv_resultado.json`, fuera del
repositorio). Las imágenes salen de `tools/anuncio_regalo_dic.py` (ver su cabecera). Nada está publicado.

## Antes de publicar

- **Precio de Apple:** 38,00 € (adaptador MD3J4ZM/A 19,00 € + cable MW493ZM/A o MUQ93ZM/A 19,00 €), comprobado en
  apple.com/es el 12/12/2026. Revíselo el 15, 22 y 29/12 y el 05/01. Si cambia, se pausan los anuncios que lo llevan
  (A2, A2b, A3, A3n, A3r y A4p) y se rehacen con `--apple-fecha` y `--apple-precio`.
- **Regalo:** publique estos anuncios solo cuando el cable de regalo ya funcione en la web, también en los pedidos que
  combinan USB-C y Lightning («Puede combinar USB-C y Lightning» depende de eso).
- **Archivos _SOLO-SI-CORREOS-DIARIO (A3n y A3r):** solo con su compromiso de llevar los paquetes a Correos cada día
  laborable (también el 17/12 y el 28/12). Sin ese compromiso, use A3 (sin fecha). Si algún pedido no llega en el plazo
  prometido, se pausan ese mismo día.
- **En todos:** botón «Comprar». Enlace `https://pillatumovil.com/collections/packs`. Parámetros de URL:
  `utm_source=meta&utm_medium=paid&utm_campaign=<concepto>-2026-12&utm_content=<anuncio>&utm_term={{placement}}&utm_id={{ad.id}}`
  (concepto: `uno-para-regalar`, `si-regala-iphone` o `estrena-iphone`; anuncio: A2, A2b, A3, A3n, A3r, A4p o A4e).
  Todas las mejoras automáticas de Advantage+ apagadas. Ningún enlace dentro del texto principal.
- **Imágenes por ubicación:** `_4x5` para los Feeds; `_9x16_historias` para Historias; `_9x16_reels` para Reels.
  En Historias y Reels todo el texto está en x 90-990, y 280-1240. En la de Reels, también el producto, y no hay nada
  en la columna de iconos de la derecha.

Cambios sobre los textos del plan, solo para cumplir las reglas:
- «(apple.com/es, 12/12/2026)» pasa a «(precio del 12/12/2026 en la web de Apple)»: la comparación siempre con
  «precio del …» y sin direcciones web en el texto principal (Meta las convertiría en enlace a Apple).
- Las frases de entrega («sale en 24 h laborables por Correos», «para recibirlo antes de Reyes…») solo quedan en A3n y
  A3r, que llevan fecha y se apagan solos. En A2 y A4p (sin fecha, hasta el 06/01) se quitan: la fecha de Reyes ya va
  en A3r, que termina el 27/12, y así nadie tiene que editar un anuncio en plenas fiestas.
- El fin del 6 de enero va siempre unido al regalo: en las imágenes de A2/A2b, «Regalo hasta el 6 de enero» (el plan
  decía «Pedidos hasta el 6 de enero», que podía leerse como que el precio de 2 packs se acaba); en las descripciones,
  «Cable de regalo hasta el 6 de enero» (Meta combina titulares y descripciones: «El 2.º pack le sale por 14,00 € más» +
  «Hasta el 6 de enero» daría a entender que ese precio termina).
- Los titulares con plazo de entrega llevan «(península)», como la imagen y el texto principal.
- A3 (el de reserva, sin fecha) no tiene texto propio en el plan: es el de A3n sin fechas ni plazos de envío.
- A3n: «Para Reyes, hasta el domingo 27 de diciembre» lleva «(península)», como en la imagen.

---

## A2 · «Uno para el iPhone que regala» (y A2b)

Imágenes: `A2_uno-para-el-iphone-que-regala_{4x5,9x16_historias,9x16_reels}.png`.
A2b es la misma con «El 2.º pack, 14,00 € más» en lugar de «17,00 € cada pack», para probarlas una contra otra
(`A2b_uno-para-el-iphone-que-regala_segundo-pack_*.png`). Mismos textos.
Cuándo: desde el día de la edición (D0) hasta el 06/01/2027 a las 23:59.

**Texto principal 1**

```
🎁 Hasta el 6 de enero, con 2 packs le regalamos 1 cable original de Apple. 2 packs: 33,99 €.
Uno para el iPhone que regala y otro para el suyo: la caja del iPhone no trae cargador.
Adaptador de 20 W + cable de 1 m, originales de Apple, nuevos y en su caja precintada.
1 pack: 19,99 € · 2 packs: 33,99 € (17,00 € cada uno) · 3 packs: 45,99 € (15,33 € cada uno). Puede combinar USB-C y Lightning.
Cable de regalo con 2 o 3 packs, pedidos hasta el 06/01/2027 a las 23:59 (hora peninsular).
En Apple, cada adaptador + cable: 38,00 € (precio del 12/12/2026 en la web de Apple).
Envío gratis. Tienda online independiente, no afiliada a Apple Inc.
```

(El plan proponía añadir aquí, con el compromiso de Correos diario, «Para recibirlo antes de Reyes, pida hasta el
domingo 27/12 (península).». No se pone: A2 no lleva fecha y dura hasta el 06/01; ese plazo va en A3r.)

**Titulares**
1. `2 packs + cable de regalo · 33,99 €`
2. `Uno para regalar y otro para usted`
3. `El 2.º pack le sale por 14,00 € más`

**Descripción:** `Cable de regalo hasta el 6 de enero` (el plan decía `Hasta el 6 de enero`; ver arriba por qué)

---

## A3 · «Si regala un iPhone» · sin fecha (el de reserva)

Imágenes: `A3_si-regala-un-iphone_sin-fecha_{4x5,9x16_historias,9x16_reels}.png`.
Cuándo: solo si NO hay compromiso de Correos diario; en lugar de A3n y A3r, desde D0 hasta el 06/01 a las 23:59.

**Texto principal 1**

```
Si este año regala un iPhone, sepa que la caja no trae cargador: trae el cable, pero no el adaptador de corriente.
Adaptador de 20 W + cable de 1 m, originales de Apple, nuevos y en su caja precintada: 19,99 €. En Apple, 38,00 € (precio del 12/12/2026 en la web de Apple).
Con 2 o 3 packs, 1 cable de regalo (hasta el 6 de enero).
Envío gratis. Tienda online independiente, no afiliada a Apple Inc.
```

**Titulares**
1. `Si regala un iPhone, regale el cargador`
2. `¿Regala un iPhone? La caja no trae cargador`

**Descripción:** el plan no da ninguna para el concepto 3. Propuesta (no está en el plan): `Cable de regalo hasta el 6 de enero · Envío gratis`.

---

## A3n · «Si regala un iPhone» · Navidad · SOLO SI CORREOS DIARIO

Imágenes: `A3n_si-regala-un-iphone_navidad-hasta-16-12_SOLO-SI-CORREOS-DIARIO_{4x5,9x16_historias,9x16_reels}.png`.
Cuándo: desde D0 hasta el miércoles 16/12 a las 23:59 (fin programado en el anuncio).

**Texto principal 1**

```
Si este año regala un iPhone, sepa que la caja no trae cargador: trae el cable, pero no el adaptador de corriente.
Adaptador de 20 W + cable de 1 m, originales de Apple, nuevos y en su caja precintada: 19,99 €. En Apple, 38,00 € (precio del 12/12/2026 en la web de Apple).
Con 2 o 3 packs, 1 cable de regalo (hasta el 6 de enero).
Pida hasta el miércoles 16 de diciembre y le llega antes del jueves 24 (península). Para Reyes, hasta el domingo 27 de diciembre (península).
Envío gratis, sale en 24 h laborables por Correos. Tienda online independiente, no afiliada a Apple Inc.
```

**Titulares**
1. `Si regala un iPhone, regale el cargador`
2. `¿Regala un iPhone? La caja no trae cargador`
3. `Pida hasta el 16/12 · llega antes del 24/12 (península)`

**Descripción:** el plan no da ninguna. Propuesta (no está en el plan): `Cable de regalo hasta el 6 de enero · Envío gratis`.

---

## A3r · «Para Reyes: si regala un iPhone» · SOLO SI CORREOS DIARIO

Imágenes: `A3r_si-regala-un-iphone_reyes-hasta-27-12_SOLO-SI-CORREOS-DIARIO_{4x5,9x16_historias,9x16_reels}.png`.
Cuándo: del jueves 17/12 a las 00:00 al domingo 27/12 a las 23:59 (inicio y fin programados en el anuncio).

**Texto principal 1**

```
Si este año regala un iPhone, sepa que la caja no trae cargador: trae el cable, pero no el adaptador de corriente.
Adaptador de 20 W + cable de 1 m, originales de Apple, nuevos y en su caja precintada: 19,99 €. En Apple, 38,00 € (precio del 12/12/2026 en la web de Apple).
Con 2 o 3 packs, 1 cable de regalo (hasta el 6 de enero).
Para Reyes, pida hasta el domingo 27 de diciembre (península).
Envío gratis, sale en 24 h laborables por Correos. Tienda online independiente, no afiliada a Apple Inc.
```

**Titulares**
1. `Si regala un iPhone, regale el cargador`
2. `¿Regala un iPhone? La caja no trae cargador`
3. `Para Reyes, pida hasta el 27/12 (península)`

**Descripción:** el plan no da ninguna. Propuesta (no está en el plan): `Cable de regalo hasta el 6 de enero · Envío gratis`.

---

## A4p · «¿Estrena iPhone?» · con regalo

Imágenes: `A4p_estrena-iphone_del-25-12-al-06-01_{4x5,9x16_historias,9x16_reels}.png`.
Cuándo: se crea en la segunda tanda (lunes 21/12), programado del 25/12 a las 00:00 al 06/01 a las 23:59.

**Texto principal 1**

```
¿Estrena iPhone estas fiestas? La caja trae el cable, pero no el adaptador de corriente.
Aquí tiene el adaptador de 20 W y un segundo cable de 1 m, originales de Apple, nuevos y en su caja precintada: 19,99 €. En Apple, 38,00 € (precio del 12/12/2026 en la web de Apple).
Con 2 o 3 packs, 1 cable de regalo hasta el 6 de enero.
Envío gratis. Tienda online independiente, no afiliada a Apple Inc.
```

(El plan añadía «, sale en 24 h laborables por Correos» con el compromiso; este anuncio no lleva fecha, así que no se pone.)

**Titulares**
1. `¿Estrena iPhone? Le falta el adaptador`
2. `Adaptador + cable de Apple · 19,99 €`
3. `Con 2 o 3 packs, cable de regalo`

**Descripción:** el plan no da ninguna. Propuesta (no está en el plan): `Cable de regalo hasta el 6 de enero · Envío gratis`.

---

## A4e · «¿Le han regalado un iPhone?» · sin regalo

Imágenes: `A4e_le-han-regalado-un-iphone_desde-07-01_{4x5,9x16_historias,9x16_reels}.png`.
Sin regalo, sin fechas y sin precio de Apple (así no se queda viejo en enero).
Cuándo: se crea el 21/12, programado desde el 07/01 a las 00:00, sin fecha de fin.

**Texto principal 1**

```
¿Le han regalado un iPhone? La caja trae el cable, pero no el adaptador de corriente.
Adaptador de 20 W + cable de 1 m, originales de Apple, nuevos y en su caja precintada: 19,99 €.
Envío gratis. Tienda online independiente, no afiliada a Apple Inc.
```

**Titulares**
1. `¿Estrena iPhone? Le falta el adaptador`
2. `Adaptador + cable de Apple · 19,99 €`

**Descripción:** el plan no da ninguna. Propuesta (no está en el plan): `Envío gratis`.
