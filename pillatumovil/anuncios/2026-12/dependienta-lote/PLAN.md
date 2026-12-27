# Plan: 4 vídeos nuevos con la dependienta

27/12/2026. **Nada generado, nada publicado, nada gastado.** Los precios en créditos son presupuestos gratuitos de
Higgsfield, pedidos hoy.

## Para usted, en corto

El anuncio de la dependienta (A1) es el que trae clientes: del 25 al 26/12 se llevó 14,16 € de los 21,04 € gastados,
23 clics, 9 carritos, 5 pagos empezados y el pedido #1031. Los vídeos dibujados tuvieron muchos menos clics.

Por eso hay 4 vídeos más con **la misma chica**, en **la misma mesa de envíos** de la tienda online (no una tienda de
calle). Los cuatro usan la misma foto de la chica y la misma escena, así que se verán como una serie.

La voz no dice precios ni fechas. Los precios y el cable de regalo salen escritos en pantalla. Cada vídeo sale con dos
finales: uno con el cable de regalo (hasta el 6 de enero) y otro sin regalo (desde el 7 de enero). Y cada uno en dos
tamaños: vertical para Reels e Historias, y 4:5 para el feed de Facebook (de ahí vino el pedido #1031).

### Orden recomendado

| N.º | Vídeo | Por qué en este puesto | Créditos por intento | Créditos en total |
|---|---|---|---|---|
| 1 | **«¿Estrena iPhone? En la caja no viene cargador»** | Es el mismo problema que el A1 («¿Su iPhone vino sin cargador?»), que es el que vendió. Y ahora, con Reyes, mucha gente estrena iPhone. Conviene tenerlo antes del 6 de enero. Además es el más barato. | 15 | 37–59 |
| 2 | **«Así le preparamos su pedido»** | El A1 tuvo 9 carritos y 5 pagos empezados, pero 1 sola compra. Algo frena a la gente al final y no sabemos qué. Una razón posible es la duda de si será original, en una tienda que no conocen. Este vídeo contesta a eso enseñando cómo se prepara el pedido. | 15 | 42–69 |
| 3 | **«¿Su cable está así?»** | Otro problema que el cliente ve en casa: el cable roto. Sirve todo el año y empuja a comprar 3 packs («uno en cada sitio»). | 15 | 42–69 |
| 4 | **«¿Qué cable necesita su iPhone?»** | Ayuda a elegir entre USB-C y Lightning, pero explica más de lo que engancha, y salen tres cajas (más fácil que la IA las dibuje mal). Va el último. | 15 | 42–69 |

- **Los cuatro: entre 163 y 266 créditos.** Para probar cada uno una sola vez: 60 (4 × 15).
- **Ahora quedan 1,2 créditos.** No llega ni para un intento.
- Mi consejo: recargar primero para el vídeo 1 (unos 60 créditos), ver cómo sale y decidir con eso los demás.

### Lo que tiene que hacer usted

1. **Recargar créditos en Higgsfield.** Unos 60 para el primer vídeo; entre 163 y 266 para los cuatro.
2. **Mirar estas imágenes** (son las que usa la IA para copiar la chica y las cajas):
   - la chica: `anuncios/2026-12/nuevo-tema/dependienta-que-cable/referencias/ref-1-dependienta.png`;
   - el pack (adaptador + cable USB-C), para los vídeos 1, 2 y 3:
     `anuncios/2026-12/dependienta-lote/iphone-nuevo-sin-cargador/referencias/ref-pack-usb-c-escala-real.png`
     (las de los vídeos 2 y 3 son exactamente la misma imagen);
   - solo para el vídeo 4: `anuncios/2026-12/nuevo-tema/dependienta-que-cable/referencias/ref-2-tres-cajas-escala-real.png`
     y **`ref-5-caja-cable-lightning.png`** (la caja Lightning; todavía no la ha visto nadie de la tienda);
   - solo para el vídeo 2: `anuncios/2026-12/dependienta-lote/asi-llega-su-pedido/referencias/prueba-precinto-traseras.jpg`
     (sus fotos, con la tira de la flecha verde sin abrir).
3. **Contestar dos cosas del vídeo 2:** ¿envía los pedidos en caja de cartón con papel kraft? ¿Las cajas de Apple salen
   siempre sin abrir? Si usa sobre acolchado, cambio la escena antes de gastar nada.
4. **Decidir una cosa de la tarjeta del final:** la herramienta de montaje no pone «Toque «Comprar»» (lo dice la chica
   en voz alta justo antes) ni «Precios con IVA». ¿Le vale así o lo añado a la herramienta?
5. Cuando le enseñe cada vídeo: **darme el visto bueno** (o decirme qué cambiar) y **marcar usted la casilla de IA en
   Meta**, como en los otros anuncios.

### Lo que haré yo después

1. **Generar** cada vídeo en Higgsfield, en el orden de arriba: primero una foto de prueba (2 créditos) y luego el vídeo
   (15 por intento, 3 intentos como mucho). Antes de cada paso miro el precio, gratis.
2. **Revisarlo:** que diga exactamente lo del guion, con acento de España; que sea la misma chica; que las cajas se lean
   bien; que no haya logotipos, letreros ni tienda de calle dibujados por la IA.
3. **Montarlo** en el ordenador, sin créditos, con `tools/montaje_dependienta_lote.py`: subtítulos, precios, sello del
   regalo, tarjeta final con la línea legal, los dos finales y los dos tamaños.
4. **Pedir una revisión a otro agente** y **enviárselo a usted** para que lo vea.
5. **Publicar solo con su «sí»**, y apuntarlo en `anuncios/2026-11/LEEME.md`.

Fechas que mandan: el final con regalo vale hasta el **6 de enero a las 23:59**. El precio de Apple que sale en ese
final (38,00 €, del 27/12/2026) se vuelve a mirar si se monta después del 3 de enero. Lo que no esté listo el 6 de enero
sale solo con el final sin regalo.

---

## Technical section (English)

### Batch state on 27/12/2026

| # | Slug | Script folder | Spec | Sources | Pack ref | Ad code | Output folder (tool default) |
|---|---|---|---|---|---|---|---|
| 1 | `iphone-nuevo-sin-cargador` | `anuncios/2026-12/dependienta-lote/iphone-nuevo-sin-cargador/` | `montaje.json` | `fuentes-apple-2026-12-27.json` | `referencias/ref-pack-usb-c-escala-real.png` | DEI | `anuncios/2026-12/dependienta-lote/iphone-nuevo-sin-cargador/` |
| 2 | `asi-llega-su-pedido` | `anuncios/2026-12/dependienta-lote/asi-llega-su-pedido/` | `montaje.json` | `fuentes-apple-2026-12-27.json` | `referencias/ref-6-pack-usb-c-escala-real.png` | DPED | `anuncios/2026-12/dependienta-lote/asi-llega-su-pedido/` |
| 3 | `cable-roto-dependienta` | `anuncios/2026-12/dependienta-lote/cable-roto-dependienta/` | `montaje.json` | `fuentes-apple-2026-12-27.json` | `referencias/ref-6-pack-adaptador-cable-usb-c.png` | DCR | `anuncios/2026-12/dependienta-lote/cable-roto-dependienta/` |
| 4 | `dependienta-que-cable` | `anuncios/2026-12/nuevo-tema/dependienta-que-cable/` | `montaje.json` (new, 27/12) | `fuentes-apple-2026-12-27.json` (new, 27/12) | `referencias/ref-2-tres-cajas-escala-real.png` + `ref-5` | DQC | `anuncios/2026-12/dependienta-lote/dependienta-que-cable/` |

- Identity: all four use `anuncios/2026-12/nuevo-tema/dependienta-que-cable/referencias/ref-1-dependienta.png` as
  reference 1, with the same CHARACTER block. Set: the same SETTING block in every prompt B, word for word (video 2
  adds its open mailer box; video 3 adds the old cable). No neon/sign in any of them; no prompt names the Apple logo.
- The three pack refs are byte-identical (md5 `5f6fa65c70087b5952a7aa651e42e3ec`). Upload it once and reuse the
  media id. Same for `ref-1`, `ref-3` (adapter box) and `ref-4` (USB-C cable box) from `dependienta-que-cable/referencias/`.
- `muse_video_2_0` (checked with `models_explore` today) takes only `image_references` (max 20), `video_references`
  and `audio_references`: no start-frame role. The step-A still is a 2-credit test of the scene and a composition
  guide, not a guaranteed first frame. All four prompts now say so.
- Every factual claim was fetched today with plain curl (default user agent) and is quoted with URL in each folder's
  `fuentes-apple-2026-12-27.json`. Apple price: 19,00 € per part, 38,00 € adapter + cable, dated 27/12/2026.
- Spec validation today (stand-in clip `anuncios/2026-11/video-persona/clip-seedance.mp4`, outputs in the session
  scratch folder only): `fotos` with no FALLO for all four specs, both endings; full `montar` of the new
  `dependienta-que-cable` spec: «comprobación: OK», exit 0, 15,0 s, 1080×1920 + 1080×1350, -14,1 LUFS, -2,2 dBTP.

### Credits (free quotes, 27/12/2026 01:20 Spain time; balance 1,2)

| Step | Model and params | Quote | Credits |
|---|---|---|---|
| A start frame | `gpt_image_2_6`, 9:16, `batch_size` 2, `use_case` ugc | `quote:sdpsWZTc_8HaGIIjroTKaA` | 2 |
| B main take | `muse_video_2_0`, `mode` generate, 15 s, 9:16 (720p, native audio) | `quote:xs2B4cLx0jI20KJtc07bGw` | 15 |
| C b-roll | `muse_video_2_0`, `mode` generate, 5 s, 9:16 | `quote:1ie9wEyy3bub54VdN9IiHw` | 5 |

| Video | A (1–2 rounds) | B (2–3 attempts) | C | Total |
|---|---|---|---|---|
| 1 iphone-nuevo-sin-cargador | 2–4 | 30–45 | 1–2 × 5 = 5–10 | **37–59** |
| 2 asi-llega-su-pedido | 2–4 | 30–45 | 2–4 × 5 = 10–20 | **42–69** |
| 3 cable-roto-dependienta | 2–4 | 30–45 | 2–4 × 5 = 10–20 | **42–69** |
| 4 dependienta-que-cable | 2–4 | 30–45 | 2–4 × 5 = 10–20 | **42–69** |
| **Batch** | | | | **163–266** (one B attempt each: 60) |

Re-quote with the references attached right before each generation (`estimate_image_cost` / `estimate_video_cost`)
and generate from the returned `quote_ref`.

### Common pipeline (every video)

All local commands from `pillatumovil/` with `taskset -c 2,3` (ffmpeg with `-threads 2`). Raw clips never go into the
repository (it is public): keep them in `<script folder>/brutos/` and pass them with `--clip`.

0. **Pre-flight.** `balance` ≥ the video's max (or ≥ 15 for a single test). Today's date: from 07/01/2027 build only
   `--finales sinregalo`. Apple price must be ≤ 7 days old for `regalo`; otherwise:
   `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py apple <script folder>/precio-apple/`
   and change only `"apple": {"fuentes": "precio-apple/fuentes-apple-AAAA-MM-DD.json"}` in `montaje.json`. Never run
   it in the script folder itself: on the same day it overwrites the full `fuentes-apple-AAAA-MM-DD.json`. If weeks have
   passed, re-download every URL in the sources JSON with plain curl and confirm each `cita` is still there. If the
   price changes, update the Meta copy too. Owner has seen the references (above).
1. **Upload references** in the order of the script's section 3 (`media_upload` → `curl -X PUT` → `media_confirm`).
2. **Step A:** quote, then `generate_image` (`gpt_image_2_6`, 9:16, `batch_size` 2, `use_case` ugc, prompt A, refs
   1–4/5 in order). Full-size check: box text exact, adapter box the largest, five fingers, nothing written outside
   the boxes, no logo on wall/clothes/shipping boxes, no phone, no shop counter or window. One more round if both
   fail; then continue without it.
3. **Step B:** quote, then `generate_video` (`muse_video_2_0`, `mode` generate, `duration` 15, `aspect_ratio` 9:16,
   `image_references` [ref-1, pack/box refs…, step-A still last if it passed], prompt B). Add
   `anuncios/2026-11/video-persona/voz-dic.mp3` as `audio_references` only if attempt 1 does not sound Spanish from
   Spain.
4. **QC:** `taskset -c 2,3 ffmpeg -threads 2 -i clip.mp4 -vf fps=4 qc/%03d.png`, then watch with sound. Exact lines,
   Castilian accent, first word at frame 0, lips in sync, same woman as ref-1 throughout, box text stable, only the
   script's boxes, nothing drawn (logos, signs, screens, card terminal, street), seller not customer. Max 3 attempts,
   each adding the concrete fix to the prompt.
5. **Step C** only to patch a specific defect; splice with ffmpeg in a voice pause before `montar` (the tool takes one
   clip) and cut the subtitles over it.
6. **Optional upscale:** `taskset -c 2,3 python3 tools/mejorar_4k.py clip.mp4 clip-4k.mp4 MODELOS --cara gfpgan`
   (`--prueba` first); save as `<script folder>/brutos/clip_principal_9x16.mp4`.
7. **Real timings** (faster-whisper small, int8, CPU):
   `taskset -c 2,3 ffmpeg -threads 2 -loglevel error -i CLIP -ac 1 -ar 16000 -f f32le voz16k.f32`
   `taskset -c 2,3 python3 -c "import numpy as n,faster_whisper as f;m=f.WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2);s,_=m.transcribe(n.fromfile('voz16k.f32',n.float32),language='es',word_timestamps=True);[print(f'{w.start:6.2f} {w.end:6.2f} {w.word}') for x in s for w in x.words]"`
   Put word times into `subtitulos` (and shift chips/rótulos that follow the voice).
8. **Placement stills:** `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py fotos SPEC T1 T2 … --clip CLIP --final regalo --guias --trabajo WORK`
   (repeat with `--final sinregalo`). Move `y` of subtitles/chips/rótulos/sello and `recorte_4x5` until nothing covers
   eyes, mouth or box text. Must print no `FALLO`.
9. **Montage:** `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py montar SPEC --clip CLIP --trabajo WORK`.
   Must end with «comprobación: OK» for both endings and exit 0. Look at every contact sheet in WORK.
10. **Independent review**, then send to the owner. Upload to Meta only after his explicit OK (button Comprar /
    SHOP_NOW, link `https://pillatumovil.com/collections/packs`, no URL in the primary text, 9:16 in Stories/Reels, 4:5
    elsewhere, Advantage+ creative enhancements off, owner ticks the AI box, `regalo` ad ends 06/01/2027 23:59). Log
    in `anuncios/2026-11/LEEME.md`.

### Per video

**1 · `iphone-nuevo-sin-cargador`** (37–59 credits)
- Refs, in order: `nuevo-tema/dependienta-que-cable/referencias/ref-1-dependienta.png`,
  `dependienta-lote/iphone-nuevo-sin-cargador/referencias/ref-pack-usb-c-escala-real.png`, `…/ref-3-caja-adaptador-20w.png`,
  `…/ref-4-caja-cable-usb-c.png`, step-A still.
- QC specifics: says «dos cables» (not just «dos»); «precintados» not «presentados»; adapter always in her right hand.
- Stills: `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py fotos anuncios/2026-12/dependienta-lote/iphone-nuevo-sin-cargador/montaje.json 0 2.5 5.5 9.5 11.4 12.8 --clip CLIP --final regalo --guias`
  (watch the left chips at y 450 against her hair/eyes).
- Montage: `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py montar anuncios/2026-12/dependienta-lote/iphone-nuevo-sin-cargador/montaje.json --clip CLIP`
- Apple price folder if needed: `anuncios/2026-12/dependienta-lote/iphone-nuevo-sin-cargador/precio-apple/`.

**2 · `asi-llega-su-pedido`** (42–69 credits) — blocked until the owner confirms cardboard box + kraft paper and
unopened Apple boxes.
- Refs, in order: ref-1, `dependienta-lote/asi-llega-su-pedido/referencias/ref-6-pack-usb-c-escala-real.png`, ref-3,
  ref-4, step-A still. Do not attach ref-2 or ref-5 (a third box would end up in the parcel).
- QC specifics: only the two boxes go into the mailer; the label stays blank; head below y ≈ 430 and box fronts above
  y 1250 (1080×1920).
- Stills: `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py fotos anuncios/2026-12/dependienta-lote/asi-llega-su-pedido/montaje.json 1 6.6 9.5 13 --clip CLIP --final regalo --guias`
- Montage: `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py montar anuncios/2026-12/dependienta-lote/asi-llega-su-pedido/montaje.json --clip CLIP`
- Apple price folder if needed: `anuncios/2026-12/dependienta-lote/asi-llega-su-pedido/precio-apple/` (the script
  says `brutos/apple`; either works, never the script folder itself).

**3 · `cable-roto-dependienta`** (42–69 credits)
- Refs, in order: ref-1, `dependienta-lote/cable-roto-dependienta/referencias/ref-6-pack-adaptador-cable-usb-c.png`,
  ref-3, ref-4, step-A still. The old cable has no reference: it must come out white, unbranded, frayed (not cut or
  burnt).
- QC specifics: «deshilachado» clear; no text/logo on the old cable; no sparks/smoke.
- Stills: `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py fotos anuncios/2026-12/dependienta-lote/cable-roto-dependienta/montaje.json 0.3 3.0 6.5 10.0 12.8 14.5 --clip CLIP --final regalo --guias`
- Montage: `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py montar anuncios/2026-12/dependienta-lote/cable-roto-dependienta/montaje.json --clip CLIP`
- Before publishing, re-check the safety sentence on
  `https://support.apple.com/es-es/guide/iphone/iph301fc905/ios` (it rate-limits with 429: wait, do not change the
  request).

**4 · `dependienta-que-cable`** (42–69 credits) — needs the owner's OK on `ref-5-caja-cable-lightning.png`.
- Refs, in order: ref-1, ref-2 (three boxes), ref-3, ref-4, ref-5, step-A still (all in
  `anuncios/2026-12/nuevo-tema/dependienta-que-cable/referencias/`).
- QC specifics: USB-C box in her right hand, Lightning in her left; Lightning box text on two lines; «Toque «Comprar».»
  ends before 13,75 s (end card from 13,75 s, as in A1).
- Stills: `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py fotos anuncios/2026-12/nuevo-tema/dependienta-que-cable/montaje.json 0 3 6 8.5 11.5 13.2 --clip CLIP --final regalo --guias`
- Montage: `taskset -c 2,3 python3 tools/montaje_dependienta_lote.py montar anuncios/2026-12/nuevo-tema/dependienta-que-cable/montaje.json --clip CLIP`
  (outputs go to `anuncios/2026-12/dependienta-lote/dependienta-que-cable/`).
- Apple price folder if needed: `anuncios/2026-12/nuevo-tema/dependienta-que-cable/precio-apple/`.

### Known gaps (not fixable from the specs)

- The tool's end card has no «Toque «Comprar»» and no «Precios con IVA» (owner decision; needs a tool change).
- The tool masters at -14 LUFS (A1 was -12,1) and writes 4:5 at 1080×1350 with no 4K file (A1 used 1440×1800 and
  2160×3840). Meta accepts both sizes.
- All subtitle times and text positions are provisional until the real clips exist.
- Nothing records whether order #1031 was served the 4:5 or the 9:16 file (most likely 4:5, from the placement rules).
