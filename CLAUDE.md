# Reglas de trabajo con los temas de la tienda

La tienda tiene DOS temas que deben ser SIEMPRE IDÉNTICOS (todos los archivos,
incluido `config/settings_data.json`):

- `204363039045` — "TEMA PRINCIPAL 👑"
- `210400379205` — "Copia de ✅ PUBLICAR v2 — precios + cables + Google"

El dueño publica unas veces uno y otras el otro, y a veces se le olvida volver
a publicar. Da igual cuál esté publicado: los dos tienen que verse igual.

Cómo se trabaja:

1. Shopify no deja escribir en el tema publicado (MAIN). Todo cambio se sube
   primero al que esté SIN publicar, desde este repositorio
   (`themeFilesUpsert` con URL `raw.githubusercontent.com/.../<commit>/theme/...`).
2. Se comprueba con `checksumMd5` que el archivo subido coincide con el del repo
   (a veces Shopify devuelve un job y no guarda nada).
3. Se pide al dueño que publique ese tema.
4. En cuanto lo publique, se sube lo mismo al otro tema (que ahora es el no
   publicado) y se comparan los checksums de los dos temas.
5. Si el dueño cambia algo desde el editor de temas en uno, se copia al otro
   igual.

Nunca dejar un cambio solo en uno de los dos temas.

# Facturas

Antes de hacer una factura, pedir SIEMPRE a Fernando el número de serie (o el
IMEI) del iPhone y el email del cliente, si no los ha dado todavía. Lo pidió él
el 25/12/2026.
