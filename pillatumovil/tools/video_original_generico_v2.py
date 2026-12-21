"""Reel «¿Genérico u original?» v2, versión VIRAL (21/12/2026): un render, dos cortes.

  organico  Reels de Instagram / TikTok (22-30 s): gancho «¿Cuál es el original?» con cuenta atrás 3-2-1, revelación,
            las 3 pistas de Apple, interrupción «¡Cuidado!», «En pillatumovil, el original: 19,99 €» y cierre con
            pregunta para comentarios («¿Usted acertó? Dígamelo en comentarios.») + firma pillatumovil.com.
  anuncio   Meta (20-28 s): el mismo cuerpo y cierre con el precio (19,99 € frente a 38,00 € en Apple, con fecha),
            el cable de regalo con 2 o 3 packs hasta el 6 de enero, envío gratis, botón pillatumovil.com y la línea legal.
            En 9:16 (1080x1920) y 4:5 (1080x1350, recorte y 90-1440 del 9:16).

Qué cambia frente a la v1 (tools/video_original_generico.py, que NO se toca: esta versión la importa como
biblioteca de dibujo, audio y tiempos): gancho en el primer segundo con movimiento inmediato, un golpe visual cada
0,8-1,5 s, frases cortas, voz más rápida (Kokoro em_alex a 1,20), golpes de zoom en las palabras clave, subtítulos
palabra a palabra con «pop», interrupción a mitad («¡CUIDADO!» sobre marfil), música procedural con caída en la
revelación y parada en el «¡Cuidado!», y el final SIN foto cruda: las cajas reales recortadas y enderezadas sobre el
fondo de la marca, igual que los estáticos (tools/anuncio_regalo_dic.py: pack_real() y cable_real()).

Uso:
  python3 video_original_generico_v2.py voz     GUION.json SALIDA_DIR      # voz de los dos cortes + tiempos (Whisper)
  python3 video_original_generico_v2.py fotos   GUION.json SALIDA_DIR CORTE T1 T2 ...
  python3 video_original_generico_v2.py video   GUION.json SALIDA_DIR      # los dos cortes, 4:5, portadas, hoja
  python3 video_original_generico_v2.py comprobar GUION.json SALIDA_DIR
  Variables: TRABAJO (temporales, fuera del repo; por defecto /tmp/video_generico_viral), HOJAS (carpeta de las hojas
  de contactos), CORTES (organico,anuncio).

Reglas que cumple por diseño: de usted; solo afirmaciones de Apple verificadas (claims.json de la v1: C01, C05) y
datos propios del producto; negativas en condicional y atribuidas a Apple; precio de Apple siempre con «precio del
<fecha>», nunca tachado ni en rojo; sin plazos ni fechas de entrega (la única fecha es «hasta el 6 de enero» del
regalo); sin etiqueta de IA; sin MFi ni «distribuidor»; sin logotipo de Apple dibujado (las cajas reales llevan su
impresión); sin otras marcas; textos y visuales clave en x 90-990, y 280-1240 y nada en x>=853 con y>=1152 (la
esquina se funde con el fondo en cada fotograma). Gratis y en local; 2 hilos como máximo.
"""
import json, math, os, re, subprocess, sys, time, functools, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import video_original_generico as v1                      # noqa: E402  (biblioteca: dibujo, audio, tiempos)
from video_original_generico import (W, H, FPS, S, Lienzo, Sprite, fuente, ancho, conector, telefono, bateria,  # noqa: E402
                                     check, equis, aviso, caja_oro, ficha, destellos, precio_grande, brillo_contorno,
                                     lazo, caja_pts, registra, cl, pr, eo, eio, back, lerp, mezcla, alpha,
                                     NOCHE, ORO, ORO_T, ORO_OSC, MARFIL, GRIS, GRIS_CL, TINTA, ROJO, FRIO, GRIS_OFF)

REPO = os.path.dirname(HERE)
TRABAJO = os.environ.get('TRABAJO') or '/tmp/video_generico_viral'
VELOCIDAD = 1.20
PAUSA_LINEA = 0.20
VOZ_OFFSET = v1.VOZ_OFFSET                       # la voz empieza a los 0,12 s (lo usa hacer_tiempos de la v1)
COLA = {'organico': 1.75, 'anuncio': 1.70}        # segundos tras la última palabra
APPLE_FECHA = '21/12/2026'
CORTES = ('organico', 'anuncio')
PRONUNCIA = [('Apple', 'Ápel'), ('Lightning', 'láitnin'), ('iPhone', 'áifon'), ('pillatumovil', 'Pillatumóvil'),
             ('B!', 'be!')]
# QA 21/12: arreglos sobre los fonemas. «En Apple» sin acento en «En» salía «Napple» (Whisper oía «Napple»/«Apple»).
FONEMAS = [(r'^en ˈapel', 'ˈen ˈapel')]


def corta_cola(a, sr, palabra):
    """QA 21/12: quita la «cola» que Kokoro deja tras una palabra suelta. Tras la -s final añade una vocal sorda
    («Dos.» sonaba «dose»: Whisper oía «doce», también en la mezcla) y tras «Uno.» un soplo («unos»). Corta al
    acabar la -s (o 30 ms después de la última vocal) con un fundido de 14 ms."""
    n = int(0.005 * sr); k = len(a) // n
    fr = a[:k * n].reshape(k, n)
    db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9); db -= db.max()
    zc = (np.abs(np.diff(np.sign(fr), axis=1)) > 0).mean(1)
    fric = (zc > 0.3) & (db > -35)
    if palabra.rstrip('.,!?').endswith('s') and fric.any():
        corte = (int(np.where(fric)[0][-1]) + 1) * n + int(0.012 * sr)
    else:
        voz = np.where((db > -16) & (zc <= 0.3))[0]
        if not len(voz): return a
        corte = (int(voz[-1]) + 1) * n + int(0.03 * sr)
    b = a[:min(len(a), corte)].copy(); f = int(0.014 * sr); b[-f:] *= np.linspace(1, 0, f) ** 1.5
    return b


# ================================================================ VOZ (Kokoro) + TIEMPOS (faster-whisper de la v1)
def lineas_corte(g, corte):
    return [l for l in g['voice_lines'] if l['corte'] in ('ambos', corte)]


def guion_corte(g, corte):
    """Guion con el formato de la v1 (text_voice por línea) para reutilizar v1.hacer_tiempos."""
    ls = []
    for l in lineas_corte(g, corte):
        d = dict(l); d['text_voice'] = ' '.join(f for f, _ in l['frases']); ls.append(d)
    return dict(g, voice_lines=ls)


def hacer_voz(g, modelos=None, voz='em_alex', vel=VELOCIDAD):
    import soundfile as sf, warnings
    warnings.filterwarnings('ignore')
    from kokoro_onnx import Kokoro
    md = v1.modelos_dir(modelos)
    k = Kokoro(os.path.join(md, 'kokoro-v1.0.onnx'), os.path.join(md, 'voices-v1.0.bin'))
    cache = {}

    def frase(txt, cola=False):
        if (txt, cola) not in cache:
            t = txt
            for a, b in PRONUNCIA: t = t.replace(a, b)
            fon = k.tokenizer.phonemize(t, 'es')
            fon = re.sub(r'^(\W*)f', r'\1ff', fon)            # «f» inicial más larga (si no, suena a «p»)
            fon = re.sub(r'^(\W*)s(?!s)', r'\1ss', fon)       # QA 21/12: «s» inicial doble (en la frase larga de L07
            for a, b in FONEMAS: fon = re.sub(a, b, fon)      # Kokoro se comía la «s»: «egún Apple»)
            audio, sr = k.create(fon, voice=voz, speed=vel, lang='es', is_phonemes=True)
            audio = v1.recorta(audio.astype(np.float32), sr)
            if cola: audio = corta_cola(audio, sr, txt)
            audio *= 0.12 / max(float(np.sqrt(np.mean(audio ** 2))), 1e-4)
            cache[(txt, cola)] = (audio, sr, fon)
        return cache[(txt, cola)]

    info_cortes = {}
    for corte in CORTES:
        sr = 24000; pista = []; pos = 0.0; lineas = []
        for i, l in enumerate(lineas_corte(g, corte)):
            if i:
                p = l.get('pausa_antes', PAUSA_LINEA); pista.append(np.zeros(int(p * sr), np.float32)); pos += p
            ini = pos; trozos = []
            for nf, (txt, pausa) in enumerate(l['frases']):
                audio, sr, fon = frase(txt, bool(l.get('corta_cola')))
                pista.append(audio); pos += len(audio) / sr
                trozos.append({'texto': txt, 'fonemas': fon, 'ini': round(pos - len(audio) / sr, 3), 'fin': round(pos, 3)})
                if nf < len(l['frases']) - 1:
                    pista.append(np.zeros(int(pausa * sr), np.float32)); pos += pausa
            lineas.append({'id': l['id'], 'ini': round(ini, 3), 'fin': round(pos, 3), 'frases': trozos})
        bruto = np.concatenate(pista) * 0.5
        out = os.path.join(TRABAJO, corte); os.makedirs(os.path.join(out, 'voz'), exist_ok=True)
        crudo = os.path.join(out, 'voz', 'voz_kokoro_24k.wav'); sf.write(crudo, bruto, sr, subtype='PCM_24')
        final = os.path.join(out, 'voz', 'voz.wav'); tmp = final + '.tmp.wav'
        # narrador con más pegada que la v1: más presencia y compresión algo más firme; ganancia FIJA (sin loudnorm
        # dinámico) para que el cuerpo suene idéntico en los dos cortes
        cadena = ('highpass=f=85,equalizer=f=230:t=q:w=1.1:g=-2.5,equalizer=f=3000:t=q:w=1.2:g=3.0,'
                  'equalizer=f=6500:t=q:w=1.5:g=1.5,acompressor=threshold=-24dB:ratio=3.2:attack=4:release=90:makeup=2,'
                  'aresample=48000')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-i', crudo, '-af', cadena, '-ar', '48000',
                        '-ac', '1', '-c:a', 'pcm_s24le', tmp], check=True)
        info_cortes[corte] = (tmp, final, lineas)
    # una sola ganancia (la del corte anuncio) para los dos: -16 LUFS
    i_ref, _, _ = v1.medir(info_cortes['anuncio'][0])
    gan = 10 ** ((-16.0 - i_ref) / 20)
    res = {}
    for corte, (tmp, final, lineas) in info_cortes.items():
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', f'volume={gan:.5f}', '-c:a', 'pcm_s24le', final], check=True)
        os.remove(tmp)
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', final],
                                   capture_output=True, text=True).stdout)
        info = {'tts': f'Kokoro v1.0 (onnx) voz {voz}, lang es, velocidad {vel}', 'duracion': round(dur, 3), 'lineas': lineas}
        json.dump(info, open(os.path.join(TRABAJO, corte, 'voz', 'lineas.json'), 'w'), ensure_ascii=False, indent=1)
        print(f'voz {corte}: {dur:.2f} s ({v1.medir(final)[0]:.1f} LUFS)')
        res[corte] = info
    return res


def hacer_tiempos(g):
    """Tiempos palabra a palabra con Whisper (v1.hacer_tiempos) y, encima, el arranque EXACTO de cada frase: cada
    frase se sintetiza aparte, así que se sabe al milisegundo dónde empieza; la primera palabra de cada frase se fija
    ahí (Whisper a veces se come una palabra suelta, como «¡Cuidado!», y corre las demás)."""
    for corte in CORTES:
        print(f'tiempos {corte}:')
        gc = guion_corte(g, corte); out = os.path.join(TRABAJO, corte)
        v1.hacer_tiempos(gc, out)
        info = json.load(open(os.path.join(out, 'voz', 'lineas.json')))
        tj_p = os.path.join(out, 'voz', 'tiempos.json'); tj = json.load(open(tj_p))
        for l, li, lt in zip(gc['voice_lines'], info['lineas'], tj['lineas']):
            toks = v1.tokens_linea(l)                      # [(texto en pantalla, [palabras dichas])]
            k = 0; consumidas = 0
            for fr in li['frases']:
                n_pal = len(fr['texto'].split())
                if k < len(toks):
                    p0 = lt['palabras'][k]; t_ok = round(fr['ini'] + VOZ_OFFSET, 3)
                    if abs(p0['t0'] - t_ok) > 0.04:
                        print(f"  {l['id']}: «{p0['txt']}» {p0['t0']:.3f} -> {t_ok:.3f} (inicio real de la frase)")
                    p0['t0'] = t_ok; p0['t1'] = max(p0['t1'], t_ok + 0.06)
                    if k > 0: lt['palabras'][k - 1]['t1'] = min(lt['palabras'][k - 1]['t1'], round(fr['ini'] - 0.0 + VOZ_OFFSET, 3))
                    for j in range(k + 1, len(lt['palabras'])):          # orden estricto tras el ajuste
                        lt['palabras'][j]['t0'] = max(lt['palabras'][j]['t0'], lt['palabras'][j - 1]['t0'] + 0.04)
                # avanzar tantos tokens como palabras dichas tenga la frase
                while k < len(toks) and consumidas + len(toks[k][1]) <= n_pal:
                    consumidas += len(toks[k][1]); k += 1
                consumidas = 0
            aplica_inicios(l, li, lt, toks)
        json.dump(tj, open(tj_p, 'w'), ensure_ascii=False, indent=1)


def aplica_inicios(l, li, lt, toks):
    """QA 21/12: Whisper (con o sin pista) coloca el inicio de algunas palabras hasta 0,2 s antes o después (p. ej.
    «Apple,» de L07 0,21 s antes; «packs,» 0,12 s antes; «38,00 €» 0,15 s tarde). Por eso cada línea del guion lleva
    `inicios`: el arranque de cada palabra dicha, medido a mano en la forma de onda y el espectro (cierre de las
    oclusivas, arranque de las fricativas, cambio de vocal), en segundos desde el inicio de cada frase. Kokoro es
    determinista: solo se aplica si los fonemas y la duración de la frase son los mismos con los que se midió; si no,
    avisa y se queda con los tiempos de Whisper (hay que volver a medir)."""
    man = l.get('inicios')
    if not man: return
    frs = li['frases']
    ok = len(man) == len(frs) and all(
        m['fonemas'] == fr['fonemas'] and abs(m['dur'] - (fr['fin'] - fr['ini'])) < 0.006 and len(m['t']) == len(fr['texto'].split())
        for m, fr in zip(man, frs))
    if not ok:
        print(f"  AVISO {l['id']}: la voz ha cambiado; los `inicios` medidos a mano ya no valen (se usan los de Whisper)")
        return
    ons = [round(fr['ini'] + VOZ_OFFSET + x, 3) for m, fr in zip(man, frs) for x in m['t']]
    if sum(len(vs) for _, vs in toks) != len(ons):
        print(f"  AVISO {l['id']}: las palabras dichas no casan con los subtítulos; se usan los tiempos de Whisper"); return
    j = 0; pals = lt['palabras']
    for ti, (_, vs) in enumerate(toks):
        if abs(pals[ti]['t0'] - ons[j]) > 0.08:
            print(f"  {l['id']}: «{pals[ti]['txt']}» {pals[ti]['t0']:.3f} -> {ons[j]:.3f} (medido)")
        pals[ti]['t0'] = ons[j]; j += len(vs)
    for ti, p in enumerate(pals):
        p['t1'] = round(pals[ti + 1]['t0'] if ti + 1 < len(pals) else frs[-1]['fin'] + VOZ_OFFSET, 3)


# ================================================================ TIEMPOS DE ESCENA
class Corte:
    """Tiempos de un corte: T['L04'] -> v1.Linea (w(i) = inicio de la palabra i, en s del vídeo)."""
    def __init__(self, g, corte):
        self.g = g; self.corte = corte
        tj = json.load(open(os.path.join(TRABAJO, corte, 'voz', 'tiempos.json')))
        self.ls = [v1.Linea(d) for d in tj['lineas']]
        self.T = {l.id.split('_')[0]: l for l in self.ls}
        self.lineas_g = {l['id']: l for l in lineas_corte(g, corte)}
        self.fin_voz = self.ls[-1].fin
        self.dur = round(self.fin_voz + COLA[corte], 2)
        self.nf = int(round(self.dur * FPS))


def golpe(t, t0, sube=0.05, baja=0.16):
    """Golpe 0 -> 1 -> 0: sube en `sube` s y cae exponencialmente."""
    if t < t0: return 0.0
    d = t - t0
    return eo(d / sube) if d < sube else math.exp(-(d - sube) / baja)


def flota(t, fase, amp=3.0, f=0.45): return amp * math.sin(2 * math.pi * f * t + fase)


# ================================================================ PRODUCTO REAL (los mismos recortes que los estáticos)
_EST = {}
def est():
    """tools/anuncio_regalo_dic.py: cajas reales enderezadas (pack_real) y cable de regalo (cable_real)."""
    if 'm' not in _EST:
        import anuncio_regalo_dic as m; _EST['m'] = m
    return _EST['m']


def _con_suelo(im, apoyos, reflejo, key):
    """Sprite (2x) con sombra de contacto y reflejo suave en el suelo; ancla en el centro de la base."""
    w, h = im.size; pad = int(36 * S); rh = int(h * 0.20)
    base = Image.new('RGBA', (w + 2 * pad, h + rh + 2 * pad), (0, 0, 0, 0))
    som = Image.new('L', base.size, 0); d = ImageDraw.Draw(som)
    for a0, a1 in apoyos:
        d.rectangle([pad + a0 + 0.03 * (a1 - a0), pad + h - 6, pad + a1 - 0.03 * (a1 - a0), pad + h + 4], fill=255)
    som = Image.composite(som.filter(ImageFilter.GaussianBlur(5 * S)).point(lambda v: int(v * 0.85)),
                          som.filter(ImageFilter.GaussianBlur(16 * S)).point(lambda v: int(v * 0.6)),
                          som.filter(ImageFilter.GaussianBlur(5 * S)).point(lambda v: 255 if v > 30 else 0))
    capa = Image.new('RGBA', base.size, (0, 2, 8, 0)); capa.putalpha(som); base.alpha_composite(capa)
    if reflejo:
        ref = im.transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, w, rh))
        fade = (np.clip(1 - np.arange(rh, dtype=np.float32) / rh, 0, 1) ** 1.8 * reflejo)[:, None]
        a_ = (np.asarray(ref.getchannel('A'), np.float32) * fade).astype(np.uint8)
        ref.putalpha(Image.fromarray(a_)); ref = ref.filter(ImageFilter.GaussianBlur(1.5 * S))
        base.alpha_composite(ref, (pad, pad + h + 2))
    base.alpha_composite(im, (pad, pad))
    sp = Sprite(base, pad + w / 2, pad + h, {'cuerpo': (-w / 2 / S, -h / S, w / 2 / S, 0)})
    return registra(key, sp)


@functools.lru_cache(maxsize=8)
def pack_sprite(ancho1x, reflejo=0.13):
    pk, cajas = est().pack_real()
    w2 = int(round(ancho1x * S)); esc = w2 / pk.shape[1]; h2 = int(round(pk.shape[0] * esc))
    r = est()._escalar(pk, w2, h2)
    im = Image.fromarray(np.dstack([np.clip(r[..., :3], 0, 255), np.clip(r[..., 3:] * 255, 0, 255)]).astype(np.uint8), 'RGBA')
    return _con_suelo(im, [(int(a0 * esc), int(a1 * esc)) for a0, a1, _ in cajas], reflejo, ('pack', ancho1x))


@functools.lru_cache(maxsize=8)
def cable_sprite(ancho1x):
    c = est().cable_real()
    w2 = int(round(ancho1x * S)); h2 = int(round(c.shape[0] * w2 / c.shape[1]))
    r = est()._escalar(c, w2, h2)
    im = Image.fromarray(np.dstack([np.clip(r[..., :3], 0, 255), np.clip(r[..., 3:] * 255, 0, 255)]).astype(np.uint8), 'RGBA')
    return _con_suelo(im, [(int(0.15 * w2), int(0.85 * w2))], 0.0, ('cable', ancho1x))


# ================================================================ DIBUJO: piezas nuevas
CLAVES = []          # (fase, caja 1x) de los visuales clave pegados (producto real), para comprobar la zona segura
FASE = {'f': 'mundo'}


def pega_clave(lz, sp, x, y, a=1.0, ex=1.0):
    lz.pega(sp, x, y, a=a, ex=ex)
    if a > 0.05 and 'cuerpo' in sp.p:
        b = sp.p['cuerpo']; CLAVES.append((FASE['f'], (x + b[0] * ex, y + b[1] * ex, x + b[2] * ex, y + b[3] * ex)))


def palabras_pop(lz, cx, y, palabras, size, t, fam='U', wght=800, a=1.0, pop=0.18):
    """Línea centrada; cada palabra (txt, color, t_golpe|None) crece un poco cuando se dice. y = línea base."""
    f = fuente(fam, size, wght); esp = ancho(' ', f) * 1.1
    ks = [1 + pop * (golpe(t, tp) if tp is not None else 0) for _, _, tp in palabras]
    ws = [ancho(p[0], f) * k for p, k in zip(palabras, ks)]      # la palabra que late empuja a sus vecinas
    x = cx - (sum(ws) + esp * (len(ws) - 1)) / 2
    for (txt, col, tp), w, k in zip(palabras, ws, ks):
        lz.texto(x + w / 2, y, txt, fuente(fam, round(size * k * 2) / 2, wght), col, a=a, anchor='ms')
        x += w + esp


def texto_pop(lz, x, y, txt, size, t, t0, col=MARFIL, fam='U', wght=800, a=1.0, desde=1.5, anchor='mm'):
    """Texto que entra con golpe de escala (desde -> 1, con rebote)."""
    p = pr(t, t0, 0.22)
    if p <= 0: return
    k = lerp(desde, 1.0, back(p))
    lz.texto(x, y, txt, fuente(fam, round(size * k * 2) / 2, wght), col, a=a * eo(min(1.0, p * 2.5)), anchor=anchor)


def etiqueta_letra(lz, x, y, letra, estado, a=1.0, e=1.0):
    """Círculo «A» / «B». estado: 0 neutro, 1 original (oro), -1 falso (gris)."""
    if a <= 0.004: return
    r = 34 * e
    if estado > 0: fondo, col, borde = ORO, NOCHE, ORO_T
    elif estado < 0: fondo, col, borde = GRIS_OFF, GRIS_CL, GRIS
    else: fondo, col, borde = TINTA, MARFIL, MARFIL
    lz.circulo(x, y, r, fill=fondo, borde=borde, grosor=3, a=a)
    lz.texto(x, y + 2 * e, letra, fuente('U', round(38 * e * 2) / 2, 800), col, a=a, anchor='mm')


def anillo(lz, cx, cy, r, frac, a=1.0, g=8):
    if a <= 0.004: return
    lz.circulo(cx, cy, r + 10, fill=alpha(NOCHE, 235), a=a)
    lz.d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], 0, 360, fill=alpha(GRIS_OFF, 255 * a), width=int(g * S))
    if frac > 0.002:
        lz.d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], -90, -90 + 360 * frac,
                 fill=alpha(ORO, 255 * a), width=int(g * S))


def barrido(lz, sp, x, y, nombre, u, fuerza=0.85, e=1.0):
    """Reflejo que cruza la zona `nombre` del sprite pegado en (x, y) (solo sobre el propio objeto)."""
    if not (0 < u < 1): return
    x0, y0, x1, y1 = caja_pts(sp, nombre, x, y, e)
    sx0, sy0 = int((x0 - x) * S + sp.ax), int((y0 - y) * S + sp.ay)
    sx1, sy1 = int((x1 - x) * S + sp.ax), int((y1 - y) * S + sp.ay)
    if sx1 - sx0 < 4 or sy1 - sy0 < 4: return
    m = np.asarray(sp.a.crop((sx0, sy0, sx1, sy1)), np.float32) / 255
    h, w = m.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    pos = lerp(-0.4 * w, 1.4 * w + 0.5 * h, eio(u))
    band = np.clip(1 - np.abs(xx + 0.5 * yy - pos) / (0.16 * w + 4), 0, 1) ** 1.5
    mm = Image.fromarray((m * band * 255 * fuerza).astype(np.uint8))
    lz.im.paste((255, 255, 255), (int(round(x * S - sp.ax)) + sx0, int(round(y * S - sp.ay)) + sy0), mm)


def icono_regalo(lz, x, y, s, col, a=1.0):
    """Regalo (caja con lazo) en un cuadrado de lado s con esquina superior izquierda en (x, y)."""
    if a <= 0.004: return
    k = s / 40
    lz.rrect(x + 1 * k, y + 12 * k, x + 39 * k, y + 20 * k, 2 * k, fill=col, a=a)
    lz.rrect(x + 4 * k, y + 22 * k, x + 36 * k, y + 39 * k, 2 * k, fill=col, a=a)
    lz.circulo(x + 14 * k, y + 7 * k, 5.5 * k, borde=col, grosor=3.0 * k, a=a)
    lz.circulo(x + 26 * k, y + 7 * k, 5.5 * k, borde=col, grosor=3.0 * k, a=a)


def bocadillo(lz, cx, cy, w, h, t, a=1.0, e=1.0, puntos=True):
    """Bocadillo de comentario (borde oro) con tres puntos «escribiendo»."""
    if a <= 0.004: return
    w, h = w * e, h * e
    x0, y0 = cx - w / 2, cy - h / 2
    cola = [(cx - w * 0.22, y0 + h - 4), (cx - w * 0.30, y0 + h + 30 * e), (cx - w * 0.04, y0 + h - 4)]
    lz.d.polygon([(px * S, py * S) for px, py in cola], fill=alpha(ORO, 255 * a))
    lz.rrect(x0, y0, x0 + w, y0 + h, h * 0.34, fill=ORO, a=a)
    lz.rrect(x0 + 5 * e, y0 + 5 * e, x0 + w - 5 * e, y0 + h - 5 * e, h * 0.30, fill=TINTA, a=a)
    lz.d.polygon([((cx - w * 0.22 + 7 * e) * S, (y0 + h - 9 * e) * S), ((cx - w * 0.27) * S, (y0 + h + 17 * e) * S),
                  ((cx - w * 0.07) * S, (y0 + h - 9 * e) * S)], fill=alpha(TINTA, 255 * a))
    if puntos:
        for i in range(3):
            fase = (t * 2.2 - i * 0.22) % 1.0
            sube = 7 * e * max(0.0, math.sin(math.pi * min(1.0, fase * 2.2)))
            lz.circulo(cx + (i - 1) * 30 * e, cy - sube, 9 * e, fill=MARFIL, a=a * (0.55 + 0.45 * (sube > 0.5)))


def boton(lz, cx, cy, txt, t, t_pul=None, a=1.0, size=32):
    if a <= 0.004: return (0, 0, 0, 0)
    pul = 0.0
    if t_pul is not None and t >= t_pul:
        tau = t - t_pul
        if tau < 0.9: pul = 0.05 * abs(math.sin(math.pi * tau / 0.45))
    fb = fuente('U', size, 700); wb = ancho(txt, fb) + 96; hb = 62; k = 1 + pul
    lz.rrect(cx - wb / 2 * k, cy - hb / 2 * k, cx + wb / 2 * k, cy + hb / 2 * k, hb / 2 * k, fill=ORO, a=a)
    lz.texto(cx, cy + 1, txt, fuente('U', round(size * k * 2) / 2, 700), NOCHE, a=a, anchor='mm')
    return (cx - wb / 2 * k, cy - hb / 2 * k, cx + wb / 2 * k, cy + hb / 2 * k)


def legal(lz, y, a=1.0):
    f = fuente('A', 25, 500); txt = 'Tienda online independiente, no afiliada a Apple Inc.'
    w = ancho(txt, f); cx = min(540, 846 - w / 2)          # dentro de x 90-846 (columna de iconos a partir de 853)
    lz.texto(cx, y, txt, f, GRIS, a=a, anchor='mm')


def funde_abajo(lz, bg, y0, y1):
    """Funde con el fondo todo lo dibujado por debajo de y0 (rampa hasta y1): los cables «se pierden» en la noche."""
    Y0, Y1 = int(y0 * S), int(y1 * S)
    rampa = (np.clip((np.arange(H * S - Y0, dtype=np.float32) - 0) / max(1, Y1 - Y0), 0, 1) * 255).astype(np.uint8)
    m = Image.fromarray(np.repeat(rampa[:, None], W * S, axis=1))
    lz.im.paste(bg.crop((0, Y0, W * S, H * S)), (0, Y0), m)


def pastilla_pop(lz, cx, cy, txt, size, t, t0, fondo=ORO, col=NOCHE, fam='U', wght=800, a=1.0, padx=26, desde=1.4):
    p = pr(t, t0, 0.22)
    if p <= 0 or a <= 0.004: return
    k = lerp(desde, 1.0, back(p)); aa = a * eo(min(1.0, p * 2.5))
    f = fuente(fam, round(size * k * 2) / 2, wght); w = ancho(txt, f) + 2 * padx * k; h = size * 1.62 * k
    lz.rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, h / 2, fill=fondo, a=aa)
    lz.texto(cx, cy + size * 0.04 * k, txt, f, col, a=aa, anchor='mm')


# ================================================================ ESCENAS
# fase 'mundo': objetos (les afecta la cámara: golpes de zoom y empuje); fase 'ui': rótulos, fichas, títulos (nítidos,
# sin escalar; se colocan con C.cam_pt para seguir a los objetos).
XA0, XB0, YT0, E0 = 335, 725, 690, 1.15          # gancho: A (falso) a la izquierda, B (original) a la derecha
XA1, XB1, YT1, E1 = 385, 695, 656, 1.40          # detalles: las dos puntas grandes (QA 21/12: 16 px más abajo,
                                                  # la punta suelta del falso casi tocaba el rótulo FALSO)
Y_ETQ = 548                                       # rótulos FALSO / ORIGINAL
Y_FICHA = 1004


def q8(v): return round(v * 8) / 8


def _det_tiempos(C):
    T = C.T; L4, L5, L6 = T['L04'], T['L05'], T['L06']
    # (instante, lado, texto de la ficha, zona del recuadro dorado, detalle)
    fichas = [(L4.w(3), 'B', 'Una sola pieza', 'pieza', 0), (L4.w(7), 'A', 'Varias piezas', 'junta', 0),
              (L5.w(1), 'B', 'Liso', 'punta', 1), (L5.w(3), 'A', 'Áspero', 'punta', 1),
              (L6.w(1), 'B', 'Contactos redondeados', 'contactos', 2), (L6.w(4), 'A', 'Contactos cuadrados', 'contactos', 2)]
    ini_det = [L4.w(2) - 0.05, L5.ini - 0.04, L6.ini - 0.04]
    return fichas, ini_det


def _actividad(t, C):
    T = C.T; L4, L5, L6 = T['L04'], T['L05'], T['L06']
    obj = {None: (1.0, 1.0), 'B': (0.38, 1.0), 'A': (1.0, 0.38)}
    cur = obj[None]
    for tb, who in ((L4.w(2), 'B'), (L4.w(6), 'A'), (L5.w(0), 'B'), (L5.w(2), 'A'), (L6.w(0), 'B'), (L6.w(3), 'A')):
        e = eio(pr(t, tb - 0.07, 0.16))
        if e <= 0: break
        cur = (lerp(cur[0], obj[who][0], e), lerp(cur[1], obj[who][1], e))
    return cur


def _estado_falso(t, C):
    T = C.T
    p = pr(t, T['L04'].w(7) - 0.03, 0.30)
    desp = min(1.25, back(p, 1.7)) if p > 0 else 0.0
    asp = eo(pr(t, T['L05'].w(3) - 0.03, 0.30))
    return q8(desp), q8(asp)


def _geo_conectores(t, C):
    """Posiciones (mundo) de A y B: entrada inmediata, cuenta atrás, revelación y empuje hacia los detalles."""
    T = C.T; L2, L3, L4 = T['L02'], T['L03'], T['L04']
    t_det = L4.ini - 0.06
    m = eio(pr(t, t_det, 0.40))
    ent = back(pr(t, -0.17, 0.5), 1.2); oy = (1 - ent) * 190
    beats = [(L2.w(0), 'A'), (L2.w(1), 'B'), (L2.w(2), 'AB')]
    sA = max([golpe(t, tb, 0.05, 0.30) for tb, w in beats if 'A' in w] + [0]) * (1 - m)
    sB = max([golpe(t, tb, 0.05, 0.30) for tb, w in beats if 'B' in w] + [0]) * (1 - m)
    E = lerp(E0, E1, m)
    ya = lerp(YT0, YT1, m) + oy - 16 * sA + flota(t, 0, 2.5) * (1 - m)
    yb = lerp(YT0, YT1, m) + oy - 16 * sB + flota(t, 1.6, 2.5) * (1 - m)
    return dict(m=m, E=E, xa=lerp(XA0, XA1, m), xb=lerp(XB0, XB1, m), ya=ya, yb=yb, sA=sA, sB=sB, t_det=t_det)


def esc_conectores(lz, t, C, fase):
    T = C.T; L1, L2, L3, L4, L5, L6 = (T[k] for k in ('L01', 'L02', 'L03', 'L04', 'L05', 'L06'))
    G = _geo_conectores(t, C); m = G['m']; E = G['E']
    t_rev = L3.w(2); rev = eo(pr(t, t_rev - 0.03, 0.2))
    desp, asp = _estado_falso(t, C)
    fichas, ini_det = _det_tiempos(C)
    if t < G['t_det']:
        aA = 1 - 0.52 * rev; aB = 1.0
    else:
        fa, fb = _actividad(t, C); vuelta = eo(pr(t, G['t_det'], 0.3))
        aA = lerp(0.48, fa, vuelta); aB = fb
    if fase == 'mundo':
        if m < 1:
            sA_, sB_ = conector('L', 'gen', E0), conector('L', 'orig', E0)
        if m > 0:
            sA_, sB_ = conector('L', 'gen', E1, 1150, desp, asp), conector('L', 'orig', E1)
        ex = E / (E1 if m > 0 else E0)
        for x, y, s in ((G['xa'], G['ya'], G['sA']), (G['xb'], G['yb'], G['sB'])):
            if s > 0.01: lz.resplandor(x, y + 150 * E / E0, 170, 270, ORO_T, a=0.42 * s)
        # filo dorado del original desde la revelación (y en «Original:» de cada detalle)
        brillo = rev * (1 - m) + m * aB * 0.55
        if brillo > 0.01: lz.pega(brillo_contorno(sB_.key, ORO[:3], 10, 1.5), G['xb'], G['yb'], a=0.85 * brillo, ex=ex)
        lz.pega(sA_, G['xa'], G['ya'], a=aA, ex=ex)
        lz.pega(sB_, G['xb'], G['yb'], a=aB, ex=ex)
        if rev > 0 and m < 1: destellos(lz, G['xb'], G['yb'] + 60, pr(t, t_rev, 0.7), n=14, radio=230)
        if m > 0:
            # reflejo que cruza la punta del original en «liso»
            barrido(lz, sB_, G['xb'], G['yb'], 'punta', pr(t, L5.w(1) - 0.06, 0.5), e=ex)
            # recuadros dorados sobre la zona de la que se habla
            for i, (ton, lado, txt, zona, det) in enumerate(fichas):
                fin = fichas[i + 1][0] if i + 1 < len(fichas) else L6.fin + 0.4
                if not (ton - 0.05 <= t < fin + 0.15): continue
                sp, x, y = (sA_, G['xa'], G['ya']) if lado == 'A' else (sB_, G['xb'], G['yb'])
                b = caja_pts(sp, zona, x, y, ex); pad = 10 if zona != 'pieza' else 14
                a_ = eo(pr(t, ton - 0.05, 0.16)) * (1 - eo(pr(t, fin, 0.15)))
                caja_oro(lz, b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad, a=a_)
        return
    # ---------------- ui
    # título del gancho: ya legible en el fotograma 1 (miniatura); cada palabra late cuando se dice
    sal = eo(pr(t, L3.ini - 0.06, 0.16))
    if sal < 1:
        a = 1 - sal; dy = -14 * sal
        palabras_pop(lz, 540, 382 + dy, [('¿CUÁL', MARFIL, L1.w(0)), ('ES', MARFIL, L1.w(1)), ('EL', MARFIL, L1.w(2))], 72, t, a=a,
                     pop=0.12)
        palabras_pop(lz, 540, 466 + dy, [('ORIGINAL?', ORO_T, L1.w(3))], 72, t, a=a, pop=0.16)
        # ¡ADIVINE! + cuenta atrás
        ca = 1 - eo(pr(t, t_rev - 0.10, 0.14))
        pastilla_pop(lz, 540, 540, '¡ADIVINE!', 34, t, L1.fin - 0.10, a=ca)
        beats = [L2.w(0), L2.w(1), L2.w(2)]
        if t >= beats[0] - 0.08 and ca > 0:
            i = max(k for k, b in enumerate(beats) if t >= b - 0.08) if t >= beats[0] - 0.08 else 0
            sig = beats[i + 1] if i + 1 < 3 else t_rev
            frac = 1 - cl((t - beats[i]) / max(0.2, sig - beats[i]))
            ap = eo(pr(t, beats[0] - 0.10, 0.12)) * ca
            cx, cy = 540, 830
            anillo(lz, cx, cy, 58, frac, a=ap)
            texto_pop(lz, cx, cy + 3, '321'[i], 72, t, beats[i] - 0.02, col=ORO_T if i == 2 else MARFIL, a=ap, desde=1.7)
    # letras A / B (gancho) -> rótulos FALSO / ORIGINAL (desde la revelación)
    for x, y, letra in ((G['xa'], G['ya'], 'A'), (G['xb'], G['yb'], 'B')):
        X, Y = C.cam_pt(x, y - 68)
        est_ = (1 if letra == 'B' else -1) if t >= t_rev else 0
        etiqueta_letra(lz, X, Y, letra, est_, a=(1 - eo(pr(t, G['t_det'], 0.14))) * eo(pr(t, -0.2, 0.3)),
                       e=1 + 0.25 * golpe(t, t_rev) * (letra == 'B'))
    if t >= t_rev - 0.02:
        for x, txt, col, lado in ((G['xa'], 'FALSO', GRIS_CL, 'A'), (G['xb'], 'ORIGINAL', ORO_T, 'B')):
            X, _ = C.cam_pt(x, 0)
            a_ = (aA if lado == 'A' else aB) if m > 0 else 1.0
            texto_pop(lz, X, lerp(534, Y_ETQ, m), txt, 40, t, t_rev + (0.0 if lado == 'B' else 0.10), col=col,
                      a=max(0.55, a_), desde=1.8)
    if m <= 0: return
    # cabecera de los detalles: SEGÚN APPLE · n/3 + barra de progreso
    ah = eo(pr(t, L4.ini - 0.04, 0.2))
    n = sum(1 for d in ini_det if t >= d)
    f = fuente('A', 30, 760)
    txt = 'SEGÚN APPLE' + (f' · {n}/3' if n else '')
    lz.texto(540, 468, txt, f, ORO_T, a=ah, anchor='mm')
    for k in range(3):
        x0 = 540 - (3 * 70 + 2 * 12) / 2 + k * 82
        lz.rrect(x0, 500, x0 + 70, 508, 4, fill=GRIS_OFF, a=ah)
        ll = eo(pr(t, ini_det[k], 0.25))
        if ll > 0: lz.rrect(x0, 500, x0 + 70 * ll, 508, 4, fill=ORO, a=ah)
    # fichas de cada detalle (las del detalle anterior salen al empezar el siguiente)
    f30 = 30
    for i, (ton, lado, txt, zona, det) in enumerate(fichas):
        fin = ini_det[det + 1] if det + 1 < 3 else 1e9
        ce = eo(pr(t, ton - 0.02, 0.20)) * (1 - eo(pr(t, fin - 0.02, 0.12)))
        if ce <= 0.004: continue
        x = G['xa'] if lado == 'A' else G['xb']
        X, Y = C.cam_pt(x, Y_FICHA)
        fw = ancho(txt, fuente('A', f30, 650)) + 2 * 16 + f30 * 1.62 * 0.62 + 10
        X = max(96 + fw / 2, min(984 - fw / 2, X))
        if lado == 'A': X = min(X, 520 - fw / 2)          # QA 21/12: 40 px entre las dos fichas (antes 16)
        else: X = max(X, 560 + fw / 2)
        k = 1 + 0.10 * golpe(t, ton, 0.04, 0.12)
        ficha(lz, X, Y + 14 * (1 - ce), txt, round(f30 * k * 2) / 2, a=ce, icono='check' if lado == 'B' else 'equis',
              borde=ORO if lado == 'B' else GRIS, wght=650, padx=16)


PALABRA_ALTO = '¡CUIDADO!'      # la interrupción (la v2 probó «¡OJO!», pero el TTS lo dice poco claro: Whisper oía «dojo»)


@functools.lru_cache(maxsize=1)
def _talla_alto():
    """Tamaño de la palabra de la interrupción: con el golpe (x1,3) y la sacudida cabe en x 120-960."""
    size = 240
    while ancho(PALABRA_ALTO, fuente('U', size, 800)) * 1.3 + 2 * 16 > 840: size -= 2
    return size


def esc_ojo(lz, t, C, fase):
    """Interrupción a mitad: «¡CUIDADO!» enorme sobre marfil (0,5 s) y después el aviso de Apple sobre el Lightning falso."""
    L7 = C.T['L07']; t0 = L7.ini - 0.03; t_osc = L7.w(1) - 0.12
    if t < t_osc:
        if fase == 'mundo':
            lz.im.paste(MARFIL[:3], (0, 0, W * S, H * S))
            d = t - t0
            sx = 15 * math.exp(-d / 0.13) * math.sin(2 * math.pi * 21 * d)
            sy = 9 * math.exp(-d / 0.13) * math.cos(2 * math.pi * 17 * d)
            k = lerp(1.3, 1.0, back(pr(t, t0, 0.20), 1.4))
            lz.texto(540 + sx, 770 + sy, PALABRA_ALTO, fuente('U', round(_talla_alto() * k * 2) / 2, 800), NOCHE, anchor='mm')
            b = eo(pr(t, t0 + 0.08, 0.25))
            lz.rrect(540 - 260 * b, 918, 540 + 260 * b, 932, 7, fill=ORO, a=b)
        return
    t_li = L7.w(4); t_pod = L7.w(6); t_est = L7.w(7)
    e = eo(pr(t, t_osc, 0.18))
    TX, TEL_Y, TEL_H, EC = 318, 632, 400, 0.92
    if fase == 'mundo':
        y_fin = TEL_Y + TEL_H - 136 * EC + 8
        y_tip = lerp(1100, y_fin, eo(pr(t, t_li - 0.06, 0.28)))
        if t >= t_pod - 0.05:
            lz.resplandor(TX, TEL_Y + TEL_H + 20, 190, 120, ROJO, a=0.30 * eo(pr(t, t_pod - 0.05, 0.2)) *
                          (0.75 + 0.25 * math.sin(2 * math.pi * 3 * (t - t_pod))))
        lz.pega(conector('L', 'gen', EC, 600), TX, y_tip, a=e)
        k = lerp(0.9, 1.0, back(pr(t, t_osc, 0.3)))
        lz.pega(telefono(262, TEL_H), TX, TEL_Y + 10 * (1 - e), ex=k, a=e)
        parp = 1.0; off = eo(pr(t, t_est + 0.45, 0.25))
        if t_est <= t < t_est + 0.45: parp = 1.0 if int((t - t_est) / 0.09) % 2 == 0 else 0.1
        elif t >= t_est + 0.45: parp = 0.0
        bateria(lz, TX, TEL_Y + TEL_H * 0.52, e=1.0 * k, nivel=0.62, rayo=parp, apagada=off, a=e)
        if t_est <= t < t_est + 0.32:          # «fallo» en la pantalla
            rng = np.random.default_rng(int(t * 30))
            for _ in range(4):
                yy = TEL_Y + 40 + rng.random() * (TEL_H - 80); hh = 3 + rng.random() * 10
                lz.rrect(TX - 112, yy, TX + 112, yy + hh, 2, fill=alpha(MARFIL, 70), a=0.8)
        pa = pr(t, t_pod - 0.03, 0.22)
        if pa > 0:
            sac = 5 * math.sin((t - t_pod) * 80) if 0 < t - t_pod < 0.25 else 0
            aviso(lz, TX + 98, TEL_Y + TEL_H + 4, 28, a=eo(pa), e=back(pa), sacude=sac)
        return
    lz.texto(540, 468, 'SEGÚN APPLE', fuente('A', 30, 760), ORO_T, a=e, anchor='mm')
    v1.rotulo(lz, 494, [[('LIGHTNING ', MARFIL), ('FALSO', ORO_T)], [('O SIN CERTIFICAR', MARFIL)]], size=46, a=e,
              dy=10 * (1 - e))
    # columna derecha: el aviso de Apple, grande, palabra a palabra
    XC = 530
    ce = pr(t, t_pod - 0.04, 0.22)
    if ce > 0:
        k = lerp(1.5, 1.0, back(ce))
        aviso(lz, XC + 34, 708, 32, a=eo(ce), e=k, sacude=(5 * math.sin((t - t_pod) * 80) if 0 < t - t_pod < 0.25 else 0))
    f = fuente('U', 46, 800)
    for j, (txt, col, tw) in enumerate((('Su iPhone', MARFIL, t_pod - 0.04), ('se podría', ORO_T, t_pod),
                                         ('estropear', MARFIL, t_est))):
        lp = pr(t, tw, 0.2)
        if lp > 0:
            kk = lerp(1.3, 1.0, back(lp))
            lz.texto(XC, 784 + j * 60, txt, fuente('U', round(46 * kk * 2) / 2, 800), col, a=eo(min(1.0, lp * 2.5)), anchor='ls')
    pe = eo(pr(t, t_osc + 0.25, 0.25))
    ficha(lz, XC, 1000, 'Lightning · iPhone 14 y anteriores', 26, a=pe * 0.95, ancla='l', borde=GRIS, col=GRIS_CL, wght=600)
    lz.texto(XC + 4, 1056, 'Fuente: soporte de Apple,', fuente('A', 25, 450), GRIS, a=pe, anchor='lm')
    lz.texto(XC + 4, 1088, 'art. 111103', fuente('A', 25, 450), GRIS, a=pe, anchor='lm')


def _linea_apple():
    return f'En Apple, adaptador + cable: 38,00 € (precio del {APPLE_FECHA})'


def esc_final(lz, t, C, fase):
    """«En pillatumovil, el original: 19,99 €» con las cajas reales recortadas; en el anuncio sigue hasta la tarjeta final."""
    T = C.T; L8 = T['L08']; ad = C.corte == 'anuncio'
    t_in = L8.ini - 0.10; t_pr = L8.w(4)
    e = eo(pr(t, t_in, 0.25))
    t_ap = T['L09a'].w(0) - 0.05 if ad else 1e9
    L10 = T['L10a'] if ad else None
    t_cab = L10.w(5) - 0.10 if ad else 1e9
    t_reg = L10.w(7) - 0.05 if ad else 1e9
    t_env = L10.w(8) if ad else 1e9
    t_bot = L10.w(12) - 0.1 if ad else 1e9
    r = eio(pr(t, t_cab, 0.40))                      # re-maquetado de la tarjeta final al entrar el cable de regalo
    xp, base, ep = lerp(540, 383, r), lerp(864, 788, r), lerp(0.96, 0.80, r)
    if fase == 'mundo':
        pe = pr(t, L8.w(1) - 0.16, 0.42)
        lz.resplandor(540, lerp(700, 640, r), 420, 260, ORO, a=0.20 * e)
        if pe > 0:
            pega_clave(lz, pack_sprite(480), xp, base + 70 * (1 - back(pe)), a=eo(min(1.0, pe * 2)),
                       ex=ep * lerp(0.9, 1.0, eo(pe)))
        if ad and t >= t_cab + 0.15:
            pc = pr(t, t_cab + 0.16, 0.32)              # entra «saltando» en su sitio (no desde fuera del encuadre)
            sp = cable_sprite(250)
            xc = 786
            pega_clave(lz, sp, xc, 788 + 30 * (1 - eo(pc)), a=eo(min(1.0, pc * 2.2)), ex=lerp(0.55, 1.0, back(pc)))
            le = back(pr(t, t_reg, 0.3))
            if le > 0: lz.pega(lazo(), xc - 92, 788 - 190, a=eo(pr(t, t_reg, 0.15)), ex=0.9 * le)
            destellos(lz, xc, 788 - 110, pr(t, t_reg, 0.7), n=10, radio=170)
        return
    palabras_pop(lz, 540, 494, [('EN', MARFIL, L8.w(0)), ('PILLATUMOVIL', ORO_T, L8.w(1))], 38, t, a=e, pop=0.14)
    # precio
    pp = pr(t, t_pr - 0.02, 0.30)
    if pp > 0:
        brillo = pr(t, t_pr + 0.40, 0.6) if t < t_pr + 1.0 else -1
        k = lerp(1.5, 1.0, back(pp)) * (1 + 0.04 * (golpe(t, T['L09a'].w(2), 0.05, 0.2) if ad else 0))
        precio_grande(lz, 540, lerp(942, 862, r), '19,99 €', lerp(116, 100, r), a=eo(min(1.0, pp * 2)), esc=k, brillo=brillo)
    sub = eo(pr(t, L8.w(3) - 0.05, 0.22))
    lz.texto(540, lerp(1020, 936, r), 'Adaptador 20 W + cable · originales de Apple', fuente('A', 30, 620), MARFIL, a=sub,
             anchor='mm')
    # fichas Nuevos / En caja sellada (en el anuncio dejan el sitio a la línea de Apple)
    sale = eo(pr(t, t_ap - 0.1, 0.14))
    for i, txt in enumerate(('Nuevos', 'En caja sellada')):
        ce = eo(pr(t, t_pr + 0.45 + 0.18 * i, 0.2)) * (1 - sale)
        if ce > 0.004:
            ficha(lz, 540 + (-130 if i == 0 else 110), 1082 + 10 * (1 - ce), txt, 30, a=ce, icono='check', padx=18, wght=620)
    if not ad: return
    # línea de Apple con su fecha (aparece entera de una vez). QA 21/12: mientras la voz dice «En Apple, treinta y
    # ocho» va GRANDE, en dos líneas, y hace de subtítulo (esa línea de voz ya no lleva subtítulo: antes salía
    # «En Apple, 38,00 €.» enorme y SIN fecha, y la fecha solo en letra de 27 px gris). Al entrar el cable de regalo
    # se funde con la línea pequeña de la tarjeta final, que también lleva la fecha.
    ae = eo(pr(t, t_ap, 0.18))
    a_gr, a_pq = ae * (1 - r), ae * r
    if a_gr > 0.004:
        k = lerp(1.12, 1.0, back(pr(t, t_ap, 0.25)))
        runs = [('En Apple, adaptador + cable: ', GRIS_CL), ('38,00 €', MARFIL)]
        s1 = 40
        while sum(ancho(tx, fuente('A', s1, 640)) for tx, _ in runs) * 1.12 > 880: s1 -= 1
        y1 = 1088 - 24 * r
        v1.texto_rico(lz, 540, y1, runs, fuente('A', round(s1 * k * 2) / 2, 640), a=a_gr, anchor_y='m')
        lz.texto(540, y1 + 46 * k, f'(precio del {APPLE_FECHA})', fuente('A', round(30 * k * 2) / 2, 540), GRIS_CL,
                 a=a_gr, anchor='mm')
    if a_pq > 0.004:
        fa = fuente('A', 27, 520); txt = _linea_apple(); ya = 990
        if ancho(txt, fa) <= 892:
            lz.texto(540, ya, txt, fa, GRIS_CL, a=a_pq, anchor='mm')
        else:
            lz.texto(540, ya - 14, 'En Apple, adaptador + cable: 38,00 €', fa, GRIS_CL, a=a_pq, anchor='mm')
            lz.texto(540, ya + 16, f'(precio del {APPLE_FECHA})', fa, GRIS_CL, a=a_pq, anchor='mm')
    # regalo
    gp = pr(t, t_reg, 0.30)
    if gp > 0:
        fg = fuente('A', 27, 720); tg = 'Cable de regalo con 2 o 3 packs · hasta el 6 de enero'
        wg = ancho(tg, fg) + 48 + 38; hg = 50; k = lerp(1.18, 1.0, back(gp)); ag = eo(min(1.0, gp * 2.2))
        cy = 1054 - 18 * (1 - eo(gp))
        x0 = 540 - wg / 2 * k
        lz.rrect(x0, cy - hg / 2 * k, 540 + wg / 2 * k, cy + hg / 2 * k, hg / 2 * k, fill=ORO, a=ag)
        icono_regalo(lz, x0 + 22 * k, cy - 14 * k, 28 * k, NOCHE, a=ag)
        lz.texto(x0 + (22 + 28 + 12) * k, cy + 1, tg, fuente('A', round(27 * k * 2) / 2, 720), NOCHE, a=ag, anchor='lm')
    # envío gratis + USB-C o Lightning
    for i, txt in enumerate(('Envío gratis', 'USB-C o Lightning')):
        ce = eo(pr(t, t_env + 0.16 * i, 0.2))
        if ce > 0.004:
            ficha(lz, 540 + (-150 if i == 0 else 150), 1112 + 8 * (1 - ce), txt, 26, a=ce, icono='check' if i == 0 else None,
                  padx=18, wght=620)
    be = eo(pr(t, t_bot, 0.22))
    boton(lz, 540, 1172, 'pillatumovil.com', t, t_pul=C.fin_voz + 0.15, a=be)
    legal(lz, 1224, a=eo(pr(t, t_bot + 0.1, 0.25)))


def esc_pregunta(lz, t, C, fase):
    """Cierre del orgánico: «¿USTED ACERTÓ?» con los dos cables (vuelta al gancho) y «Dígamelo en comentarios»."""
    L9 = C.T['L09o']; t0 = L9.ini - 0.10
    ent = back(pr(t, t0, 0.42), 1.2); oy = (1 - ent) * 140
    xa, xb, yt = 350, 730, 668
    if fase == 'mundo':
        sa, sb = conector('L', 'gen', 0.92), conector('L', 'orig', 0.92)
        lz.pega(brillo_contorno(sb.key, ORO[:3], 9, 1.4), xb, yt + oy, a=0.8)
        lz.pega(sa, xa, yt + oy + flota(t, 0, 2.5), a=0.55)
        lz.pega(sb, xb, yt + oy + flota(t, 1.6, 2.5))
        funde_abajo(lz, C.bg, 1010, 1110)
        return
    # QA 21/12: «¿Ha acertado?» (perfecto: lo normal en España para algo que acaba de pasar; antes «¿Usted acertó?»)
    palabras_pop(lz, 540, 522, [('¿HA', MARFIL, L9.w(0)), ('ACERTADO?', ORO_T, L9.w(1))], 66, t, a=eo(pr(t, t0, 0.2)), pop=0.12)
    for x, txt, col, ic in ((xa, 'FALSO', GRIS_CL, -1), (xb, 'ORIGINAL', ORO_T, 1)):
        lz.texto(x, 604 + oy * 0.5, txt, fuente('U', 34, 800), col, a=eo(pr(t, t0 + 0.05, 0.2)), anchor='mm')
    bp = pr(t, L9.w(2) - 0.06, 0.3)
    if bp > 0: bocadillo(lz, 540, 820, 172, 112, t, a=eo(min(1.0, bp * 2)), e=back(bp))
    cp = pr(t, L9.w(2) - 0.02, 0.26)
    if cp > 0:
        k = lerp(1.25, 1.0, back(cp))
        ficha(lz, 540, 1064 + 12 * (1 - eo(cp)), 'Dígamelo en comentarios', round(36 * k * 2) / 2, a=eo(cp), borde=ORO,
              wght=720, padx=28, grosor=2.5)
    fe = eo(pr(t, C.fin_voz + 0.10, 0.35))
    lz.texto(540, 1158, 'pillatumovil.com', fuente('U', 36, 700), ORO_T, a=fe, anchor='mm')
    legal(lz, 1214, a=fe)


# ================================================================ SUBTÍTULOS PALABRA A PALABRA (con «pop»)
CAP_SIZE, CAP_Y, CAP_LH, CAP_W = 54, 354, 66, 880
BANDA = (276, 440)               # franja de subtítulos (la escena no dibuja nada importante aquí)


def _envuelve(textos, f):
    lineas = [[]]
    for i, tx in enumerate(textos):
        if lineas[-1] and ancho(' '.join(textos[j] for j in lineas[-1] + [i]), f) > CAP_W: lineas.append([i])
        else: lineas[-1].append(i)
    return lineas


def paginas(C, maxp=5):
    f = fuente('A', CAP_SIZE, 760); pags = []
    for l in C.ls:
        lg = C.lineas_g[l.id]
        if lg.get('subtitulos') is False: continue
        saltar = set(lg.get('subtitulos_saltar', []))
        idx = [i for i in range(len(l.pal)) if i not in saltar]
        frases_ = [[]]
        for i in idx:
            if i in lg.get('paginas', []) and frases_[-1]: frases_.append([])
            frases_[-1].append(i)
            if l.pal[i]['txt'].endswith(('.', '?', '!')) and i != idx[-1] and not lg.get('paginas'): frases_.append([])
        for fr in frases_:
            def parte(g_):
                if len(g_) <= maxp and len(_envuelve([l.pal[i]['txt'] for i in g_], f)) <= 2: return [g_]
                cortes = [k for k in range(1, len(g_)) if l.pal[g_[k - 1]]['txt'].endswith((',', ':', ';'))]
                k = min(cortes, key=lambda c: abs(c - len(g_) / 2)) if cortes else math.ceil(len(g_) / 2)
                return parte(g_[:k]) + parte(g_[k:])
            for g_ in parte(fr): pags.append((l, g_))
    out = []
    # líneas cuya primera palabra no lleva subtítulo (sin subtítulos, o con la 1.ª saltada: «¡Cuidado!»). Antes la
    # última página de la línea anterior seguía puesta y reaparecía 0,1 s tras la tarjeta marfil («Falso: cuadrados.»)
    sin_sub = {l.id for l in C.ls if C.lineas_g[l.id].get('subtitulos') is False
               or 0 in C.lineas_g[l.id].get('subtitulos_saltar', [])}
    for n, (l, g_) in enumerate(pags):
        ini = l.pal[g_[0]]['t0'] - 0.03
        fin = (pags[n + 1][0].pal[pags[n + 1][1][0]]['t0'] - 0.03) if n + 1 < len(pags) else C.fin_voz + 0.45
        i_l = C.ls.index(l)
        ultima_de_linea = n + 1 >= len(pags) or pags[n + 1][0] is not l
        if ultima_de_linea and i_l + 1 < len(C.ls) and C.ls[i_l + 1].id in sin_sub:
            fin = min(fin, l.fin + 0.10)          # QA 21/12: la página no se queda puesta sobre una línea sin subtítulos
        txts = [l.pal[i]['txt'] for i in g_]; lins = _envuelve(txts, f); oro = [l.pal[i]['oro'] for i in g_]
        pos = {}
        for li, ln in enumerate(lins):
            ws = [ancho(txts[j], f) + (22 if oro[j] else 0) for j in ln]; esp = ancho(' ', f) + 4
            x = 540 - (sum(ws) + esp * (len(ln) - 1)) / 2
            for j, w in zip(ln, ws): pos[j] = (x, CAP_Y + li * CAP_LH, w); x += w + esp
        out.append({'ini': ini, 'fin': fin, 'pal': [l.pal[i] for i in g_], 'pos': pos})
    return out


def dibuja_subtitulos(lz, t, pags, oy=0.0):
    for pg in pags:
        if not (pg['ini'] <= t < pg['fin'] + 0.3): continue
        if t >= pg['fin'] and pg is not pags[-1]: continue
        a_pag = 1.0 if t < pg['fin'] else max(0.0, 1 - (t - pg['fin']) / 0.3)
        dichas = [i for i, p in enumerate(pg['pal']) if p['t0'] <= t]
        if not dichas: continue
        actual = dichas[-1]
        # escala de cada palabra en este instante y posiciones recalculadas por línea
        ks = {}
        for i, p in enumerate(pg['pal']):
            if p['t0'] > t: ks[i] = 1.0
            elif p['oro']: ks[i] = 1 + 0.15 * golpe(t, p['t0'], 0.05, 0.14)
            elif i == actual: ks[i] = 1 + 0.09 * golpe(t, p['t0'], 0.04, 0.10)
            else: ks[i] = 1.0
        xs = {}
        for yl in sorted({v[1] for v in pg['pos'].values()}):
            idx = sorted([i for i, v in pg['pos'].items() if v[1] == yl], key=lambda i: pg['pos'][i][0])
            base_w = sum(pg['pos'][i][2] for i in idx); x0 = pg['pos'][idx[0]][0]
            esp = (pg['pos'][idx[-1]][0] + pg['pos'][idx[-1]][2] - x0 - base_w) / max(1, len(idx) - 1)
            tot = sum(pg['pos'][i][2] * ks[i] for i in idx) + esp * (len(idx) - 1)
            x = x0 + base_w / 2 + esp * (len(idx) - 1) / 2 - tot / 2
            for i in idx: xs[i] = x; x += pg['pos'][i][2] * ks[i] + esp
        for i in dichas:
            p = pg['pal'][i]; _, yb, w = pg['pos'][i]; yb -= oy; x = xs[i]; w = w * ks[i]
            e = eo(pr(t, p['t0'], 0.08)); dy = 8 * (1 - e)
            cx = x + w / 2
            if p['oro']:
                k = ks[i]
                bw, bh = w, CAP_SIZE * 1.18 * k; cy = yb - CAP_SIZE * 0.33 + dy
                lz.rrect(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2, 12 * k, fill=ORO, a=e * a_pag)
                lz.texto(cx, yb + dy + (k - 1) * CAP_SIZE * 0.33, p['txt'], fuente('A', round(CAP_SIZE * k * 2) / 2, 780),
                         NOCHE, a=e * a_pag, anchor='ms')
                continue
            if i == actual:
                k = ks[i]
                lz.texto(cx, yb + dy, p['txt'], fuente('A', round(CAP_SIZE * k * 2) / 2, 760), MARFIL, a=e * a_pag, anchor='ms')
            else:
                lz.texto(cx, yb + dy, p['txt'], fuente('A', CAP_SIZE, 760), GRIS_CL, a=e * a_pag, anchor='ms')


# ================================================================ COMPOSICIÓN DE FOTOGRAMAS
def _rampa(n, ini, fin):
    v = np.arange(n, dtype=np.float32)
    return np.clip((v - ini) / max(1.0, fin - ini), 0, 1)


class Montaje:
    def __init__(self, g, corte):
        c = Corte(g, corte)
        self.g, self.corte, self.T, self.ls, self.fin_voz, self.dur, self.nf, self.lineas_g = (
            g, corte, c.T, c.ls, c.fin_voz, c.dur, c.nf, c.lineas_g)
        T = self.T
        self.bg = v1.fondo_base(); self.bg1 = np.asarray(self.bg.reduce(S), np.float32)
        self.t_osc = T['L07'].w(1) - 0.12
        self.esc = [(0.0, esc_conectores, None), (T['L07'].ini - 0.03, esc_ojo, 'corte'), (T['L08'].ini - 0.10, esc_final, 'latigo')]
        if corte == 'organico': self.esc.append((T['L09o'].ini - 0.10, esc_pregunta, 'latigo'))
        self.pags = paginas(self)
        # esquina de los iconos (x>=853, y>=1152): se funde con el fondo (rampa de 50 px)
        rx = _rampa(W - 803, 25, 50)[None, :]; ry = _rampa(H - 1102, 25, 50)[:, None]
        self.esquina = (rx * ry)[..., None]
        L2, L3, L4, L5, L6, L7, L8 = (T[k] for k in ('L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08'))
        G = lambda tt: _geo_conectores(tt, self)                      # noqa: E731
        self.t_rev = L3.w(2)
        p = [(b, 0.022, 540, 830) for b in (L2.w(0), L2.w(1), L2.w(2))]
        p += [(self.t_rev, 0.06, XB0, 860)]
        p += [(L4.w(7), 0.035, XA1, 760), (L5.w(1), 0.025, XB1, 720), (L5.w(3), 0.03, XA1, 720),
              (L6.w(2), 0.02, XB1, 720), (L6.w(4), 0.025, XA1, 720)]
        p += [(L7.w(6), 0.035, 540, 900), (L8.w(4), 0.05, 540, 860)]
        if corte == 'anuncio': p += [(T['L10a'].w(7), 0.025, 540, 900)]
        else: p += [(T['L09o'].w(1), 0.035, 540, 700)]
        self.golpes = p
        self.cam = (1.0, 540, 900, 0, 0)

    def indice(self, t):
        return max(k for k, e in enumerate(self.esc) if e[0] <= t)

    def camara(self, t, i):
        fn = self.esc[i][1]
        z, cx, cy = 1.0, 540, 900
        if fn is esc_conectores:
            z = 1 + 0.08 * eio(pr(t, self.T['L06'].w(1) - 0.15, 0.5)); cx, cy = 540, 640
        best, k = 0.0, 1.0
        for t0, amp, px, py in self.golpes:
            if t0 < self.esc[i][0] - 0.05: continue           # un golpe no pasa a la escena siguiente
            v = amp * golpe(t, t0, 0.04, 0.13)
            k += v
            if v > best and z <= 1.001: best, cx, cy = v, px, py
        return z * k, cx, cy, 0.0, 0.0

    def cam_pt(self, x, y):
        k, cx, cy, sx, sy = self.cam
        return cx + (x - cx) * k + sx, cy + (y - cy) * k + sy

    def escena(self, i, t):
        fn = self.esc[i][1]
        lz = Lienzo(self.bg)
        FASE['f'] = 'mundo'; fn(lz, t, self, 'mundo')
        k, cx, cy, sx, sy = self.cam = self.camara(t, i)
        if abs(k - 1) > 1e-3:
            lz.im = lz.im.transform(lz.im.size, Image.AFFINE, (1 / k, 0, S * (cx - (cx + sx) / k), 0, 1 / k, S * (cy - (cy + sy) / k)),
                                    Image.BICUBIC)
            lz.d = ImageDraw.Draw(lz.im, 'RGBA')
        FASE['f'] = 'ui'; fn(lz, t, self, 'ui')
        im = np.asarray(lz.final(), np.float32)
        claro = fn is esc_ojo and t < self.t_osc
        if not claro:
            r = im[1102:, 803:]; im = im.copy(); im[1102:, 803:] = r * (1 - self.esquina) + self.bg1[1102:, 803:] * self.esquina
        return im

    def fotograma(self, t, subt=True):
        i = self.indice(t)
        im = self.escena(i, t)
        XF = 0.10
        for j, (c, fn, tipo) in enumerate(self.esc):
            if tipo == 'latigo' and c - XF <= t < c + XF:
                a_im = im if i == j - 1 else self.escena(j - 1, t)
                b_im = im if i == j else self.escena(j, t)
                im = latigo(a_im, b_im, (t - (c - XF)) / (2 * XF))
        fl = 0.55 * golpe(t, self.t_rev - 0.02, 0.03, 0.08)          # destello (mezcla «trama»: ilumina sin ensuciar)
        if fl > 0.003: im = 255 - (255 - im) * (1 - fl * np.array((1.0, 0.93, 0.78), np.float32))
        out = Image.fromarray(np.clip(im + 0.5, 0, 255).astype(np.uint8), 'RGB')
        claro = self.esc[i][1] is esc_ojo and t < self.t_osc
        if subt and not claro: subtitulos(out, t, self.pags)
        return out


def latigo(a, b, u):
    """Barrido horizontal rápido (con desenfoque de movimiento) de a hacia b."""
    u = cl(u); off = eio(u) * W
    tira = np.concatenate([a, b], axis=1)
    desen = int(90 * math.sin(math.pi * u))
    pasos = 7 if desen > 4 else 1
    acc = np.zeros_like(a)
    for s in range(pasos):
        o = int(off + (s - (pasos - 1) / 2) * desen / max(1, pasos - 1))
        o = max(0, min(W, o)); acc += tira[:, o:o + W]
    return acc / pasos


def subtitulos(im, t, pags):
    if not any(pg['ini'] <= t < pg['fin'] + 0.3 for pg in pags): return
    y0, y1 = BANDA
    banda = im.crop((0, y0, W, y1)).resize((W * S, (y1 - y0) * S), Image.BICUBIC)
    lz = Lienzo(banda)
    FASE['f'] = 'subt'
    dibuja_subtitulos(lz, t, pags, oy=y0)
    im.paste(lz.im.reduce(S), (0, y0))


def fotos_prueba(g, corte, tiempos, carpeta):
    M = Montaje(g, corte); os.makedirs(carpeta, exist_ok=True); rutas = []
    for tt in tiempos:
        t0 = time.time(); im = M.fotograma(float(tt))
        p = os.path.join(carpeta, f'{corte}_{float(tt):06.2f}.png'); im.save(p); rutas.append(p)
        print(f'{corte} {tt}: {time.time() - t0:.2f} s -> {p}')
    return rutas


# ================================================================ AUDIO: música y efectos procedurales (numpy, sin derechos de terceros)
SR = v1.SR
_f = v1._filtro_fft


def _env(n, a, r): return v1._env(n, a, r)


def _pluck(f, d, dec, arm=((1, 1.0), (2, 0.45), (3, 0.22), (4, 0.10))):
    n = int(d * SR); t = np.arange(n, dtype=np.float32) / SR
    y = np.zeros(n, np.float32)
    for h, a in arm: y += a * np.sin(2 * np.pi * f * h * t) * np.exp(-t * dec * (1 + 0.5 * (h - 1)))
    return (y * _env(n, 0.003, 0.02)).astype(np.float32)


def _kick(d=0.32):
    n = int(d * SR); t = np.arange(n) / SR
    f = 44 + 95 * np.exp(-t * 30)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) + 0.10 * _f(v1._ruido(n, 3), lo=2000) * np.exp(-t * 120)
    return (y / (np.abs(y).max() + 1e-9)).astype(np.float32)


def _clap(seed=4):
    n = int(0.22 * SR); t = np.arange(n) / SR
    r = _f(v1._ruido(n, seed), lo=900, hi=5000)
    e = np.zeros(n, np.float32)
    for k, d0 in enumerate((0.0, 0.011, 0.022)):
        j = int(d0 * SR); e[j:] += np.exp(-(t[: n - j]) * (90 if k < 2 else 22)) * (0.7 if k < 2 else 1.0)
    y = r * e
    return (y / (np.abs(y).max() + 1e-9)).astype(np.float32)


def _hat(d=0.06, dec=70, seed=5):
    n = int(d * SR); t = np.arange(n) / SR
    y = _f(v1._ruido(n, seed), lo=7000) * np.exp(-t * dec)
    return (y / (np.abs(y).max() + 1e-9)).astype(np.float32)


def _pone(buf, t, s, g=1.0, pan=None):
    j = int(round(t * SR))
    if j >= len(buf) or j + len(s) <= 0: return
    a = max(0, -j); j = max(0, j); L_ = min(len(s) - a, len(buf) - j)
    if L_ <= 0: return
    if buf.ndim == 1: buf[j:j + L_] += s[a:a + L_] * g
    else:
        p = 0.5 if pan is None else pan
        buf[j:j + L_, 0] += s[a:a + L_] * g * (1 - p) * 2 ** 0.5; buf[j:j + L_, 1] += s[a:a + L_] * g * p * 2 ** 0.5


def _tramos(n, puntos):
    """Envolvente por tramos [(t, valor)] con rampas cortas (10 ms) entre valores."""
    t = np.arange(n, dtype=np.float32) / SR
    g = np.zeros(n, np.float32) + puntos[0][1]
    for k in range(1, len(puntos)):
        tk, vk = puntos[k]; vp = puntos[k - 1][1]
        g += (vk - vp) * np.clip((t - tk) / 0.01, 0, 1)
    return g


def musica_v2(dur, m):
    """120 ppm, La menor (Am-F-C-G). Intro en tensión (pad + latido + charles) hasta la revelación, donde CAE el ritmo
    entero; PARADA seca en el «¡Cuidado!»; vuelve sin melodía (tensión) y entra otra vez entero con el precio."""
    n = int(dur * SR); beat = 0.5; g0 = m['revela']
    prog = [(45, [57, 60, 64, 69, 72, 76]), (41, [53, 57, 60, 65, 69, 72]), (48, [55, 60, 64, 67, 72, 76]),
            (43, [55, 59, 62, 67, 71, 74])]
    kick = np.zeros(n, np.float32); clap = np.zeros((n, 2), np.float32); hats = np.zeros((n, 2), np.float32)
    bajo = np.zeros(n, np.float32); arp = np.zeros((n, 2), np.float32); pad = np.zeros((n, 2), np.float32)
    lat = np.zeros(n, np.float32); sc = np.ones(n, np.float32)
    K, C_, Hh, Hs = _kick(), _clap(), _hat(), _hat(0.035, 110, 6)
    kmin = -int(g0 / beat) - 2; kmax = int((dur - g0) / beat) + 2
    tt = np.arange(n, dtype=np.float32) / SR
    for k in range(kmin, kmax):
        tb = g0 + k * beat
        if tb >= dur: break
        root, tonos = prog[(k // 4) % 4]
        _pone(kick, tb, K, 1.0)
        j = int(tb * SR)
        if 0 <= j < n:
            L_ = min(n - j, int(0.25 * SR)); sc[j:j + L_] = np.minimum(sc[j:j + L_], 1 - 0.45 * np.exp(-np.arange(L_) / SR / 0.08))
        _pone(lat, tb, _pluck(v1.midi(root - 12), 0.4, 9, ((1, 1.0), (2, 0.3))), 1.0 if k % 2 == 0 else 0.6)
        if k % 4 in (1, 3): _pone(clap, tb, C_, 1.0, 0.5)
        for s_ in range(4):
            th = tb + s_ * beat / 4
            _pone(hats, th, Hh if s_ == 2 else Hs, (1.0 if s_ == 2 else 0.45), 0.6 if s_ % 2 else 0.4)
        for s_, oct_ in enumerate((0, 12)):                # bajo en corcheas: tónica y su octava
            _pone(bajo, tb + s_ * beat / 2, _pluck(v1.midi(root + oct_), 0.26, 13), 0.9 if s_ == 0 else 0.55)
        for s_ in range(4):
            nota = tonos[[0, 2, 4, 2, 1, 3, 5, 3][(k % 2) * 4 + s_]] + 12
            _pone(arp, tb + s_ * beat / 4, _pluck(v1.midi(nota), 0.30, 16), 0.8 if s_ == 0 else 0.55, 0.35 + 0.3 * (s_ % 2))
        if k % 4 == 0:                                   # pad: un acorde por compás
            L_ = min(n - max(0, j), int(2.3 * SR))
            if L_ > 0 and j < n:
                j0 = max(0, j); t2 = np.arange(L_, dtype=np.float32) / SR
                e = _env(L_, 0.35, 0.6)
                for q, nota in enumerate(tonos[:4]):
                    for det, pan in ((-0.06, 0.3), (0.06, 0.7)):
                        v = (np.sin(2 * np.pi * v1.midi(nota + det) * t2 + q) + 0.3 * np.sin(4 * np.pi * v1.midi(nota + det) * t2)) * e
                        pad[j0:j0 + L_, 0] += v * (1 - pan); pad[j0:j0 + L_, 1] += v * pan
    pad = _f(pad, lo=110, hi=2400); arp = _f(arp, lo=250, hi=5200); bajo = _f(bajo, lo=35, hi=420); lat = _f(lat, hi=160)
    clap = _f(clap, lo=300)
    o, of, pc, fin = m['ojo'], m['ojo_fin'], m['precio'], dur
    S1 = lambda pts: _tramos(n, pts)              # noqa: E731
    g_k = S1([(0, 0.0), (g0, 1.0), (o, 0.0), (of, 0.85), (pc, 1.0)])
    g_c = S1([(0, 0.0), (g0, 1.0), (o, 0.0), (of, 0.0), (pc, 1.0)])
    g_h = S1([(0, 0.0), (g0, 1.0), (o, 0.0), (of, 0.40), (pc, 1.0)])     # sin charles en la cuenta atrás
    g_b = S1([(0, 0.0), (g0, 1.0), (o, 0.0), (of, 0.9), (pc, 1.0)])
    g_a = S1([(0, 0.0), (g0, 1.0), (o, 0.0), (of, 0.0), (pc, 1.0)])
    g_p = S1([(0, 0.9), (g0, 1.0), (o, 0.0), (of, 1.0), (pc, 1.0)])
    g_l = S1([(0, 1.0), (g0, 0.0), (o, 0.0), (of, 0.0)])
    intro = np.clip(tt / max(0.1, g0), 0, 1)        # el pad de la intro crece hacia la revelación
    g_p = g_p * np.where(tt < g0, 0.45 + 0.55 * intro, 1.0)
    scm = sc[:, None]
    mez = (pad * 0.22 * g_p[:, None] * scm + arp * 0.13 * g_a[:, None] * scm + (bajo * 0.36 * g_b * sc)[:, None]
           + (kick * 0.55 * g_k)[:, None] + clap * 0.16 * g_c[:, None] + hats * 0.075 * g_h[:, None] + (lat * 0.35 * g_l)[:, None])
    envio = v1._reverb(pad * 0.22 * g_p[:, None] + arp * 0.13 * g_a[:, None] + clap * 0.16 * g_c[:, None], 1.6, 1.0)
    mez = mez + envio * 0.22
    mez *= _env(n, 0.02, 0.7)[:, None]
    return mez.astype(np.float32)


def sfx_scratch(d=0.30):
    """Rayado de disco: ruido filtrado + tono con la velocidad yendo y viniendo."""
    n = int(d * SR); t = np.arange(n) / SR
    vel = np.sin(2 * np.pi * (t / d) * 1.5) * np.exp(-t * 3)
    f = 240 + 1200 * np.abs(vel)
    tono = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.abs(vel)
    ru = _f(v1._ruido(n, 12), lo=600, hi=5000) * np.abs(vel)
    y = (0.6 * tono + 0.8 * ru) * _env(n, 0.004, 0.05)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1).astype(np.float32)


def sfx_golpe():
    a = v1.sfx_thump(0.5); b = v1.sfx_clac()
    y = a.copy(); y[:len(b)] += 0.45 * b
    n = len(y); t = np.arange(n) / SR
    y += 0.35 * _f(v1._ruido(n, 13), hi=900)[:, None] * np.exp(-t * 18)[:, None]
    return (y / (np.abs(y).max() + 1e-9)).astype(np.float32)


def sfx_tic(f=1250):
    n = int(0.12 * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) * np.exp(-t * 48) + 0.5 * np.sin(2 * np.pi * f * 2.02 * t) * np.exp(-t * 70)
    y += 0.4 * _f(v1._ruido(n, 14), lo=3000) * np.exp(-t * 400)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1).astype(np.float32)


def sfx_pop(f0=520, f1=1100, d=0.07):
    n = int(d * SR); t = np.arange(n) / SR
    f = f0 + (f1 - f0) * (t / d)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 45) * _env(n, 0.002, 0.01)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1).astype(np.float32)


def sfx_brillo(d=0.6, seed=15):
    n = int(d * SR); y = np.zeros(n, np.float32); rng = np.random.default_rng(seed)
    for _ in range(9):
        j = int(rng.uniform(0, 0.35) * SR); f = rng.uniform(3500, 7500); L_ = n - j; t = np.arange(L_) / SR
        y[j:] += (np.sin(2 * np.pi * f * t) * np.exp(-t * 18)).astype(np.float32) * rng.uniform(0.4, 1.0)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y * 0.8, y], 1).astype(np.float32)


def sfx_riser(d=0.9):
    n = int(d * SR); t = np.arange(n) / SR
    f = 200 * (8 ** (t / d))
    y = 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / d) ** 2 + _f(v1._ruido(n, 16), lo=1200, hi=9000) * (t / d) ** 2.5
    y *= _env(n, 0.05, 0.015); y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1).astype(np.float32)


def sfx_teclas(d=0.5):
    n = int(d * SR); y = np.zeros((n, 2), np.float32); c = sfx_tic(2600)[: int(0.03 * SR)]
    for k, tk in enumerate((0.0, 0.11, 0.19, 0.31, 0.40)):
        j = int(tk * SR); L_ = min(len(c), n - j); y[j:j + L_] += c[:L_] * (0.6 + 0.4 * (k % 2))
    return y / (np.abs(y).max() + 1e-9)


def banco_sfx_v2():
    b = v1.banco_sfx()
    b.update({'golpe': sfx_golpe(), 'scratch': sfx_scratch(), 'tic': sfx_tic(1250), 'tic_alto': sfx_tic(1660), 'pop': sfx_pop(),
              'pop2': sfx_pop(700, 1400, 0.06), 'brillo': sfx_brillo(), 'riser': sfx_riser(), 'teclas': sfx_teclas(),
              'caja': v1.sfx_campana((81, 88, 93), sep=0.06, d=1.1), 'ding': v1.sfx_campana((84, 91), sep=0.07, d=1.2)})
    return b


def eventos_sfx(M):
    T = M.T; ev = []
    def add(t, s_, g): ev.append((max(0.0, t), s_, g))
    L1, L2, L3, L4, L5, L6, L7, L8 = (T[k] for k in ('L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08'))
    add(0.0, 'golpe', 0.16); add(0.0, 'whoosh', 0.09)
    add(L1.fin - 0.10, 'pop2', 0.10)
    for i in range(3): add(L2.w(i) - 0.11, 'tic_alto' if i == 2 else 'tic', 0.17)     # antes de la palabra, no encima
    add(M.t_rev - 0.70, 'riser', 0.06)
    add(M.t_rev - 0.02, 'golpe', 0.26); add(M.t_rev, 'ding', 0.13); add(M.t_rev + 0.05, 'brillo', 0.05)
    add(L4.ini - 0.08, 'whoosh_s', 0.08)
    fichas, ini_det = _det_tiempos(M)
    for ton, lado, txt, zona, det in fichas: add(ton - 0.01, 'pop' if lado == 'B' else 'pop2', 0.09)
    add(L4.w(7) - 0.02, 'clac', 0.11); add(L5.w(1) - 0.04, 'brillo', 0.06); add(L5.w(3) - 0.02, 'clac', 0.06)
    add(L6.w(1) - 0.16, 'whoosh_s', 0.06)
    add(L7.ini - 0.03, 'scratch', 0.17); add(L7.ini - 0.03, 'golpe', 0.30)
    add(M.t_osc, 'whoosh_s', 0.08); add(L7.w(4) + 0.18, 'click', 0.12)
    add(L7.w(6) - 0.03, 'thump', 0.18); add(L7.w(7), 'zumbido', 0.05)
    add(L8.ini - 0.12, 'whoosh', 0.12); add(L8.w(1) - 0.14, 'thump', 0.12)
    add(L8.w(4) - 0.02, 'golpe', 0.20); add(L8.w(4), 'caja', 0.13)
    add(L8.w(4) + 0.45, 'pop', 0.07); add(L8.w(4) + 0.63, 'pop', 0.07)
    if M.corte == 'organico':
        L9 = T['L09o']
        add(L9.ini - 0.12, 'whoosh', 0.12); add(L9.w(1), 'pop2', 0.10); add(L9.w(2) - 0.06, 'teclas', 0.07)
        add(M.fin_voz + 0.10, 'ding', 0.06)
    else:
        L9, L10 = T['L09a'], T['L10a']
        add(L9.w(0) - 0.05, 'tick', 0.08); add(L9.w(2), 'thump', 0.10)
        add(L10.w(5) - 0.10, 'whoosh', 0.10); add(L10.w(7) - 0.05, 'ding', 0.11); add(L10.w(7), 'brillo', 0.05)
        add(L10.w(8), 'pop', 0.07); add(L10.w(8) + 0.16, 'pop', 0.07); add(L10.w(12) - 0.1, 'pop2', 0.08)
        add(M.fin_voz + 0.15, 'boton', 0.10)
    return ev


def hacer_audio(M, carpeta):
    """Voz + música (ducking ~-8 dB) + efectos -> master a -14 LUFS, pico real <= -1,5 dBTP."""
    os.makedirs(carpeta, exist_ok=True)
    dur = M.dur; n = int(dur * SR)
    voz = v1.leer_wav48(os.path.join(TRABAJO, M.corte, 'voz', 'voz.wav'))
    pista_voz = np.zeros((n, 2), np.float32); j0 = int(VOZ_OFFSET * SR)
    L_ = min(len(voz), n - j0); pista_voz[j0:j0 + L_] = voz[:L_]
    T = M.T
    mus = musica_v2(dur, {'revela': M.t_rev, 'ojo': T['L07'].ini - 0.03, 'ojo_fin': M.t_osc + 0.02, 'precio': T['L08'].w(4) - 0.02})
    p_m = os.path.join(carpeta, 'musica_cruda.wav'); v1.escribir_wav(p_m, mus)
    i_m, _, _ = v1.medir(p_m); mus *= 10 ** ((-22.0 - i_m) / 20)
    env = np.sqrt(np.convolve(pista_voz[:, 0] ** 2, np.ones(int(0.04 * SR)) / int(0.04 * SR), 'same'))
    act = np.clip(env / 0.02, 0, 1).astype(np.float32)
    g = np.zeros(n, np.float32); y = 0.0
    at, re_ = 1 - math.exp(-1 / (0.025 * SR)), 1 - math.exp(-1 / (0.25 * SR))
    blk = 240
    for i in range(0, n, blk):
        v = act[i:i + blk].max(); coef = 1 - (1 - (at if v > y else re_)) ** blk
        y = y + (v - y) * coef; g[i:i + blk] = y
    g = np.concatenate([g[int(0.07 * SR):], np.full(int(0.07 * SR), g[-1], np.float32)])   # 70 ms de anticipación:
    mus_d = mus * (1 - 0.64 * g)[:, None]     # la música ya está baja cuando arranca cada palabra (~-9 dB bajo la voz)
    v1.escribir_wav(os.path.join(carpeta, 'musica.wav'), mus_d)
    banco = banco_sfx_v2(); fx = np.zeros((n, 2), np.float32)
    for t, nombre, gan in eventos_sfx(M):
        s_ = banco[nombre]; k0 = int(t * SR); L2 = min(len(s_), n - k0)
        if L2 > 0: fx[k0:k0 + L2] += s_[:L2] * gan
    v1.escribir_wav(os.path.join(carpeta, 'efectos.wav'), fx)
    v1.escribir_wav(os.path.join(carpeta, 'voz_pista.wav'), pista_voz)
    mezcla_ = pista_voz + mus_d + fx
    p_mix = os.path.join(carpeta, 'mezcla.wav'); v1.escribir_wav(p_mix, mezcla_)
    i0, _, _ = v1.medir(p_mix)
    gan = 10 ** ((-14.0 - i0) / 20)
    p_fin = os.path.join(carpeta, 'master.wav')
    for intento in range(4):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-i', p_mix, '-af',
                        f'volume={gan:.5f},alimiter=limit=0.74:attack=3:release=60:level=false,'
                        f'afade=t=out:st={dur - 0.45:.3f}:d=0.45', '-c:a', 'pcm_s24le', p_fin], check=True)
        i1, tp1, lra = v1.medir(p_fin)
        if abs(i1 + 14) <= 0.3 and tp1 <= -1.5: break
        gan *= 10 ** ((-14.0 - i1) / 20)
    print(f'audio {M.corte}: {i1:.1f} LUFS, pico real {tp1:.1f} dBTP, LRA {lra:.1f}')
    return p_fin, (i1, tp1, lra)


# ================================================================ VÍDEO
X264 = v1.X264
Y_4x5 = 90                       # recorte 4:5: y 90-1440 (subtítulos y escena enteros dentro)
NOMBRES = {'organico': 'organico_9x16.mp4', 'anuncio': 'anuncio_9x16.mp4'}


def _trabajador(g, corte, f0, f1, destino):
    M = Montaje(g, corte)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', *X264, '-threads', '1', destino]
    pr_ = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for k in range(f0, f1):
        pr_.stdin.write(M.fotograma(k / FPS).tobytes())
        if (k - f0) % 150 == 0: print(f'  [{corte} {os.path.basename(destino)}] {k - f0}/{f1 - f0} ({time.time() - t0:.0f} s)', flush=True)
    pr_.stdin.close(); pr_.wait()


def hacer_video(g, corte, salida, trabajadores=2):
    import multiprocessing as mp
    M = Montaje(g, corte)
    tmp = os.path.join(TRABAJO, corte, 'render'); os.makedirs(tmp, exist_ok=True)
    print(f'vídeo {corte}: {M.dur:.2f} s, {M.nf} fotogramas')
    trozos = np.linspace(0, M.nf, trabajadores + 1).astype(int)
    segs = [os.path.join(tmp, f'seg{k}.mp4') for k in range(trabajadores)]
    ps = [mp.get_context('fork').Process(target=_trabajador, args=(g, corte, trozos[k], trozos[k + 1], segs[k]))
          for k in range(trabajadores)]
    for p_ in ps: p_.start()
    master, medida = hacer_audio(M, os.path.join(TRABAJO, corte, 'audio'))
    for p_ in ps: p_.join()
    lista = os.path.join(tmp, 'lista.txt'); open(lista, 'w').write(''.join(f"file '{s_}'\n" for s_ in segs))
    v916 = os.path.join(salida, NOMBRES[corte])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-f', 'concat', '-safe', '0', '-i', lista, '-i', master,
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                    '-movflags', '+faststart', '-shortest', v916], check=True)
    salidas = [v916]
    if corte == 'anuncio':
        v45 = os.path.join(salida, 'anuncio_4x5.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', v916, '-vf', f'crop=1080:1350:0:{Y_4x5}', *X264[:6],
                        '-crf', '16', *X264[8:], '-threads', '2', '-c:a', 'copy', '-movflags', '+faststart', v45], check=True)
        salidas.append(v45)
    return M, salidas, medida


T_PORTADA = 1.15                 # gancho completo: título, A/B, ¡ADIVINE! aún sin entrar del todo


def portadas(g, salida):
    """Portadas desde el render RGB (sRGB exacto, sin pasar por YUV): el mismo fotograma del gancho."""
    rutas = []
    for corte in CORTES:
        M = Montaje(g, corte); im = M.fotograma(T_PORTADA)
        if corte == 'organico':
            p = os.path.join(salida, 'portada_organico.jpg'); im.save(p, quality=93, subsampling=0); rutas.append(p)
        else:
            p = os.path.join(salida, 'portada_anuncio_9x16.jpg'); im.save(p, quality=93, subsampling=0); rutas.append(p)
            p = os.path.join(salida, 'portada_anuncio_4x5.jpg')
            im.crop((0, Y_4x5, W, Y_4x5 + 1350)).save(p, quality=93, subsampling=0); rutas.append(p)
    return rutas


# ================================================================ COMPROBACIONES
PROHIBIDAS = v1.PROHIBIDAS + [r'\bllega', r'barat', r'\bti\b', r'\btus\b', r'\btuyo', r'oficial', r'u-?green', r'huawei',
                               r'amazon', r'aliexpress', r'hecho con', r'\bpromet', r'urgente', r'quedan pocos']


def comprobar(g, corte, cada=2):
    """Cajas de todo lo dibujado (con la cámara aplicada) frente a la zona segura, píxeles de la esquina de iconos y
    palabras prohibidas en pantalla y en la voz."""
    M = Montaje(g, corte)
    cajas = []; textos = set()
    o_t, o_r, o_c, o_esc = Lienzo.texto, Lienzo.rrect, Lienzo.circulo, Montaje.escena
    est_ = {'t': 0.0}
    def reg(tipo, txt, x0, y0, x1, y1):
        oy = BANDA[0] if FASE['f'] == 'subt' else 0
        cajas.append([est_['t'], FASE['f'], tipo, txt, x0, y0 + oy, x1, y1 + oy])
    def texto(self, x, y, txt, f, col, a=1.0, anchor='la'):
        if a > 0.05 and txt.strip():
            l, t_, r, b = self.d.textbbox((x * S, y * S), txt, font=f, anchor=anchor)
            reg('texto', txt, l / S, t_ / S, r / S, b / S); textos.add(txt)
        return o_t(self, x, y, txt, f, col, a, anchor)
    def rrect(self, x0, y0, x1, y1, r, fill=None, borde=None, grosor=0, a=1.0):
        if a > 0.05: reg('forma', '', x0, y0, x1, y1)
        return o_r(self, x0, y0, x1, y1, r, fill, borde, grosor, a)
    def circulo(self, x, y, r, fill=None, borde=None, grosor=0, a=1.0):
        if a > 0.05: reg('forma', '', x - r, y - r, x + r, y + r)
        return o_c(self, x, y, r, fill, borde, grosor, a)
    def escena(self, i, t):
        n0 = len(cajas); c0 = len(CLAVES)
        im = o_esc(self, i, t)
        k, cx, cy, sx, sy = self.cam
        for c in cajas[n0:]:
            if c[1] == 'mundo':
                c[4], c[6] = cx + (c[4] - cx) * k + sx, cx + (c[6] - cx) * k + sx
                c[5], c[7] = cy + (c[5] - cy) * k + sy, cy + (c[7] - cy) * k + sy
        for f_, b in CLAVES[c0:]:
            bb = b if f_ != 'mundo' else (cx + (b[0] - cx) * k, cy + (b[1] - cy) * k, cx + (b[2] - cx) * k, cy + (b[3] - cy) * k)
            cajas.append([t, f_, 'producto', 'recorte real', *bb])
        return im
    Lienzo.texto, Lienzo.rrect, Lienzo.circulo, Montaje.escena = texto, rrect, circulo, escena
    esquina_max = 0.0; fuera = []
    ventanas = [(c - 0.11, c + 0.11) for c, fn, tipo in M.esc if tipo == 'latigo']
    try:
        for k_ in range(0, M.nf, cada):
            t = k_ / FPS; est_['t'] = t
            n0 = len(cajas)
            im = np.asarray(M.fotograma(t), np.float32)
            claro = M.esc[M.indice(t)][1] is esc_ojo and t < M.t_osc
            if not claro and not (M.t_rev - 0.05 < t < M.t_rev + 0.45):
                esquina_max = max(esquina_max, float(np.abs(im[1152:, 853:] - M.bg1[1152:, 853:]).max()))
            if any(a <= t < b for a, b in ventanas): continue
            for t_, f_, tipo, txt, x0, y0, x1, y1 in cajas[n0:]:
                mal = x0 < 89.5 or x1 > 990.5 or y0 < 279.5 or y1 > 1240.5 or (x1 > 853 and y1 > 1152)
                if mal: fuera.append((round(t_, 2), f_, tipo, txt, round(x0), round(y0), round(x1), round(y1)))
    finally:
        Lienzo.texto, Lienzo.rrect, Lienzo.circulo, Montaje.escena = o_t, o_r, o_c, o_esc
    voz = ' '.join(' '.join(f for f, _ in l['frases']) for l in lineas_corte(g, corte))
    todo = '\n'.join(sorted(textos)) + '\n' + voz
    prohib = {pat: re.findall(pat, todo, flags=0 if pat == r'\bIA\b' else re.I) for pat in PROHIBIDAS}
    prohib = {k: v for k, v in prohib.items() if v}
    return {'corte': corte, 'cajas_revisadas': len(cajas), 'fuera_de_zona': fuera[:60], 'n_fuera': len(fuera),
            'esquina_iconos_dif_max': round(esquina_max, 2), 'prohibidas': prohib, 'textos_en_pantalla': sorted(textos)}


def transcribir(video):
    """Transcribe el audio final SIN pista del guion (faster-whisper con array numpy)."""
    from faster_whisper import WhisperModel
    a = v1.leer16k(video)
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2)
    segs, _ = m.transcribe(a, language='es', word_timestamps=True, beam_size=5, vad_filter=False)
    pal = [(w.word.strip(), round(w.start, 2)) for s_ in segs for w in s_.words]
    return ' '.join(p for p, _ in pal), pal


def comprobar_subtitulos(corte, pal):
    tj = json.load(open(os.path.join(TRABAJO, corte, 'voz', 'tiempos.json')))
    caps = [(v1.norm(p['txt']), p['t0']) for l in tj['lineas'] for p in l['palabras'] if v1.norm(p['txt'])]
    oidas = [(v1.norm(w), t) for w, t in pal if v1.norm(w)]
    import difflib
    sm = difflib.SequenceMatcher(None, [c[0] for c in caps], [o[0] for o in oidas], autojunk=False)
    difs = [abs(caps[a_ + k][1] - oidas[b_ + k][1]) for a_, b_, n_ in sm.get_matching_blocks() for k in range(n_)]
    return {'palabras_subtitulo': len(caps), 'casadas': len(difs), 'desfase_medio_s': round(float(np.mean(difs)), 3),
            'desfase_max_s': round(float(np.max(difs)), 3)}


# ================================================================ MAIN
if __name__ == '__main__':
    orden, guion, salida = sys.argv[1], sys.argv[2], sys.argv[3]
    G = json.load(open(guion, encoding='utf8'))
    APPLE_FECHA = G.get('apple_fecha', APPLE_FECHA)
    cortes = [c for c in os.environ.get('CORTES', ','.join(CORTES)).split(',') if c]
    if orden == 'voz':
        hacer_voz(G); hacer_tiempos(G)
    elif orden == 'tiempos':                    # solo los tiempos (tras medir a mano los `inicios` del guion)
        hacer_tiempos(G)
    elif orden == 'fotos':
        fotos_prueba(G, sys.argv[4], sys.argv[5:], os.environ.get('PRUEBAS', os.path.join(TRABAJO, 'pruebas')))
    elif orden == 'video':
        os.makedirs(salida, exist_ok=True)
        hojas = os.environ.get('HOJAS', TRABAJO)
        for corte in cortes:
            t0 = time.time()
            M, vids, medida = hacer_video(G, corte, salida)
            v1.hoja_contactos(vids[0], os.path.join(hojas, f'video-generico-viral_{corte}_hoja.png'))
            print(f'{corte} listo en {time.time() - t0:.0f} s: {vids} ({M.dur:.2f} s; audio {medida})')
        print('portadas:', portadas(G, salida))
    elif orden == 'audio':
        for corte in cortes:
            M = Montaje(G, corte); master, medida = hacer_audio(M, os.path.join(TRABAJO, corte, 'audio'))
            vids = [NOMBRES[corte]] + (['anuncio_4x5.mp4'] if corte == 'anuncio' else [])
            for v in vids:
                pv = os.path.join(salida, v); tmp = pv + '.tmp.mp4'
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-i', pv, '-i', master, '-map', '0:v', '-map', '1:a',
                                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', tmp],
                               check=True)
                os.replace(tmp, pv); print('audio nuevo en', pv, medida)
    elif orden == 'oir':
        for corte in cortes:
            v = os.path.join(salida, NOMBRES[corte]); txt, pal = transcribir(v)
            print(json.dumps({'corte': corte, 'transcripcion_sin_pista': txt, 'subtitulos': comprobar_subtitulos(corte, pal),
                              'audio_master': v1.medir(v)}, ensure_ascii=False, indent=1))
    elif orden == 'comprobar':
        res = []
        for corte in cortes:
            r = comprobar(G, corte)
            v = os.path.join(salida, NOMBRES[corte])
            if os.path.exists(v):
                txt, pal = transcribir(v); r['transcripcion_sin_pista'] = txt
                r['subtitulos'] = comprobar_subtitulos(corte, pal); r['audio_master'] = v1.medir(v)
            res.append(r)
            print(json.dumps({k: v_ for k, v_ in r.items() if k != 'textos_en_pantalla'}, ensure_ascii=False, indent=1)[:5000])
        json.dump(res, open(os.path.join(TRABAJO, 'comprobacion.json'), 'w'), ensure_ascii=False, indent=1)
