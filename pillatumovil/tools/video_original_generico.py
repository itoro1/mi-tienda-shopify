"""Reel «¿Cable genérico u original?» (9:16 y 4:5) dibujado entero por código.

13/12/2026. Lee el guion (guion.json de la fase de guion) y hace TODO en local y gratis:
voz (Kokoro TTS, voz em_alex, español de España), tiempos palabra a palabra (faster-whisper
sobre la propia voz), escenas dibujadas a 2x (conectores Lightning/USB-C semi-3D, despieces,
teléfono con batería, recuadros dorados, «!» rojos, checks), subtítulos palabra a palabra,
música y efectos sintetizados con numpy, mezcla a -14 LUFS y exportación.

Uso (desde cualquier carpeta):
  python3 video_original_generico.py voz    GUION.json SALIDA_DIR    # 1) voz + tiempos
  python3 video_original_generico.py fotos  GUION.json SALIDA_DIR T1 T2 ...   # PNG de prueba
  python3 video_original_generico.py video  GUION.json SALIDA_DIR    # 2) vídeo + audio + 4:5 + portadas
  python3 video_original_generico.py todo   GUION.json SALIDA_DIR

Dependencias: numpy, Pillow, ffmpeg; kokoro-onnx + soundfile (voz; modelos en
~/.cache/pillatumovil-tts o en --modelos), faster-whisper (tiempos). Sin servicios de pago.
Codifica con 2 hilos como máximo (taskset/-threads 2): la máquina es compartida.

Reglas que este script respeta por diseño (y que hay que respetar si se cambia el guion):
de usted; solo afirmaciones verificadas con fuente de Apple; el precio de Apple siempre con
«precio del 12/12/2026», nunca tachado ni en rojo; sin plazos de entrega; sin etiqueta de IA;
sin «MFi» ni «distribuidor oficial»; sin logotipo de Apple dibujado; sin otras marcas;
textos y visuales dentro de la zona segura de Reels (x 90-990, y 280-1240; nada en x>=853
cuando y>=1152).

QA 13/12/2026: los textos ya se funden de verdad (con Pillow 13 el alfa del texto se ignoraba); la fecha del
precio de Apple está en pantalla siempre que hay un precio de Apple; fotos de producto solo reales (las cajas
de L11 son recortes de fotos del dueño); sin choques de rótulos en L09, L11 y L12; letra pequeña de 25 px;
subtítulos ajustados al final de cada pausa de la voz.
"""
import json, math, os, re, subprocess, sys, unicodedata, difflib, functools, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)                      # carpeta pillatumovil/
FUENTES = os.path.join(HERE, 'fuentes')
W, H, FPS, S = 1080, 1920, 30, 2                  # S = supersampling
VOZ_OFFSET = 0.12                                 # la voz empieza a los 0,12 s
TRABAJO = os.environ.get('TRABAJO') or os.path.join('/tmp', 'video_original_generico')   # temporales (fuera del repo)
COLA_FINAL = 2.0                                  # tarjeta final tras la última palabra

# ---------------------------------------------------------------- paleta
def hexc(h, a=255):
    h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

NOCHE = hexc('#0B0F1A'); FOCO = hexc('#1A1F2B'); ORO = hexc('#C9A86A'); ORO_T = hexc('#D9BB7C')
ORO_OSC = hexc('#7D5F28'); MARFIL = hexc('#F4F1EA'); GRIS = hexc('#8C909A'); GRIS_CL = hexc('#B8BCC6')
TINTA = hexc('#141824'); ROJO = hexc('#E5484D'); CALOR = hexc('#FF6A3D'); FRIO = hexc('#DCDDE0')
GRIS_OFF = hexc('#5A5F6A'); BARRA_GRIS = hexc('#3A4050'); FICHA_PRECIO = hexc('#1E2330')

def alpha(c, a): return (c[0], c[1], c[2], int(max(0, min(255, a))))


# ================================================================ VOZ
PRONUNCIA = [('Apple', 'Ápel'), ('Lightning', 'láitnin'), ('iPhone', 'áifon')]
# pausas (s) dentro de una línea, después de la frase que acaba en el texto dado
PAUSA_FRASE = {'estropear.': 0.42, 'original.': 0.22}
PAUSA_LINEA = 0.20
PAUSA_ANTES = {'L09_elija_original': 0.26, 'L10_precio_apple': 0.24, 'L11_precio_pillatumovil': 0.18,
               'L13_cta': 0.22}
VELOCIDAD = 1.12


def modelos_dir(arg=None):
    for d in [arg, os.environ.get('PILLATU_TTS'), os.path.expanduser('~/.cache/pillatumovil-tts'),
              '/tmp/claude-0/s/347769746539/scratchpad/tts/modelos']:
        if d and os.path.exists(os.path.join(d, 'kokoro-v1.0.onnx')): return d
    raise SystemExit('Faltan los modelos de Kokoro (kokoro-v1.0.onnx y voices-v1.0.bin). Descárguelos de '
                     'github.com/thewh1teagle/kokoro-onnx/releases (model-files-v1.0) en ~/.cache/pillatumovil-tts')


def frases(texto):
    """Parte una línea solo donde PAUSA_FRASE pide una pausa más larga que la natural."""
    trozos, act = [], []
    for w in texto.split():
        act.append(w)
        if w in PAUSA_FRASE: trozos.append(' '.join(act)); act = []
    if act: trozos.append(' '.join(act))
    return trozos


def recorta(a, sr, umbral_db=-48, pre=0.035, post=0.05):
    env = np.abs(a); thr = 10 ** (umbral_db / 20) * env.max()
    idx = np.where(env > thr)[0]
    if not len(idx): return a
    a = a[max(0, idx[0] - int(pre * sr)): idx[-1] + int(post * sr)].copy()
    f = int(0.008 * sr); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    return a


def hacer_voz(g, out, modelos=None, voz='em_alex', vel=VELOCIDAD):
    import soundfile as sf, warnings
    warnings.filterwarnings('ignore')
    from kokoro_onnx import Kokoro
    md = modelos_dir(modelos)
    k = Kokoro(os.path.join(md, 'kokoro-v1.0.onnx'), os.path.join(md, 'voices-v1.0.bin'))
    sr = 24000; pista = []; pos = 0.0; lineas = []
    for i, l in enumerate(g['voice_lines']):
        if i:
            p = PAUSA_ANTES.get(l['id'], PAUSA_LINEA); pista.append(np.zeros(int(p * sr), np.float32)); pos += p
        ini = pos; trozos = []; lista = frases(l['text_voice'])
        for nf, fr in enumerate(lista):
            t = fr
            for a, b in PRONUNCIA: t = t.replace(a, b)
            fon = k.tokenizer.phonemize(t, 'es')
            # una «f» al principio de frase sale tan corta que suena a «p» («Palso», «Píjese»): se alarga
            fon = re.sub(r'^(\W*)f', r'\1ff', fon)
            audio, sr = k.create(fon, voice=voz, speed=vel, lang='es', is_phonemes=True, sentence_pause=0.16, clause_pause=0.06)
            audio = recorta(audio.astype(np.float32), sr)
            rms = np.sqrt(np.mean(audio ** 2)); audio *= 0.12 / max(rms, 1e-4)   # nivel parejo
            pista.append(audio); pos += len(audio) / sr
            trozos.append({'texto': fr, 'ini': round(pos - len(audio) / sr, 3), 'fin': round(pos, 3)})
            fin_fr = fr.split()[-1]
            if nf < len(lista) - 1:
                p = PAUSA_FRASE.get(fin_fr, 0.12); pista.append(np.zeros(int(p * sr), np.float32)); pos += p
        lineas.append({'id': l['id'], 'ini': round(ini, 3), 'fin': round(pos, 3), 'frases': trozos})
    bruto = np.concatenate(pista); bruto /= max(1e-6, np.abs(bruto).max()) / 0.7
    os.makedirs(os.path.join(out, 'voz'), exist_ok=True)
    os.makedirs(TRABAJO, exist_ok=True)
    crudo = os.path.join(TRABAJO, 'voz_kokoro_24k_bruto.wav'); sf.write(crudo, bruto, sr, subtype='PCM_24')
    # cadena de narrador: paso alto, menos barro, presencia, compresión suave, 48 kHz, -16 LUFS
    final = os.path.join(out, 'voz', 'voz.wav')
    cadena = ('highpass=f=80,equalizer=f=220:t=q:w=1.1:g=-2.0,equalizer=f=3200:t=q:w=1.3:g=2.2,'
              'equalizer=f=6500:t=q:w=1.5:g=1.2,'
              'acompressor=threshold=-22dB:ratio=2.8:attack=6:release=110:makeup=1.5,'
              'aresample=48000,loudnorm=I=-16:TP=-2:LRA=7:linear=false')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-i', crudo, '-af', cadena,
                    '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s24le', final], check=True)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', final],
                               capture_output=True, text=True).stdout)
    info = {'tts': f'Kokoro v1.0 (onnx) voz {voz}, lang es (espeak-ng es = castellano), velocidad {vel}',
            'duracion': round(dur, 3), 'lineas': lineas}
    json.dump(info, open(os.path.join(out, 'voz', 'lineas.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'voz: {dur:.2f} s -> {final}')
    return info


# ================================================================ TIEMPOS (faster-whisper)
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))


def leer16k(p):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def tokens_linea(l):
    """[(texto en pantalla, [palabras dichas])] de una línea, con el caption_map."""
    mapa = {m['caption']: m['voice'].split() for m in l.get('caption_map', [])}
    return [(c, mapa.get(c, [c])) for c in l['caption_words']]


def _silencio_digital(audio, sr=16000, paso=0.01, umbral_db=-38, minimo=0.12):
    """Máscara por tramos de 10 ms: True en las pausas de la voz (las insertadas entre frases, que son silencio
    digital, y las que hace el propio TTS tras un punto): tramos por debajo de -38 dB durante 0,12 s o más.
    Los cierres de las oclusivas (p, t, k) duran menos y no cuentan."""
    n = int(paso * sr); k = len(audio) // n
    rms = np.sqrt(np.mean(audio[:k * n].reshape(k, n).astype(np.float64) ** 2, axis=1))
    bajo = 20 * np.log10(rms + 1e-12) < umbral_db
    out = np.zeros_like(bajo); i = 0
    while i < k:
        if bajo[i]:
            j = i
            while j < k and bajo[j]: j += 1
            if (j - i) * paso >= minimo: out[i:j] = True
            i = j
        else: i += 1
    return out


def _arranque_tras_silencio(sil, t, t_prev, paso=0.01, adelanto=0.015):
    """Si la palabra que Whisper pone en t es la primera tras un silencio digital, devuelve el instante real en
    que empieza (fin del silencio, un pelín antes); si no, None."""
    f = int(t / paso)
    if f >= len(sil): return None
    if sil[f]:                                     # Whisper la pone dentro del silencio: va al final del silencio
        j = f
        while j < len(sil) and sil[j] and j - f < 60: j += 1
        return j * paso - adelanto if j < len(sil) and not sil[j] else None
    for k in range(f - 1, max(-1, f - 26), -1):    # Whisper la pone tarde: el silencio acaba justo antes
        if sil[k]:
            fin = (k + 1) * paso
            if t_prev is None or t_prev < fin - 0.03: return fin - adelanto
            return None
    return None


def hacer_tiempos(g, out):
    from faster_whisper import WhisperModel
    info = json.load(open(os.path.join(out, 'voz', 'lineas.json')))
    audio = leer16k(os.path.join(out, 'voz', 'voz.wav'))
    silencio = _silencio_digital(audio)
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2)
    res = {'lineas': [], 'transcripcion': []}
    for l, li in zip(g['voice_lines'], info['lineas']):
        a0, a1 = max(0, li['ini'] - 0.05), li['fin'] + 0.05
        seg = audio[int(a0 * 16000): int(a1 * 16000)]
        segs, _ = m.transcribe(seg, language='es', word_timestamps=True, beam_size=5,
                               initial_prompt=l['text_voice'].replace('u ese be ce', 'USB-C'))
        oidas = [(w.word.strip(), w.start + a0, w.end + a0) for s in segs for w in s.words]
        res['transcripcion'].append({'id': l['id'], 'oido': ' '.join(o[0] for o in oidas)})
        toks = tokens_linea(l)
        # cada palabra dicha (normalizada) apunta a su token en pantalla
        dichas = [(norm(v), ti) for ti, (c, vs) in enumerate(toks) for v in vs if norm(v)]
        ov = [(norm(o[0]), o[1], o[2]) for o in oidas if norm(o[0])]
        t0 = [None] * len(dichas); t1 = [None] * len(dichas)
        sm = difflib.SequenceMatcher(None, [d[0] for d in dichas], [o[0] for o in ov], autojunk=False)
        for a, b, n in sm.get_matching_blocks():
            for kk in range(n): t0[a + kk], t1[a + kk] = ov[b + kk][1], ov[b + kk][2]
        # tokens en pantalla que el reconocedor escribe igual (cifras: «2», «USB-C»)
        for ti, (c, vs) in enumerate(toks):
            idx = [i for i, d in enumerate(dichas) if d[1] == ti]
            if all(t0[i] is None for i in idx):
                for o in ov:
                    if o[0] == norm(c) and not any(o[1] == x for x in t0 if x is not None):
                        t0[idx[0]], t1[idx[-1]] = o[1], o[2]; break
        # huecos: se reparten entre vecinas, proporcional a las letras
        for i in range(len(dichas)):
            if t0[i] is None:
                ant = max([j for j in range(i) if t1[j] is not None], default=None)
                sig = min([j for j in range(i + 1, len(dichas)) if t0[j] is not None], default=None)
                ta = t1[ant] if ant is not None else li['ini']
                tb = t0[sig] if sig is not None else li['fin']
                grupo = [j for j in range((ant + 1) if ant is not None else 0, sig if sig is not None else len(dichas))]
                letras = [max(1, len(dichas[j][0])) for j in grupo]; tot = sum(letras); acc = 0
                for j, n in zip(grupo, letras):
                    if t0[j] is None: t0[j] = ta + (tb - ta) * acc / tot
                    if t1[j] is None: t1[j] = ta + (tb - ta) * (acc + n) / tot
                    acc += n
        palabras = []
        for ti, (c, vs) in enumerate(toks):
            idx = [i for i, d in enumerate(dichas) if d[1] == ti]
            s0 = min(t0[i] for i in idx); s1 = max(t1[i] for i in idx)
            palabras.append({'txt': c, 't0': s0, 't1': s1, 'oro': c in l.get('caption_highlight', [])})
        # QA 13/12: Whisper adelanta o retrasa hasta 0,15 s la primera palabra tras una pausa insertada
        # (silencio digital) o tras la pausa del propio TTS. Esa palabra empieza justo donde acaba la pausa: se ajusta ahí.
        for k_, p in enumerate(palabras):
            ini_sil = _arranque_tras_silencio(silencio, p['t0'], palabras[k_ - 1]['t0'] if k_ else None)
            if ini_sil is not None: p['t0'] = ini_sil
            p['t1'] = max(p['t1'], p['t0'] + 0.06)
        for p in palabras:
            p['t0'] = round(p['t0'] + VOZ_OFFSET, 3); p['t1'] = round(p['t1'] + VOZ_OFFSET, 3)
        for i in range(1, len(palabras)):                      # orden estricto
            palabras[i]['t0'] = max(palabras[i]['t0'], palabras[i - 1]['t0'] + 0.04)
        res['lineas'].append({'id': l['id'], 'ini': round(li['ini'] + VOZ_OFFSET, 3),
                              'fin': round(li['fin'] + VOZ_OFFSET, 3), 'palabras': palabras})
    res['duracion_voz'] = info['duracion']
    json.dump(res, open(os.path.join(out, 'voz', 'tiempos.json'), 'w'), ensure_ascii=False, indent=1)
    for t in res['transcripcion']: print(f"  {t['id']:32s} oído: {t['oido']}")
    return res



# ================================================================ DIBUJO: utilidades
def cl(x): return 0.0 if x < 0 else 1.0 if x > 1 else x
def pr(t, t0, d): return cl((t - t0) / d) if d > 0 else float(t >= t0)
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2
def back(x, s=0.9): x = cl(x); c = s + 1; return 1 + c * (x - 1) ** 3 + s * (x - 1) ** 2   # rebote ~4 %
def lerp(a, b, x): return a + (b - a) * x
def mezcla(c1, c2, x): return tuple(int(round(lerp(a, b, cl(x)))) for a, b in zip(c1, c2))


@functools.lru_cache(maxsize=512)
def fuente(fam, size, wght=700, wdth=100):
    f = ImageFont.truetype(os.path.join(FUENTES, 'Unbounded.ttf' if fam == 'U' else 'Archivo.ttf'),
                           max(4, int(round(size * S))))
    f.set_variation_by_axes([wght] if fam == 'U' else [wght, wdth])
    return f


_MED = ImageDraw.Draw(Image.new('L', (8, 8)))
def ancho(txt, f): return _MED.textlength(txt, font=f) / S


def fondo_base():
    """Noche con foco radial suave en (540, 820) y viñeta; con un poco de grano contra el banding."""
    yy, xx = np.mgrid[0:H * S, 0:W * S].astype(np.float32) / S
    d = np.sqrt(((xx - 540) / 820) ** 2 + ((yy - 820) / 980) ** 2)
    k = np.clip(1 - d, 0, 1) ** 1.6
    noche = np.array(NOCHE[:3], np.float32); foco = np.array(FOCO[:3], np.float32) * 1.06
    img = noche + (foco - noche) * k[..., None]
    vig = 1 - 0.30 * np.clip(np.sqrt(((xx - 540) / 760) ** 2 + ((yy - 900) / 1250) ** 2) - 0.55, 0, 1)
    img = img * vig[..., None]
    rng = np.random.default_rng(7)
    img += rng.normal(0, 0.9, img.shape[:2]).astype(np.float32)[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGB')


class Sprite:
    """Imagen RGBA a 2x con un ancla (ax, ay) en píxeles 2x y puntos de referencia (1x, relativos al ancla)."""
    def __init__(self, im, ax, ay, puntos=None):
        self.im = im; self.ax = ax; self.ay = ay; self.p = puntos or {}
        self.rgb = im.convert('RGB'); self.a = im.getchannel('A')

    def escalado(self, ex, ey=None):
        ey = ex if ey is None else ey
        if abs(ex - 1) < 1e-3 and abs(ey - 1) < 1e-3: return self
        w = max(1, int(round(self.im.width * ex))); h = max(1, int(round(self.im.height * ey)))
        return Sprite(self.im.resize((w, h), Image.BICUBIC), self.ax * ex, self.ay * ey,
                      {k: (v[0] * ex, v[1] * ey) if len(v) == 2 else (v[0] * ex, v[1] * ey, v[2] * ex, v[3] * ey)
                       for k, v in self.p.items()})


class Lienzo:
    def __init__(self, base):
        self.im = base.copy(); self.d = ImageDraw.Draw(self.im, 'RGBA')

    def pega(self, sp, x, y, a=1.0, ex=1.0, ey=None):
        """Pega el sprite con su ancla en (x, y) (coordenadas 1x)."""
        if a <= 0.004: return
        if ex != 1.0 or (ey is not None and ey != 1.0): sp = sp.escalado(ex, ey)
        px = int(round(x * S - sp.ax)); py = int(round(y * S - sp.ay))
        m = sp.a if a >= 0.996 else sp.a.point(lambda v: int(v * a))
        self.im.paste(sp.rgb, (px, py), m)

    def pega_im(self, im, x, y, a=1.0):
        """Pega una imagen RGBA (a 2x) con su esquina superior izquierda en (x, y) 1x."""
        m = im.getchannel('A')
        if a < 0.996: m = m.point(lambda v: int(v * a))
        self.im.paste(im.convert('RGB'), (int(round(x * S)), int(round(y * S))), m)

    def texto(self, x, y, txt, f, col, a=1.0, anchor='la'):
        # QA 13/12: con Pillow 13, ImageDraw.text NO mezcla el alfa del color sobre una imagen RGB (las formas
        # sí): todo texto con a < 1 salía opaco, así que no había fundidos de texto y dos rótulos que se
        # cruzaban en el mismo sitio se leían a la vez. Ahora el texto se pinta como máscara × opacidad.
        if a <= 0.004: return
        op = col[3] / 255 * a
        if op >= 0.996:
            self.d.text((x * S, y * S), txt, font=f, fill=col[:3], anchor=anchor); return
        l, t_, r, b = self.d.textbbox((x * S, y * S), txt, font=f, anchor=anchor)
        l, t_ = int(math.floor(l)) - 2, int(math.floor(t_)) - 2
        r, b = int(math.ceil(r)) + 2, int(math.ceil(b)) + 2
        if r <= l or b <= t_: return
        m = Image.new('L', (r - l, b - t_), 0)
        ImageDraw.Draw(m).text((x * S - l, y * S - t_), txt, font=f, fill=255, anchor=anchor)
        self.im.paste(tuple(col[:3]), (l, t_, r, b), m.point(lambda v: int(v * op + 0.5)))

    def rrect(self, x0, y0, x1, y1, r, fill=None, borde=None, grosor=0, a=1.0):
        if a <= 0.004: return
        self.d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S,
                                 fill=alpha(fill, fill[3] * a) if fill else None,
                                 outline=alpha(borde, borde[3] * a) if borde else None, width=int(round(grosor * S)))

    def linea(self, pts, col, grosor, a=1.0):
        if a <= 0.004: return
        self.d.line([(x * S, y * S) for x, y in pts], fill=alpha(col, col[3] * a), width=int(round(grosor * S)),
                    joint='curve')
        r = grosor * S / 2
        for x, y in (pts[0], pts[-1]):
            self.d.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=alpha(col, col[3] * a))

    def circulo(self, x, y, r, fill=None, borde=None, grosor=0, a=1.0):
        if a <= 0.004: return
        self.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S],
                       fill=alpha(fill, fill[3] * a) if fill else None,
                       outline=alpha(borde, borde[3] * a) if borde else None, width=int(round(grosor * S)))

    def resplandor(self, x, y, rx, ry, col, a):
        """Halo radial suave (aditivo aproximado con alfa)."""
        if a <= 0.004: return
        sp = _halo(int(rx), int(ry), col[:3])
        self.pega(sp, x, y, a)

    def final(self):
        return self.im.reduce(S)


@functools.lru_cache(maxsize=64)
def _halo(rx, ry, col):
    w, h = rx * 2 * S, ry * 2 * S
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    al = (np.clip(1 - d, 0, 1) ** 2 * 255).astype(np.uint8)
    im = Image.new('RGBA', (w, h), col + (0,)); im.putalpha(Image.fromarray(al))
    return Sprite(im, w / 2, h / 2)


def mascara(w, h, dibujo, suave=0.6):
    """Máscara L de w x h (px 2x) dibujada con la función dibujo(ImageDraw)."""
    m = Image.new('L', (w, h), 0); dibujo(ImageDraw.Draw(m))
    return m.filter(ImageFilter.GaussianBlur(suave)) if suave else m


def cilindro(w, h, base, lo=0.70, hi=1.03, brillo=0.45, pos=0.30, anch=0.09, vert=(1.03, 0.90),
             brillo2=0.0, pos2=0.74, anch2=0.05):
    """Relleno con sombreado de cilindro vertical (luz arriba a la izquierda)."""
    u = (np.arange(w, dtype=np.float32) + 0.5) / max(1, w)
    prof = lo + (hi - lo) * np.sin(np.pi * np.clip(u * 0.94 + 0.03, 0, 1)) ** 0.6
    spec = brillo * np.exp(-((u - pos) / anch) ** 2) + brillo2 * np.exp(-((u - pos2) / anch2) ** 2)
    v = np.linspace(vert[0], vert[1], h, dtype=np.float32)[:, None]
    b = np.array(base[:3], np.float32)
    col = b[None, None, :] * prof[None, :, None] * v[:, :, None]
    s = np.clip(spec, 0, 1)[None, :, None]
    col = col * (1 - s) + 255 * s
    return np.clip(col, 0, 255)


def compone(lienzo_np, alfa_np, col, m, x, y):
    """Pinta col (h, w, 3) con máscara m (L) en (x, y) sobre arrays RGBA float (lienzo, alfa)."""
    h, w = col.shape[:2]
    mm = np.asarray(m, np.float32)[:h, :w] / 255.0
    sl = (slice(y, y + h), slice(x, x + w))
    lienzo_np[sl] = lienzo_np[sl] * (1 - mm[..., None]) + col * mm[..., None]
    alfa_np[sl] = np.maximum(alfa_np[sl], mm)


def a_sprite(rgb, al, ax, ay, puntos=None, sombra=None):
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
    im.putalpha(Image.fromarray(np.clip(al * 255, 0, 255).astype(np.uint8)))
    if sombra:
        dx, dy, r, op = sombra
        sh = im.getchannel('A').filter(ImageFilter.GaussianBlur(r * S)).point(lambda v: int(v * op))
        base = Image.new('RGBA', im.size, (0, 0, 0, 0))
        capa = Image.new('RGBA', im.size, (2, 4, 10, 0)); capa.putalpha(sh)
        base.alpha_composite(capa, (int(dx * S), int(dy * S)))
        base.alpha_composite(im); im = base
    return Sprite(im, ax, ay, puntos)


@functools.lru_cache(maxsize=96)
def brillo_contorno(sp_key, col, radio, fuerza):
    """Halo de color alrededor de la silueta de un sprite (filo de luz), con margen para que no se corte."""
    sp = _SPRITES[sp_key]
    pad = int(radio * S * 3)
    a = Image.new('L', (sp.a.width + 2 * pad, sp.a.height + 2 * pad), 0); a.paste(sp.a, (pad, pad))
    a = a.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(radio * S))
    a = a.point(lambda v: min(255, int(v * fuerza)))
    im = Image.new('RGBA', a.size, col + (0,)); im.putalpha(a)
    return Sprite(im, sp.ax + pad, sp.ay + pad)


_SPRITES = {}
def registra(key, sp): _SPRITES[key] = sp; sp.key = key; return sp


# ================================================================ DIBUJO: objetos
@functools.lru_cache(maxsize=256)
def conector(tipo='L', var='orig', esc=1.0, cable=1150, desp=0.0, aspero=0.0, sombra=True):
    """Conector de pie, punta arriba, sin logotipos. tipo 'L' (Lightning) o 'C' (USB-C);
    var 'orig' (marfil, liso, brillante) o 'gen' (blanco frío, mate, varias piezas).
    desp: despiece 0..1 (la lámina se separa del collar). aspero: textura irregular 0..1.
    Ancla: centro de la punta, arriba (con desp=0). Puntos en 1x relativos al ancla."""
    k = S * esc
    def P(v): return int(round(v * k))
    gen = var == 'gen'
    bw, bh = (86, 136) if tipo == 'L' else (106, 112)
    hw, hh = (176, 206) if gen else (164, 224)
    cw, ch = bw + (34 if gen else 28), 18
    btw, bbw, bhh = (126, 66, 108) if gen else (116, 62, 118)
    cbw = 46 if gen else 48
    m, sube = 36, 40
    W1 = hw + 2 * m; cx = W1 / 2
    top = m + sube
    y0t = top - desp * sube; y1t = y0t + bh
    yc0 = top + bh - 4; yc1 = yc0 + ch
    yh0 = yc1 - 4; yh1 = yh0 + hh
    yb0 = yh1 - 12; yb1 = yb0 + bhh
    yk0 = yb1 - 14; yk1 = yk0 + cable
    Wp, Hp = P(W1), P(yk1 + 4)
    lz = np.zeros((Hp, Wp, 3), np.float32); al = np.zeros((Hp, Wp), np.float32)
    rng = np.random.default_rng(11)

    def parte(x0, y0, x1, y1, forma, rgbfun, r=0):
        X0, Y0, X1, Y1 = P(x0), P(y0), P(x1), P(y1)
        w, h = max(2, X1 - X0), max(2, Y1 - Y0)
        if forma == 'rr': mk = mascara(w, h, lambda d: d.rounded_rectangle([0, 0, w - 1, h - 1], radius=P(r), fill=255))
        elif forma == 'top': mk = mascara(w, h, lambda d: (d.rounded_rectangle([0, 0, w - 1, h - 1 + P(r)], radius=P(r), fill=255)))
        else: mk = mascara(w, h, forma)
        compone(lz, al, rgbfun(w, h), mk, X0, Y0)

    base_c = np.array((FRIO if gen else MARFIL)[:3], np.float32)
    # cable
    def cab(w, h):
        c = cilindro(w, h, base_c, lo=0.55, hi=1.0, brillo=0.10 if gen else 0.22, pos=0.33, anch=0.12, vert=(1.0, 0.95))
        if tipo == 'C' and not gen:   # trenzado
            yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
            per = 7 * k
            t1 = ((xx + yy * 0.75) % per) < per / 2; t2 = ((xx - yy * 0.75) % per) < per / 2
            c *= (1 - 0.06 * t1 - 0.04 * t2)[..., None]
        fade = np.clip(1 - (np.arange(h) / max(1, h) - 0.35) / 0.65, 0.35, 1)[:, None, None]
        return c * fade
    parte(cx - cbw / 2, yk0, cx + cbw / 2, yk1, 'rr', cab, r=4)
    # funda / alivio de tensión
    def bota_mask(d, w, h):
        tw, bwp = P(btw), P(bbw)
        d.polygon([((w - tw) / 2, 0), ((w + tw) / 2, 0), ((w + bwp) / 2, h - P(14)), ((w - bwp) / 2, h - P(14))], fill=255)
        d.rounded_rectangle([(w - bwp) / 2, h - P(30), (w + bwp) / 2, h - 1], radius=P(14), fill=255)
    def bota(w, h):
        c = cilindro(w, h, base_c, lo=0.62, hi=1.02, brillo=0.12 if gen else 0.35, pos=0.33, anch=0.07, vert=(0.92, 1.0))
        if gen:
            yy = np.arange(h, dtype=np.float32)[:, None]
            c *= (1 - 0.10 * (((yy / k) % 11) < 2.2))[..., None]
        return c
    parte(cx - btw / 2, yb0, cx + btw / 2, yb1, lambda d: bota_mask(d, P(btw), P(yb1) - P(yb0)), bota)
    # carcasa
    def carc(w, h):
        c = cilindro(w, h, base_c, lo=0.74 if not gen else 0.80, hi=1.03, brillo=0.62 if not gen else 0.16,
                     pos=0.27, anch=0.055 if not gen else 0.11, vert=(1.04, 0.84), brillo2=0.18 if not gen else 0.0)
        yy = np.arange(h, dtype=np.float32)[:, None] / max(1, h)
        c *= (1 - 0.20 * np.exp(-yy / 0.05))[..., None]        # oclusión bajo el collar
        if gen:   # junta de dos piezas y acabado mate con grano
            c *= (1 - 0.18 * (np.abs(yy - 0.32) < 0.006))[..., None]
            c *= (1 + 0.025 * rng.standard_normal((h, w)).astype(np.float32))[..., None]
        return c
    parte(cx - hw / 2, yh0, cx + hw / 2, yh1, 'rr', carc, r=30 if gen else 40)
    # collar / inserto de placa frontal (Apple: gris/metálico en el original; blanco o negro en el falso)
    def coll(w, h):
        if gen: return cilindro(w, h, (236, 236, 238), lo=0.86, hi=1.0, brillo=0.05, vert=(1.0, 0.92))
        return cilindro(w, h, (150, 156, 166), lo=0.55, hi=1.08, brillo=0.55, pos=0.3, anch=0.06, vert=(1.06, 0.85))
    parte(cx - cw / 2, yc0, cx + cw / 2, yc1, 'rr', coll, r=8)
    if gen:   # junta visible entre la lámina y el collar
        parte(cx - cw / 2 + 4, yc0, cx + cw / 2 - 4, yc0 + 2.2, 'rr', lambda w, h: np.full((h, w, 3), 70, np.float32), r=1)
    # punta metálica
    metal = (206, 210, 218) if not gen else (200, 202, 206)
    def punta(w, h):
        c = cilindro(w, h, metal, lo=0.50, hi=1.10, brillo=0.70 if not gen else 0.35, pos=0.27, anch=0.05,
                     vert=(1.07, 0.86), brillo2=0.35 if not gen else 0.12, pos2=0.72, anch2=0.04)
        if aspero > 0:
            g = rng.standard_normal((h, w)).astype(np.float32)
            g = np.asarray(Image.fromarray(np.clip(128 + g * 60, 0, 255).astype(np.uint8)).filter(
                ImageFilter.GaussianBlur(1.4 * k)), np.float32) / 128 - 1
            c *= (1 + aspero * 0.30 * g)[..., None]
            manchas = (rng.random((h, w)) > 0.985).astype(np.float32)
            manchas = np.asarray(Image.fromarray((manchas * 255).astype(np.uint8)).filter(
                ImageFilter.GaussianBlur(1.6 * k)), np.float32) / 255
            c *= (1 - aspero * 0.55 * np.clip(manchas * 3, 0, 1))[..., None]
        return c
    if tipo == 'L':
        def pm(d, w, h):
            if aspero > 0:   # borde irregular
                pts = []
                n = 18
                for i in range(n + 1): pts.append((i * w / n + rng.normal(0, 0.6 * k * aspero), P(14) * 0 + rng.normal(0, 0.8 * k * aspero) + (P(6) if i in (0, n) else 0)))
                for i in range(n + 1): pts.append((w - 1 + rng.normal(0, 0.7 * k * aspero), P(10) + i * (h - P(10)) / n))
                pts.append((0, h - 1))
                for i in range(n, -1, -1): pts.append((rng.normal(0, 0.7 * k * aspero), P(10) + i * (h - P(10)) / n))
                d.polygon(pts, fill=255)
            else:
                d.rounded_rectangle([0, 0, w - 1, h - 1 + P(16)], radius=P(16), fill=255)
        parte(cx - bw / 2, y0t, cx + bw / 2, y1t, lambda d: pm(d, P(bw), P(y1t) - P(y0t)), punta)
        # contactos: 8 en fila
        pitch = 0.80 * bw / 8; pw = pitch * (0.50 if not gen else 0.58); ph = bh * 0.32; cy0 = y0t + bh * 0.13
        oro_c = (214, 180, 104) if not gen else (226, 184, 66)
        for i in range(8):
            xx0 = cx - 0.40 * bw + pitch * (i + 0.5) - pw / 2
            jx = rng.normal(0, 0.5) if gen else 0; jy = rng.normal(0, 1.4) if gen else 0; jh = rng.normal(0, 2.0) if gen else 0
            def cont(w, h, oro_c=oro_c):
                c = cilindro(w, h, oro_c, lo=0.78, hi=1.12, brillo=0.25 if not gen else 0.1, pos=0.35, anch=0.2, vert=(1.08, 0.9))
                if gen and aspero > 0:
                    c *= (1 + aspero * 0.18 * rng.standard_normal((h, w)).astype(np.float32))[..., None]
                return c
            if gen: parte(xx0 + jx, cy0 + jy, xx0 + jx + pw, cy0 + jy + ph + jh, 'rr', cont, r=0.4)
            else: parte(xx0, cy0, xx0 + pw, cy0 + ph, 'rr', cont, r=pw / 2)
        pc = (cx - 0.40 * bw - W1 / 2, cy0 - top, cx + 0.40 * bw - W1 / 2, cy0 + ph - top)
    else:
        parte(cx - bw / 2, y0t, cx + bw / 2, y1t + 8, 'rr', punta, r=bw * 0.30)
        # boca ovalada (se ve un poco desde arriba) con lengüeta
        ow, oh = bw * 0.80, bh * 0.20
        def boca(w, h):
            c = np.zeros((h, w, 3), np.float32) + np.array([24, 27, 34], np.float32)
            yy = np.arange(h, dtype=np.float32)[:, None] / h
            return c * (0.8 + 0.4 * yy)[..., None]
        parte(cx - ow / 2, y0t + 7, cx + ow / 2, y0t + 7 + oh, 'rr', boca, r=oh / 2)
        parte(cx - ow * 0.33, y0t + 7 + oh * 0.42, cx + ow * 0.33, y0t + 7 + oh * 0.62, 'rr',
              lambda w, h: cilindro(w, h, (120, 126, 136), lo=0.8, hi=1.1, brillo=0.2), r=2)
        if gen:   # costura del casquillo
            parte(cx - bw / 2 + 3, y0t + bh * 0.55, cx + bw / 2 - 3, y0t + bh * 0.55 + 1.6, 'rr',
                  lambda w, h: np.full((h, w, 3), 96, np.float32), r=0.5)
        pc = (-ow / 2, y0t + 7 - top, ow / 2, y0t + 7 + oh - top)
    pts = {'punta': (cx - bw / 2 - W1 / 2, y0t - top, cx + bw / 2 - W1 / 2, y1t - top),
           'contactos': pc,
           'collar': (cx - cw / 2 - W1 / 2, yc0 - top, cx + cw / 2 - W1 / 2, yc1 - top),
           'junta': (cx - cw / 2 - W1 / 2, y1t - top - 6, cx + cw / 2 - W1 / 2, yc0 - top + 8),
           'carcasa': (cx - hw / 2 - W1 / 2, yh0 - top, cx + hw / 2 - W1 / 2, yh1 - top),
           'pieza': (cx - cw / 2 - W1 / 2, y0t - top, cx + cw / 2 - W1 / 2, yc1 - top)}
    pts = {kk: tuple(v * esc for v in vv) for kk, vv in pts.items()}
    key = ('con', tipo, var, esc, cable, desp, aspero, sombra)
    return registra(key, a_sprite(lz, al, P(cx), P(top), pts, sombra=(10, 18, 16, 0.65) if sombra else None))


def caja_pts(sp, nombre, x, y, e=1.0):
    """Caja (1x, pantalla) de un punto con nombre de un conector pegado en (x, y) con escala extra e."""
    x0, y0, x1, y1 = sp.p[nombre]
    return (x + x0 * e, y + y0 * e, x + x1 * e, y + y1 * e)


@functools.lru_cache(maxsize=32)
def adaptador(esc=1.0, sombra=True):
    """Adaptador de 20 W en vista 3/4, sin logotipo; clavijas europeas redondas arriba, puerto USB-C de frente."""
    k = S * esc
    def P(v): return int(round(v * k))
    fw, fh, dx, dy = 230, 236, 58, 40
    m = 40; pin_h = 108
    W1 = fw + dx + 2 * m; H1 = fh + dy + pin_h + 2 * m
    ox, oy = m, m + pin_h
    Wp, Hp = P(W1), P(H1)
    lz = np.zeros((Hp, Wp, 3), np.float32); al = np.zeros((Hp, Wp), np.float32)
    marf = np.array(MARFIL[:3], np.float32)
    sil0 = Image.new('L', (Wp, Hp), 0)
    ImageDraw.Draw(sil0).polygon([(P(ox), P(oy + dy)), (P(ox + dx), P(oy)), (P(ox + fw + dx), P(oy)), (P(ox + fw + dx), P(oy + fh)),
                                  (P(ox + fw), P(oy + dy + fh)), (P(ox), P(oy + dy + fh))], fill=255)
    sil = sil0.filter(ImageFilter.GaussianBlur(P(20))).point(lambda v: 0 if v < 110 else 255 if v > 150 else int((v - 110) * 255 / 40))
    sil = sil.filter(ImageFilter.GaussianBlur(0.7))
    silf = np.asarray(sil, np.float32) / 255
    def cara(poly):
        mk = Image.new('L', (Wp, Hp), 0); ImageDraw.Draw(mk).polygon([(P(x), P(y)) for x, y in poly], fill=255)
        return np.asarray(mk.filter(ImageFilter.GaussianBlur(P(2.5))), np.float32) / 255 * silf
    yy, xx = np.mgrid[0:Hp, 0:Wp].astype(np.float32)
    u = (xx - P(ox)) / max(1, P(fw)); v = (yy - P(oy + dy)) / max(1, P(fh))
    front = marf * (0.90 + 0.10 * np.clip(np.sin(np.pi * np.clip(u * 0.8 + 0.1, 0, 1)), 0, 1) ** 0.7)[..., None] * (1.03 - 0.16 * np.clip(v, 0, 1))[..., None]
    spec = 0.28 * np.exp(-((u - 0.2) / 0.07) ** 2)
    front = front * (1 - spec[..., None]) + 255 * spec[..., None]
    top = marf * (1.0 + 0.04 * (xx - P(ox)) / max(1, P(fw + dx)))[..., None]
    side = marf * (0.72 - 0.08 * np.clip((yy - P(oy)) / max(1, P(fh + dy)), 0, 1))[..., None]
    mf = cara([(ox - 30, oy + dy), (ox + fw, oy + dy), (ox + fw, oy + dy + fh + 30), (ox - 30, oy + dy + fh + 30)])
    mt = cara([(ox - 30, oy + dy), (ox + dx - 10, oy - 30), (ox + fw + dx + 30, oy - 30), (ox + fw, oy + dy)])
    ms = cara([(ox + fw, oy + dy), (ox + fw + dx + 30, oy - 30), (ox + fw + dx + 30, oy + fh + 30), (ox + fw, oy + dy + fh + 30)])
    for col, mk in ((side, ms), (top, mt), (front, mf)):
        lz[:] = lz * (1 - mk[..., None]) + col * mk[..., None]
    al[:] = silf
    # filo de luz en la arista frontal superior
    filo = Image.new('L', (Wp, Hp), 0)
    ImageDraw.Draw(filo).line([(P(ox + 14), P(oy + dy)), (P(ox + fw - 6), P(oy + dy))], fill=255, width=max(1, P(2)))
    ff_ = np.asarray(filo.filter(ImageFilter.GaussianBlur(P(1.5))), np.float32) / 255 * silf * 0.7
    lz[:] = lz * (1 - ff_[..., None]) + 255 * ff_[..., None]
    # puerto USB-C
    pw_, ph_ = 100, 28; px0 = ox + fw / 2 - pw_ / 2; py0 = oy + dy + fh * 0.64
    pm = mascara(Wp, Hp, lambda d: d.rounded_rectangle([P(px0), P(py0), P(px0 + pw_), P(py0 + ph_)], radius=P(ph_ / 2), fill=255))
    compone(lz, al, np.full((Hp, Wp, 3), (30, 33, 40), np.float32), pm, 0, 0)
    tm = mascara(Wp, Hp, lambda d: d.rounded_rectangle([P(px0 + 22), P(py0 + 11), P(px0 + pw_ - 22), P(py0 + 17)], radius=P(3), fill=255))
    compone(lz, al, np.full((Hp, Wp, 3), (110, 116, 126), np.float32), tm, 0, 0)
    # clavijas (casquillo + punta metálica) sobre la cara superior
    for f_ in (0.30, 0.70):
        cxp = ox + dx / 2 + fw * f_; cyp = oy + dy / 2
        dpin = 24
        manga = mascara(P(dpin + 10), P(44), lambda d: d.rounded_rectangle([0, 0, P(dpin + 10) - 1, P(44) - 1], radius=P(9), fill=255))
        compone(lz, al, cilindro(P(dpin + 10), P(44), marf, lo=0.78, hi=1.02, brillo=0.25), manga, P(cxp - (dpin + 10) / 2), P(cyp - 38))
        pin = mascara(P(dpin), P(pin_h - 6), lambda d: d.rounded_rectangle([0, 0, P(dpin) - 1, P(pin_h - 6) - 1], radius=P(dpin / 2), fill=255))
        compone(lz, al, cilindro(P(dpin), P(pin_h - 6), (196, 200, 208), lo=0.45, hi=1.1, brillo=0.7, pos=0.3, anch=0.08, vert=(1.1, 0.8)),
                pin, P(cxp - dpin / 2), P(cyp - 38 - (pin_h - 6) + 10))
        base = mascara(P(dpin + 14), P(12), lambda d: d.ellipse([0, 0, P(dpin + 14) - 1, P(12) - 1], fill=255))
        compone(lz, al, np.full((P(12), P(dpin + 14), 3), (196, 192, 184), np.float32), base, P(cxp - (dpin + 14) / 2), P(cyp - 6))
    im = a_sprite(lz, al, Wp / 2, Hp / 2, {'cuerpo': (ox - W1 / 2, oy - pin_h - H1 / 2 + 10, ox + fw + dx - W1 / 2, oy + dy + fh - H1 / 2)},
                  sombra=(12, 20, 18, 0.7) if sombra else None)
    d = ImageDraw.Draw(im.im)
    d.text((P(ox + fw / 2), P(oy + dy + fh * 0.36)), '20 W', font=fuente('A', 26 * esc, 600), fill=(200, 196, 188, 255), anchor='mm')
    im.rgb = im.im.convert('RGB')
    return registra(('adap', esc, sombra), im)


@functools.lru_cache(maxsize=16)
def rollo_cable(esc=1.0):
    """Cable enrollado (dibujado) con su conector USB-C asomando arriba a la derecha."""
    k = S * esc
    def P(v): return int(round(v * k))
    W1, H1 = 520, 380
    Wp, Hp = P(W1), P(H1)
    lz = np.zeros((Hp, Wp, 3), np.float32); al = np.zeros((Hp, Wp), np.float32)
    marf = np.array(MARFIL[:3], np.float32)
    yy, xx = np.mgrid[0:Hp, 0:Wp].astype(np.float32)
    cx0, cy0 = 175, 220
    anillos = [(128, 96, -6, 8), (122, 90, 4, 2), (116, 86, -2, -4), (126, 94, 6, 5), (120, 88, 0, 0)]
    for i, (rx, ry, ox, oy) in enumerate(anillos):
        cxr, cyr = cx0 + ox, cy0 + oy
        g = 17
        mk = mascara(Wp, Hp, lambda d: d.ellipse([P(cxr - rx), P(cyr - ry), P(cxr + rx), P(cyr + ry)], outline=255, width=P(g)))
        d = np.sqrt(((xx - P(cxr)) / P(rx)) ** 2 + ((yy - P(cyr)) / P(ry)) ** 2)
        tub = np.clip((1 - d) / (g / min(rx, ry)) , 0, 1)          # 0 fuera .. 1 dentro del tubo
        lum = (0.72 + 0.30 * np.clip(np.sin(np.pi * tub), 0, 1) ** 0.8) * (0.98 - 0.12 * (yy / Hp)) - 0.03 * i
        compone(lz, al, marf * lum[..., None], mk, 0, 0)
    bm = mascara(Wp, Hp, lambda d: d.rounded_rectangle([P(cx0 - 36), P(cy0 + 62), P(cx0 + 36), P(cy0 + 122)], radius=P(12), fill=255))
    compone(lz, al, cilindro(Wp, Hp, marf, lo=0.86, hi=1.02, brillo=0.15) * 0 + marf * 0.97, bm, 0, 0)
    sp = a_sprite(lz, al, P(cx0), P(cy0), sombra=(10, 16, 14, 0.6))
    c = conector('C', 'orig', round(0.58 * esc, 3), 70, 0.0, 0.0, False)
    rot = c.im.rotate(-38, resample=Image.BICUBIC, expand=True)
    sp.im.alpha_composite(rot, (int(P(cx0 + 40)), int(P(0))))
    sp.rgb = sp.im.convert('RGB'); sp.a = sp.im.getchannel('A')
    return registra(('rollo', esc), sp)


@functools.lru_cache(maxsize=8)
def telefono(w=290, h=470):
    """Teléfono genérico de frente (sin logotipo ni botones), parte de arriba fundida con el fondo."""
    Wp, Hp = int((w + 60) * S), int((h + 60) * S)
    lz = np.zeros((Hp, Wp, 3), np.float32); al = np.zeros((Hp, Wp), np.float32)
    o = 30 * S
    body = mascara(Wp, Hp, lambda d: d.rounded_rectangle([o, o, o + w * S, o + h * S], radius=56 * S, fill=255))
    yy = np.arange(Hp, dtype=np.float32)[:, None, None] / Hp
    compone(lz, al, np.zeros((Hp, Wp, 3), np.float32) + np.array([22, 27, 39], np.float32) * (1.05 - 0.3 * yy), body, 0, 0)
    pant = mascara(Wp, Hp, lambda d: d.rounded_rectangle([o + 11 * S, o + 11 * S, o + (w - 11) * S, o + (h - 11) * S], radius=46 * S, fill=255))
    compone(lz, al, np.zeros((Hp, Wp, 3), np.float32) + np.array([12, 15, 23], np.float32), pant, 0, 0)
    borde = mascara(Wp, Hp, lambda d: d.rounded_rectangle([o, o, o + w * S, o + h * S], radius=56 * S, outline=255, width=3 * S))
    compone(lz, al, np.zeros((Hp, Wp, 3), np.float32) + np.array(MARFIL[:3], np.float32) * 0.42, borde, 0, 0)
    puerto = mascara(Wp, Hp, lambda d: d.rounded_rectangle([o + (w / 2 - 34) * S, o + (h - 4) * S, o + (w / 2 + 34) * S, o + (h + 3) * S], radius=4 * S, fill=255))
    compone(lz, al, np.zeros((Hp, Wp, 3), np.float32) + 8, puerto, 0, 0)
    fade = np.clip((np.arange(Hp, dtype=np.float32) / Hp - 0.03) / 0.16, 0, 1)[:, None] ** 1.5
    al = al * fade
    return registra(('tel', w, h), a_sprite(lz, al, Wp / 2, o, {}))      # ancla: centro arriba del cuerpo


def bateria(lz, cx, cy, e=1.0, nivel=0.65, rayo=1.0, apagada=0.0, a=1.0):
    """Icono de batería con rayo dorado. apagada 0..1 la pasa a gris sin rayo."""
    w, h = 132 * e, 62 * e
    x0, y0 = cx - w / 2, cy - h / 2
    lz.rrect(x0, y0, x0 + w, y0 + h, 14 * e, borde=MARFIL, grosor=5 * e, a=0.9 * a)
    lz.rrect(x0 + w + 4 * e, cy - 12 * e, x0 + w + 13 * e, cy + 12 * e, 4 * e, fill=MARFIL, a=0.9 * a)
    col = mezcla(ORO, GRIS_OFF, apagada) + (255,)
    lz.rrect(x0 + 10 * e, y0 + 10 * e, x0 + 10 * e + (w - 20 * e) * nivel, y0 + h - 10 * e, 7 * e, fill=col, a=a)
    if rayo > 0.01:
        pts = [(0.10, -0.42), (-0.16, 0.06), (0.0, 0.06), (-0.10, 0.44), (0.18, -0.08), (0.02, -0.08)]
        poly = [(cx + px * h * 1.15 * S / S, cy + py * h * 1.15) for px, py in pts]
        lz.d.polygon([(x * S, y * S) for x, y in poly], fill=alpha(NOCHE, 255 * rayo * a))
        poly2 = [(cx + px * h * 0.95, cy + py * h * 0.95) for px, py in pts]
        lz.d.polygon([(x * S, y * S) for x, y in poly2], fill=alpha(MARFIL, 255 * rayo * a))


def check(lz, cx, cy, r, a=1.0, fondo=ORO, trazo=NOCHE, e=1.0):
    if a <= 0.004: return
    lz.circulo(cx, cy, r * e, fill=fondo, a=a)
    pts = [(cx - 0.42 * r * e, cy + 0.02 * r * e), (cx - 0.12 * r * e, cy + 0.32 * r * e), (cx + 0.45 * r * e, cy - 0.30 * r * e)]
    lz.linea(pts, trazo, max(2, 0.17 * r * e), a=a)


def equis(lz, cx, cy, r, a=1.0, fondo=GRIS_OFF, trazo=MARFIL, e=1.0):
    if a <= 0.004: return
    lz.circulo(cx, cy, r * e, fill=fondo, a=a)
    q = 0.34 * r * e
    lz.linea([(cx - q, cy - q), (cx + q, cy + q)], trazo, max(2, 0.15 * r * e), a=a)
    lz.linea([(cx - q, cy + q), (cx + q, cy - q)], trazo, max(2, 0.15 * r * e), a=a)


def aviso(lz, cx, cy, r, a=1.0, e=1.0, sacude=0.0):
    """Círculo rojo con «!» (solo Lightning, L04)."""
    if a <= 0.004: return
    cx += sacude
    lz.circulo(cx, cy, r * e * 1.35, fill=ROJO, a=0.18 * a)
    lz.circulo(cx, cy, r * e, fill=ROJO, a=a)
    lz.rrect(cx - 0.11 * r * e, cy - 0.55 * r * e, cx + 0.11 * r * e, cy + 0.18 * r * e, 0.1 * r * e, fill=MARFIL, a=a)
    lz.circulo(cx, cy + 0.45 * r * e, 0.12 * r * e, fill=MARFIL, a=a)


def pregunta(lz, cx, cy, r, a=1.0, e=1.0):
    if a <= 0.004: return
    lz.circulo(cx, cy, r * e, fill=TINTA, borde=MARFIL, grosor=3, a=a)
    lz.texto(cx, cy + 2 * e, '?', fuente('U', 0.95 * r * e, 800), MARFIL, a=a, anchor='mm')


def caja_oro(lz, x0, y0, x1, y1, a=1.0, r=14, g=3.2):
    """Recuadro dorado con resplandor (como los recuadros naranjas de la referencia)."""
    if a <= 0.004: return
    pad = 26
    w, h = int((x1 - x0 + 2 * pad) * S), int((y1 - y0 + 2 * pad) * S)
    if w < 4 or h < 4: return
    capa = Image.new('L', (w, h), 0)
    ImageDraw.Draw(capa).rounded_rectangle([pad * S, pad * S, w - pad * S, h - pad * S], radius=r * S, outline=255, width=int(7 * S))
    capa = capa.filter(ImageFilter.GaussianBlur(7 * S)).point(lambda v: int(min(255, v * 1.25) * a))
    lz.im.paste(Image.new('RGB', (w, h), ORO[:3]), (int((x0 - pad) * S), int((y0 - pad) * S)), capa)
    lz.rrect(x0, y0, x1, y1, r, borde=ORO, grosor=g, a=a)


def ficha(lz, x, y, txt, size=30, a=1.0, ancla='c', fondo=TINTA, borde=ORO, col=MARFIL, wght=600, icono=None,
          padx=22, alto=None, fam='A', grosor=2):
    """Pastilla con texto. ancla 'c' (centro), 'l' (izquierda) o 'r'. Devuelve la caja (1x)."""
    f = fuente(fam, size, wght)
    tw = ancho(txt, f); h = alto or size * 1.62
    iw = (h * 0.62 + 10) if icono else 0
    w = tw + 2 * padx + iw
    x0 = x - w / 2 if ancla == 'c' else x if ancla == 'l' else x - w
    y0 = y - h / 2
    if a > 0.004:
        lz.rrect(x0, y0, x0 + w, y0 + h, h / 2, fill=fondo, borde=borde, grosor=grosor if borde else 0, a=a)
        if icono == 'check': check(lz, x0 + padx + h * 0.31 - 4, y, h * 0.31, a=a)
        elif icono == 'aviso': aviso(lz, x0 + padx + h * 0.31 - 4, y, h * 0.31, a=a)
        elif icono == 'equis': equis(lz, x0 + padx + h * 0.31 - 4, y, h * 0.31, a=a)
        lz.texto(x0 + padx + iw, y + size * 0.03, txt, f, col, a=a, anchor='lm')
    return (x0, y0, x0 + w, y0 + h)


def texto_rico(lz, cx, y, runs, f, a=1.0, anchor_y='t'):
    """Texto centrado en cx con tramos de color [(texto, color)]. y es la parte de arriba (o el centro si anchor_y='m')."""
    tot = sum(ancho(t, f) for t, c in runs); x = cx - tot / 2
    for t, c in runs:
        lz.texto(x, y, t, f, c, a=a, anchor='ls' if anchor_y == 'b' else ('lm' if anchor_y == 'm' else 'la'))
        x += ancho(t, f)
    return tot


def rotulo(lz, y, lineas, size=52, wght=800, a=1.0, dy=0.0, max_w=880, inter=1.18):
    """Rótulo de sección en Unbounded mayúsculas. lineas: lista de listas de tramos [(texto, color)]."""
    if a <= 0.004: return
    while True:
        f = fuente('U', size, wght)
        if max(sum(ancho(t, f) for t, c in ln) for ln in lineas) <= max_w or size < 20: break
        size -= 2
    for i, ln in enumerate(lineas):
        texto_rico(lz, 540, y + dy + i * size * inter, ln, f, a=a)


def fuente_apple(lz, txt, a=1.0, derecha=False):
    """Línea de fuente abajo, dentro de x 90-840 (o en la columna derecha, en dos líneas, si abajo hay un primer plano)."""
    if a <= 0.004: return
    f = fuente('A', 25, 450)            # QA 13/12: 25 px como mínimo de letra pequeña (antes 24 y bajaba a 23,5)
    txt = txt.replace('artículo', 'art.')
    if derecha:
        corte = txt.find(' (')
        l1, l2 = (txt[:corte], txt[corte + 1:]) if corte > 0 else (txt, '')
        l1 = l1.replace('artículo', 'art.')
        while max(ancho(l1, f), ancho(l2, f)) > 400: f = fuente('A', f.size / S - 1, 450)
        w = max(ancho(l1, f), ancho(l2, f))
        lz.rrect(552, 1064, 552 + w + 22, 1132, 16, fill=alpha(NOCHE, 200), a=a)
        lz.texto(563, 1084, l1, f, GRIS_CL, a=a * 0.9, anchor='lm')
        lz.texto(563, 1113, l2, f, GRIS_CL, a=a * 0.9, anchor='lm')
        return
    while ancho(txt, f) > 735: f = fuente('A', f.size / S - 1, 450)     # caja hasta x≈847 (< 853)
    w = ancho(txt, f)
    lz.rrect(92, 1194, 92 + w + 20, 1230, 18, fill=alpha(NOCHE, 200), a=a)
    lz.texto(102, 1212, txt, f, GRIS_CL, a=a * 0.9, anchor='lm')


def destellos(lz, cx, cy, t, n=10, radio=150, col=ORO_T, semilla=3):
    """Puntitos dorados que salen y se desvanecen (t 0..1)."""
    if t <= 0 or t >= 1: return
    rng = np.random.default_rng(semilla)
    for i in range(n):
        ang = rng.uniform(0, 2 * np.pi); dist = radio * (0.5 + 0.6 * rng.random()) * eo(t)
        x, y = cx + np.cos(ang) * dist, cy + np.sin(ang) * dist
        r = (3 + 4 * rng.random()) * (1 - t)
        estrella(lz, x, y, r * 2.2, col, a=(1 - t) ** 1.2)


def estrella(lz, x, y, r, col, a=1.0):
    pts = []
    for i in range(8):
        ang = i * np.pi / 4; rr = r if i % 2 == 0 else r * 0.28
        pts.append(((x + np.cos(ang) * rr) * S, (y + np.sin(ang) * rr) * S))
    lz.d.polygon(pts, fill=alpha(col, 255 * a))


# ================================================================ FOTOS REALES
BALANCE_BLANCOS = {'fotos/recortes/cable.png': (236, 233, 226),            # gris medio objetivo: blanco algo cálido
                   'fotos/reales/cajas-frente-usb-c.jpg': (206, 203, 197)}


@functools.lru_cache(maxsize=16)
def foto(ruta_rel, caja_w, caja_h, modo='contain', recorte=None, radio=0, centro_y=0.5):
    """Foto real a 2x encajada en caja_w x caja_h (1x). recorte: (x0, y0, x1, y1) en px originales."""
    im = Image.open(os.path.join(REPO, ruta_rel)).convert('RGBA')
    if recorte: im = im.crop(recorte)
    if ruta_rel in BALANCE_BLANCOS:      # corrección de balance de blancos (la foto real sale azulada)
        a_ = np.asarray(im, np.float32); m_ = a_[..., 3] > 200
        med = a_[m_][:, :3].mean(0); objetivo = np.array(BALANCE_BLANCOS[ruta_rel], np.float32)
        k_ = objetivo / med * med.mean() / objetivo.mean()
        a_[..., :3] = np.clip(a_[..., :3] * k_, 0, 255)
        im = Image.fromarray(a_.astype(np.uint8), 'RGBA')
    W2, H2 = int(caja_w * S), int(caja_h * S)
    if modo == 'contain':
        k = min(W2 / im.width, H2 / im.height)
        im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    else:
        k = max(W2 / im.width, H2 / im.height)
        im = im.resize((int(im.width * k + 0.5), int(im.height * k + 0.5)), Image.LANCZOS)
        x0 = (im.width - W2) // 2; y0 = int((im.height - H2) * centro_y)
        im = im.crop((x0, y0, x0 + W2, y0 + H2))
        if radio:
            m = Image.new('L', im.size, 0)
            ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=radio * S, fill=255)
            im.putalpha(ImageChops.multiply(im.getchannel('A'), m.filter(ImageFilter.GaussianBlur(0.7))))
    sp = Sprite(im, im.width / 2, im.height / 2)
    return registra(('foto', ruta_rel, caja_w, caja_h, modo, recorte, radio), sp)


@functools.lru_cache(maxsize=4)
def logo(ancho_px=330):
    im = Image.open(os.path.join(REPO, 'marca/v3/movil-p_logo-horizontal-oscuro-transparente.png')).convert('RGBA')
    w = int(ancho_px * S); im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    return Sprite(im, im.width / 2, im.height / 2)


@functools.lru_cache(maxsize=8)
def sombra_suave(w, h, r, op=0.55):
    """Sombra difusa de una tarjeta (sprite oscuro)."""
    pad = int(r * 2.5)
    im = Image.new('L', (int((w + 2 * pad) * S), int((h + 2 * pad) * S)), 0)
    ImageDraw.Draw(im).rounded_rectangle([pad * S, pad * S, (pad + w) * S, (pad + h) * S], radius=24 * S, fill=int(255 * op))
    im = im.filter(ImageFilter.GaussianBlur(r * S))
    out = Image.new('RGBA', im.size, (0, 2, 8, 0)); out.putalpha(im)
    return Sprite(out, out.width / 2, out.height / 2)


@functools.lru_cache(maxsize=8)
def lazo():
    """Lazo dorado sencillo (vectorial)."""
    w, h = 170, 130
    im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def P(x, y): return (x * S, y * S)
    oro2 = ORO[:3] + (255,); osc = ORO_OSC[:3] + (255,); cla = ORO_T[:3] + (255,)
    d.polygon([P(85, 62), P(18, 20), P(8, 58), P(22, 96)], fill=osc)
    d.polygon([P(85, 62), P(152, 20), P(162, 58), P(148, 96)], fill=osc)
    d.polygon([P(85, 62), P(24, 28), P(16, 58), P(28, 88)], fill=oro2)
    d.polygon([P(85, 62), P(146, 28), P(154, 58), P(142, 88)], fill=oro2)
    d.polygon([P(78, 66), P(52, 126), P(66, 118), P(74, 128)], fill=osc)
    d.polygon([P(92, 66), P(118, 126), P(104, 118), P(96, 128)], fill=osc)
    d.ellipse([P(70, 47)[0], P(70, 47)[1], P(100, 77)[0], P(100, 77)[1]], fill=cla)
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    return Sprite(im, im.width / 2, im.height / 2)


@functools.lru_cache(maxsize=8)
def pastilla_sprite(txt, size, fam, wght, fondo, col, padx=30):
    f = fuente(fam, size, wght); tw = ancho(txt, f); h = size * 1.7; w = tw + 2 * padx
    im = Image.new('RGBA', (int((w + 40) * S), int((h + 40) * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20 * S, 20 * S, (20 + w) * S, (20 + h) * S], radius=h / 2 * S, fill=fondo)
    d.text(((20 + w / 2) * S, (20 + h / 2 + size * 0.04) * S), txt, font=f, fill=col, anchor='mm')
    return Sprite(im, im.width / 2, 20 * S)          # ancla: centro arriba (cuelga de ahí)


@functools.lru_cache(maxsize=8)
def mascara_texto(txt, size, wght):
    f = fuente('U', size, wght)
    l, t, r, b = f.getbbox(txt)
    m = Image.new('L', (r - l + 40, b - t + 40), 0)
    ImageDraw.Draw(m).text((20 - l, 20 - t), txt, font=f, fill=255)
    return m, (r - l + 40) / 2, (b - t + 40) / 2


def precio_grande(lz, cx, cy, txt, size, a=1.0, esc=1.0, brillo=-1.0, col=ORO_T, wght=800):
    """Precio enorme en oro con barrido de brillo (brillo 0..1 = posición del reflejo)."""
    if a <= 0.004: return
    m, ax, ay = mascara_texto(txt, round(size * esc, 1), wght)
    capa = Image.new('RGB', m.size, col[:3])
    if 0 <= brillo <= 1:
        w, h = m.size
        xx = np.arange(w, dtype=np.float32)[None, :] + np.arange(h, dtype=np.float32)[:, None] * 0.35
        pos = -0.2 * w + brillo * 1.6 * w
        band = np.clip(1 - np.abs(xx - pos) / (0.07 * w), 0, 1)[..., None]
        arr = np.asarray(capa, np.float32) * (1 - band * 0.75) + 255 * band * 0.75
        capa = Image.fromarray(arr.astype(np.uint8))
    mm = m if a >= 0.996 else m.point(lambda v: int(v * a))
    lz.im.paste(capa, (int(cx * S - ax), int(cy * S - ay)), mm)


# ================================================================ TIEMPOS DE ESCENA
class Linea:
    def __init__(self, d):
        self.id = d['id']; self.ini = d['ini']; self.fin = d['fin']; self.pal = d['palabras']
    def w(self, i): return self.pal[i]['t0']
    def w1(self, i): return self.pal[i]['t1']


def carga_tiempos(out):
    tj = json.load(open(os.path.join(out, 'voz', 'tiempos.json')))
    ls = [Linea(d) for d in tj['lineas']]
    return ls, {l.id[:3]: l for l in ls}


def cortes_escena(ls):
    c = [0.0]
    for l in ls[1:]: c.append(min(l.ini, l.w(0)) - 0.10)
    return c


# ================================================================ ESCENAS
def flota(t, fase, amp=3.0, f=0.45): return amp * math.sin(2 * math.pi * f * t + fase)


def esc_L01(lz, t, L, Ls):
    sube = back(pr(t, 0.0, 0.42)); oy = (1 - sube) * 60
    eg = eo(pr(t, L.w(1), 0.25)); eor = eo(pr(t, L.w(3), 0.25))
    rotulo(lz, 462, [[('¿GENÉRICO U ', MARFIL), ('ORIGINAL?', ORO_T)]], size=52)
    sg = conector('L', 'gen', 1.15); so = conector('L', 'orig', 1.15)
    xg, xo = 345, 735
    yg = 660 + oy - 12 * eg + flota(t, 0); yo = 660 + oy - 12 * eor + flota(t, 1.6)
    if eor > 0: lz.pega(brillo_contorno(so.key, ORO[:3], 9, 1.5), xo, yo, a=0.85 * eor)
    lz.pega(sg, xg, yg); lz.pega(so, xo, yo)
    f = fuente('A', 30, 700)
    lz.texto(xg, 612 + oy * 0.5 - 12 * eg, 'GENÉRICO', f, mezcla(GRIS, MARFIL, eg) + (255,), anchor='mm')
    lz.texto(xo, 612 + oy * 0.5 - 12 * eor, 'ORIGINAL', f, ORO_T, anchor='mm')


def esc_L02(lz, t, L, Ls):
    t_sep = L.w(4)
    j = eio(pr(t, L.ini - 0.12, 0.38))
    s = back(pr(t, t_sep, 0.42))
    push = 1 + 0.10 * eio(pr(t, L.ini, max(0.3, t_sep - L.ini))) * (1 - eo(pr(t, t_sep, 0.35)))
    xg = lerp(lerp(345, 528, j), 330, s); xo = lerp(lerp(735, 552, j), 750, s)
    sola = j * (1 - eo(pr(t, t_sep, 0.25)))
    def cam(x, y): return 540 + (x - 540) * push, 900 + (y - 900) * push
    e = round(1.15 * push, 2)
    sg = conector('L', 'gen', e); so = conector('L', 'orig', e)
    gx, gy = cam(xg, 648 + flota(t, 0)); ox, oy = cam(xo, 648 + flota(t, 1.6))
    lz.pega(sg, gx, gy, a=1 - 0.45 * sola); lz.pega(so, ox, oy, a=1 - 0.40 * sola)
    sal = eo(pr(t, t_sep - 0.16, 0.12)); ec = eo(pr(t, t_sep - 0.03, 0.22))
    rotulo(lz, 462, [[('POR FUERA SE PARECEN', MARFIL)]], size=50, a=1 - sal, dy=-10 * sal)
    rotulo(lz, 462, [[('PERO NO SON ', MARFIL), ('IGUALES', ORO_T)]], size=50, a=ec, dy=10 * (1 - ec))
    # línea dorada y «≠»
    lp = eo(pr(t, t_sep + 0.05, 0.35))
    if lp > 0: lz.linea([(540, 612), (540, 612 + 560 * lp)], ORO, 2.5)
    ne = back(pr(t, t_sep + 0.12, 0.3))
    if ne > 0:
        lz.circulo(540, 880, 58 * ne, fill=NOCHE, borde=ORO, grosor=2.5)
        lz.texto(540, 884, '≠', fuente('U', 86 * ne, 700), ORO_T, anchor='mm')
    f = fuente('A', 30, 700); la = eo(pr(t, t_sep + 0.1, 0.3))
    lz.texto(330, 600, 'GENÉRICO', f, MARFIL, a=la, anchor='mm')
    lz.texto(750, 600, 'ORIGINAL', f, ORO_T, a=la, anchor='mm')


_CITA = '«Apple recomienda el uso exclusivo de accesorios certificados por Apple…»'


@functools.lru_cache(maxsize=2)
def maqueta_cita(size=42, ancho_max=720):
    f = fuente('A', size, 560)
    palabras = _CITA.split(); lineas = [[]]
    for p in palabras:
        prueba = ' '.join(lineas[-1] + [p])
        if lineas[-1] and ancho(prueba, f) > ancho_max: lineas.append([p])
        else: lineas[-1].append(p)
    pos = []          # (palabra, linea, x0, x1) relativo al borde izq. del bloque
    for i, ln in enumerate(lineas):
        x = 0
        for p in ln:
            w = ancho(p, f); pos.append((p, i, x, x + w)); x += w + ancho(' ', f)
    return lineas, pos


def esc_L03(lz, t, L, Ls):
    e = eo(pr(t, L.ini - 0.12, 0.38))
    enc = eio(pr(t, L.ini + (L.fin - L.ini) * 0.74, 0.40))
    rotulo(lz, 470, [[('LO QUE DICE APPLE', ORO_T)]], size=36, wght=800, a=e, dy=12 * (1 - e))
    size = 50; lineas, pos = maqueta_cita(size)
    k = 1 - 0.12 * enc
    alto_txt = len(lineas) * size * 1.32
    cw, ch = 860, alto_txt + 120
    cx, cy = 540, 840 + 40 * (1 - e) - 24 * enc
    lz.pega(sombra_suave(int(cw), int(ch), 28, 0.75), cx, cy + 18 * k, a=e, ex=k)
    x0, y0 = cx - cw / 2 * k, cy - ch / 2 * k
    lz.rrect(x0, y0, x0 + cw * k, y0 + ch * k, 28 * k, fill=MARFIL, a=e)
    lz.rrect(x0 + 40 * k, y0 + 36 * k, x0 + 46 * k, y0 + ch * k - 36 * k, 3 * k, fill=ORO, a=e)
    f = fuente('A', round(size * k * 2) / 2, 560)
    bx = x0 + 70 * k; by = y0 + 60 * k
    for i, ln in enumerate(lineas):
        lz.texto(bx, by + i * size * 1.32 * k, ' '.join(ln), f, TINTA, a=e, anchor='la')
    # subrayado dorado bajo «accesorios certificados por Apple…»
    up = eio(pr(t, L.w(4) - 0.08, 0.6))
    if up > 0:
        tramo = [q for q in pos if q[0] in ('accesorios', 'certificados', 'por', 'Apple…»')]
        tramo = [q for q in tramo if pos.index(q) >= [p[0] for p in pos].index('accesorios')]
        total = sum(q[3] - q[2] for q in tramo); hecho = up * total
        por_linea = {}
        for q in tramo:
            seg = min(hecho, q[3] - q[2]); hecho -= seg
            if seg <= 0: break
            a0, a1 = por_linea.get(q[1], (q[2], q[2]))
            por_linea[q[1]] = (min(a0, q[2]), q[2] + seg)
        for li, (a0, a1) in por_linea.items():
            yy = by + (li * size * 1.32 + size * 1.12) * k
            lz.rrect(bx + a0 * k, yy, bx + a1 * k, yy + 6 * k, 3 * k, fill=ORO, a=e)
    fuente_apple(lz, 'Fuente: soporte de Apple, artículo 111103 (consultado el 13/12/2026)', a=e)


def filas_avisos(lz, t, filas, x0=516, y0=642, ancho_txt=392, size=32):
    """Filas con «!» rojo y texto (aparecen en su tiempo)."""
    f = fuente('A', size, 600); y = y0
    for t_on, txt in filas:
        palabras = txt.split(); lns = [[]]
        for p in palabras:
            if lns[-1] and ancho(' '.join(lns[-1] + [p]), f) > ancho_txt: lns.append([p])
            else: lns[-1].append(p)
        h = len(lns) * size * 1.2
        e = eo(pr(t, t_on, 0.28))
        if e > 0:
            sac = (4 * math.sin((t - t_on) * 90) if 0 < t - t_on < 0.14 else 0)
            dx = 28 * (1 - e)
            aviso(lz, x0 + 24 + dx, y + 26, 24, a=e, e=back(pr(t, t_on, 0.25)), sacude=sac)
            for i, ln in enumerate(lns):
                lz.texto(x0 + 66 + dx, y + 26 + i * size * 1.2, ' '.join(ln), f, MARFIL, a=e, anchor='lm')
        y += max(h, 52) + 26


def esc_L04(lz, t, L, Ls):
    t_su = L.w(9); t_pod = L.w(12); t_est1 = L.w1(13); t_o = L.w(14)
    e = eo(pr(t, L.ini - 0.12, 0.35))
    lz.texto(540, 474, 'SEGÚN APPLE', fuente('A', 28, 700), ORO_T, a=e, anchor='mm')
    rotulo(lz, 500, [[('LIGHTNING ', MARFIL), ('FALSO', ORO_T)], [('O SIN CERTIFICAR', MARFIL)]], size=44, wght=800, a=e)
    # teléfono que baja y conector que se enchufa
    tb = eo(pr(t, t_su - 0.05, 0.45))
    push = 1 + 0.035 * eio(pr(t, t_est1, 1.0))
    cxd, EC = 318, 0.9
    TEL_Y, TEL_H = 640, 320
    y_fin = TEL_Y + TEL_H - 136 * EC + 6
    y_tip = lerp(700, y_fin, tb) + (flota(t, 0, 2.5) if tb < 0.05 else 0)
    def cam(x, y): return cxd + (x - cxd) * push, 900 + (y - 900) * push
    sp = conector('L', 'gen', round(EC * push, 3))
    gx, gy = cam(cxd, y_tip)
    lz.pega(sp, gx, gy, a=e)
    # brillo cálido en la carcasa (podría calentarse)
    hc = pr(t, t_est1 - 0.05, 0.25)
    if hc > 0:
        pulso = 0.2 + 0.4 * (0.5 + 0.5 * math.sin(2 * math.pi * 2.0 * (t - t_est1)))
        hx, hy = cam(cxd, y_tip + 236 * EC)
        lz.resplandor(hx, hy, 140, 160, CALOR, a=hc * pulso)
    if tb > 0:
        tel = telefono(286, TEL_H)
        ty = lerp(TEL_Y - 230, TEL_Y, tb)          # baja desde arriba sin pasar por la franja tapada (y < 280)
        px, py = cam(cxd, ty)
        lz.pega(tel, px, py, ex=push, a=eo(min(1.0, tb * 1.6)))
        off = eo(pr(t, t_o + 0.45, 0.3))
        parp = 1.0
        if t_o <= t < t_o + 0.5: parp = 1.0 if int((t - t_o) / 0.125) % 2 == 0 else 0.15
        elif t >= t_o + 0.5: parp = 0.0
        bx, by = cam(cxd, ty + TEL_H * 0.5)
        bateria(lz, bx, by, e=0.95 * push, nivel=0.62, rayo=parp, apagada=off, a=eo(min(1.0, tb * 1.6)))
    # pastilla de contexto (antes de que baje el teléfono)
    ap = e * (1 - eo(pr(t, t_su - 0.1, 0.25)))
    ficha(lz, 540, 622, 'Lightning · iPhone 14 y anteriores', 28, a=ap, borde=GRIS, wght=600)
    filas_avisos(lz, t, [(t_pod, 'Su iPhone se podría estropear'),
                         (t_est1 + 0.02, 'El conector podría calentarse más de la cuenta'),
                         (L.w(15), 'Puede que no cargue')])
    fuente_apple(lz, 'Fuente: soporte de Apple, artículo 111103 (consultado el 13/12/2026)', a=e)


def cajas_interp(t, objetivos):
    """objetivos: [(t_on, caja)] -> caja actual interpolada (salta con suavidad) y alfa."""
    act = None; a = 0.0
    for i, (ton, caja) in enumerate(objetivos):
        if t >= ton:
            if act is None: act = caja; a = eo(pr(t, ton, 0.2))
            else:
                k = eio(pr(t, ton, 0.24)); act = tuple(lerp(p, q, k) for p, q in zip(act, caja))
    return act, a


def esc_reconocer(lz, t, L, Ls, var):
    orig = var == 'orig'
    e = eo(pr(t, L.ini - 0.12, 0.38))
    X, Y0, E = 330, 652, 2.3
    # entrada: el de antes sale por la izquierda, este entra por la derecha
    xs = X + 680 * (1 - e)
    t_pz, t_liso, t_cont = (L.w(2), L.w(5), L.w(6)) if orig else (L.w(1), L.w(5), L.w(6))
    t_fin = L.w(7) + 0.42
    # zoom suave a los contactos
    z = 1 + 0.15 * eio(pr(t, t_cont - 0.05, 0.35)) * (1 - eio(pr(t, t_fin, 0.3)))
    desp = 0.0 if orig else eo(pr(t, t_pz, 0.32))
    asp = 0.0 if orig else eo(pr(t, t_liso, 0.30))
    q = lambda v: round(v * 8) / 8
    sp = conector('L', var, E, 140, q(desp), q(asp))
    piv = caja_pts(sp, 'contactos', xs, Y0)
    pvx, pvy = (piv[0] + piv[2]) / 2, (piv[1] + piv[3]) / 2
    def cam(x, y): return pvx + (x - pvx) * z, pvy + (y - pvy) * z
    # comparación final (solo en el falso): se aleja y aparecen los dos pequeños
    comp = 0.0 if orig else eio(pr(t, t_fin, 0.42))
    if comp > 0:
        Ez = lerp(E, 1.0, comp); xg = lerp(X, 330, comp); yg = lerp(Y0, 690, comp)
        spc = conector('L', var, round(Ez, 2), 1150 if comp > 0.5 else 300, 1.0 if comp < 0.5 else 0.0, q(asp) if comp < 0.5 else 0.0)
        lz.pega(spc, xg, yg)
        so = conector('L', 'orig', 1.0)
        lz.pega(so, lerp(1200, 750, comp), 690)
        check(lz, 750 + 98, 700, 28, a=comp, e=back(pr(t, t_fin + 0.2, 0.25)))
        equis(lz, 330 + 98, 700, 28, a=comp, e=back(pr(t, t_fin + 0.15, 0.25)))
    else:
        if not orig or e < 1:
            pass
        if not orig and e < 1:      # el original sale por la izquierda
            so = conector('L', 'orig', E, 140)
            lz.pega(so, X - 700 * e, Y0)
        gx, gy = cam(xs, Y0)
        if z > 1.001: sp = conector('L', var, round(E * z, 2), 140, q(desp), q(asp))
        if orig:
            ge = eo(pr(t, L.w(1), 0.3))
            if ge > 0: lz.pega(brillo_contorno(sp.key, ORO[:3], 10, 1.4), gx, gy, a=0.7 * ge)
        lz.pega(sp, gx, gy)
    ac = e * (1 - eo(min(1.0, comp * 2.5)))
    # rótulos
    if orig:
        r0 = eo(pr(t, L.w(1) - 0.16, 0.12)); r1 = eo(pr(t, L.w(1) - 0.03, 0.22))
        rotulo(lz, 462, [[('CÓMO RECONOCERLO', MARFIL)]], size=50, a=e * (1 - r0), dy=-8 * r0)
        rotulo(lz, 458, [[('ORIGINAL', ORO_T)]], size=60, a=r1, dy=8 * (1 - r1))
    else:
        rotulo(lz, 462, [[('FALSO O SIN CERTIFICAR', MARFIL)]], size=44, a=ac, max_w=780)
    lz.texto(540, 553, 'Según Apple', fuente('A', 28, 700), ORO_T, a=ac, anchor='mm')
    # recuadros dorados que saltan de zona en zona (coordenadas de pantalla con el zoom)
    def cz(nombre, pad):
        b = caja_pts(conector('L', var, E, 140, q(desp), q(asp)), nombre, xs, Y0)
        (a0, b0), (a1, b1) = cam(b[0], b[1]), cam(b[2], b[3])
        return (a0 - pad, b0 - pad, a1 + pad, b1 + pad)
    if orig:
        objs = [(t_pz, cz('pieza', 14)), (t_liso, cz('punta', 6)), (t_cont, cz('contactos', 9))]
        chips = [(t_pz, 'Una sola pieza', 700), (t_liso, 'Liso', 792), (t_cont, 'Contactos redondeados', 884)]
        inserto = 'Inserto gris/metálico'; icono = 'check'
    else:
        objs = [(t_pz, cz('junta', 10)), (t_liso, cz('punta', 6)), (t_cont, cz('contactos', 9))]
        chips = [(t_pz, 'Más de una pieza', 700), (t_liso, 'Áspero o irregular', 792), (t_cont, 'Contactos cuadrados', 884)]
        inserto = 'Inserto blanco o negro'; icono = 'equis'
    caja, ab = cajas_interp(t, objs)
    if caja and ac > 0:
        caja_oro(lz, *caja, a=ab * ac)
    for i, (ton, txt, yy) in enumerate(chips):
        ce = eo(pr(t, ton, 0.25))
        if ce <= 0: continue
        act = (i == len(chips) - 1) or t < chips[i + 1][0]
        bb = ficha(lz, 552 + 12 * (1 - ce), yy, txt, 31, a=ce * ac, ancla='l', icono=icono,
                   borde=ORO if act else GRIS, wght=600, padx=16)
        if act and caja:
            lz.linea([(caja[2], (caja[1] + caja[3]) / 2), (bb[0] - 6, yy)], ORO, 2, a=ce * ac * ab)
    if not orig:   # la x de las fichas del falso va dentro de la pastilla: se dibuja encima de un hueco
        pass
    ie = eo(pr(t, t_pz + 0.2, 0.3)) * ac
    if ie > 0:
        cc = cz('collar', 0)
        bb = ficha(lz, 552, 1000, inserto, 27, a=ie, ancla='l', borde=GRIS, col=GRIS_CL, wght=500, padx=16)
        lz.linea([(cc[2] + 6, (cc[1] + cc[3]) / 2), (bb[0] - 6, 1000)], GRIS, 1.5, a=ie)
    fuente_apple(lz, 'Fuente: soporte de Apple, artículo 111103 (consultado el 13/12/2026)', a=ac, derecha=True)


def esc_L05(lz, t, L, Ls): esc_reconocer(lz, t, L, Ls, 'orig')
def esc_L06(lz, t, L, Ls): esc_reconocer(lz, t, L, Ls, 'gen')


def discontinuo(lz, x0, y0, x1, y1, col, g=2.5, dash=14, hueco=10, a=1.0):
    for (xa, ya, xb, yb) in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)):
        L_ = math.hypot(xb - xa, yb - ya); n = int(L_ // (dash + hueco))
        for i in range(n + 1):
            s0 = i * (dash + hueco) / L_; s1 = min(1, (i * (dash + hueco) + dash) / L_)
            if s0 >= 1: break
            lz.linea([(lerp(xa, xb, s0), lerp(ya, yb, s0)), (lerp(xa, xb, s1), lerp(ya, yb, s1))], col, g, a=a)


def mini_movil(lz, cx, cy, a=1.0, rayo=1.0, e=1.0):
    lz.rrect(cx - 34 * e, cy - 58 * e, cx + 34 * e, cy + 58 * e, 14 * e, fill=TINTA, borde=alpha(MARFIL, 150), grosor=2.5, a=a)
    bateria(lz, cx, cy, e=0.36 * e, nivel=0.6, rayo=rayo, apagada=0.0, a=a)


def esc_L07(lz, t, L, Ls):
    e = eo(pr(t, L.ini - 0.12, 0.3))
    t_cum = L.w(5); t_pue = L.w(8)
    def giro(t0):
        p = pr(t, t0, 0.5); return abs(math.cos(math.pi * p)), p >= 0.5
    exg, cg = giro(L.ini - 0.02); exo, co = giro(L.ini + 0.06)
    yb = 690
    sg = conector('C' if cg else 'L', 'gen', 1.0); so = conector('C' if co else 'L', 'orig', 1.0)
    lz.pega(sg, 330, yb + flota(t, 0, 2), ex=max(0.02, exg), ey=1.0)
    lz.pega(so, 750, yb + flota(t, 1.6, 2), ex=max(0.02, exo), ey=1.0)
    bad = 1 - eo(pr(t, L.ini - 0.1, 0.2))
    check(lz, 848, 700, 28, a=bad); equis(lz, 428, 700, 28, a=bad)
    rotulo(lz, 462, [[('¿Y EN ', MARFIL), ('USB-C', ORO_T), ('?', MARFIL)]], size=54, a=e, dy=10 * (1 - e))
    ficha(lz, 540, 568, 'iPhone 15 y posteriores', 26, a=e, borde=GRIS, wght=600)
    oe = eo(pr(t, L.ini + 0.5, 0.3))
    lz.texto(750, 650, 'ORIGINAL', fuente('A', 28, 700), ORO_T, a=oe, anchor='mm')
    de = eo(pr(t, t_cum - 0.1, 0.3))
    if de > 0:
        discontinuo(lz, 222, 676, 438, 1072, GRIS, a=de)
        lz.texto(330, 650, 'Fuera del estándar USB-C', fuente('A', 26, 600), GRIS_CL, a=de, anchor='mm')
    qe = pr(t, t_pue, 0.25)
    if qe > 0:
        pregunta(lz, 512, 780, 38, a=eo(qe), e=back(qe))
        tit = 1.0 if int((t - t_pue) / 0.18) % 3 else 0.2
        mini_movil(lz, 512, 920, a=eo(qe), rayo=tit, e=1.25)
        lz.texto(540, 1104, 'Según Apple', fuente('A', 26, 700), ORO_T, a=eo(qe), anchor='mm')
        ficha(lz, 540, 1150, 'Puede no funcionar según lo previsto', 32, a=eo(qe), borde=MARFIL, wght=600)
    fuente_apple(lz, 'Fuente: soporte de Apple, artículo 105099 (consultado el 13/12/2026)', a=e)


def esc_L08(lz, t, L, Ls):
    e = eo(pr(t, L.ini - 0.12, 0.38)); t_cum = L.w(4); t_est = L.w(6)
    rotulo(lz, 462, [[('EL ADAPTADOR ', MARFIL), ('ORIGINAL', ORO_T)]], size=46, a=e, dy=10 * (1 - e))
    k = lerp(0.9, 1.0, back(pr(t, L.ini - 0.12, 0.45)))
    ad = adaptador(1.28)
    cy = 812 + 30 * (1 - e) + flota(t, 0.4, 2.5)
    lz.pega(ad, 540, cy, a=e, ex=k)
    b = ad.p['cuerpo']
    cb = (540 + b[0] * k - 16, cy + b[1] * k - 12, 540 + b[2] * k + 16, cy + b[3] * k + 14)
    ce = pr(t, t_cum, 0.3)
    if ce > 0: check(lz, cb[2] - 4, cb[1] + 150, 40, a=eo(ce), e=back(ce))
    be = eo(pr(t, t_est, 0.25))
    caja_oro(lz, *cb, a=be, r=26)
    ficha(lz, 540, 1100, 'Según Apple: cumple los estándares de seguridad', 28, a=be, icono='check', wght=600)
    f2 = eo(pr(t, t_est + 0.5, 0.3))
    ficha(lz, 540, 1156, 'y los límites de temperatura de superficie', 27, a=f2, wght=600)
    fuente_apple(lz, 'Fuente: Apple, Guía de uso del iPhone, información de seguridad', a=e)


def etiqueta_precio(lz, px, py, ang, a=1.0):
    """Etiqueta de precio vacía (solo contorno dorado) que cuelga de (px, py) girada ang grados."""
    if a <= 0.004: return
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def R(x, y): return (px + x * ca - y * sa, py + x * sa + y * ca)
    cuerda = [R(0, 0), R(0, 44)]
    lz.linea(cuerda, ORO_T, 2, a=a)
    forma = [(0, 30), (74, 78), (74, 236), (-74, 236), (-74, 78), (0, 30)]
    pts = [R(x, y) for x, y in forma]
    lz.d.polygon([(x * S, y * S) for x, y in pts], fill=alpha(TINTA, 200 * a))
    lz.linea(pts, ORO, 4, a=a)
    hx, hy = R(0, 62); lz.circulo(hx, hy, 9, borde=ORO, grosor=3, a=a)
    cx, cy = R(0, 158)
    lz.texto(cx, cy, '?', fuente('U', 64, 700), alpha(ORO_T, 255), a=a * 0.9, anchor='mm')


def esc_L09(lz, t, L, Ls):
    e = eo(pr(t, L.ini - 0.12, 0.35)); t_el = L.w(2); t_pe = L.w(5)
    sep = eio(pr(t, t_pe, 0.35))
    ad = adaptador(0.8)
    xa = lerp(372, 300, sep); xc = lerp(712, 790, sep)
    lz.pega(ad, xa, 905 + flota(t, 0.3, 2.5), a=e)
    so = conector('C', 'orig', 0.95)
    ge = eo(pr(t, t_el, 0.3)) * (1 - eo(pr(t, t_pe, 0.3)))
    if ge > 0: lz.pega(brillo_contorno(so.key, ORO[:3], 9, 1.4), xc, 700 + flota(t, 1.2, 2.5), a=0.7 * ge)
    lz.pega(so, xc, 700 + flota(t, 1.2, 2.5), a=e)
    r1 = pr(t, t_el - 0.04, 0.22); r2 = eo(pr(t, t_pe + 0.06, 0.25)); r1s = eo(pr(t, t_pe - 0.10, 0.14))
    # QA 13/12: «POR ESO…» sale ANTES de que entre «ELIJA EL ORIGINAL» (antes se fundían en el mismo sitio
    # y durante 4-5 fotogramas se leía «ELIJAPOR ESO…RIGINAL»)
    r0 = eo(pr(t, t_el - 0.20, 0.14))
    rotulo(lz, 462, [[('POR ESO…', MARFIL)]], size=52, a=e * (1 - r0), dy=-10 * r0)
    ka = lerp(1.12, 1.0, back(r1))
    if r1 > 0 and r1s < 1:
        f = fuente('U', round(64 * ka), 800); tw = ancho('ELIJA EL ORIGINAL', f)
        lz.texto(540, 500, 'ELIJA EL ORIGINAL', f, ORO_T, a=eo(r1) * (1 - r1s), anchor='mm')
    rotulo(lz, 456, [[('…PERO NO AL', MARFIL)], [('PRECIO DE APPLE', ORO_T)]], size=52, a=r2, dy=10 * (1 - r2))
    # check grande estampado
    ck = pr(t, t_el + 0.04, 0.22); sale = eo(pr(t, t_pe - 0.12, 0.16))
    if ck > 0 and sale < 1:
        check(lz, 540, 790, 70, a=eo(ck) * (1 - sale) ** 2, e=lerp(1.6, 1.0, eo(ck)) * (1 - 0.7 * sale))
        destellos(lz, 540, 790, pr(t, t_el + 0.1, 0.7), n=10, radio=170)
    # etiqueta vacía que entra balanceándose
    te = pr(t, t_pe + 0.25, 0.45)
    if te > 0:
        tau = max(0.0, t - (t_pe + 0.25))
        ang = 16 * math.exp(-2.4 * tau) * math.cos(2 * math.pi * 1.25 * tau)
        etiqueta_precio(lz, 540, lerp(420, 612, eo(te)), ang, a=eo(te))


def esc_L10(lz, t, L, Ls):
    e = eo(pr(t, L.ini - 0.12, 0.35)); t_ad = L.w(2); t_mas = L.w(3); t_cab = L.w(4); t_tot = L.w(5)
    rotulo(lz, 470, [[('EN LA WEB DE APPLE', MARFIL)]], size=40, a=e, dy=10 * (1 - e))
    sube = 18 * eo(pr(t, t_tot, 0.3))
    lz.pega(adaptador(0.62), 290, 760 - sube + flota(t, 0.2, 2), a=e)
    lz.pega(rollo_cable(0.66), 790, 760 - sube + flota(t, 1.4, 2), a=e)
    me = pr(t, t_mas, 0.25)
    if me > 0: lz.texto(540, 766 - sube, '+', fuente('U', 80 * back(me), 700), ORO_T, a=eo(me), anchor='mm')
    for t_on, x in ((t_ad, 290), (t_cab, 790)):
        ce = pr(t, t_on, 0.25)
        if ce > 0:
            ficha(lz, x, 912 - sube + 14 * (1 - eo(ce)), '19,00 €', 42, a=eo(ce), fondo=FICHA_PRECIO, borde=None,
                  wght=700, padx=26, alto=70)
    te = pr(t, t_tot, 0.3)
    if te > 0:      # sin contador: una cifra intermedia se podría leer como precio
        k = lerp(1.18, 1.0, back(te))
        lz.texto(540, 1040, '38,00 €', fuente('U', round(112 * k * 2) / 2, 700), MARFIL, a=eo(pr(t, t_tot, 0.15)), anchor='mm')
        da = eo(pr(t, t_tot + 0.1, 0.3))
        lz.texto(540, 1188, 'Se venden por separado', fuente('A', 26, 500), GRIS, a=da, anchor='mm')
    # QA 13/12: la fecha va en pantalla desde el primer fotograma de la escena, porque los «19,00 €» de Apple
    # salen antes que el total (antes aparecía con el total y los 19,00 € se veían 1,3 s sin fecha)
    # misma línea, tamaño y sitio que en L11: en el fundido entre escenas no se ve doble
    lz.texto(540, 1150, 'Precio del 12/12/2026 en la web de Apple', fuente('A', 28, 500), GRIS_CL, a=e, anchor='mm')


def barras(lz, y_g, y_o, h, size, crece, a=1.0):
    """Barras a escala real: 38,00 € (700 px) frente a 19,99 € (368 px)."""
    if a <= 0.004: return
    x0 = 190; wg = 700; wo = 700 * 19.99 / 38.0 * crece
    lz.rrect(x0, y_g - h / 2, x0 + wg, y_g + h / 2, h / 2, fill=BARRA_GRIS, a=a)
    lz.texto(x0 + 22, y_g + 1, 'En Apple · 38,00 €', fuente('A', size, 700), MARFIL, a=a, anchor='lm')
    if wo > 2:
        lz.rrect(x0, y_o - h / 2, x0 + max(h, wo), y_o + h / 2, h / 2, fill=ORO, a=a)
        lz.texto(x0 + max(h, wo) + 16, y_o + 1, 'pillatumovil · 19,99 €', fuente('A', size, 700), ORO_T, a=a * eo(crece), anchor='lm')


CAJA_ANCHO_MM = {'fotos/recortes/caja_adaptador.png': (79.0, 748), 'fotos/recortes/caja_cable.png': (67.0, 661)}  # (mm reales, px del frontal en el recorte)


@functools.lru_cache(maxsize=4)
def cajas_reales(caja_w, caja_h):
    """Las dos cajas REALES (recortes de fotos del dueño, sacados de fotos/reales) lado a lado, con su anchura
    real (cargador 79 mm, cable 67 mm), balance de blancos (las fotos salen azuladas a la sombra) y sombra suave.
    Sustituye a fotos/recortes/pro_cajas.png, que viene de una foto de estudio y tiene la caja del cable tan
    alta como la del cargador."""
    piezas = []
    for rel, (mm, px) in CAJA_ANCHO_MM.items():
        im = Image.open(os.path.join(REPO, rel)).convert('RGBA')
        a_ = np.asarray(im, np.float32); m_ = a_[..., 3] > 200
        med = a_[m_][:, :3].mean(0)
        a_[..., :3] = a_[..., :3] * (med.mean() / med)                      # gris neutro
        lum = a_[..., :3].mean(2)[m_]; g_ = 236.0 / max(1.0, np.percentile(lum, 92))   # el blanco de la caja, blanco
        a_[..., :3] = np.clip(a_[..., :3] * g_ * np.array([1.012, 1.0, 0.975]), 0, 255)  # un pelín cálido
        im = Image.fromarray(a_.astype(np.uint8), 'RGBA')
        k_ = (mm / 79.0) * (748 / px)                                        # misma escala mm -> px para las dos
        piezas.append(im.resize((int(im.width * k_), int(im.height * k_)), Image.LANCZOS))
    hueco = 30
    Wc = sum(p.width for p in piezas) + hueco; Hc = max(p.height for p in piezas)
    lienzo = Image.new('RGBA', (Wc + 120, Hc + 120), (0, 0, 0, 0))
    x = 60
    for p in piezas:
        lienzo.alpha_composite(p, (x, 60 + Hc - p.height)); x += p.width + hueco
    sh = lienzo.getchannel('A').filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * 0.6))
    capa = Image.new('RGBA', lienzo.size, (2, 4, 10, 0)); capa.putalpha(sh)
    base = Image.new('RGBA', lienzo.size, (0, 0, 0, 0)); base.alpha_composite(capa, (10, 22)); base.alpha_composite(lienzo)
    W2, H2 = int(caja_w * S), int(caja_h * S)
    k = min(W2 / base.width, H2 / base.height)
    base = base.resize((int(base.width * k), int(base.height * k)), Image.LANCZOS)
    return registra(('cajas_reales', caja_w, caja_h), Sprite(base, base.width / 2, base.height / 2))


def esc_L11(lz, t, L, Ls):
    e = eo(pr(t, L.ini - 0.12, 0.3)); t_pi = L.w(1); t_pr = L.w(2)
    n_ = len(L.pal)
    # QA 13/12: las barras bajan ANTES de que entre la foto y se dibujan encima de ella (antes la foto pasaba
    # por encima de «En Apple · 38,00 €» durante ~0,3 s)
    m = eio(pr(t, t_pr - 0.24, 0.36))           # paso de barras grandes a bloque de abajo
    rotulo(lz, 470, [[('EN ', MARFIL), ('PILLATUMOVIL', ORO_T)]], size=44, a=e * (1 - eo(pr(t, t_pr - 0.16, 0.14))))   # sale antes del precio
    crece = eo(pr(t, t_pi + 0.05, 0.55))
    # foto real + precio
    fe = pr(t, t_pr + 0.04, 0.35)
    if fe > 0:
        lz.resplandor(540, 820, 330, 230, ORO, a=0.22 * eo(fe))
        fl = pr(t, t_pr - 0.02, 0.3)
        if fl < 1: lz.resplandor(540, 600, 460, 260, ORO_T, a=0.55 * (1 - fl) * eo(min(1, fl * 4)))
        ft = cajas_reales(540, 300)
        lz.pega(ft, 540, 812 + 20 * (1 - eo(fe)), a=eo(fe), ex=lerp(0.92, 1.0, eo(fe)))
    barras(lz, lerp(740, 1056, m), lerp(840, 1102, m), lerp(74, 40, m), lerp(34, 28, m), crece, a=e)
    pe = pr(t, t_pr, 0.3)
    if pe > 0:
        brillo = pr(t, t_pr + 0.45, 0.6) if t < t_pr + 1.05 else -1
        precio_grande(lz, 540, 532, '19,99 €', 150, a=eo(pe), esc=lerp(1.25, 1.0, back(pe)), brillo=brillo)
        lz.texto(540, 630, 'MÁS BARATO QUE EN APPLE', fuente('A', 30, 700), ORO_T, a=eo(pr(t, t_pr + 0.4, 0.3)), anchor='mm')
    # cada ficha con su palabra: «Originales», «nuevos», «caja sellada»
    chips = [('Originales de Apple', L.w(min(3, n_ - 1))), ('Nuevos', L.w(min(4, n_ - 1))), ('En caja sellada', L.w(min(7, n_ - 1)))]
    f = fuente('A', 27, 600); ws = [ancho(c, f) + 2 * 18 + 30 for c, _ in chips]; gap = 14
    x = 540 - (sum(ws) + gap * 2) / 2
    for (c, ton), w in zip(chips, ws):
        ce = eo(pr(t, ton - 0.03, 0.25))
        ficha(lz, x, 996 + 10 * (1 - ce), c, 27, a=ce, ancla='l', icono='check', padx=18)
        x += w + gap
    # la fecha del precio de Apple, desde el primer fotograma (la barra «En Apple · 38,00 €» sale desde el principio)
    lz.texto(540, 1150, 'Precio del 12/12/2026 en la web de Apple', fuente('A', 28, 500), GRIS_CL, a=e, anchor='mm')


def esc_L12(lz, t, L, Ls):
    e = eo(pr(t, L.ini - 0.12, 0.38)); t_cab = L.w(5); t_has = L.w(8)
    rotulo(lz, 466, [[('CON ', MARFIL), ('2 O 3 PACKS', ORO_T)]], size=46, a=e, dy=10 * (1 - e))
    lz.resplandor(540, 830, 330, 230, ORO, a=0.16 * e)
    ft = foto('fotos/recortes/cable.png', 520, 370)
    xf = 540 + 500 * (1 - e)
    lz.pega(ft, xf, 826 + flota(t, 0.5, 2.5), a=e)
    le = back(pr(t, L.ini + 0.15, 0.35))
    if le > 0: lz.pega(lazo(), xf - 196, 700, a=eo(pr(t, L.ini + 0.15, 0.2)), ex=le)
    te = pr(t, t_cab - 0.05, 0.4)
    if te > 0:
        tau = max(0, t - (t_cab - 0.05))
        ang = 5 * math.exp(-2.6 * tau) * math.cos(2 * math.pi * 1.4 * tau)
        sp = pastilla_sprite('CABLE DE REGALO', 34, 'U', 800, ORO[:3] + (255,), NOCHE[:3] + (255,))
        rot = sp.im.rotate(ang, resample=Image.BICUBIC, center=(sp.ax, sp.ay))
        # QA 13/12: cae desde justo debajo del rótulo (antes caía desde y 470 y pasaba por encima de
        # «CON 2 O 3 PACKS», que acaba en y≈513)
        lz.pega(Sprite(rot, sp.ax, sp.ay), 540, lerp(534, 552, eo(te)), a=eo(min(1.0, te * 1.6)))
    he = eo(pr(t, t_has, 0.3))
    ficha(lz, 540, 1052 + 10 * (1 - he), 'Hasta el 6 de enero', 34, a=he, wght=700)
    f = fuente('A', 26, 500)
    lz.texto(540, 1112, '1 cable por pedido de 2 o 3 packs', f, GRIS_CL, a=he, anchor='mm')
    lz.texto(540, 1148, '2 packs: 33,99 € · 3 packs: 45,99 €', f, GRIS_CL, a=he, anchor='mm')


RECORTE_FINAL = (440, 560, 1790, 2220)


def esc_L13(lz, t, L, Ls, fin_voz):
    t0 = L.ini - 0.12; t_com = L.w(3)
    def en(dt, d=0.35): return eo(pr(t, t0 + dt, d))
    # logo, cuando ya no hay subtítulos
    le = eo(pr(t, fin_voz + 0.78, 0.4))
    if le > 0: lz.pega(logo(330), 540, 358 + 8 * (1 - le), a=le)
    # foto real (recorte sin la bolsa del logotipo grande ni la caja del iPhone)
    a = en(0.0, 0.4)
    ft = foto('fotos/reales/cajas-frente-usb-c.jpg', 750, 450, 'cover', RECORTE_FINAL, 26, 0.70)
    lz.pega(sombra_suave(750, 450, 26, 0.8), 540, 690, a=a)
    lz.pega(ft, 540, 673 + 24 * (1 - a), a=a, ex=lerp(0.96, 1.0, a))
    lz.rrect(165, 448 + 24 * (1 - a), 915, 898 + 24 * (1 - a), 26, borde=alpha(ORO, 150), grosor=2, a=a)
    # precio
    pa = pr(t, t0 + 0.15, 0.35)
    f_p = fuente('U', 92, 800); wp = ancho('19,99 €', f_p)
    f_s = fuente('A', 28, 600); f_s2 = fuente('A', 24, 500)
    ws = max(ancho('el pack · envío gratis', f_s), ancho('adaptador + cable', f_s2))
    x0 = 540 - (wp + 22 + ws) / 2
    precio_grande(lz, x0 + wp / 2, 962, '19,99 €', 92, a=eo(pa), esc=lerp(1.15, 1.0, back(pa)),
                  brillo=pr(t, t0 + 0.6, 0.7) if t < t0 + 1.3 else -1)
    lz.texto(x0 + wp + 22, 948, 'el pack · envío gratis', f_s, MARFIL, a=eo(pa), anchor='lm')
    lz.texto(x0 + wp + 22, 982, 'adaptador + cable', f_s2, GRIS_CL, a=eo(pa), anchor='lm')
    # precio de Apple con fecha (>= 30 px, nunca tachado)
    fa = fuente('A', 30, 500)
    txt = 'En Apple, adaptador + cable: 38,00 € (precio del 12/12/2026)'
    if ancho(txt, fa) <= 880:
        lz.texto(540, 1040, txt, fa, GRIS_CL, a=en(0.25), anchor='mm')
    else:
        lz.texto(540, 1026, 'En Apple, adaptador + cable: 38,00 €', fa, GRIS_CL, a=en(0.25), anchor='mm')
        lz.texto(540, 1060, '(precio del 12/12/2026)', fa, GRIS_CL, a=en(0.25), anchor='mm')
    # regalo
    ficha(lz, 540, 1108 if ancho(txt, fa) <= 880 else 1110, 'Cable de regalo con 2 o 3 packs · hasta el 6 de enero', 27,
          a=en(0.35), wght=600)
    # botón
    ba = en(0.45)
    pul = 0.0
    if t >= t_com:
        tau = t - t_com
        if tau < 0.8: pul = 0.06 * abs(math.sin(math.pi * tau / 0.4))
    fb = fuente('U', 32, 700); wb = ancho('pillatumovil.com', fb) + 110; hb = 62
    k = 1 + pul
    yb = 1172
    lz.rrect(540 - wb / 2 * k, yb - hb / 2 * k, 540 + wb / 2 * k, yb + hb / 2 * k, hb / 2 * k, fill=ORO, a=ba)
    lz.texto(540 - 18 * k, yb + 1, 'pillatumovil.com', fuente('U', round(32 * k * 2) / 2, 700), NOCHE, a=ba, anchor='mm')
    bote = 5 * abs(math.sin(2 * math.pi * 1.2 * max(0, t - t_com))) if t >= t_com else 0
    ax_, ay_ = 540 + wb / 2 * k - 40, yb - 8 + bote
    lz.linea([(ax_ - 9, ay_ - 4), (ax_, ay_ + 5), (ax_ + 9, ay_ - 4)], NOCHE, 3.5, a=ba)
    lz.texto(540, 1224, 'Tienda online independiente, no afiliada a Apple Inc.', fuente('A', 25, 500), GRIS, a=en(0.5), anchor='mm')


ESCENAS = [esc_L01, esc_L02, esc_L03, esc_L04, esc_L05, esc_L06, esc_L07, esc_L08, esc_L09, esc_L10, esc_L11, esc_L12, esc_L13]


# ================================================================ SUBTÍTULOS PALABRA A PALABRA
CAP_SIZE, CAP_Y, CAP_LH, CAP_W = 52, 346, 64, 860


def _envuelve(textos, f):
    lineas = [[]]
    for i, tx in enumerate(textos):
        if lineas[-1] and ancho(' '.join(textos[j] for j in lineas[-1] + [i]), f) > CAP_W: lineas.append([i])
        else: lineas[-1].append(i)
    return lineas


def _parte_frase(l, fr, f, maxp=8):
    """Parte una frase en páginas de <= maxp palabras y <= 2 líneas, mejor por comas o dos puntos."""
    ok = lambda g: len(g) <= maxp and len(_envuelve([l.pal[i]['txt'] for i in g], f)) <= 2
    if ok(fr): return [fr]
    cortes = [k for k in range(1, len(fr)) if l.pal[fr[k - 1]]['txt'].endswith((',', ':', ';'))]
    if cortes:
        mid = len(fr) / 2; k = min(cortes, key=lambda c: abs(c - mid))
        return _parte_frase(l, fr[:k], f, maxp) + _parte_frase(l, fr[k:], f, maxp)
    k = math.ceil(len(fr) / 2)
    return _parte_frase(l, fr[:k], f, maxp) + _parte_frase(l, fr[k:], f, maxp)


def paginas_subtitulos(ls, fin_voz):
    f = fuente('A', CAP_SIZE, 720)
    pags = []
    for l in ls:
        frases_ = [[]]
        for i, p in enumerate(l.pal):
            frases_[-1].append(i)
            if p['txt'].endswith(('.', '?', '!')) and i < len(l.pal) - 1: frases_.append([])
        for fr in frases_:
            for g in _parte_frase(l, fr, f): pags.append((l, g))
    out = []
    for n, (l, g) in enumerate(pags):
        ini = l.pal[g[0]]['t0'] - 0.03
        fin = (pags[n + 1][0].pal[pags[n + 1][1][0]]['t0'] - 0.03) if n + 1 < len(pags) else fin_voz + 0.45
        txts = [l.pal[i]['txt'] for i in g]
        lins = _envuelve(txts, f)
        pos = {}
        oro = [l.pal[i]['oro'] for i in g]
        for li, ln in enumerate(lins):
            anchos = [ancho(txts[j], f) + (16 if oro[j] else 0) for j in ln]; esp = ancho(' ', f)
            tot = sum(anchos) + esp * (len(ln) - 1); x = 540 - tot / 2
            for j, w in zip(ln, anchos):
                pos[j] = (x, CAP_Y + li * CAP_LH, w); x += w + esp
        out.append({'ini': ini, 'fin': fin, 'pal': [l.pal[i] for i in g], 'pos': pos})
    return out


def subtitulos(lz, t, pags):
    for pg in pags:
        if not (pg['ini'] <= t < pg['fin'] + 0.3): continue
        a_pag = 1.0 if t < pg['fin'] else 1 - (t - pg['fin']) / 0.3
        if t >= pg['fin'] and pg is not pags[-1]: continue
        dichas = [i for i, p in enumerate(pg['pal']) if p['t0'] <= t]
        if not dichas: continue
        actual = dichas[-1]
        for i in dichas:
            p = pg['pal'][i]; x, yb, w = pg['pos'][i]
            e = eo(pr(t, p['t0'], 0.09)); dy = 6 * (1 - e)
            if p['oro']:
                be = pr(t, p['t0'], 0.14); k = lerp(1.14, 1.0, eo(be))
                cx_, cy_ = x + w / 2, yb - CAP_SIZE * 0.30
                bw_, bh_ = (w + 4) * k, (CAP_SIZE * 1.12) * k
                lz.rrect(cx_ - bw_ / 2, cy_ - bh_ / 2, cx_ + bw_ / 2, cy_ + bh_ / 2, 10, borde=ORO, grosor=2.2, a=eo(be) * a_pag)
            if i == actual: f = fuente('A', CAP_SIZE, 720); col = MARFIL
            else: f = fuente('A', CAP_SIZE, 560); col = GRIS
            lz.texto(x + w / 2, yb + dy, p['txt'], f, col, a=e * a_pag, anchor='ms')


# ================================================================ COMPOSICIÓN DE FOTOGRAMAS
class Montaje:
    def __init__(self, g, out):
        self.g = g; self.out = out
        self.ls, self.T = carga_tiempos(out)
        self.fin_voz = self.ls[-1].fin
        self.dur = round(self.fin_voz + COLA_FINAL, 2)
        self.cortes = cortes_escena(self.ls)
        self.pags = paginas_subtitulos(self.ls, self.fin_voz)
        self.bg = fondo_base()
        self.nf = int(round(self.dur * FPS))

    def escena(self, i, t):
        lz = Lienzo(self.bg)
        if i == len(ESCENAS) - 1: esc_L13(lz, t, self.ls[i], self.ls, self.fin_voz)
        else: ESCENAS[i](lz, t, self.ls[i], self.ls)
        return lz

    def fotograma(self, t, subt=True):
        i = max(k for k, c in enumerate(self.cortes) if c <= t)
        lz = self.escena(i, t)
        XF = 0.16
        if i > 0 and t - self.cortes[i] < XF:
            prev = self.escena(i - 1, t)
            lz.im = Image.blend(prev.im, lz.im, eio((t - self.cortes[i]) / XF))
            lz.d = ImageDraw.Draw(lz.im, 'RGBA')
        if subt: subtitulos(lz, t, self.pags)
        return lz.final()


def fotos_prueba(g, out, tiempos, carpeta):
    M = Montaje(g, out); os.makedirs(carpeta, exist_ok=True)
    rutas = []
    for tt in tiempos:
        t0 = time.time(); im = M.fotograma(float(tt))
        p = os.path.join(carpeta, f'f_{float(tt):06.2f}.png'); im.save(p); rutas.append(p)
        print(f'{tt}: {time.time() - t0:.2f} s -> {p}')
    return rutas



# ================================================================ AUDIO: música y efectos sintetizados (sin derechos de terceros)
SR = 48000


def _env(n, a, r, sr=SR):
    e = np.ones(n, np.float32); na = min(n, int(a * sr)); nr = min(n - na, int(r * sr))
    if na: e[:na] = np.linspace(0, 1, na) ** 1.5
    if nr: e[n - nr:] *= np.linspace(1, 0, nr) ** 1.5
    return e


def _filtro_fft(x, lo=None, hi=None, sr=SR, orden=2):
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(x.shape[0], 1 / sr)
    g = np.ones_like(f)
    if hi: g /= np.sqrt(1 + (f / hi) ** (2 * orden))
    if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * orden))
    return np.fft.irfft(X * (g[:, None] if x.ndim == 2 else g), n=x.shape[0], axis=0).astype(np.float32)


def _reverb(x, seg=2.2, mezcla_=0.28, seed=5):
    rng = np.random.default_rng(seed); n = int(seg * SR)
    t = np.arange(n) / SR
    out = np.zeros((x.shape[0] + n, 2), np.float32)
    for c in range(2):
        ir = rng.standard_normal(n).astype(np.float32) * np.exp(-t * 6.9 / seg).astype(np.float32)
        ir[:int(0.02 * SR)] = 0
        ir = _filtro_fft(ir, lo=200, hi=5000); ir /= np.sqrt(np.sum(ir ** 2)) + 1e-9
        L = x.shape[0] + n; nfft = 1 << (L - 1).bit_length()
        y = np.fft.irfft(np.fft.rfft(x[:, c], nfft) * np.fft.rfft(ir, nfft), nfft)[:L]
        out[:, c] = y
    seco = np.zeros_like(out); seco[:x.shape[0]] = x
    return (seco * (1 - mezcla_) + out * mezcla_ * 1.0)[:x.shape[0]]


def midi(n): return 440.0 * 2 ** ((n - 69) / 12)


def musica(dur, momentos):
    """Colchón cálido a 100 ppm: pads (Bm-G-D-A), bajo suave, pulso de corcheas tenue y un brillo al precio."""
    n = int(dur * SR); t = np.arange(n, dtype=np.float32) / SR
    beat = 60 / 100; compas = 4 * beat
    acordes = [[47, 54, 59, 62, 66], [43, 50, 55, 59, 62], [50, 57, 62, 66, 69], [45, 52, 57, 61, 64]]
    pad = np.zeros((n, 2), np.float32); bajo = np.zeros(n, np.float32); pulso = np.zeros((n, 2), np.float32)
    dur_ac = 2 * compas
    rng = np.random.default_rng(1)
    k = 0; t0 = 0.0
    while t0 < dur:
        ac = acordes[k % 4]
        i0 = int(t0 * SR); i1 = min(n, int((t0 + dur_ac + 1.2) * SR)); m = i1 - i0
        if m <= 0: break
        tt = np.arange(m, dtype=np.float32) / SR
        e = _env(m, 0.9, 1.3)
        for j, nota in enumerate(ac):
            for det, pan in ((-0.07, 0.25), (0.07, 0.75)):
                f = midi(nota + det)
                ph = rng.uniform(0, 2 * np.pi)
                v = (np.sin(2 * np.pi * f * tt + ph) + 0.35 * np.sin(4 * np.pi * f * tt + ph * 1.3)
                     + 0.12 * np.sin(6 * np.pi * f * tt + ph * 0.7)) * e * (0.9 if j else 1.0)
                lfo = 1 + 0.08 * np.sin(2 * np.pi * 0.23 * tt + j)
                pad[i0:i1, 0] += v * lfo * (1 - pan); pad[i0:i1, 1] += v * lfo * pan
        fb = midi(ac[0] - 12)
        bajo[i0:i1] += np.sin(2 * np.pi * fb * tt) * e * 0.9
        # pulso: corcheas tenues con notas del acorde (arriba)
        for b in range(int(dur_ac / (beat / 2))):
            tb = t0 + b * beat / 2
            if tb >= dur: break
            nota = ac[[2, 3, 4, 3][b % 4]] + 12
            j0 = int(tb * SR); L_ = min(n - j0, int(0.32 * SR))
            if L_ <= 0: continue
            tt2 = np.arange(L_, dtype=np.float32) / SR
            v = np.sin(2 * np.pi * midi(nota) * tt2) * np.exp(-tt2 * 13) * (1.0 if b % 2 == 0 else 0.6)
            pan = 0.35 if b % 2 else 0.65
            pulso[j0:j0 + L_, 0] += v * (1 - pan); pulso[j0:j0 + L_, 1] += v * pan
        k += 1; t0 += dur_ac
    # latido suave de bajo en cada negra
    lat = np.zeros(n, np.float32)
    for b in range(int(dur / beat) + 1):
        j0 = int(b * beat * SR); L_ = min(n - j0, int(0.25 * SR))
        if L_ <= 0: continue
        tt2 = np.arange(L_, dtype=np.float32) / SR
        f = 58 + 30 * np.exp(-tt2 * 30)
        lat[j0:j0 + L_] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt2 * 16) * (1.0 if b % 4 == 0 else 0.55)
    pad = _filtro_fft(pad, lo=90, hi=2200)
    pulso = _filtro_fft(pulso, lo=300, hi=3500)
    bajo = _filtro_fft(bajo, hi=180)
    mix = pad * 0.32 + pulso * 0.10 + (bajo * 0.30)[:, None] + (lat * 0.16)[:, None]
    # brillo en el precio
    tp = momentos.get('precio')
    if tp:
        for j, nota in enumerate([81, 85, 88, 93]):
            j0 = int((tp + j * 0.07) * SR); L_ = min(n - j0, int(1.6 * SR))
            if L_ <= 0 or j0 < 0: continue
            tt2 = np.arange(L_, dtype=np.float32) / SR
            v = np.sin(2 * np.pi * midi(nota) * tt2) * np.exp(-tt2 * 2.8) * 0.10
            mix[j0:j0 + L_, j % 2] += v
    mix = _reverb(mix, 2.4, 0.30)
    ent = _env(n, 0.25, 0.9)
    return mix * ent[:, None]


def _ruido(n, seed=0): return np.random.default_rng(seed).standard_normal(n).astype(np.float32)


def sfx_whoosh(d=0.38, f0=350, f1=3200, seed=1):
    n = int(d * SR); x = _ruido(n, seed)
    hop, nfft = 256, 1024
    out = np.zeros(n + nfft, np.float32); win = np.hanning(nfft).astype(np.float32)
    fr = np.fft.rfftfreq(nfft, 1 / SR)
    for i in range(0, n, hop):
        seg = np.zeros(nfft, np.float32); s_ = x[i:i + nfft]; seg[:len(s_)] = s_
        p = i / n; fc = f0 * (f1 / f0) ** p
        g = np.exp(-0.5 * (np.log(np.maximum(fr, 1) / fc) / 0.5) ** 2)
        out[i:i + nfft] += np.fft.irfft(np.fft.rfft(seg * win) * g, nfft).astype(np.float32) * win
    out = out[:n]
    e = np.sin(np.pi * np.linspace(0, 1, n)) ** 1.6
    y = out * e; y /= np.abs(y).max() + 1e-9
    pan = np.linspace(0.3, 0.7, n)
    return np.stack([y * (1 - pan), y * pan], 1) * 1.3


def sfx_click(f=2600, d=0.05, seed=2):
    n = int(d * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) * np.exp(-t * 120) + 0.5 * _filtro_fft(_ruido(n, seed), lo=2500) * np.exp(-t * 300)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1)


def sfx_thump(d=0.35):
    n = int(d * SR); t = np.arange(n) / SR
    f = 46 + 50 * np.exp(-t * 22)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) + 0.15 * _filtro_fft(_ruido(n, 4), hi=400) * np.exp(-t * 40)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1)


def sfx_campana(notas=(81, 88), sep=0.09, d=1.3):
    n = int((d + sep * len(notas)) * SR); y = np.zeros((n, 2), np.float32)
    for j, nota in enumerate(notas):
        f = midi(nota); j0 = int(j * sep * SR); L_ = n - j0; t = np.arange(L_) / SR
        v = (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6)
             + 0.25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12)) * np.exp(-t * 3.2)
        v *= _env(L_, 0.004, 0.05)
        y[j0:, 0] += v * (0.6 if j % 2 else 0.4); y[j0:, 1] += v * (0.4 if j % 2 else 0.6)
    return y / (np.abs(y).max() + 1e-9)


def sfx_clac():
    n = int(0.12 * SR); t = np.arange(n) / SR
    y = _filtro_fft(_ruido(n, 9), lo=1800, hi=7000) * np.exp(-t * 90)
    for f, dec in ((3150, 40), (4720, 55), (6100, 70)): y += 0.35 * np.sin(2 * np.pi * f * t) * np.exp(-t * dec)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1)


def sfx_subida(d=0.45):
    n = int(d * SR); t = np.arange(n) / SR
    f = 320 * (3.0 ** (t / d))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / d) ** 2 * 0.6 + _filtro_fft(_ruido(n, 6), lo=1500, hi=8000) * (t / d) ** 3 * 0.5
    y *= _env(n, 0.01, 0.03)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1)


def sfx_zumbido(d=0.7):
    n = int(d * SR); t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * 100 * t) + 0.4 * np.sin(2 * np.pi * 200 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t)) * _env(n, 0.15, 0.3)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1)


def sfx_tictac(d=0.5, golpes=9):
    n = int(d * SR); y = np.zeros((n, 2), np.float32); c = sfx_click(3400, 0.03, 7)
    for k in range(golpes):
        j0 = int(k * d / golpes * SR); L_ = min(len(c), n - j0); y[j0:j0 + L_] += c[:L_] * (0.6 + 0.4 * k / golpes)
    return y / (np.abs(y).max() + 1e-9)


def eventos_sfx(ls):
    """(segundo, sonido, ganancia) sincronizados con las mismas marcas que las escenas."""
    L = {l.id[:3]: l for l in ls}; ev = []
    def add(t, s, g): ev.append((max(0.0, t), s, g))
    l = L['L01']; add(0.02, 'click', 0.10); add(0.10, 'click', 0.08); add(l.w(1), 'click', 0.07); add(l.w(3), 'campana_suave', 0.05)
    l = L['L02']; add(l.ini - 0.12, 'whoosh_s', 0.07); add(l.w(4) - 0.04, 'whoosh', 0.13); add(l.w(4) + 0.12, 'click', 0.08)
    l = L['L03']; add(l.ini - 0.12, 'tick', 0.10); add(l.w(4) - 0.08, 'whoosh_s', 0.05)
    l = L['L04']; add(l.ini - 0.12, 'whoosh_s', 0.07); add(l.w(9) - 0.05, 'whoosh', 0.10); add(l.w(9) + 0.38, 'clac', 0.07)
    add(l.w(12), 'thump', 0.26); add(l.w1(13) + 0.02, 'thump', 0.20); add(l.w1(13), 'zumbido', 0.05)
    add(l.w(15), 'thump', 0.20); add(l.w(14) + 0.45, 'click_seco', 0.10)
    l = L['L05']; add(l.ini - 0.14, 'whoosh', 0.12); add(l.w(1), 'campana_suave', 0.05)
    add(l.w(2), 'tick', 0.09); add(l.w(5), 'tick', 0.09); add(l.w(6), 'tick', 0.09)
    l = L['L06']; add(l.ini - 0.14, 'whoosh', 0.12); add(l.w(1), 'clac', 0.10); add(l.w(5), 'tick', 0.09); add(l.w(6), 'tick', 0.09)
    add(l.w(7) + 0.42, 'whoosh_s', 0.08); add(l.w(7) + 0.62, 'click', 0.07)
    l = L['L07']; add(l.ini - 0.05, 'whoosh', 0.12); add(l.w(5) - 0.1, 'tick', 0.08); add(l.w(8), 'tick', 0.09)
    l = L['L08']; add(l.ini - 0.12, 'whoosh_s', 0.08); add(l.w(4), 'campana', 0.09); add(l.w(6), 'tick', 0.08)
    l = L['L09']; add(l.ini - 0.12, 'whoosh_s', 0.07); add(l.w(2) + 0.02, 'thump', 0.20); add(l.w(2) + 0.04, 'campana', 0.12)
    add(l.w(5) + 0.25, 'campana_suave', 0.06)
    l = L['L10']; add(l.ini - 0.12, 'whoosh_s', 0.08); add(l.w(2), 'tick', 0.09); add(l.w(3), 'tick', 0.07); add(l.w(4), 'tick', 0.09)
    add(l.w(5), 'thump', 0.14)
    l = L['L11']; add(l.ini - 0.12, 'whoosh_s', 0.08); add(l.w(2) - 0.47, 'subida', 0.07); add(l.w(2), 'thump', 0.26)
    add(l.w(2) + 0.02, 'campana', 0.12)
    for k in range(3): add(l.w(3) + 0.22 * k, 'tick', 0.08)
    l = L['L12']; add(l.ini - 0.12, 'whoosh', 0.10); add(l.w(5) - 0.05, 'campana', 0.10); add(l.w(8), 'tick', 0.08)
    l = L['L13']; add(l.ini - 0.12, 'whoosh_s', 0.09); add(l.w(3), 'boton', 0.12)
    return ev


def banco_sfx():
    return {'whoosh': sfx_whoosh(0.40, 300, 3500, 1), 'whoosh_s': sfx_whoosh(0.28, 500, 2600, 3), 'click': sfx_click(2600),
            'tick': sfx_click(3800, 0.035, 5), 'click_seco': sfx_click(1700, 0.04, 8), 'thump': sfx_thump(),
            'campana': sfx_campana((81, 88)), 'campana_suave': sfx_campana((88,), d=0.9), 'clac': sfx_clac(),
            'subida': sfx_subida(), 'zumbido': sfx_zumbido(), 'tictac': sfx_tictac(),
            'boton': sfx_click(1900, 0.06, 11) + 0.6 * np.vstack([sfx_thump()[:int(0.06 * SR)]])}


def leer_wav48(p):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def escribir_wav(p, x):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                    '-c:a', 'pcm_s24le', p], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


def medir(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
    lra = float(re.findall(r'LRA:\s+(-?[\d.]+) LU', r)[-1])
    return i, tp, lra


def hacer_audio(M, carpeta):
    """Voz + música (ducking) + efectos -> master a -14 LUFS, pico real <= -1,5 dBTP."""
    os.makedirs(carpeta, exist_ok=True)
    dur = M.dur; n = int(dur * SR)
    voz = leer_wav48(os.path.join(M.out, 'voz', 'voz.wav'))
    pista_voz = np.zeros((n, 2), np.float32); j0 = int(VOZ_OFFSET * SR)
    L_ = min(len(voz), n - j0); pista_voz[j0:j0 + L_] = voz[:L_]
    # música, normalizada aparte y con ducking bajo la voz
    mus = musica(dur, {'precio': M.T['L11'].w(2)})
    p_m = os.path.join(carpeta, 'musica_cruda.wav'); escribir_wav(p_m, mus)
    i_m, _, _ = medir(p_m); mus *= 10 ** ((-22.5 - i_m) / 20)
    env = np.sqrt(np.convolve(pista_voz[:, 0] ** 2, np.ones(int(0.04 * SR)) / int(0.04 * SR), 'same'))
    act = np.clip(env / 0.02, 0, 1).astype(np.float32)
    g = np.zeros(n, np.float32); y = 0.0
    at, re_ = 1 - math.exp(-1 / (0.03 * SR)), 1 - math.exp(-1 / (0.30 * SR))
    # seguidor de envolvente (bucle por bloques para ir rápido)
    blk = 240
    for i in range(0, n, blk):
        v = act[i:i + blk].max()
        coef = 1 - (1 - (at if v > y else re_)) ** blk
        y = y + (v - y) * coef; g[i:i + blk] = y
    duck = (1 - 0.50 * g)[:, None]                    # ~ -6 dB bajo la voz
    mus_d = mus * duck
    escribir_wav(os.path.join(carpeta, 'musica.wav'), mus_d)
    # efectos
    banco = banco_sfx(); fx = np.zeros((n, 2), np.float32)
    for t, nombre, gan in eventos_sfx(M.ls):
        s_ = banco[nombre]; k0 = int(t * SR); L2 = min(len(s_), n - k0)
        if L2 > 0: fx[k0:k0 + L2] += s_[:L2] * gan
    escribir_wav(os.path.join(carpeta, 'efectos.wav'), fx)
    mezcla_ = pista_voz + mus_d + fx
    p_mix = os.path.join(carpeta, 'mezcla.wav'); escribir_wav(p_mix, mezcla_)
    i0, _, _ = medir(p_mix)
    gan = 10 ** ((-14.0 - i0) / 20)
    p_fin = os.path.join(carpeta, 'master.wav')
    for intento in range(3):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-i', p_mix, '-af',
                        f'volume={gan:.5f},alimiter=limit=0.75:attack=3:release=60:level=false,'
                        f'afade=t=out:st={dur - 0.5:.3f}:d=0.5', '-c:a', 'pcm_s24le', p_fin], check=True)
        i1, tp1, lra = medir(p_fin)
        if abs(i1 + 14) <= 0.3 and tp1 <= -1.5: break
        gan *= 10 ** ((-14.0 - i1) / 20)
    print(f'audio: {i1:.1f} LUFS, pico real {tp1:.1f} dBTP, LRA {lra:.1f}')
    return p_fin, (i1, tp1, lra)



# ================================================================ VÍDEO
X264 = ['-c:v', 'libx264', '-profile:v', 'high', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p',
        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
        '-x264-params', 'aq-mode=3:aq-strength=0.9']    # aq-mode 3: protege los degradados oscuros del banding


def _trabajador(g, out, f0, f1, destino):
    M = Montaje(g, out)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', *X264, '-threads', '1', destino]
    pr_ = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for k in range(f0, f1):
        pr_.stdin.write(M.fotograma(k / FPS).tobytes())
        if (k - f0) % 150 == 0: print(f'  [{os.path.basename(destino)}] {k - f0}/{f1 - f0} ({time.time() - t0:.0f} s)', flush=True)
    pr_.stdin.close(); pr_.wait()


def hacer_video(g, out, trabajadores=2):
    import multiprocessing as mp
    M = Montaje(g, out)
    tmp = TRABAJO; os.makedirs(tmp, exist_ok=True)
    print(f'vídeo: {M.dur:.2f} s, {M.nf} fotogramas')
    trozos = np.linspace(0, M.nf, trabajadores + 1).astype(int)
    segs = [os.path.join(tmp, f'seg{k}.mp4') for k in range(trabajadores)]
    ps = [mp.get_context('fork').Process(target=_trabajador, args=(g, out, trozos[k], trozos[k + 1], segs[k])) for k in range(trabajadores)]
    for p_ in ps: p_.start()
    master, medida = hacer_audio(M, os.path.join(TRABAJO, 'audio'))
    for p_ in ps: p_.join()
    lista = os.path.join(tmp, 'lista.txt')
    open(lista, 'w').write(''.join(f"file '{s_}'\n" for s_ in segs))
    v916 = os.path.join(out, 'original_vs_generico_9x16.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lista, '-i', master,
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                    '-movflags', '+faststart', '-shortest', v916], check=True)
    v45 = os.path.join(out, 'original_vs_generico_4x5.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', v916, '-vf', f'crop=1080:1350:0:{Y_4x5}', *X264[:6],
                    '-crf', '16', *X264[8:], '-threads', '2', '-c:a', 'copy', '-movflags', '+faststart', v45], check=True)
    return M, v916, v45, medida


Y_4x5 = 90        # recorte 4:5: y 90-1440 (subtítulos y escena enteros dentro)


def portadas(M, out):
    t = M.T['L01'].w(3) + 0.45            # gancho completo: los dos conectores arriba, filo dorado, subtítulo entero
    im = M.fotograma(t)
    p1 = os.path.join(out, 'portada_9x16.jpg'); im.save(p1, quality=93, subsampling=0)
    p2 = os.path.join(out, 'portada_4x5.jpg'); im.crop((0, Y_4x5, W, Y_4x5 + 1350)).save(p2, quality=93, subsampling=0)
    return p1, p2, t


def textos_meta(g, out, M):
    mt = g['meta_texts']
    L = ['# Textos para Meta — «¿Cable genérico u original?»', '',
         f'Vídeos: original_vs_generico_9x16.mp4 (Reels/Stories) y original_vs_generico_4x5.mp4 (feed). Duración {M.dur:.1f} s.', '',
         f"Botón: **{mt['cta_button']}**. Enlace (solo en el campo de URL, nunca en el texto): `{mt['link_field_only_not_in_text']}`", '',
         '## Texto principal 1', '', '```', mt['primary_text_1'], '```', '',
         '## Texto principal 2 (corto)', '', '```', mt['primary_text_2_corto'], '```', '',
         '## Titulares', ''] + [f'{i + 1}. `{h}`' for i, h in enumerate(mt['headlines'])] + [
         '', f"## Descripción", '', f"`{mt['description']}`", '', '## Notas', ''] + [f'- {n}' for n in mt.get('notes', [])] + [
         '- La voz se ha sintetizado en local (Kokoro TTS, voz em_alex).',
         '- Revisar el precio de Apple (19,00 € + 19,00 €) justo antes de publicar: el vídeo dice «precio del 12/12/2026».', '']
    p = os.path.join(out, 'textos_meta.md'); open(p, 'w').write('\n'.join(L)); return p


def hoja_contactos(video, destino, cols=8):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video],
                               capture_output=True, text=True).stdout)
    filas = math.ceil(dur / cols)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, '-vf',
                    f"fps=1,scale=270:480,drawtext=fontfile={FUENTES}/Archivo.ttf:text='%{{pts\\:hms}}':x=6:y=6:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.5,"
                    f'tile={cols}x{filas}:padding=6:color=white', '-frames:v', '1', '-update', '1', destino], check=True)



# ================================================================ COMPROBACIONES
PROHIBIDAS = [r'\b24\s*-\s*48\b', r'\b48\s*h\b', r'\b24\s*h\b', r'\bantes\b', r'\bIA\b', r'inteligencia artificial', r'\bMFi\b',
              r'distribuidor', r'garant[ií]a', r'devoluci', r'ugreen', r'anker', r'belkin', r'baseus', r'samsung', r'xiaomi',
              r'el m[aá]s barato', r'[uú]ltimas unidades', r'se agota', r'\bt[uú]\b', r'\btu\b', r'\bte\b']


def comprobar(g, out, cada=2):
    """Cajas de todos los textos/fichas/insignias dibujados (zona segura), palabras prohibidas y subtítulos frente a la voz."""
    M = Montaje(g, out)
    cajas = []; textos = set()
    orig_texto, orig_rrect, orig_circ = Lienzo.texto, Lienzo.rrect, Lienzo.circulo
    estado = {'t': 0.0}
    def texto(self, x, y, txt, f, col, a=1.0, anchor='la'):
        if a > 0.05 and txt.strip():
            l, t_, r, b = self.d.textbbox((x * S, y * S), txt, font=f, anchor=anchor)
            cajas.append((estado['t'], 'texto', txt, l / S, t_ / S, r / S, b / S)); textos.add(txt)
        return orig_texto(self, x, y, txt, f, col, a, anchor)
    def rrect(self, x0, y0, x1, y1, r, fill=None, borde=None, grosor=0, a=1.0):
        if a > 0.05: cajas.append((estado['t'], 'forma', '', x0, y0, x1, y1))
        return orig_rrect(self, x0, y0, x1, y1, r, fill, borde, grosor, a)
    def circulo(self, x, y, r, fill=None, borde=None, grosor=0, a=1.0):
        if a > 0.05: cajas.append((estado['t'], 'forma', '', x - r, y - r, x + r, y + r))
        return orig_circ(self, x, y, r, fill, borde, grosor, a)
    Lienzo.texto, Lienzo.rrect, Lienzo.circulo = texto, rrect, circulo
    try:
        for k in range(0, M.nf, cada):
            estado['t'] = k / FPS; M.fotograma(k / FPS)
    finally:
        Lienzo.texto, Lienzo.rrect, Lienzo.circulo = orig_texto, orig_rrect, orig_circ
    fuera = []
    for t, tipo, txt, x0, y0, x1, y1 in cajas:
        # se ignoran las formas que solo pasan de largo en una transición (entran/salen por el borde)
        mal = x0 < 89.5 or x1 > 990.5 or y0 < 279.5 or y1 > 1240.5 or (x1 > 853 and y1 > 1152)
        if mal: fuera.append((round(t, 2), tipo, txt, round(x0), round(y0), round(x1), round(y1)))
    # palabras prohibidas en todo lo que se ve, se oye o se publica
    voz = ' '.join(l['text_voice'] for l in g['voice_lines'])
    mt = g['meta_texts']
    meta = '\n'.join([mt['primary_text_1'], mt['primary_text_2_corto'], mt['description'], *mt['headlines']])
    todo = '\n'.join(sorted(textos)) + '\n' + voz + '\n' + meta
    prohib = {pat: re.findall(pat, todo, flags=0 if pat == r'\bIA\b' else re.I) for pat in PROHIBIDAS}
    prohib = {k: v for k, v in prohib.items() if v}
    return {'cajas_revisadas': len(cajas), 'fuera_de_zona': fuera, 'prohibidas': prohib, 'textos_en_pantalla': sorted(textos)}


def comprobar_subtitulos(out, video):
    """Transcribe el audio final SIN pista del guion y compara con los tiempos de los subtítulos."""
    from faster_whisper import WhisperModel
    a = leer16k(video)
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2)
    segs, _ = m.transcribe(a, language='es', word_timestamps=True, beam_size=5)
    oidas = [(norm(w.word), w.start, w.word.strip()) for s_ in segs for w in s_.words if norm(w.word)]
    tj = json.load(open(os.path.join(out, 'voz', 'tiempos.json')))
    caps = [(norm(p['txt']), p['t0'], p['txt']) for l in tj['lineas'] for p in l['palabras'] if norm(p['txt'])]
    sm = difflib.SequenceMatcher(None, [c[0] for c in caps], [o[0] for o in oidas], autojunk=False)
    difs = []
    for a_, b_, n_ in sm.get_matching_blocks():
        for k in range(n_): difs.append(abs(caps[a_ + k][1] - oidas[b_ + k][1]))
    texto_oido = ' '.join(o[2] for o in oidas)
    return {'palabras_subtitulo': len(caps), 'casadas': len(difs), 'desfase_medio_s': round(float(np.mean(difs)), 3),
            'desfase_max_s': round(float(np.max(difs)), 3), 'p95_s': round(float(np.percentile(difs, 95)), 3),
            'transcripcion_sin_pista': texto_oido}


if __name__ == '__main__':
    orden, guion, salida = sys.argv[1], sys.argv[2], sys.argv[3]
    G = json.load(open(guion, encoding='utf8'))
    if orden in ('voz', 'todo'):
        hacer_voz(G, salida); hacer_tiempos(G, salida)
    if orden == 'fotos':
        fotos_prueba(G, salida, sys.argv[4:], os.environ.get('PRUEBAS', os.path.join(salida, 'pruebas')))
    if orden in ('video', 'todo'):
        t0 = time.time()
        M, v916, v45, medida = hacer_video(G, salida)
        p1, p2, tp = portadas(M, salida)
        textos_meta(G, salida, M)
        gm = os.path.join(os.path.dirname(os.path.abspath(guion)), 'guion.md')
        if os.path.exists(gm): import shutil; shutil.copy(gm, os.path.join(salida, 'guion.md'))
        hoja = os.environ.get('HOJA', os.path.join(TRABAJO, 'hoja.png'))
        hoja_contactos(v916, hoja)
        print(f'listo en {time.time() - t0:.0f} s: {v916}, {v45}, {p1}, {p2} (portada t={tp:.2f} s), hoja {hoja}')
    if orden == 'comprobar':
        r = comprobar(G, salida)
        v = os.path.join(salida, 'original_vs_generico_9x16.mp4')
        r['subtitulos'] = comprobar_subtitulos(salida, v)
        r['audio_master'] = medir(v)
        os.makedirs(TRABAJO, exist_ok=True)
        json.dump(r, open(os.path.join(TRABAJO, 'comprobacion.json'), 'w'), ensure_ascii=False, indent=1)
        print(json.dumps({k: v_ for k, v_ in r.items() if k != 'textos_en_pantalla'}, ensure_ascii=False, indent=1)[:6000])
