"""Reel «¿Su cable está así?» (9:16 y 4:5, 20-28 s) dibujado por código. Dos finales con el mismo cuerpo.

25/12/2026. Tema nuevo, distinto de los anuncios que hay en marcha («¿Cuál es el original?», «¿Le han regalado un
iPhone?», la dependienta y los estáticos): el cable del propio cliente, pelado, doblado y roto en la punta (primer
plano dibujado por código, sin fotos) -> Apple dice que un cable deshilachado hay que dejar de usarlo (cita verificada
el 25/12/2026, ver guion.md) -> cámbielo por un pack original de Apple, 19,99 € -> a ese precio, uno para la mesilla,
otro para el trabajo y otro para el salón -> 3 packs 45,99 € (15,33 € cada uno) -> final:

  regalo     con el cable de regalo «con 2 o 3 packs, hasta el 6 de enero» (hasta el 06/01/2027 23:59)
  sinregalo  sin regalo y sin fechas (desde el 07/01/2027)

Mismas piezas que los vídeos anteriores (se importan, no se copian): tools/video_original_generico.py (v1: lienzo,
fuentes, colores de marca, conector, adaptador, Whisper, audio), tools/video_original_generico_v2.py (v2: subtítulos
palabra a palabra con «pop», latigazo entre escenas, música y efectos, cajas reales con suelo) y
tools/video_estrena_iphone.py (Tela, sombras con margen, sacudida, botón). Voz Kokoro local, voz FEMENINA ef_dora.

Uso:
  TRABAJO=/ruta/temporal python3 video_cable_roto.py voz       GUION.json   # voz de los dos finales + tiempos
  TRABAJO=...            python3 video_cable_roto.py onda      GUION.json   # afina los subtítulos en la forma de onda
  TRABAJO=...            python3 video_cable_roto.py kokoro    GUION.json   # subtítulos con las duraciones de Kokoro (pip install onnx)
  TRABAJO=...            python3 video_cable_roto.py fotos     GUION.json CORTE T1 T2 ...
  TRABAJO=...            python3 video_cable_roto.py video     GUION.json   # vídeos, 4:5, portadas, textos, hojas
  TRABAJO=...            python3 video_cable_roto.py comprobar GUION.json
  Variables: SALIDA (carpeta de entrega), HOJAS (hojas de contactos), CORTES (regalo,sinregalo).

Reglas que cumple por diseño: de usted; frases cortas; la única afirmación de Apple es la de la guía de seguridad del
iPhone, citada con sus palabras, en condicional («si...») y con su fuente; precio de Apple solo en el final «regalo»,
siempre con «precio del 25/12/2026», nunca tachado ni en rojo; sin plazos de entrega; sin «antes», sin escasez; sin
etiqueta de IA; sin MFi, «distribuidor», chips ni otras marcas; sin logotipo de Apple dibujado (solo el impreso en las
cajas reales recortadas); textos y visuales clave en x 90-990, y 280-1240 y nada desde x 828, y 1127 (la esquina de
iconos se funde con el fondo en cada fotograma, con una rampa de 25 px que empieza ahí y es total en x 853, y 1152).
Subtítulos con las duraciones de fonema del propio Kokoro (orden «kokoro», QA 25/12). Gratis y en local; 2 hilos.
"""
import json, math, os, re, subprocess, sys, time, functools
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import video_original_generico as v1                     # noqa: E402  (lienzo, fuentes, dibujo, Whisper, audio)
import video_original_generico_v2 as v2                  # noqa: E402  (subtítulos con pop, latigazo, música, cajas reales)
import video_estrena_iphone as VE                        # noqa: E402  (Tela, con_sombra, sacudida)
from video_original_generico import (W, H, FPS, S, Lienzo, Sprite, fuente, ancho, registra, a_sprite, compone,   # noqa: E402
                                     mascara, cilindro, cl, pr, eo, eio, back, lerp, mezcla, alpha, ficha, destellos,
                                     precio_grande, brillo_contorno, check, estrella,
                                     NOCHE, ORO, ORO_T, ORO_OSC, MARFIL, GRIS, GRIS_CL, TINTA, GRIS_OFF, BARRA_GRIS)
from video_original_generico_v2 import golpe, flota, palabras_pop, texto_pop, pastilla_pop, boton, icono_regalo  # noqa: E402

REPO = os.path.dirname(HERE)
TRABAJO = os.environ.get('TRABAJO') or '/tmp/video_cable_roto'
SALIDA = os.environ.get('SALIDA') or os.path.join(REPO, 'anuncios', '2026-12', 'nuevo-tema', 'video-cable-roto')
CORTES = ('regalo', 'sinregalo')
VOZ = 'ef_dora'
VELOCIDAD = 1.27
VOZ_OFFSET = v1.VOZ_OFFSET
APPLE_FECHA = '25/12/2026'
COLA = {'regalo': 1.50, 'sinregalo': 1.75}
LEGAL = 'Tienda online independiente, no afiliada a Apple Inc.'
DECO = True


# ================================================================ VOZ (Kokoro ef_dora, una frase cada vez)
PRONUNCIA = [('Apple', 'Ápel'), ('pillatumovil.com', 'Pillatumóvil punto com'), ('pillatumovil', 'Pillatumóvil')]
# Retoques de fonemas comprobados con faster-whisper sin pista del guion (25/12):
#  - «¿Su cable...» con la «s» corta se oía «Tu cable» (¡tuteo!): toda «s» inicial de frase va doble (como en la v2).
#  - «adaptador» salía con la «p» geminada (ˌaðapːtaðˈoɾ).
FONEMAS = [(r'^(\W*)s(?!s)', r'\1ss'), (r'apːt', 'apt')]


def lineas_corte(g, corte):
    return [l for l in g['voice_lines'] if l.get('corte', 'ambos') in ('ambos', corte)]


def hacer_voz(g, modelos=None, voz=VOZ, vel=VELOCIDAD):
    """Como v2.hacer_voz, con voz femenina y los dos finales de este vídeo. Cada frase se sintetiza aparte (así se
    sabe al milisegundo dónde empieza) y el cuerpo es idéntico en los dos cortes (misma ganancia fija)."""
    import soundfile as sf, warnings
    warnings.filterwarnings('ignore')
    from kokoro_onnx import Kokoro
    md = v1.modelos_dir(modelos)
    k = Kokoro(os.path.join(md, 'kokoro-v1.0.onnx'), os.path.join(md, 'voices-v1.0.bin'))
    cache = {}

    def frase(txt, vel_):
        if (txt, vel_) not in cache:
            t = txt
            for a, b in PRONUNCIA: t = t.replace(a, b)
            fon = k.tokenizer.phonemize(t, 'es')
            fon = re.sub(r'^(\W*)f', r'\1ff', fon)            # «f» inicial más larga (si no, suena a «p»)
            for a, b in FONEMAS: fon = re.sub(a, b, fon)
            audio, sr = k.create(fon, voice=voz, speed=vel_, lang='es', is_phonemes=True)
            audio = v1.recorta(audio.astype(np.float32), sr)
            audio *= 0.12 / max(float(np.sqrt(np.mean(audio ** 2))), 1e-4)
            cache[(txt, vel_)] = (audio, sr, fon)
        return cache[(txt, vel_)]

    info_cortes = {}
    for corte in CORTES:
        sr = 24000; pista = []; pos = 0.0; lineas = []
        for i, l in enumerate(lineas_corte(g, corte)):
            if i:
                p = l.get('pausa_antes', 0.16); pista.append(np.zeros(int(p * sr), np.float32)); pos += p
            ini = pos; trozos = []
            for nf, (txt, pausa) in enumerate(l['frases']):
                audio, sr, fon = frase(txt, l.get('velocidad', vel))
                pista.append(audio); pos += len(audio) / sr
                trozos.append({'texto': txt, 'fonemas': fon, 'ini': round(pos - len(audio) / sr, 4), 'fin': round(pos, 4)})
                if nf < len(l['frases']) - 1:
                    pista.append(np.zeros(int(pausa * sr), np.float32)); pos += int(pausa * sr) / sr
            lineas.append({'id': l['id'], 'ini': round(ini, 4), 'fin': round(pos, 4), 'frases': trozos})
        bruto = np.concatenate(pista) * 0.5
        out = os.path.join(TRABAJO, corte); os.makedirs(os.path.join(out, 'voz'), exist_ok=True)
        crudo = os.path.join(out, 'voz', 'voz_kokoro_24k.wav'); sf.write(crudo, bruto, sr, subtype='PCM_24')
        final = os.path.join(out, 'voz', 'voz.wav'); tmp = final + '.tmp.wav'
        # voz femenina: paso alto algo más arriba, menos «caja» a 300 Hz, presencia a 3,5 kHz, aire suave
        cadena = ('highpass=f=95,equalizer=f=300:t=q:w=1.1:g=-2.5,equalizer=f=3500:t=q:w=1.2:g=2.6,'
                  'equalizer=f=8000:t=q:w=1.4:g=1.2,acompressor=threshold=-24dB:ratio=3.0:attack=4:release=90:makeup=2,'
                  'aresample=48000')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-i', crudo, '-af', cadena, '-ar', '48000',
                        '-ac', '1', '-c:a', 'pcm_s24le', tmp], check=True)
        info_cortes[corte] = (tmp, final, lineas)
    i_ref, _, _ = v1.medir(info_cortes['regalo'][0])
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
    """Whisper palabra a palabra + inicio exacto de cada frase (v2.hacer_tiempos, con los cortes de este vídeo)."""
    v2.TRABAJO, v2.CORTES = TRABAJO, CORTES
    for l in g['voice_lines']: l.setdefault('corte', 'ambos')
    v2.hacer_tiempos(g)


# ---------------------------------------------------------------- afinado en la forma de onda
def _envolventes(a, sr=16000, hop=0.0025, win=0.010):
    """Energía (dB) total, de la banda de voz (150-3800 Hz) y aguda (3800-7900 Hz) cada 2,5 ms."""
    n = len(a); X = np.fft.rfft(a.astype(np.float64)); fq = np.fft.rfftfreq(n, 1 / sr)
    def banda(lo, hi):
        Y = X.copy(); Y[(fq < lo) | (fq > hi)] = 0; return np.fft.irfft(Y, n)
    voz, agudo = banda(150, 3800), banda(3800, 7900)
    h, w = int(hop * sr), int(win * sr); idx = np.arange(0, n - w, h)
    def db(x): return np.array([10 * np.log10(np.mean(x[i:i + w] ** 2) + 1e-12) for i in idx])
    return idx / sr + win / 2, db(a), db(voz), db(agudo)


def _mel(a, sr, n_mel=40, hop=0.005, win=0.025):
    """Log-mel (40 bandas) cada 5 ms, normalizado por banda: rasgos para alinear dos voces iguales."""
    h, w = int(hop * sr), int(win * sr); nfft = 1 << (w - 1).bit_length()
    if len(a) < w: a = np.pad(a, (0, w - len(a)))
    fr = np.lib.stride_tricks.sliding_window_view(a, w)[::h] * np.hanning(w)
    P = np.abs(np.fft.rfft(fr, nfft)) ** 2
    fq = np.fft.rfftfreq(nfft, 1 / sr); mel = lambda f: 2595 * np.log10(1 + f / 700)
    m = np.linspace(mel(60), mel(min(8000, sr / 2)), n_mel + 2); fb = 700 * (10 ** (m / 2595) - 1)
    B = np.zeros((n_mel, len(fq)))
    for k in range(n_mel):
        B[k] = np.clip(np.minimum((fq - fb[k]) / (fb[k + 1] - fb[k]), (fb[k + 2] - fq) / (fb[k + 2] - fb[k + 1])), 0, None)
    X = np.log(P @ B.T + 1e-8)
    return (X - X.mean(0)) / (X.std(0) + 1e-6)


def _dtw(A, B):
    """DTW con pasos (1,1), (1,2) y (2,1) (pendiente entre 1/2 y 2) y extremos fijos. Devuelve el camino [(i, j)]."""
    N, M = len(A), len(B)
    C = np.sqrt(((A[:, None, :] - B[None, :, :]) ** 2).sum(-1))
    D = np.full((N, M), np.inf); D[0, 0] = C[0, 0]; paso = np.zeros((N, M), np.int8)
    inf = np.inf
    for i in range(1, N):
        c0 = np.r_[inf, D[i - 1, :-1]]
        c1 = np.r_[inf, inf, D[i - 1, :-2]]
        c2 = np.r_[inf, D[i - 2, :-1]] if i >= 2 else np.full(M, inf)
        cand = np.stack([c0, c1, c2]); k = np.argmin(cand, 0)
        D[i] = C[i] + cand[k, np.arange(M)]; paso[i] = k
    if not np.isfinite(D[N - 1, M - 1]): raise ValueError('DTW sin camino (duraciones muy distintas)')
    i, j = N - 1, M - 1; camino = [(i, j)]
    while i > 0 or j > 0:
        k = paso[i, j]
        if k == 0: i, j = i - 1, j - 1
        elif k == 1: i, j = i - 1, j - 2
        else: i, j = i - 2, j - 1
        camino.append((i, j))
    return camino[::-1]


def _alinea_frase(k, frase_txt, audio, sr, vel):
    """Inicio de cada palabra dicha de una frase: se sintetiza cada palabra sola con la misma voz y velocidad, se
    pegan (fronteras conocidas) y se alinea esa versión con la frase real por DTW de log-mel. Devuelve [s]."""
    palabras = frase_txt.split(); trozos = []; fronteras = []; pos = 0
    for n, w in enumerate(palabras):
        t = w
        for a_, b_ in PRONUNCIA: t = t.replace(a_, b_)
        fon = k.tokenizer.phonemize(t, 'es')
        if n == 0:
            fon = re.sub(r'^(\W*)f', r'\1ff', fon)
            for a_, b_ in FONEMAS: fon = re.sub(a_, b_, fon)
        else:
            fon = re.sub(r'apːt', 'apt', fon)
        x, _ = k.create(fon, voice=VOZ, speed=vel, lang='es', is_phonemes=True)
        x = v1.recorta(x.astype(np.float32), sr, pre=0.0, post=0.0)
        fronteras.append(pos); trozos.append(x); pos += len(x)
    ref = np.concatenate(trozos)
    A, B = _mel(audio, sr), _mel(ref, sr)
    cam = _dtw(A, B)
    hop = 0.005; res = []
    for f in fronteras:
        jf = f / sr / hop
        cands = [i for i, j in cam if j >= jf]
        res.append((cands[0] if cands else cam[-1][0]) * hop)
    return res


def afina_onda(g):
    """Coloca el inicio de cada palabra de los subtítulos con la forma de onda, no solo con Whisper: cada frase
    (sintetizada aparte, así que su inicio es exacto) se alinea por DTW (log-mel cada 5 ms) con la misma voz diciendo
    cada palabra suelta, cuyas fronteras se conocen. Si Whisper y la alineación difieren en más de 60 ms se informa.
    Escribe voz/tiempos.json (con «fuente» por palabra) y voz/onda_<id>.png para revisarlo a ojo."""
    import soundfile as sf, warnings
    warnings.filterwarnings('ignore')
    from kokoro_onnx import Kokoro
    md = v1.modelos_dir()
    k = Kokoro(os.path.join(md, 'kokoro-v1.0.onnx'), os.path.join(md, 'voices-v1.0.bin'))
    memo = {}
    for corte in CORTES:
        out = os.path.join(TRABAJO, corte)
        tj_p = os.path.join(out, 'voz', 'tiempos.json'); tj = json.load(open(tj_p))
        info = json.load(open(os.path.join(out, 'voz', 'lineas.json')))
        bruto, sr = sf.read(os.path.join(out, 'voz', 'voz_kokoro_24k.wav'), dtype='float32')
        gl = {l['id']: l for l in lineas_corte(g, corte)}
        difs = []
        for lt, li in zip(tj['lineas'], info['lineas']):
            l = gl[lt['id']]; vel = l.get('velocidad', VELOCIDAD)
            ons = []
            for fr in li['frases']:
                clave = (fr['texto'], vel)
                if clave not in memo:
                    seg = bruto[int(round(fr['ini'] * sr)):int(round(fr['fin'] * sr))]
                    memo[clave] = _alinea_frase(k, fr['texto'], seg, sr, vel)
                ons += [round(fr['ini'] + VOZ_OFFSET + x, 3) for x in memo[clave]]
            toks = v1.tokens_linea(l)
            if sum(len(vs) for _, vs in toks) != len(ons):
                print(f"  AVISO {lt['id']}: las palabras dichas no casan con los subtítulos; se quedan los de Whisper"); continue
            jv = 0
            for ti, (_, vs) in enumerate(toks):
                p = lt['palabras'][ti]; t_new = ons[jv]; jv += len(vs)
                d_ = round(t_new - p['t0'], 3)
                if abs(d_) > 0.06: difs.append((lt['id'], p['txt'], round(p['t0'], 3), t_new))
                p['t0_whisper'] = round(p['t0'], 3); p['t0'] = t_new; p['fuente'] = 'frase' if ti == 0 or abs(t_new - round(t_new, 3)) > 1 else 'dtw'
            for fr in li['frases']:
                for p in lt['palabras']:
                    if abs(p['t0'] - (fr['ini'] + VOZ_OFFSET)) < 0.002: p['fuente'] = 'frase'
            for k_ in range(1, len(lt['palabras'])):
                lt['palabras'][k_]['t0'] = max(lt['palabras'][k_]['t0'], lt['palabras'][k_ - 1]['t0'] + 0.04)
            for k_, p in enumerate(lt['palabras']):
                p['t1'] = round(lt['palabras'][k_ + 1]['t0'] if k_ + 1 < len(lt['palabras']) else lt['fin'], 3)
        tj['whisper_vs_onda_mas_de_60ms'] = difs
        json.dump(tj, open(tj_p, 'w'), ensure_ascii=False, indent=1)
        print(f'afina_onda {corte}: {len(difs)} palabras en las que Whisper se desviaba más de 60 ms')
        for c in difs: print('  ', c)
        a = v1.leer16k(os.path.join(out, 'voz', 'voz.wav'))
        tt, e_tot, e_voz, e_ag = _envolventes(a)
        _dibuja_onda(a, tt, e_voz, e_ag, tj, os.path.join(out, 'voz'))


# ---------------------------------------------------------------- tiempos con las duraciones del propio Kokoro (QA 25/12)
# El DTW contra palabras sueltas adelantaba hasta 93 ms algunas palabras átonas («para el salón», «si»). Kokoro decide la
# duración de cada fonema antes de generar el audio (tramos de 600 muestras = 25 ms a 24 kHz): esa es la frontera real
# de cada palabra dentro de la frase. Se lee del propio modelo y el DTW queda como comprobación.
ADELANTO = 0.02          # el subtítulo sale 20 ms antes del primer fonema (el fotograma lo retrasa luego 0-33 ms)


def modelo_duraciones():
    """Copia de kokoro-v1.0.onnx con una salida más: las duraciones por fonema (tensor /encoder/Clip). Se crea una vez
    en TRABAJO con el paquete onnx (pip install onnx); el modelo original no se toca."""
    destino = os.path.join(TRABAJO, 'kokoro_dur.onnx')
    if os.path.exists(destino): return destino
    import onnx
    m = onnx.load(os.path.join(v1.modelos_dir(), 'kokoro-v1.0.onnx'))
    clip = [n for n in m.graph.node if n.op_type == 'Clip' and n.name.startswith('/encoder/')]
    if len(clip) != 1: raise RuntimeError('no encuentro las duraciones (/encoder/Clip) en el modelo de Kokoro')
    m.graph.output.append(onnx.helper.make_tensor_value_info(clip[0].output[0], onnx.TensorProto.FLOAT, None))
    os.makedirs(TRABAJO, exist_ok=True); onnx.save(m, destino)
    return destino


def _inicios_kokoro(k, sess, estilo, fon, vel, seg, sr=24000):
    """Inicio (s, desde el principio del tramo recortado `seg`) de cada palabra de la cadena de fonemas `fon`."""
    toks = k.tokenizer.tokenize(fon)
    audio, dur = sess.run(None, {'tokens': np.array([[0, *toks, 0]], np.int64),
                                 'style': estilo[min(len(toks), len(estilo)) - 1].astype(np.float32),
                                 'speed': np.array([vel], np.float32)})[:2]
    audio = audio.astype(np.float32).reshape(-1); dur = dur.reshape(-1)
    spf = len(audio) / dur.sum()                                       # 600 muestras por tramo
    ini_tok = np.r_[0, np.cumsum(dur)[:-1]] * spf                     # el token 0 es el relleno
    idx = []; j = 0
    for c in fon:
        if k.tokenizer.tokenize(c): idx.append(j); j += 1
        else: idx.append(None)
    if j != len(toks): raise ValueError('fonemas y tokens no casan')
    starts = []; nueva = True
    for pos, c in enumerate(fon):
        if c == ' ': nueva = True; continue
        if nueva and idx[pos] is not None and re.match(r"[^\W\d_]|[ˈˌ]", c):
            starts.append(idx[pos] + 1); nueva = False
    # desfase del recorte (v1.recorta quita el silencio inicial): correlación del audio nuevo con el tramo real
    n = min(len(seg), sr); busca = min(len(audio) - n, int(0.6 * sr))
    c_ = np.correlate(audio[:n + max(0, busca)], seg[:n], 'valid')
    lag = int(np.argmax(c_))
    return [float((ini_tok[s] - lag) / sr) for s in starts], float(spf)


def afina_kokoro(g):
    """Pone el inicio de cada subtítulo en la frontera de fonemas que decide Kokoro (menos ADELANTO). Guarda el valor
    anterior (DTW) en t0_dtw e informa de las palabras en que difieren más de 60 ms."""
    import soundfile as sf, warnings, onnxruntime as ort
    warnings.filterwarnings('ignore')
    from kokoro_onnx import Kokoro
    md = v1.modelos_dir()
    k = Kokoro(os.path.join(md, 'kokoro-v1.0.onnx'), os.path.join(md, 'voices-v1.0.bin'))
    so = ort.SessionOptions(); so.intra_op_num_threads = 2; so.inter_op_num_threads = 1
    sess = ort.InferenceSession(modelo_duraciones(), so, providers=['CPUExecutionProvider'])
    estilo = k.get_voice_style(VOZ)
    for corte in CORTES:
        out = os.path.join(TRABAJO, corte)
        tj_p = os.path.join(out, 'voz', 'tiempos.json'); tj = json.load(open(tj_p))
        info = json.load(open(os.path.join(out, 'voz', 'lineas.json')))
        bruto, sr = sf.read(os.path.join(out, 'voz', 'voz_kokoro_24k.wav'), dtype='float32')
        gl = {l['id']: l for l in lineas_corte(g, corte)}
        difs = []
        for lt, li in zip(tj['lineas'], info['lineas']):
            l = gl[lt['id']]; vel = l.get('velocidad', VELOCIDAD)
            ons = []; minimos = []
            for fr in li['frases']:
                seg = bruto[int(round(fr['ini'] * sr)):int(round(fr['fin'] * sr))]
                rel, spf = _inicios_kokoro(k, sess, estilo, fr['fonemas'], vel, seg, sr)
                ons += [fr['ini'] + VOZ_OFFSET + x for x in rel]; minimos += [fr['ini'] + VOZ_OFFSET] * len(rel)
            # cada palabra del texto puede dar varias palabras de fonemas («pillatumovil.com» -> «Pillatumóvil punto com»)
            n_fon = []
            for fr_txt, _ in l['frases']:
                for w in fr_txt.split():
                    t_ = w
                    for a_, b_ in PRONUNCIA: t_ = t_.replace(a_, b_)
                    n_fon.append(len(t_.split()))
            toks = v1.tokens_linea(l)
            if sum(n_fon) != len(ons) or sum(len(vs) for _, vs in toks) != len(n_fon):
                print(f"  AVISO {lt['id']}: las palabras de Kokoro no casan con los subtítulos; se quedan los tiempos anteriores"); continue
            txt_on, txt_min, q = [], [], 0
            for m_ in n_fon: txt_on.append(ons[q]); txt_min.append(minimos[q]); q += m_
            jv = 0
            for ti, (_, vs) in enumerate(toks):
                p = lt['palabras'][ti]
                if 't0_dtw' not in p: p['t0_dtw'] = round(p['t0'], 3)
                t_new = round(max(txt_min[jv], txt_on[jv] - ADELANTO), 3); jv += len(vs)
                if abs(t_new - p['t0_dtw']) > 0.06: difs.append((lt['id'], p['txt'], p['t0_dtw'], t_new))
                p['t0'] = t_new; p['fuente'] = 'kokoro'
            for k_ in range(1, len(lt['palabras'])):
                lt['palabras'][k_]['t0'] = max(lt['palabras'][k_]['t0'], lt['palabras'][k_ - 1]['t0'] + 0.04)
            for k_, p in enumerate(lt['palabras']):
                p['t1'] = round(lt['palabras'][k_ + 1]['t0'] if k_ + 1 < len(lt['palabras']) else lt['fin'], 3)
        tj['metodo'] = f'duraciones de fonema de Kokoro (tramos de 25 ms) menos {ADELANTO * 1000:.0f} ms; t0_dtw = medida anterior'
        tj['kokoro_vs_dtw_mas_de_60ms'] = difs
        json.dump(tj, open(tj_p + '.tmp', 'w'), ensure_ascii=False, indent=1); os.replace(tj_p + '.tmp', tj_p)
        print(f'afina_kokoro {corte}: {len(difs)} palabras a más de 60 ms del DTW')
        for c in difs: print('  ', c)
        a = v1.leer16k(os.path.join(out, 'voz', 'voz.wav'))
        tt, e_tot, e_voz, e_ag = _envolventes(a)
        _dibuja_onda(a, tt, e_voz, e_ag, tj, os.path.join(out, 'voz'))


def _dibuja_onda(a, tt, e_voz, e_ag, tj, carpeta):
    """Una imagen por línea: forma de onda, energía de voz (oro) y aguda (gris) y la marca de cada subtítulo."""
    for lt in tj['lineas']:
        t0, t1 = max(0.0, lt['ini'] - VOZ_OFFSET - 0.08), lt['fin'] - VOZ_OFFSET + 0.08
        Wd, Hd = 1600, 360; im = Image.new('RGB', (Wd, Hd), (12, 15, 26)); d = ImageDraw.Draw(im)
        def X(t): return int((t - t0) / (t1 - t0) * Wd)
        seg = a[int(t0 * 16000):int(t1 * 16000)]
        if len(seg) < 10: continue
        cols = np.array_split(seg, Wd)
        for x, c in enumerate(cols):
            if len(c): m = float(np.abs(c).max()); d.line([(x, 150 - m * 120), (x, 150 + m * 120)], fill=(140, 146, 160))
        sel = (tt >= t0) & (tt <= t1)
        for arr, col in ((e_voz, (201, 168, 106)), (e_ag, (120, 160, 220))):
            pts = [(X(t), 340 - (v + 70) * 2.2) for t, v in zip(tt[sel], arr[sel])]
            if len(pts) > 1: d.line(pts, fill=col, width=2)
        f = v1.fuente('A', 11, 600)
        for p in lt['palabras']:
            x = X(p['t0'] - VOZ_OFFSET)
            col = {'frase': (90, 220, 120), 'dtw': (240, 214, 150), 'whisper': (230, 90, 90), 'kokoro': (90, 220, 120)}.get(p.get('fuente'), (255, 255, 255))
            d.line([(x, 10), (x, 300)], fill=col, width=2); d.text((x + 3, 10), p['txt'], font=f, fill=col)
            if 't0_dtw' in p:                                   # medida anterior (DTW), en gris, abajo
                xd = X(p['t0_dtw'] - VOZ_OFFSET); d.line([(xd, 230), (xd, 345)], fill=(150, 150, 160), width=1)
        im.save(os.path.join(carpeta, f"onda_{lt['id']}.png"))


# ================================================================ DIBUJO: el cable (tubo con sombreado de cilindro)
LUZ = np.array([-0.38, -0.70, 0.90], np.float32); LUZ /= np.linalg.norm(LUZ)
MEDIO = LUZ + np.array([0, 0, 1], np.float32); MEDIO /= np.linalg.norm(MEDIO)
FUNDA = (238, 236, 230)                     # funda del cable: blanco algo cálido (como la caja)


def curva(pts, paso=0.5):
    """Catmull-Rom por los puntos (1x) muestreada cada `paso` px 2x. Devuelve P (N, 2) en px 2x y s (N,) en px 1x."""
    p = np.asarray(pts, np.float64) * S
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        n = max(2, int(np.linalg.norm(p2 - p1) / paso * 1.5))
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(p[-2][None]); q = np.vstack(out)
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
    su = np.arange(0, seg[-1], paso)
    P = np.column_stack([np.interp(su, seg, q[:, 0]), np.interp(su, seg, q[:, 1])])
    return P, su / S


class Campo:
    """Campo de un tubo sobre un lienzo Wp x Hp (px 2x): para cada píxel, la muestra más cercana de la línea central,
    la distancia, la posición a lo largo (s, px 1x) y el desplazamiento lateral con signo (v, -1..1 dentro del tubo)."""
    def __init__(self, Wp, Hp, P, s, radio):
        self.P, self.s = P, s
        R = np.asarray(radio(s) if callable(radio) else np.full(len(s), radio), np.float32) * S
        m = np.full((Hp, Wp), 255, np.uint8)
        xi = np.clip(np.round(P[:, 0]).astype(int), 0, Wp - 1); yi = np.clip(np.round(P[:, 1]).astype(int), 0, Hp - 1)
        m[yi, xi] = 0
        ind = np.full((Hp, Wp), -1, np.int32); ind[yi, xi] = np.arange(len(P))
        _, lab = cv2.distanceTransformWithLabels(m, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
        zy, zx = np.nonzero(m == 0)
        lut = np.zeros(int(lab.max()) + 1, np.int32); lut[lab[zy, zx]] = ind[zy, zx]
        self.i = i = lut[lab]
        T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9
        yy, xx = np.mgrid[0:Hp, 0:Wp].astype(np.float32)
        dx, dy = xx - P[i, 0].astype(np.float32), yy - P[i, 1].astype(np.float32)
        self.d = np.sqrt(dx * dx + dy * dy)
        self.R = R[i]; self.si = s[i].astype(np.float32)
        self.tx, self.ty = T[i, 0].astype(np.float32), T[i, 1].astype(np.float32)
        self.v = np.clip((dx * -self.ty + dy * self.tx) / np.maximum(self.R, 1e-3), -1.5, 1.5)
        self.a = np.clip(self.R - self.d + 0.5, 0, 1)
        self.L = float(s[-1])

    def normal(self, v=None):
        v = self.v if v is None else v
        vc = np.clip(v, -1, 1); nz = np.sqrt(np.clip(1 - vc * vc, 0, 1))
        return -self.ty * vc, self.tx * vc, nz

    def sombreado(self, base, amb=0.30, kd=0.80, ks=0.55, brillo=34, v=None):
        nx, ny, nz = self.normal(v)
        dif = np.clip(nx * LUZ[0] + ny * LUZ[1] + nz * LUZ[2], 0, 1)
        esp = np.clip(nx * MEDIO[0] + ny * MEDIO[1] + nz * MEDIO[2], 0, 1) ** brillo
        borde = 0.82 + 0.18 * nz                               # oclusión en los bordes
        col = np.asarray(base, np.float32)[None, None, :] * ((amb + kd * dif) * borde)[..., None] + (255 * ks * esp)[..., None]
        return np.clip(col, 0, 255)


class Capa:
    """Lienzo RGB + alfa (float, px 2x) donde se apilan las piezas del cable."""
    def __init__(self, Wp, Hp):
        self.Wp, self.Hp = Wp, Hp
        self.rgb = np.zeros((Hp, Wp, 3), np.float32); self.al = np.zeros((Hp, Wp), np.float32)

    def pon(self, col, a):
        a = np.clip(a, 0, 1)[..., None]
        self.rgb = self.rgb * (1 - a) + col * a; self.al = np.maximum(self.al, a[..., 0])

    def linea(self, pts, ancho1x, col, a=1.0, brillo=True):
        """Hebra fina (1x) con un filo de luz: pts en px 1x locales."""
        m = Image.new('L', (self.Wp, self.Hp), 0); dr = ImageDraw.Draw(m)
        q = [(x * S, y * S) for x, y in pts]
        dr.line(q, fill=255, width=max(1, int(round(ancho1x * S))), joint='curve')
        mm = np.asarray(m.filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255 * a
        self.pon(np.broadcast_to(np.asarray(col, np.float32), (self.Hp, self.Wp, 3)), mm)
        if brillo and ancho1x >= 0.9:
            m2 = Image.new('L', (self.Wp, self.Hp), 0); ImageDraw.Draw(m2).line([(x - 0.3 * S, y - 0.4 * S) for x, y in q], fill=255,
                                                                              width=max(1, int(round(ancho1x * 0.45 * S))))
            mm2 = np.asarray(m2.filter(ImageFilter.GaussianBlur(0.5)), np.float32) / 255 * a * 0.75
            self.pon(np.full((self.Hp, self.Wp, 3), 250, np.float32), mm2)


def _ruido1d(x, semilla, octavas=((3.1, 1.0), (7.3, 0.5), (15.7, 0.25))):
    rng = np.random.default_rng(semilla); y = np.zeros_like(x, dtype=np.float32)
    for f, a in octavas: y += a * np.sin(f * x + rng.uniform(0, 6.3)).astype(np.float32)
    return y / sum(a for _, a in octavas)


def trenza(F):
    """Malla trenzada metálica (blindaje) sobre el campo F: cintas de hilos finos a ±45° que pasan una por encima y otra
    por debajo, con brillo metálico (cobre estañado)."""
    th = np.arcsin(np.clip(F.v, -1, 1))
    per = 8.0
    vuelta = th * F.R / S                                          # distancia alrededor del cilindro (px 1x)
    a1 = (F.si + vuelta) / per; a2 = (F.si - vuelta) / per
    f1, f2 = a1 - np.floor(a1), a2 - np.floor(a2)
    arriba = ((np.floor(a1) + np.floor(a2)) % 2) < 1
    perfil = np.where(arriba, np.sin(np.pi * f1), np.sin(np.pi * f2)) ** 0.45
    sub = np.where(arriba, np.cos(2 * np.pi * f1 * 4), np.cos(2 * np.pi * f2 * 4))
    base = F.sombreado((214, 214, 216), amb=0.30, kd=0.75, ks=0.70, brillo=14)
    tono = np.array([1.02, 0.97, 0.90], np.float32)
    return np.clip(base * tono * (0.30 + 0.70 * perfil * (0.88 + 0.12 * sub))[..., None], 0, 255)


def plastico(F, color, ks=0.6, brillo=40):
    return F.sombreado(color, amb=0.34, kd=0.78, ks=ks, brillo=brillo)


def desfase_curva(P, s, desp):
    """Desplaza la línea central P (2x) en perpendicular: desp(s) en px 1x (con signo)."""
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9
    Nn = np.column_stack([-T[:, 1], T[:, 0]])
    return P + Nn * (desp(s) * S)[:, None]


COLORES_HILOS = [(204, 64, 56), (236, 234, 226), (60, 150, 96), (44, 46, 54)]


def hilos(C, Wp, Hp, P, s, R, s0, s1, hinchado, semilla):
    """Cables de colores del interior entre s0 y s1 (los 4 de un cable de carga), hinchados hacia fuera."""
    for k, col in enumerate(COLORES_HILOS):
        fase = 0.6 + 0.4 * math.sin(2.3 * k + semilla)
        def desp(su, k=k, fase=fase):
            u2 = np.clip((su - s0) / max(1, s1 - s0), 0, 1)
            return (-0.50 + 0.33 * k) * R * 0.62 + hinchado * R * np.sin(np.pi * u2) ** 1.3 * fase * (1 if k % 2 else -0.8)
        Pk = desfase_curva(P, s, desp)
        Fk = Campo(Wp, Hp, Pk, s, R * 0.26)
        tramo = np.clip(np.minimum(Fk.si - (s0 - 6), (s1 + 6) - Fk.si) / 3, 0, 1)
        C.pon(plastico(Fk, col, ks=0.55, brillo=48), Fk.a * tramo)


def hebras_sueltas(C, P, s, R, s_borde, sentido, n, rng, largo=(12, 54), rizo=0.05, v_rango=(-0.95, 0.85)):
    """Hebras de la malla que se salen del borde del rasgón (en s_borde), hacia `sentido` (+1: hacia s mayor)."""
    Tn = np.gradient(P, axis=0); Tn /= np.linalg.norm(Tn, axis=1, keepdims=True)
    j = int(np.clip(np.searchsorted(s, s_borde), 0, len(s) - 1))
    base = P[j] / S; tg = Tn[j]; nn = np.array([-tg[1], tg[0]])
    for q in range(n):
        vq = rng.uniform(*v_rango)
        p0 = base + nn * vq * R * 0.86 - tg * sentido * rng.uniform(0, 6)
        ln = rng.uniform(*largo); ang = rng.normal(0, 0.5) + vq * 0.5
        dirv = tg * sentido * math.cos(ang) + nn * math.sin(ang); dirv /= np.linalg.norm(dirv)
        curv = rng.normal(0, rizo)
        pts_h = []; p = p0.copy(); dv = dirv.copy()
        for st in range(9):
            pts_h.append(tuple(p)); c_, s_ = math.cos(curv * ln / 8), math.sin(curv * ln / 8)
            dv = np.array([dv[0] * c_ - dv[1] * s_, dv[0] * s_ + dv[1] * c_]); p = p + dv * ln / 8
        col_h = (222, 224, 228) if rng.random() > 0.22 else (222, 170, 120)
        C.linea(pts_h, rng.uniform(0.9, 1.6), col_h, a=0.95)


def pega_cabeza(C, P, tipo='L', esc=1.0, separa=0.0):
    """Carcasa y punta de v1.conector (sin su bota) con el centro de la base en P[0] y la punta hacia fuera del cable.
    separa: px 1x que la carcasa se aleja de la bota (cable roto en la punta)."""
    con = v1.conector(tipo, 'orig', esc, 30, 0.0, 0.0, False)
    corte = int(round(con.ay + (446 - 76 - 4) * esc * S))           # fondo de la carcasa (2x)
    im = con.im.crop((0, 0, con.im.width, corte))
    lado = 2 * max(im.width, im.height)
    lienzo = Image.new('RGBA', (lado, lado), (0, 0, 0, 0))
    lienzo.alpha_composite(im, (int(lado / 2 - im.width / 2), int(lado / 2 - corte)))
    T0 = P[min(len(P) - 1, 10)] - P[0]; T0 = T0 / (np.linalg.norm(T0) + 1e-9)
    ang = math.degrees(math.atan2(T0[0], T0[1]))
    rot = lienzo.rotate(ang, resample=Image.BICUBIC)
    arr = np.asarray(rot, np.float32)
    cx, cy = P[0][0] - T0[0] * separa * S, P[0][1] - T0[1] * separa * S
    x0, y0 = int(round(cx - lado / 2)), int(round(cy - lado / 2))
    xa, ya = max(0, x0), max(0, y0); xb, yb = min(C.Wp, x0 + lado), min(C.Hp, y0 + lado)
    if xb <= xa or yb <= ya: return
    sub = arr[ya - y0:yb - y0, xa - x0:xb - x0]; a_ = sub[..., 3] / 255
    C.rgb[ya:yb, xa:xb] = C.rgb[ya:yb, xa:xb] * (1 - a_[..., None]) + sub[..., :3] * a_[..., None]
    C.al[ya:yb, xa:xb] = np.maximum(C.al[ya:yb, xa:xb], a_)


BOTA = 112          # largo de la bota (alivio de tensión) en px 1x a escala 1


def _cache_sprite(clave, hacer):
    """Los primeros planos tardan ~10-20 s: se guardan en TRABAJO/cache como PNG (RGBA 2x + json con el ancla)."""
    d = os.path.join(TRABAJO, 'cache'); os.makedirs(d, exist_ok=True)
    nombre = re.sub(r'[^a-z0-9_.-]+', '_', '_'.join(map(str, clave)).lower())
    pi, pj = os.path.join(d, nombre + '.png'), os.path.join(d, nombre + '.json')
    if os.path.exists(pi) and os.path.exists(pj) and os.path.getmtime(pi) > os.path.getmtime(__file__):
        meta = json.load(open(pj)); sp = Sprite(Image.open(pi).convert('RGBA'), meta['ax'], meta['ay'], {k: tuple(v) for k, v in meta['p'].items()})
        return registra(clave, sp)
    sp = hacer()
    sp.im.save(pi); json.dump({'ax': sp.ax, 'ay': sp.ay, 'p': sp.p}, open(pj, 'w'))
    return registra(clave, sp)


@functools.lru_cache(maxsize=24)
def cable_macro(estado, w1=900, h1=760):
    """Primer plano del cable (sprite con el ancla en el centro del lienzo w1 x h1). estado:
      'pelado'  gancho: carcasa del conector arriba a la derecha, la funda rota justo al salir de la bota, con la malla
                deshilachada y los cables de colores hinchados hacia fuera;
      'nuevo'   el mismo encuadre con el cable sano (para el «cámbielo»);
      'cerca'   el rasgón aún más cerca, en horizontal; 'doblado' codo cerrado con arrugas y grieta; 'roto' la bota
                separada de la carcasa, con los cables a la vista.
    Todo se funde con la noche lejos del punto de interés (como un foco): nada visible sale de la zona segura."""
    return _cache_sprite(('macro', estado, w1, h1), lambda: _cable_macro(estado, w1, h1))


def _cable_macro(estado, w1, h1):
    Wp, Hp = int(w1 * S), int(h1 * S)
    C = Capa(Wp, Hp); rng = np.random.default_rng({'pelado': 3, 'nuevo': 3, 'cerca': 5, 'doblado': 7, 'roto': 11}[estado])
    cabeza = None; hueco = None; separa = 0.0
    if estado in ('pelado', 'nuevo'):
        R = 46; esc = R / 24
        pts = [(w1 * 0.68, h1 * 0.26), (w1 * 0.54, h1 * 0.43), (w1 * 0.40, h1 * 0.60), (w1 * 0.26, h1 * 0.80), (w1 * 0.13, h1 * 1.04)]
        cabeza = esc; foco, radio_foco = (w1 * 0.50, h1 * 0.47), 410
        if estado == 'pelado': hueco = (BOTA * esc * 0.55 + 4, BOTA * esc * 0.55 + 190)
    elif estado == 'cerca':
        R = 62
        pts = [(-60, h1 * 0.66), (w1 * 0.22, h1 * 0.56), (w1 * 0.50, h1 * 0.48), (w1 * 0.78, h1 * 0.42), (w1 + 60, h1 * 0.34)]
        foco, radio_foco = (w1 * 0.50, h1 * 0.48), 430
    elif estado == 'doblado':
        R = 54
        pts = [(w1 * 0.16, h1 * 0.08), (w1 * 0.32, h1 * 0.36), (w1 * 0.47, h1 * 0.64), (w1 * 0.53, h1 * 0.70), (w1 * 0.60, h1 * 0.64),
               (w1 * 0.76, h1 * 0.38), (w1 * 0.92, h1 * 0.12)]
        foco, radio_foco = (w1 * 0.53, h1 * 0.56), 430
    elif estado == 'roto':
        R = 40; esc = R / 24
        pts = [(w1 * 0.70, h1 * 0.36), (w1 * 0.56, h1 * 0.52), (w1 * 0.42, h1 * 0.68), (w1 * 0.28, h1 * 0.86), (w1 * 0.16, h1 * 1.06)]
        cabeza = esc; separa = 70; foco, radio_foco = (w1 * 0.58, h1 * 0.42), 400
    else:
        raise ValueError(estado)
    P, s = curva(pts)
    if estado == 'cerca':
        L = s[-1]; hueco = (L * 0.40, L * 0.66)
    largo_bota = BOTA * (cabeza or 1) * 0.55
    s0b = separa                                   # donde empieza la bota (0 salvo en 'roto')
    def radio(su):
        r = np.full_like(su, R, dtype=np.float64)
        if cabeza:
            u = np.clip((su - s0b) / largo_bota, 0, 1)
            r = np.where(su < s0b + largo_bota, lerp(31 * cabeza, R, u ** 0.7), r)
        return r
    F = Campo(Wp, Hp, P, s, radio)
    abre = np.zeros((Hp, Wp), np.float32)
    if hueco:
        sa, sb = hueco
        u = np.clip((F.si - sa) / (sb - sa), 0, 1)
        lente = np.clip(np.sin(np.pi * u), 0, 1) ** 0.5
        jag = 0.20 * _ruido1d(F.si * 0.7 + F.v * 2.0, 1) + 0.10 * _ruido1d(F.si * 2.3 + F.v * 5.0, 2)
        v0 = -0.12
        abre = ((np.abs(F.v - v0) < 1.25 * lente + jag) & (F.si > sa - 8) & (F.si < sb + 8)).astype(np.float32)
        abre = cv2.GaussianBlur(abre, (0, 0), 0.7)
        Fm = Campo(Wp, Hp, P, s, R * 0.88)                       # malla
        malla = trenza(Fm)
        um = np.clip((Fm.si - sa) / (sb - sa), 0, 1)
        rasgo = (np.abs(Fm.v + 0.05) < 1.10 * np.clip(np.sin(np.pi * np.clip((um - 0.16) / 0.68, 0, 1)), 0, 1) ** 0.7
                 + 0.14 * _ruido1d(Fm.si * 2.9 + Fm.v * 4, 4)).astype(np.float32)
        malla_a = Fm.a * (1 - rasgo)
        hilos(C, Wp, Hp, P, s, R, sa + (sb - sa) * 0.10, sb - (sb - sa) * 0.10, 0.95, 1)
        C.pon(malla, malla_a * abre)
        # hebras: muchas, largas y rizadas en los dos bordes de la malla rota (el «deshilachado»)
        sm0, sm1 = sa + (sb - sa) * 0.20, sb - (sb - sa) * 0.20
        hebras_sueltas(C, P, s, R, sm0, +1, 46, rng)
        hebras_sueltas(C, P, s, R, sm1, -1, 46, rng)
        hebras_sueltas(C, P, s, R, sa + 4, -1, 10, rng, largo=(6, 18), v_rango=(-1.0, 1.0))
    funda = F.sombreado(FUNDA, amb=0.34, kd=0.76, ks=0.40, brillo=24)
    a_funda = F.a * (1 - abre)
    if estado == 'doblado':
        j = int(np.argmax(P[:, 1])); s_codo = s[j]
        cerca = np.exp(-((F.si - s_codo) / 34) ** 2)
        a_, b_ = P[j] - P[max(0, j - 40)], P[min(len(P) - 1, j + 40)] - P[j]
        lado = F.v * np.sign(a_[0] * b_[1] - a_[1] * b_[0] + 1e-9)
        arr = np.sin(2 * np.pi * (F.si - s_codo) / 7.0 + 1.6 * F.v)
        dentro_codo = lado > -0.1
        funda = funda * (1 - 0.50 * cerca * np.clip(arr, 0, 1) ** 2 * dentro_codo)[..., None] + \
            (255 - funda) * (0.40 * cerca * np.clip(-arr, 0, 1) * dentro_codo)[..., None]
        # fuera del codo, la funda estirada se blanquea y se agrieta (asoma la malla por la grieta)
        fuera = np.clip(-lado - 0.25, 0, 1) * np.exp(-((F.si - s_codo) / 22) ** 2)
        funda = funda + (255 - funda) * (0.28 * fuera)[..., None]
        grieta = ((np.abs(F.si - s_codo - 3.0 * _ruido1d(F.v * 5, 9)) < 2.0 + 15.0 * np.clip(-lado - 0.05, 0, 1) ** 1.1) & (lado < -0.05)).astype(np.float32)
        grieta = cv2.GaussianBlur(grieta, (0, 0), 0.8)
        Fm = Campo(Wp, Hp, P, s, R * 0.88)
        C.pon(trenza(Fm), Fm.a * grieta)
        a_funda = F.a * (1 - grieta * 0.95)
        hebras_sueltas(C, P, s, R, s_codo - 4, +1, 9, rng, largo=(6, 18), v_rango=(-0.98, -0.5))
        hebras_sueltas(C, P, s, R, s_codo + 4, -1, 9, rng, largo=(6, 18), v_rango=(-0.98, -0.5))
    if estado == 'roto':
        # la bota se ha separado de la carcasa: entre las dos asoman los cables y la malla, estirados
        hilos(C, Wp, Hp, P, s, R, -2, s0b + 10, 0.18, 5)
        Tn = np.gradient(P, axis=0); Tn /= np.linalg.norm(Tn, axis=1, keepdims=True)
        for q in range(34):
            j = int(np.searchsorted(s, rng.uniform(2, s0b + 4)))
            tg = Tn[j]; nn = np.array([-tg[1], tg[0]])
            p0 = P[j] / S + nn * rng.uniform(-0.95, 0.95) * R * 0.8
            ln = rng.uniform(10, 30); dv = tg * rng.choice([-1, 1]) + nn * rng.normal(0, 0.7); dv /= np.linalg.norm(dv)
            C.linea([tuple(p0), tuple(p0 + dv * ln * 0.5 + nn * rng.normal(0, 3)), tuple(p0 + dv * ln)], rng.uniform(0.9, 1.5),
                    (222, 224, 228) if rng.random() > 0.25 else (222, 170, 120), a=0.95)
        borde_b = s0b + 3.0 * _ruido1d(F.v * 6, 31) + 2.0 * _ruido1d(F.v * 13, 32)
        a_funda = F.a * np.clip(F.si - borde_b, 0, 1)
        grietas = np.zeros((Hp, Wp), np.float32)
        for q, (vq, ln) in enumerate(((-0.30, 64), (0.34, 40), (-0.72, 26))):
            g_ = (np.abs(F.v - vq - 0.10 * _ruido1d(F.si * 0.9, 20 + q)) < 0.035 + 0.05 * np.clip(1 - (F.si - s0b) / ln, 0, 1)) & (F.si < s0b + ln)
            grietas = np.maximum(grietas, g_.astype(np.float32))
        funda = funda * (1 - 0.70 * cv2.GaussianBlur(grietas, (0, 0), 0.7))[..., None]
        labio = np.clip(1 - np.abs(F.si - borde_b - 2.0) / 2.5, 0, 1) * F.a
        funda = funda * (1 - 0.30 * labio)[..., None]
    C.pon(funda, a_funda)
    if hueco:
        # borde del rasgón: canto de la funda (sombra fina dentro, filo claro fuera)
        b_in = np.clip(cv2.GaussianBlur(abre, (0, 0), 1.6 * S) - abre, 0, 1) * F.a
        C.rgb = C.rgb * (1 - 0.55 * np.clip(b_in * 2.2, 0, 1))[..., None]
        b_out = np.clip(abre - cv2.GaussianBlur(abre, (0, 0), 1.0 * S), 0, 1)
        C.pon(np.full((Hp, Wp, 3), 120, np.float32), b_out * F.a * 0.0)
    if cabeza:
        pega_cabeza(C, P, 'L', cabeza, 0.0)
    yy, xx = np.mgrid[0:Hp, 0:Wp].astype(np.float32) / S
    dfo = np.sqrt((xx - foco[0]) ** 2 + (yy - foco[1]) ** 2)
    fade = np.clip((radio_foco - dfo) / 170, 0, 1) ** 1.3
    sp = a_sprite(C.rgb, C.al * fade, Wp / 2, Hp / 2, sombra=(10, 22, 18, 0.70))
    sp.p['foco'] = (foco[0] - w1 / 2, foco[1] - h1 / 2)
    col_ = (C.rgb.max(-1) - C.rgb.min(-1) > 70) & (C.al > 0.5)          # cables de colores a la vista
    if hueco or estado == 'roto':
        ys_, xs_ = np.nonzero(col_)
        if len(xs_): sp.p['rotura'] = (xs_.mean() / S - w1 / 2, ys_.mean() / S - h1 / 2)
    if 'rotura' in sp.p: pass
    elif hueco:
        j = int(np.searchsorted(s, (hueco[0] + hueco[1]) / 2)); sp.p['rotura'] = (P[j][0] / S - w1 / 2, P[j][1] / S - h1 / 2)
    elif estado == 'doblado':
        j = int(np.argmax(P[:, 1])); sp.p['rotura'] = (P[j][0] / S - w1 / 2, P[j][1] / S - h1 / 2)
    elif estado == 'roto' and 'rotura' not in sp.p:
        sp.p['rotura'] = (P[0][0] / S - w1 / 2, P[0][1] / S - h1 / 2)
    return sp


# ================================================================ DIBUJO: piezas pequeñas (vector, a 2x)
def destellos_z(lz, cx, cy, t, n=10, radio=150, semilla=3):
    """v1.destellos con el radio recortado para que ninguna chispa salga de la zona segura (llegan a 1,1 x radio)."""
    r = min(radio, (cx - 100) / 1.1, (980 - cx) / 1.1, (cy - 292) / 1.1, (1228 - cy) / 1.1)
    if cy + 1.1 * r > 1150: r = min(r, (848 - cx) / 1.1) if cx < 848 else min(r, (1150 - cy) / 1.1)
    if r > 8: destellos(lz, cx, cy, t, n=n, radio=r, semilla=semilla)



def poli(lz, pts, col, a=1.0):
    if a <= 0.004: return
    lz.d.polygon([(x * S, y * S) for x, y in pts], fill=alpha(col, col[3] * a if len(col) > 3 else 255 * a))


def cable_linea(lz, pts, g=9.0, a=1.0, col=MARFIL):
    """Cable fino (dibujo) con sombra y filo de luz: pts en px 1x."""
    if a <= 0.004 or len(pts) < 2: return
    lz.linea(pts, (6, 8, 14, 255), g + 3, a=0.55 * a)
    lz.linea(pts, mezcla(col, (150, 146, 140), 0.35) + (255,), g, a=a)
    lz.linea([(x - g * 0.12, y - g * 0.16) for x, y in pts], col, g * 0.62, a=a)
    lz.linea([(x - g * 0.22, y - g * 0.26) for x, y in pts], (255, 255, 255, 255), max(1.2, g * 0.18), a=0.8 * a)


def bezier(p0, p1, p2, p3, n=28):
    t = np.linspace(0, 1, n)[:, None]
    q = (1 - t) ** 3 * np.array(p0) + 3 * (1 - t) ** 2 * t * np.array(p1) + 3 * (1 - t) * t ** 2 * np.array(p2) + t ** 3 * np.array(p3)
    return [tuple(v) for v in q]


def enchufe(lz, cx, cy, s=96, a=1.0):
    """Base de enchufe de pared (schuko) vista de frente."""
    lz.rrect(cx - s / 2 + 3, cy - s / 2 + 5, cx + s / 2 + 3, cy + s / 2 + 5, s * 0.2, fill=(4, 6, 12, 255), a=0.5 * a)
    lz.rrect(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, s * 0.2, fill=(206, 202, 194, 255), a=a)
    lz.rrect(cx - s / 2 + 3, cy - s / 2 + 3, cx + s / 2 - 3, cy - s / 2 + 10, 4, fill=(232, 229, 222, 255), a=0.7 * a)
    lz.circulo(cx, cy, s * 0.36, fill=(176, 172, 165, 255), a=a)
    lz.circulo(cx, cy, s * 0.30, fill=(190, 186, 178, 255), a=a)


def adaptador_frente(lz, cx, cy, s=78, a=1.0, luz=0.0):
    """Adaptador de 20 W enchufado, visto de frente (sin logotipo): cuerpo marfil y el puerto USB-C en el centro."""
    if a <= 0.004: return
    if luz > 0: lz.resplandor(cx, cy, s * 1.5, s * 1.5, ORO, a=0.45 * luz * a)
    lz.rrect(cx - s / 2 + 4, cy - s / 2 + 8, cx + s / 2 + 4, cy + s / 2 + 8, s * 0.22, fill=(2, 4, 10, 255), a=0.45 * a)
    lz.rrect(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, s * 0.22, fill=(226, 222, 214, 255), a=a)
    lz.rrect(cx - s / 2 + 4, cy - s / 2 + 3, cx + s / 2 - 6, cy + s / 2 - 8, s * 0.19, fill=(246, 243, 236, 255), a=a)
    lz.rrect(cx - s / 2 + 10, cy - s / 2 + 6, cx - s / 2 + 20, cy + s / 2 - 16, 5, fill=(255, 255, 255, 255), a=0.55 * a)
    lz.rrect(cx - s * 0.17, cy - s * 0.06, cx + s * 0.17, cy + s * 0.06, s * 0.06, fill=(34, 37, 46, 255), a=a)
    if luz > 0: lz.rrect(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, s * 0.22, borde=ORO_T, grosor=2.5, a=luz * a * 0.8)


def movil_carga(lz, cx, cy, w=78, h=150, carga=0.0, a=1.0, nivel=0.62):
    """Móvil de pie (sin logotipo ni muesca) con la pantalla que se enciende al cargar: anillo y rayo dorados."""
    if a <= 0.004: return
    lz.rrect(cx - w / 2 + 3, cy - h / 2 + 6, cx + w / 2 + 3, cy + h / 2 + 6, w * 0.2, fill=(2, 4, 10, 255), a=0.5 * a)
    lz.rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, w * 0.2, fill=(150, 154, 164, 255), a=a)
    lz.rrect(cx - w / 2 + 3, cy - h / 2 + 3, cx + w / 2 - 3, cy + h / 2 - 3, w * 0.17, fill=(16, 19, 28, 255), a=a)
    if carga > 0.01:
        lz.rrect(cx - w / 2 + 5, cy - h / 2 + 5, cx + w / 2 - 5, cy + h / 2 - 5, w * 0.15, fill=(34, 40, 64, 255), a=a * carga)
        r = w * 0.27
        lz.d.arc([(cx - r) * S, (cy - r - 6) * S, (cx + r) * S, (cy + r - 6) * S], 0, 360, fill=alpha(GRIS_OFF, 255 * a * carga), width=int(4 * S))
        lz.d.arc([(cx - r) * S, (cy - r - 6) * S, (cx + r) * S, (cy + r - 6) * S], -90, -90 + 360 * nivel * min(1, carga * 1.4),
                 fill=alpha(ORO, 255 * a * carga), width=int(4 * S))
        k = r * 0.9
        rayo = [(0.12, -0.55), (-0.22, 0.08), (0.0, 0.08), (-0.12, 0.55), (0.24, -0.10), (0.02, -0.10)]
        poli(lz, [(cx + x * k, cy - 6 + y * k) for x, y in rayo], ORO_T, a=a * carga)


def lampara(lz, x, ybase, h=150, a=1.0, luz=1.0):
    """Lámpara de mesilla: base, pie y pantalla marfil con halo cálido."""
    if luz > 0: lz.resplandor(x, ybase - h + 20, 240, 200, (255, 196, 120, 255), a=0.40 * luz * a)
    lz.rrect(x - 30, ybase - 12, x + 30, ybase, 6, fill=(150, 120, 74, 255), a=a)
    lz.rrect(x - 4, ybase - h + 40, x + 4, ybase - 10, 3, fill=(170, 138, 86, 255), a=a)
    poli(lz, [(x - 34, ybase - h), (x + 34, ybase - h), (x + 56, ybase - h + 64), (x - 56, ybase - h + 64)], (236, 222, 192, 255), a=a)
    poli(lz, [(x - 34, ybase - h), (x - 10, ybase - h), (x - 22, ybase - h + 64), (x - 56, ybase - h + 64)], (250, 240, 216, 255), a=a * 0.8)
    lz.rrect(x - 56, ybase - h + 60, x + 56, ybase - h + 68, 4, fill=(255, 214, 150, 255), a=a * (0.5 + 0.5 * luz))


def suelo(lz, y, a=1.0):
    """Suelo: franja algo más oscura que se funde hacia abajo y hacia los lados (dentro de x 96-984, y < 1124: fuera de la
    rampa de la esquina de iconos, que empieza en y 1127)."""
    for k in range(12):
        y0 = y + k * (1124 - y) / 12; y1 = y + (k + 1) * (1124 - y) / 12
        lz.rrect(110 + 4 * k, y0, 970 - 4 * k, y1, 0, fill=(6, 9, 16, 255), a=0.55 * a * (1 - k / 12))
    for k in range(10):
        lz.rrect(100 + 40 * k, y - 1, 980 - 40 * k, y + 1, 0, fill=(52, 58, 76, 255), a=0.10 * a)


def pared(lz, a=1.0, tono=(22, 27, 42)):
    """Panel de pared algo más claro que la noche, con los bordes fundidos (así no hay cortes en la zona segura)."""
    lz.resplandor(540, 820, 560, 470, tono + (255,), a=0.9 * a)


# ---------------------------------------------------------------- las tres habitaciones (escenas de L06)
SITIOS = {'mesilla': {'enchufe': (246, 742), 'movil': (552, 790)},
          'trabajo': {'enchufe': (226, 712), 'movil': (330, 828)},
          'salon': {'enchufe': (190, 1000), 'movil': (300, 838)}}     # QA 25/12: en x 150 el destello del adaptador pasaba de x 90


def habitacion(lz, cual, t_ench, t, a=1.0, ox=0.0):
    """Dibuja una de las tres habitaciones. t_ench: instante en que el adaptador entra en el enchufe."""
    if a <= 0.004: return
    sit = SITIOS[cual]
    ex, ey = sit['enchufe']; mx, my = sit['movil']
    ex += ox; mx += ox
    en = pr(t, t_ench - 0.22, 0.22)                       # el adaptador se acerca y entra
    carga = eo(pr(t, t_ench + 0.06, 0.25))
    luz_ad = golpe(t, t_ench, 0.04, 0.35)
    pared(lz, a)
    if cual == 'mesilla':
        suelo(lz, 1078, a)
        # cama (derecha): colchón, edredón y almohada
        lz.rrect(796 + ox, 900, 984, 1078, 24, fill=(30, 38, 62, 255), a=a)
        lz.rrect(796 + ox, 880, 984, 960, 30, fill=(46, 58, 92, 255), a=a)
        lz.rrect(816 + ox, 836, 970 + ox, 902, 30, fill=(214, 208, 196, 255), a=a)
        lz.rrect(824 + ox, 842, 960 + ox, 860, 14, fill=(236, 232, 222, 255), a=0.6 * a)
        # mesilla
        lz.rrect(410 + ox, 878, 770 + ox, 1078, 10, fill=(70, 50, 34, 255), a=a)
        lz.rrect(400 + ox, 860, 780 + ox, 884, 8, fill=(104, 76, 52, 255), a=a)
        lz.rrect(404 + ox, 860, 776 + ox, 866, 4, fill=(150, 116, 80, 255), a=a * 0.8)
        lz.rrect(430 + ox, 912, 750 + ox, 990, 8, borde=(46, 32, 22, 255), grosor=3, a=a)
        lz.circulo(590 + ox, 951, 7, fill=ORO, a=a)
        lampara(lz, 690 + ox, 860, 170, a=a, luz=1.0)
        movil_carga(lz, mx, my, 70, 136, carga, a)
        lz.rrect(mx - 30, my + 64, mx + 30, my + 72, 3, fill=(40, 44, 56, 255), a=a)
    elif cual == 'trabajo':
        suelo(lz, 1100, a)
        # escritorio
        lz.rrect(140 + ox, 900, 960 + ox, 926, 8, fill=(116, 88, 60, 255), a=a)
        lz.rrect(144 + ox, 900, 956 + ox, 906, 4, fill=(160, 126, 88, 255), a=a * 0.8)
        for lx in (170, 916):
            lz.rrect(lx + ox, 926, lx + 18 + ox, 1100, 4, fill=(60, 46, 32, 255), a=a)
        # portátil (sin logotipo): pantalla encendida y teclado en perspectiva
        sx0, sx1, sy0, sy1 = 470 + ox, 790 + ox, 690, 892
        lz.rrect(sx0 - 8, sy0 - 8, sx1 + 8, sy1 + 4, 14, fill=(150, 154, 164, 255), a=a)
        lz.rrect(sx0, sy0, sx1, sy1 - 2, 8, fill=(30, 40, 66, 255), a=a)
        lz.resplandor((sx0 + sx1) / 2, (sy0 + sy1) / 2, 180, 110, (90, 120, 180, 255), a=0.35 * a)
        for k_ in range(4):
            lz.rrect(sx0 + 28, sy0 + 30 + k_ * 34, sx0 + 28 + (190, 240, 150, 210)[k_], sy0 + 44 + k_ * 34, 6, fill=(72, 92, 140, 255), a=a)
        poli(lz, [(sx0 - 30, 900), (sx1 + 30, 900), (sx1 + 6, 890), (sx0 - 6, 890)], (176, 180, 190, 255), a=a)
        lz.resplandor((sx0 + sx1) / 2, 760, 260, 160, (70, 100, 170, 255), a=0.20 * a)
        # taza
        lz.rrect(838 + ox, 838, 888 + ox, 900, 8, fill=(230, 226, 218, 255), a=a)
        lz.circulo(894 + ox, 866, 14, borde=(230, 226, 218, 255), grosor=6, a=a)
        movil_carga(lz, mx, my, 66, 128, carga, a)
        lz.rrect(mx - 28, my + 60, mx + 28, my + 68, 3, fill=(40, 44, 56, 255), a=a)
    else:
        suelo(lz, 1084, a)
        # lámpara de pie detrás del sofá
        # QA 25/12: halo más pequeño y lámpara 30 px a la izquierda; antes el halo pasaba de x 990
        lz.resplandor(870 + ox, 640, 160, 200, (255, 196, 120, 255), a=0.40 * a)
        lz.rrect(866 + ox, 650, 874 + ox, 1084, 3, fill=(150, 120, 74, 255), a=a)
        poli(lz, [(828 + ox, 590), (912 + ox, 590), (932 + ox, 660), (808 + ox, 660)], (236, 222, 192, 255), a=a)
        # sofá
        lz.rrect(400 + ox, 780, 976, 960, 40, fill=(46, 62, 96, 255), a=a)
        lz.rrect(420 + ox, 800, 680 + ox, 900, 30, fill=(58, 76, 114, 255), a=a)
        lz.rrect(696 + ox, 800, 960, 900, 30, fill=(58, 76, 114, 255), a=a)
        lz.rrect(380 + ox, 900, 984, 1040, 30, fill=(40, 54, 86, 255), a=a)
        lz.rrect(400 + ox, 896, 976, 950, 24, fill=(64, 84, 124, 255), a=a)
        lz.rrect(360 + ox, 850, 430 + ox, 1040, 30, fill=(52, 70, 106, 255), a=a)
        lz.rrect(420 + ox, 1036, 440 + ox, 1084, 6, fill=(30, 22, 16, 255), a=a)
        lz.rrect(940, 1036, 960, 1084, 6, fill=(30, 22, 16, 255), a=a)
        lz.rrect(540 + ox, 820, 640 + ox, 900, 20, fill=(201, 168, 106, 255), a=a)          # cojín oro
        # mesita auxiliar a la izquierda
        lz.rrect(228 + ox, 900, 372 + ox, 916, 6, fill=(116, 88, 60, 255), a=a)
        lz.rrect(290 + ox, 916, 308 + ox, 1084, 4, fill=(80, 60, 42, 255), a=a)
        lz.rrect(256 + ox, 1074, 342 + ox, 1084, 4, fill=(80, 60, 42, 255), a=a)
        movil_carga(lz, mx, my, 66, 128, carga, a)
        lz.rrect(mx - 28, my + 60, mx + 28, my + 68, 3, fill=(40, 44, 56, 255), a=a)
    # enchufe, adaptador (entra en t_ench) y cable hasta el móvil
    enchufe(lz, ex, ey, 92, a)
    dy = 70 * (1 - eo(en)); ka = lerp(1.25, 1.0, eo(en))
    ax_, ay_ = ex, ey + dy * 0 - dy
    abajo = my + 68
    if cual == 'salon':
        pts = bezier((ax_, ay_ + 10), (ax_ + 20, ay_ + 60), (mx - 60, abajo + 160), (mx, abajo - 4))
        pts = bezier((ax_, ay_ + 10), (ax_ + 40, ay_ - 40), (mx - 30, abajo + 60), (mx, abajo - 4))
    else:
        pts = bezier((ax_, ay_ + 10), (ax_ + 10, ay_ + 170), (mx - 40, abajo + 90), (mx, abajo - 4))
    cable_linea(lz, pts, 9, a=a * eo(min(1.0, en * 1.4)))
    adaptador_frente(lz, ax_, ay_, 78 * ka, a=a * eo(min(1.0, en * 2)), luz=luz_ad)
    if luz_ad > 0.05: destellos_z(lz, ax_, ay_, pr(t, t_ench, 0.6), n=9, radio=110, semilla=7)


def icono_sitio(lz, cual, cx, cy, e=1.0, a=1.0, col=MARFIL, g=4.0):
    """Icono de línea de cada sitio: mesilla con lámpara, escritorio con portátil, sofá."""
    if a <= 0.004: return
    def L(pts, gg=g): lz.linea([(cx + x * e, cy + y * e) for x, y in pts], col, gg * e, a=a)
    if cual == 'mesilla':
        L([(-60, 50), (-60, 0), (40, 0), (40, 50)]); L([(-60, 22), (40, 22)])
        L([(10, 0), (10, -40)]); L([(-12, -40), (32, -40), (42, -70), (-22, -70), (-12, -40)])
        L([(60, 50), (60, 10), (90, 10)])
    elif cual == 'trabajo':
        L([(-80, 30), (80, 30)]); L([(-70, 30), (-70, 60)]); L([(70, 30), (70, 60)])
        L([(-40, 22), (40, 22)]); L([(-34, 22), (-30, -30), (30, -30), (34, 22)])
    else:
        L([(-80, 40), (-80, -10), (-60, -10), (-60, 10), (60, 10), (60, -10), (80, -10), (80, 40), (-80, 40)])
        L([(-60, -10), (-60, -36), (60, -36), (60, -10)]); L([(-72, 40), (-72, 56)]); L([(72, 40), (72, 56)])


def anillo_discontinuo(lz, cx, cy, r, frac, a=1.0, g=4.0, col=ORO_T):
    """Anillo dorado discontinuo que se cierra (frac 0..1) alrededor de un detalle."""
    if a <= 0.004 or frac <= 0: return
    n = 26; paso = 360 / n
    for k in range(int(n * frac)):
        a0 = -90 + k * paso
        lz.d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], a0, a0 + paso * 0.6, fill=alpha(col, 255 * a), width=int(g * S))


def titular(lz, cx, y, palabras, size, t, a=1.0, max_w=900, pop=0.10):
    """Titular grande (Unbounded 800) que cabe en max_w; cada palabra (txt, color, t_golpe) late al decirse."""
    f = fuente('U', size, 800)
    while sum(ancho(p[0], f) for p in palabras) + ancho(' ', f) * 1.2 * (len(palabras) - 1) > max_w and size > 30:
        size -= 2; f = fuente('U', size, 800)
    palabras_pop(lz, cx, y, palabras, size, t, a=a, pop=pop)
    return size


def legal(lz, y, a=1.0):
    """Línea legal a 26 px (mínimo legible a 1080 de ancho). QA 25/12: a ancho normal llegaba a x 846 y la «c.» final
    caía en la rampa con que se funde la esquina de iconos (desde x 828, y 1127), que la apagaba. Archivo al 90 % de
    ancho: 559 px, centrada (x 260-820)."""
    f = fuente('A', 26, 520, 90); w = ancho(LEGAL, f); cx = min(540, 822 - w / 2)
    lz.texto(cx, y, LEGAL, f, GRIS_CL, a=a, anchor='mm')


# ================================================================ ESCENAS (fase 'mundo': objetos, les afecta la cámara; 'ui': textos)
X_MACRO, Y_MACRO = 540, 846
Y_GANCHO = 904


def esc_gancho(lz, t, M, fase):
    L1 = M.T['L01']; t_asi = L1.w(3)
    if fase == 'mundo':
        sp = cable_macro('pelado')
        k = 1.0 + 0.05 * t / 1.3
        lz.pega(sp, X_MACRO, Y_GANCHO, ex=k)
        fx, fy = sp.p['rotura']; rx, ry = X_MACRO + fx * k, Y_GANCHO + fy * k
        M.rotura = (rx, ry)
        return
    rx, ry = M.rotura
    fr = eo(pr(t, t_asi - 0.05, 0.35))
    anillo_discontinuo(lz, rx, ry, 132 + 10 * (1 - fr), fr, a=0.95)
    # titular desde el fotograma 0 (no entra con fundido): «¿SU CABLE / ESTÁ ASÍ?»
    w = [p['t0'] for p in L1.pal]
    titular(lz, 540, 398, [('¿SU', MARFIL, w[0]), ('CABLE', MARFIL, w[1])], 92, t, pop=0.12)
    titular(lz, 540, 502, [('ESTÁ', MARFIL, w[2]), ('ASÍ?', ORO_T, w[3])], 92, t, pop=0.16)


PROBLEMAS = [('cerca', 'PELADO.'), ('doblado', 'DOBLADO.'), ('roto', 'ROTO EN LA PUNTA.')]


def _desde(txt, size, maximo=1.35, ancho_max=880):
    """Escala de entrada del golpe de texto sin que el titular pase de x 90-990 (con la sacudida de ±9 px y el rebote
    de back(), que llega a ~1,1 x): QA 25/12, «DOBLADO.» a 1,35 x medía 1.000 px y se salía en su primer fotograma."""
    w = ancho(txt, fuente('U', size, 800))
    return max(1.0, min(maximo, ancho_max / w))


def esc_problema(n):
    def esc(lz, t, M, fase):
        L2 = M.T['L02']; t0 = [L2.w(0), L2.w(1), L2.w(2)][n]
        est, txt = PROBLEMAS[n]
        sx, sy = VE.sacudida(t, t0, 9, 0.26)
        if fase == 'mundo':
            sp = cable_macro(est)
            k = lerp(1.10, 1.0, eo(pr(t, t0 - 0.03, 0.5)))
            yb = Y_MACRO + (70 if n == 2 else 20)
            lz.pega(sp, X_MACRO - (30 if n == 2 else 0) + sx, yb + sy, ex=k)
            fx, fy = sp.p.get('rotura', (0, 0)); M.rotura = (X_MACRO - (30 if n == 2 else 0) + fx * k + sx, yb + fy * k + sy)
            return
        rx, ry = M.rotura
        anillo_discontinuo(lz, rx, ry, 118, eo(pr(t, t0 + 0.08, 0.3)), a=0.9)
        if n < 2:
            texto_pop(lz, 540 + sx, 460, txt, 104, t, t0 - 0.02, col=ORO_T if n == 0 else MARFIL, desde=_desde(txt, 104))
        else:
            texto_pop(lz, 540 + sx, 410, 'ROTO EN', 90, t, t0 - 0.02, col=MARFIL, desde=_desde('ROTO EN', 90))
            texto_pop(lz, 540 + sx, 508, 'LA PUNTA.', 90, t, L2.w(4) - 0.02, col=ORO_T, desde=_desde('LA PUNTA.', 90))
    return esc


CITA_APPLE = '«El cable de carga está deshilachado o presenta algún otro desperfecto.»'
FUENTE_APPLE = 'Fuente: Apple, Manual de uso del iPhone (seguridad)'


def esc_apple(lz, t, M, fase):
    L3 = M.T['L03']; t0 = L3.ini - 0.10; t_des = L3.w(4); t_usar = L3.w(9)
    e = eo(pr(t, t0, 0.28)); apaga = eo(pr(t, t_usar - 0.05, 0.35))
    if fase == 'mundo':
        sp = cable_macro('pelado')
        k = 0.56 * (1 + 0.10 * eio(pr(t, t_des - 0.1, 0.5)))
        lz.pega(sp, 540, 736 - 30 * (1 - e), a=e * (1 - 0.55 * apaga), ex=k)
        fx, fy = sp.p['rotura']; M.rotura = (540 + fx * k, 736 - 30 * (1 - e) + fy * k)
        return
    rx, ry = M.rotura
    fr = eo(pr(t, t_des - 0.04, 0.32))
    anillo_discontinuo(lz, rx, ry, 80, fr, a=0.9 * (1 - apaga))
    v1.rotulo(lz, 456, [[('SEGÚN ', MARFIL), ('APPLE', ORO_T)]], size=46, a=e, dy=8 * (1 - e))
    # tarjeta con la cita literal
    y0, y1 = 886, 1124
    ce = eo(pr(t, t0 + 0.12, 0.30))
    if ce > 0.004:
        dy = -20 * (1 - ce)
        lz.pega(v1.sombra_suave(860, y1 - y0, 14, 0.6), 540, (y0 + y1) / 2 + 8 + dy, a=ce)
        lz.rrect(110, y0 + dy, 970, y1 + dy, 26, fill=TINTA, borde=alpha(ORO, 150), grosor=2, a=ce)
        lz.rrect(110, y0 + dy, 120, y1 + dy, 4, fill=ORO, a=ce)
        lz.texto(148, y0 + 44 + dy, 'Deje de usar el cable si:', fuente('A', 34, 700), ORO_T, a=ce, anchor='lm')
        f = fuente('A', 38, 560)
        lineas = ['«El cable de carga está', 'deshilachado o presenta algún', 'otro desperfecto.»']
        for i, ln in enumerate(lineas):
            if i == 1:
                hl = eo(pr(t, t_des, 0.2))
                w1 = ancho('deshilachado', f)
                if hl > 0: lz.rrect(142, y0 + 128 - 26 + dy, 150 + w1, y0 + 128 + 24 + dy, 10, fill=ORO, a=ce * hl)
                lz.texto(148, y0 + 128 + dy, 'deshilachado', f, mezcla(MARFIL, NOCHE, hl) + (255,), a=ce, anchor='lm')
                lz.texto(148 + w1, y0 + 128 + dy, ln[len('deshilachado'):], f, MARFIL, a=ce, anchor='lm')
            else:
                lz.texto(148, y0 + 84 + 44 * i + dy, ln, f, MARFIL, a=ce, anchor='lm')
        lz.texto(148, y0 + 214 + dy, FUENTE_APPLE, fuente('A', 26, 500), GRIS_CL, a=ce, anchor='lm')
    if apaga > 0.004:
        ficha(lz, 540, 1180, 'Deje de usarlo', 32, a=apaga, icono='equis', wght=720, padx=22)


def esc_cambio(lz, t, M, fase):
    L4 = M.T['L04']; t0 = L4.ini - 0.10
    t_pack, t_ori, t_ad, t_ca, t_pr = L4.w(3), L4.w(4), L4.w(7), L4.w(9), L4.w(10)
    barrido = pr(t, t0 + 0.08, 0.42)                     # el cable roto se cura con un barrido dorado
    sale = eio(pr(t, t_pack - 0.20, 0.30))
    pe = pr(t, t_pack - 0.10, 0.40)
    baja = eio(pr(t, t_pr - 0.18, 0.36))
    base_pk = lerp(1000, 1010, baja); ancho_pk = 560
    if fase == 'mundo':
        if sale < 1:
            a_ = 1 - sale; k = 1.0 - 0.25 * sale
            sr, sn = cable_macro('pelado'), cable_macro('nuevo')
            if barrido < 1:
                lz.pega(sr, X_MACRO, Y_MACRO - 60 * sale, a=a_, ex=k)
            if barrido > 0:
                # el cable nuevo entra de izquierda a derecha detrás de una franja dorada
                im = sn.im if abs(k - 1) < 1e-3 else sn.escalado(k).im
                pos = lerp(-0.15, 1.15, eio(barrido)) * im.width
                xx = np.arange(im.width, dtype=np.float32)[None, :] + 0.35 * np.arange(im.height, dtype=np.float32)[:, None]
                m = np.clip((pos - xx) / (0.04 * im.width), 0, 1)
                al = (np.asarray(im.getchannel('A'), np.float32) * m * a_).astype(np.uint8)
                spk = sn if abs(k - 1) < 1e-3 else sn.escalado(k)
                px = int(round(X_MACRO * S - spk.ax)); py = int(round((Y_MACRO - 60 * sale) * S - spk.ay))
                lz.im.paste(spk.rgb, (px, py), Image.fromarray(al))
                if 0 < barrido < 1:
                    band = np.clip(1 - np.abs(pos - xx) / (0.035 * im.width), 0, 1) ** 1.5
                    bm = (np.asarray(im.getchannel('A'), np.float32) / 255 * band * 255 * 0.9 * a_).astype(np.uint8)
                    lz.im.paste(ORO_T[:3], (px, py), Image.fromarray(bm))
        if pe > 0:
            v2.pega_clave(lz, v2.pack_sprite(ancho_pk), 540, base_pk + 60 * (1 - back(pe)), a=eo(min(1.0, pe * 2)),
                          ex=lerp(0.9, 1.0, eo(pe)) * lerp(1.0, 0.84, baja))
        return
    if barrido > 0 and sale < 1:
        ce = eo(pr(t, t0 + 0.40, 0.25)) * (1 - sale)
        if ce > 0: ficha(lz, 540, 1150, 'Cable nuevo', 32, a=ce, icono='check', wght=700)
        destellos_z(lz, 540, 840, pr(t, t0 + 0.3, 0.7), n=16, radio=300, semilla=3)
    # «ORIGINALES DE APPLE» y etiquetas bajo cada caja
    # QA 25/12: en y 1128 y con el golpe a 1,4 x, el extremo derecho entraba 2 fotogramas en la esquina de iconos y se
    # fundía; más arriba y con un golpe más corto se queda en x < 840, y < 1136 (fuera de la rampa salvo la curva)
    pastilla_pop(lz, 540, 1104, 'ORIGINALES DE APPLE', 34, t, t_ori - 0.03, desde=1.12)
    if t >= t_ori: destellos_z(lz, 540, 1010, pr(t, t_ori, 0.7), n=10, radio=220, semilla=8)
    kp = lerp(1.0, 0.84, baja)
    xa = 540 + kp * (-ancho_pk / 2 + ancho_pk * (790 / 1510) / 2); xc = 540 + kp * (-ancho_pk / 2 + ancho_pk * (840 + 335) / 1510)
    for x_, tt_, txt in ((xa, t_ad, 'Adaptador 20 W'), (xc, t_ca, 'Cable 1 m')):
        ce = pr(t, tt_ - 0.04, 0.22)
        if ce > 0:
            k = lerp(1.25, 1.0, back(ce))
            lz.texto(x_, base_pk + 40, txt, fuente('A', round(32 * k * 2) / 2, 700), MARFIL, a=eo(min(1.0, ce * 2)), anchor='mm')
    # precio
    pp = pr(t, t_pr - 0.02, 0.30)
    if pp > 0:
        brillo = pr(t, t_pr + 0.40, 0.6) if t < t_pr + 1.0 else -1
        precio_grande(lz, 540, 530, '19,99 €', 128, a=eo(min(1.0, pp * 2)), esc=lerp(1.45, 1.0, back(pp)), brillo=brillo)
        lz.texto(540, 610, 'el pack · adaptador + cable', fuente('A', 32, 620), MARFIL, a=eo(pr(t, t_pr + 0.2, 0.25)), anchor='mm')
        destellos_z(lz, 540, 600, pr(t, t_pr, 0.9), n=18, radio=280, semilla=12)


CASA = (150, 560, 930, 1110)          # casa en línea: x0, y_alero, x1, y_suelo (QA 25/12: 40 px más arriba, fuera de la esquina)
SALAS = [('mesilla', 280), ('trabajo', 540), ('salon', 800)]


def esc_sitio(lz, t, M, fase):
    L5 = M.T['L05']; t0 = L5.ini - 0.10; e = eo(pr(t, t0, 0.3))
    golpes = [L5.w(4), L5.w(6), L5.w(7)]
    if fase == 'mundo':
        x0, ya, x1, ys = CASA
        dib = eo(pr(t, t0, 0.55))
        col = ORO_T
        pts = [(x0, ys), (x0, ya), (540, ya - 150), (x1, ya), (x1, ys), (x0, ys)]
        # el contorno se dibuja de golpe pero con un trazo que crece
        tot = len(pts) - 1; n_ = dib * tot
        trazo = []
        for k in range(tot):
            if n_ <= k: break
            u = min(1.0, n_ - k); p0, p1 = pts[k], pts[k + 1]
            trazo.append(p0); trazo.append((p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u))
        if len(trazo) > 1: lz.linea(trazo, col, 5, a=e)
        for xw in (410, 670):
            lz.linea([(xw, ya + 6), (xw, ys)], alpha(col, 160), 3, a=e * eo(pr(t, t0 + 0.25, 0.3)))
        for (cual, cx), tg in zip(SALAS, golpes):
            icono_sitio(lz, cual, cx, 990, 0.95, a=e * eo(pr(t, t0 + 0.3, 0.3)), col=MARFIL, g=4)
            p = pr(t, tg - 0.08, 0.30)
            if p > 0:
                yy = lerp(660, 780, back(p))
                adaptador_frente(lz, cx, yy, 64, a=eo(min(1.0, p * 3)), luz=golpe(t, tg, 0.04, 0.4))
                cable_linea(lz, bezier((cx, yy + 8), (cx, yy + 70), (cx + 30, 860), (cx + 10, 910)), 7, a=eo(min(1.0, p * 3)))
        return
    for (cual, cx), tg in zip(SALAS, golpes):
        if t >= tg: destellos_z(lz, cx, 760, pr(t, tg, 0.6), n=8, radio=100, semilla=sum(map(ord, cual)) % 97)
        # dentro de cada habitación, bajo su icono: debajo del suelo, la «3» caía en la esquina de iconos al hacer el pop
        pastilla_pop(lz, cx, 1074, str(SALAS.index((cual, cx)) + 1), 30, t, tg - 0.02, padx=18)


def esc_lugar(n):
    cual = SALAS[n][0]
    nombre = {'mesilla': 'MESILLA', 'trabajo': 'TRABAJO', 'salon': 'SALÓN'}[cual]
    def esc(lz, t, M, fase):
        L6 = M.T['L06']; ts = [L6.w(0), L6.w(4), L6.w(8)]; t0 = ts[n]
        t_ench = t0 + 0.26
        if fase == 'mundo':
            habitacion(lz, cual, t_ench, t, 1.0)
            return
        pastilla_pop(lz, 540, 492, f'{n + 1} · {nombre}', 40, t, t0 - 0.04, desde=1.3)
    return esc


def esc_tres(lz, t, M, fase):
    L7 = M.T['L07']; t0 = L7.ini - 0.10; t_pr = L7.w(2); t_15 = L7.w(4)
    if fase == 'mundo':
        for i, (cual, _) in enumerate(SALAS):
            p = pr(t, t0 + 0.06 * i, 0.32)
            if p <= 0: continue
            cx = 240 + 300 * i; cy = 650
            k = lerp(0.8, 1.0, back(p)); a_ = eo(min(1.0, p * 2))
            lz.rrect(cx - 118 * k, cy - 118 * k, cx + 118 * k, cy + 118 * k, 26 * k, fill=TINTA, borde=alpha(ORO, 170), grosor=2.5, a=a_)
            icono_sitio(lz, cual, cx - 10 * k, cy + 6 * k, 0.95 * k, a=a_, col=MARFIL, g=4)
            cable_linea(lz, bezier((cx + 78 * k, cy - 56 * k), (cx + 80 * k, cy - 20 * k), (cx + 96 * k, cy + 10 * k), (cx + 92 * k, cy + 40 * k)), 5 * k, a=a_)
            adaptador_frente(lz, cx + 78 * k, cy - 62 * k, 40 * k, a=a_)
        return
    for i in range(3):
        cx = 240 + 300 * i
        pastilla_pop(lz, cx, 528, str(i + 1), 28, t, t0 + 0.06 * i, padx=16)
        if t >= t_15 - 0.03:
            pastilla_pop(lz, cx, 790, '15,33 €', 30, t, t_15 - 0.03 + 0.07 * i, padx=18)
    pastilla_pop(lz, 540, 880, '3 PACKS', 40, t, L7.w(0) - 0.03, fondo=ORO, col=NOCHE)
    pp = pr(t, t_pr - 0.02, 0.30)
    if pp > 0:
        brillo = pr(t, t_pr + 0.40, 0.6) if t < t_pr + 1.0 else -1
        precio_grande(lz, 540, 1000, '45,99 €', 132, a=eo(min(1.0, pp * 2)), esc=lerp(1.45, 1.0, back(pp)), brillo=brillo)
        destellos_z(lz, 540, 1000, pr(t, t_pr, 0.9), n=18, radio=300, semilla=19)
    ce = pr(t, t_15 + 0.25, 0.3)
    if ce > 0:
        lz.texto(540, 1106, '15,33 € cada pack', fuente('A', 40, 700), MARFIL, a=eo(ce), anchor='mm')
    lz.texto(540, 1170, '1 pack: 19,99 € · 2 packs: 33,99 €', fuente('A', 30, 560), GRIS_CL, a=eo(pr(t, t_pr + 0.5, 0.3)), anchor='mm')


def esc_regalo(lz, t, M, fase):
    L8 = M.T['L08']; t0 = L8.ini - 0.10; t_cab = L8.w(5); t_reg = L8.w(7); t_has = L8.w(8)
    e = eo(pr(t, t0, 0.3))
    if fase == 'mundo':
        ent = back(pr(t, t0, 0.5)); xf = lerp(640, 540, ent)
        lz.resplandor(540, 820, 330, 240, ORO, a=0.18 * e)
        v2.pega_clave(lz, v2.cable_sprite(420), xf, 1000 + flota(t, 0.5, 2.5), a=e)
        le = pr(t, t_reg - 0.05, 0.3)
        if le > 0: lz.pega(VE.lazo_grande(1.0), xf - 140, 720, a=eo(min(1.0, le * 2)), ex=lerp(0.2, 0.6, back(le)))
        return
    v1.rotulo(lz, 470, [[('CON ', MARFIL), ('2 O 3 PACKS', ORO_T)]], size=46, a=e, dy=10 * (1 - e))
    te = pr(t, t_cab - 0.05, 0.4)
    if te > 0:
        pastilla_pop(lz, 540, 580, 'CABLE DE REGALO', 38, t, t_cab - 0.05)
    destellos_z(lz, 540, 700, pr(t, t_reg, 0.8), n=14, radio=300, semilla=5)
    he = eo(pr(t, t_has, 0.28))
    ficha(lz, 540, 1086 + 10 * (1 - he), 'Hasta el 6 de enero', 38, a=he, wght=720)
    lz.texto(540, 1150, '1 cable por pedido de 2 o 3 packs', fuente('A', 28, 560), GRIS_CL, a=he, anchor='mm')


def esc_final(lz, t, M, fase):
    L9 = M.T['L09']; t0 = L9.ini - 0.12; t_web = L9.w(4); reg = M.corte == 'regalo'
    def en(dt, d=0.35): return eo(pr(t, t0 + dt, d))
    yb = 880 if reg else 906                     # línea del precio
    if fase == 'mundo':
        a = en(0.0, 0.45)
        lz.resplandor(540, 680, 420, 260, ORO, a=0.22 * a)
        v2.pega_clave(lz, v2.pack_sprite(460), 540, (yb - 64) + 24 * (1 - a), a=a, ex=lerp(0.94, 1.0, a))
        return
    le = eo(pr(t, M.fin_voz + 0.50, 0.4))
    if le > 0: lz.pega(v1.logo(330), 540, 362 + 8 * (1 - le), a=le)
    pa = pr(t, t0 + 0.15, 0.35)
    f_p = fuente('U', 92, 800); wp = ancho('19,99 €', f_p)
    f_s = fuente('A', 32, 700); l1, l2 = 'el pack', 'envío gratis'
    ws = max(ancho(l1, f_s), ancho(l2, f_s)); x0 = 540 - (wp + 24 + ws) / 2
    precio_grande(lz, x0 + wp / 2, yb, '19,99 €', 92, a=eo(pa), esc=lerp(1.15, 1.0, back(pa)),
                  brillo=pr(t, t0 + 0.6, 0.7) if t < t0 + 1.3 else -1)
    lz.texto(x0 + wp + 24, yb - 18, l1, f_s, MARFIL, a=eo(pa), anchor='lm')
    lz.texto(x0 + wp + 24, yb + 20, l2, f_s, ORO_T, a=eo(pa), anchor='lm')
    lz.texto(540, yb + 66, 'Adaptador 20 W + cable, originales de Apple', fuente('A', 31, 620), MARFIL, a=en(0.2), anchor='mm')
    lz.texto(540, yb + 112, '2 packs: 33,99 € · 3 packs: 45,99 €', fuente('A', 32, 680), MARFIL, a=en(0.25), anchor='mm')
    if reg:
        fa = fuente('A', 27, 520)
        lz.texto(540, yb + 156, f'En Apple, adaptador + cable: 38,00 € (precio del {APPLE_FECHA})', fa, GRIS_CL, a=en(0.30), anchor='mm')
        gp = pr(t, t0 + 0.35, 0.3)
        if gp > 0:
            fg = fuente('A', 27, 720); tg = 'Cable de regalo con 2 o 3 packs · hasta el 6 de enero'
            wg = ancho(tg, fg) + 48 + 38; hg = 48; k = lerp(1.15, 1.0, back(gp)); ag = eo(min(1.0, gp * 2.2)); cy = yb + 206
            xg = 540 - wg / 2 * k
            lz.rrect(xg, cy - hg / 2 * k, 540 + wg / 2 * k, cy + hg / 2 * k, hg / 2 * k, fill=ORO, a=ag)
            icono_regalo(lz, xg + 22 * k, cy - 14 * k, 28 * k, NOCHE, a=ag)
            lz.texto(xg + (22 + 28 + 12) * k, cy + 1, tg, fuente('A', round(27 * k * 2) / 2, 720), NOCHE, a=ag, anchor='lm')
        yboton = 1166
    else:
        ce = en(0.35, 0.25)
        if ce > 0.004:
            ficha(lz, 540, yb + 174 + 8 * (1 - ce), 'Elija cable USB-C o Lightning', 30, a=ce, icono='check', padx=22, wght=640)
        yboton = 1168
    v2.boton(lz, 540, yboton, 'pillatumovil.com', t, t_pul=t_web, a=en(0.45))
    legal(lz, 1222, a=en(0.5))


# ================================================================ MONTAJE
class Corte:
    def __init__(self, g, corte):
        tj = json.load(open(os.path.join(TRABAJO, corte, 'voz', 'tiempos.json')))
        self.ls = [v1.Linea(d) for d in tj['lineas']]
        self.T = {l.id.split('_')[0]: l for l in self.ls}
        self.lineas_g = {l['id']: l for l in lineas_corte(g, corte)}
        self.fin_voz = self.ls[-1].fin
        self.dur = round(self.fin_voz + COLA[corte], 2)
        self.nf = int(round(self.dur * FPS))


def _rampa(n, ini, fin):
    v = np.arange(n, dtype=np.float32)
    return np.clip((v - ini) / max(1.0, fin - ini), 0, 1)


class Montaje:
    def __init__(self, g, corte):
        c = Corte(g, corte)
        self.g, self.corte, self.T, self.ls, self.fin_voz, self.dur, self.nf, self.lineas_g = (
            g, corte, c.T, c.ls, c.fin_voz, c.dur, c.nf, c.lineas_g)
        T = self.T; self.rotura = (540, 846)
        self.bg = v1.fondo_base(); self.bg1 = np.asarray(self.bg.reduce(S), np.float32)
        L2, L6 = T['L02'], T['L06']
        # (inicio, escena, transición): 'corte' seco, 'latigo' barrido, 'flash' corte con destello
        e = [(0.0, esc_gancho, None), (L2.w(0) - 0.02, esc_problema(0), 'flash'), (L2.w(1) - 0.02, esc_problema(1), 'flash'),
             (L2.w(2) - 0.02, esc_problema(2), 'flash'), (T['L03'].ini - 0.10, esc_apple, 'latigo'),
             (T['L04'].ini - 0.10, esc_cambio, 'latigo'), (T['L05'].ini - 0.10, esc_sitio, 'latigo'),
             (L6.w(0) - 0.08, esc_lugar(0), 'latigo'), (L6.w(4) - 0.08, esc_lugar(1), 'latigo'), (L6.w(8) - 0.08, esc_lugar(2), 'latigo'),
             (T['L07'].ini - 0.10, esc_tres, 'latigo')]
        if corte == 'regalo': e.append((T['L08'].ini - 0.10, esc_regalo, 'latigo'))
        e.append((T['L09'].ini - 0.12, esc_final, 'latigo'))
        self.esc = e
        self.pags = v2.paginas(self)
        rx = _rampa(W - 803, 25, 50)[None, :]; ry = _rampa(H - 1102, 25, 50)[:, None]
        self.esquina = (rx * ry)[..., None]
        L1, L3, L4, L5, L7 = T['L01'], T['L03'], T['L04'], T['L05'], T['L07']
        self.golpes = [(L1.w(3), 0.05, 540, 820), (L3.w(4), 0.025, 540, 700), (L4.w(0), 0.03, 540, 840), (L4.w(3), 0.03, 540, 900),
                       (L4.w(10), 0.04, 540, 600), (L5.w(7), 0.02, 540, 900), (L7.w(2), 0.04, 540, 1000)]
        if corte == 'regalo': self.golpes.append((T['L08'].w(7), 0.03, 540, 900))
        self.cam = (1.0, 540, 900)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d_in = np.minimum.reduce([xx - 90, 990 - xx, yy - 280, 1240 - yy])
        mz = np.clip(d_in / 30, 0, 1); mz[1102:, 803:] *= (1 - self.esquina[..., 0])
        self.mascara_zona = mz[..., None]          # en los latigazos, nada se sale de la zona segura
        self.foco_flash = np.clip(1 - np.sqrt(((xx - 540) / 470) ** 2 + ((yy - 800) / 560) ** 2), 0, 1) ** 1.5

    def indice(self, t):
        return max(k for k, e in enumerate(self.esc) if e[0] <= t)

    def camara(self, t, i):
        k = 1.0; best = 0.0; cx, cy = 540, 900
        for t0, amp, px, py in self.golpes:
            if t0 < self.esc[i][0] - 0.05: continue
            v = amp * golpe(t, t0, 0.04, 0.13); k += v
            if v > best: best, cx, cy = v, px, py
        return k, cx, cy

    def escena(self, i, t):
        fn = self.esc[i][1]
        lz = Lienzo(self.bg)
        v2.FASE['f'] = 'mundo'; fn(lz, t, self, 'mundo')
        k, cx, cy = self.cam = self.camara(t, i)
        if abs(k - 1) > 1e-3:
            lz.im = lz.im.transform(lz.im.size, Image.AFFINE, (1 / k, 0, S * (cx - cx / k), 0, 1 / k, S * (cy - cy / k)), Image.BICUBIC)
            lz.d = ImageDraw.Draw(lz.im, 'RGBA')
            rx, ry = self.rotura; self.rotura = (cx + (rx - cx) * k, cy + (ry - cy) * k)
        v2.FASE['f'] = 'ui'; fn(lz, t, self, 'ui')
        im = np.asarray(lz.final(), np.float32).copy()
        r = im[1102:, 803:]; im[1102:, 803:] = r * (1 - self.esquina) + self.bg1[1102:, 803:] * self.esquina
        return im

    def fotograma(self, t, subt=True):
        i = self.indice(t)
        im = self.escena(i, t)
        XF = 0.09
        for j, (c, fn, tipo) in enumerate(self.esc):
            if tipo == 'latigo' and c - XF <= t < c + XF and j > 0:
                a_im = im if i == j - 1 else self.escena(j - 1, t)
                b_im = im if i == j else self.escena(j, t)
                im = v2.latigo(a_im, b_im, (t - (c - XF)) / (2 * XF))
                im = self.bg1 + (im - self.bg1) * self.mascara_zona
            if tipo == 'flash' and c <= t < c + 0.12:
                fl = 0.45 * (1 - (t - c) / 0.12) * self.foco_flash
                im = 255 - (255 - im) * (1 - fl[..., None] * np.array((1.0, 0.94, 0.82), np.float32))
        out = Image.fromarray(np.clip(im + 0.5, 0, 255).astype(np.uint8), 'RGB')
        if subt: v2.subtitulos(out, t, self.pags)
        return out


def fotos_prueba(g, corte, tiempos, carpeta):
    M = Montaje(g, corte); os.makedirs(carpeta, exist_ok=True); rutas = []
    for tt in tiempos:
        t0 = time.time(); im = M.fotograma(float(tt))
        p = os.path.join(carpeta, f'{corte}_{float(tt):06.2f}.png'); im.save(p); rutas.append(p)
        print(f'{corte} {tt}: {time.time() - t0:.2f} s -> {p}')
    return rutas


# ================================================================ AUDIO (música y efectos de la v2, por código)
SR = v1.SR


def colchon(n, t0, t1):
    """Acorde suave (La menor) para que la cita de Apple no quede en silencio cuando la música se para."""
    y = np.zeros((n, 2), np.float32); i0, i1 = int(t0 * SR), min(n, int(t1 * SR))
    if i1 <= i0: return y
    m = i1 - i0; tt = np.arange(m, dtype=np.float32) / SR; e = v1._env(m, 0.25, 0.35)
    for q, nota in enumerate((57, 60, 64, 69)):
        for det, pan in ((-0.05, 0.3), (0.05, 0.7)):
            v = (np.sin(2 * np.pi * v1.midi(nota + det) * tt + q) + 0.25 * np.sin(4 * np.pi * v1.midi(nota + det) * tt)) * e
            y[i0:i1, 0] += v * (1 - pan); y[i0:i1, 1] += v * pan
    return v1._filtro_fft(y, lo=110, hi=1800)


def eventos_sfx(M):
    T = M.T; ev = []
    def add(t, s_, g): ev.append((max(0.0, t), s_, g))
    L1, L2, L3, L4, L5, L6, L7, L9 = (T[k] for k in ('L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L09'))
    add(0.0, 'golpe', 0.16); add(0.0, 'whoosh', 0.08); add(L1.w(3) - 0.03, 'thump', 0.12); add(L1.w(3) + 0.02, 'tic_alto', 0.08)
    add(L2.w(0) - 0.02, 'golpe', 0.20); add(L2.w(0), 'scratch', 0.09)
    add(L2.w(1) - 0.02, 'golpe', 0.18); add(L2.w(1), 'clac', 0.12)
    add(L2.w(2) - 0.02, 'golpe', 0.20); add(L2.w(2) + 0.01, 'clac', 0.14)
    add(L3.ini - 0.16, 'whoosh_s', 0.08); add(L3.w(4), 'tick', 0.08); add(L3.w(9) - 0.04, 'click_seco', 0.10)
    add(L4.ini - 0.70, 'riser', 0.05); add(L4.ini - 0.14, 'whoosh', 0.10); add(L4.ini + 0.05, 'ding', 0.11); add(L4.ini + 0.1, 'brillo', 0.05)
    add(L4.w(3) - 0.10, 'thump', 0.12); add(L4.w(4) - 0.03, 'pop', 0.08); add(L4.w(7) - 0.04, 'pop2', 0.07); add(L4.w(9) - 0.04, 'pop2', 0.07)
    add(L4.w(10) - 0.02, 'golpe', 0.20); add(L4.w(10), 'caja', 0.12)
    add(L5.ini - 0.14, 'whoosh_s', 0.09)
    for i in (4, 6, 7): add(L5.w(i) - 0.08, 'pop', 0.08)
    for i in (0, 4, 8):
        add(L6.w(i) - 0.10, 'whoosh_s', 0.08); add(L6.w(i) + 0.26, 'click_seco', 0.14); add(L6.w(i) + 0.30, 'ding', 0.05)
    add(L7.ini - 0.14, 'whoosh', 0.09); add(L7.w(0) - 0.03, 'pop', 0.08); add(L7.w(2) - 0.02, 'golpe', 0.20); add(L7.w(2), 'caja', 0.12)
    for i in range(3): add(L7.w(4) - 0.03 + 0.07 * i, 'pop2', 0.06)
    if M.corte == 'regalo':
        L8 = T['L08']
        add(L8.ini - 0.14, 'whoosh', 0.09); add(L8.w(5) - 0.05, 'pop', 0.08); add(L8.w(7), 'ding', 0.11); add(L8.w(7), 'brillo', 0.05)
        add(L8.w(8), 'tick', 0.07)
    add(L9.ini - 0.16, 'whoosh', 0.10); add(L9.w(4), 'boton', 0.10)
    return ev


def hacer_audio(M, carpeta):
    """Voz + música (v2.musica_v2, con caída en «Pelado», parada en la cita de Apple con un colchón suave, vuelta en
    «Cámbielo» y entera en el precio) + efectos -> master a -14 LUFS, pico real <= -1,5 dBTP."""
    os.makedirs(carpeta, exist_ok=True)
    dur = M.dur; n = int(dur * SR)
    voz = v1.leer_wav48(os.path.join(TRABAJO, M.corte, 'voz', 'voz.wav'))
    pista_voz = np.zeros((n, 2), np.float32); j0 = int(VOZ_OFFSET * SR)
    L_ = min(len(voz), n - j0); pista_voz[j0:j0 + L_] = voz[:L_]
    T = M.T
    marcas = {'revela': T['L02'].w(0) - 0.02, 'ojo': T['L03'].ini - 0.12, 'ojo_fin': T['L04'].ini - 0.10, 'precio': T['L04'].w(10) - 0.02}
    mus = v2.musica_v2(dur, marcas)
    mus = mus + colchon(n, marcas['ojo'] - 0.05, marcas['ojo_fin'] + 0.25) * 0.05
    p_m = os.path.join(carpeta, 'musica_cruda.wav'); v1.escribir_wav(p_m, mus)
    i_m, _, _ = v1.medir(p_m); mus *= 10 ** ((-21.5 - i_m) / 20)
    env = np.sqrt(np.convolve(pista_voz[:, 0] ** 2, np.ones(int(0.04 * SR)) / int(0.04 * SR), 'same'))
    act = np.clip(env / 0.02, 0, 1).astype(np.float32)
    g = np.zeros(n, np.float32); y = 0.0
    at, re_ = 1 - math.exp(-1 / (0.025 * SR)), 1 - math.exp(-1 / (0.25 * SR)); blk = 240
    for i in range(0, n, blk):
        v = act[i:i + blk].max(); coef = 1 - (1 - (at if v > y else re_)) ** blk
        y = y + (v - y) * coef; g[i:i + blk] = y
    g = np.concatenate([g[int(0.07 * SR):], np.full(int(0.07 * SR), g[-1], np.float32)])
    mus_d = mus * (1 - 0.62 * g)[:, None]
    banco = v2.banco_sfx_v2(); fx = np.zeros((n, 2), np.float32)
    for t, nombre, gan in eventos_sfx(M):
        s_ = banco[nombre]; k0 = int(t * SR); L2 = min(len(s_), n - k0)
        if L2 > 0: fx[k0:k0 + L2] += s_[:L2] * gan
    v1.escribir_wav(os.path.join(carpeta, 'voz_pista.wav'), pista_voz)
    p_mix = os.path.join(carpeta, 'mezcla.wav'); v1.escribir_wav(p_mix, pista_voz + mus_d + fx)
    i0, _, _ = v1.medir(p_mix); gan = 10 ** ((-14.0 - i0) / 20)
    p_fin = os.path.join(carpeta, 'master.wav')
    for _ in range(5):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-i', p_mix, '-af',
                        f'volume={gan:.5f},alimiter=limit=0.74:attack=3:release=60:level=false,'
                        f'afade=t=out:st={dur - 0.45:.3f}:d=0.45', '-c:a', 'pcm_s24le', p_fin], check=True)
        i1, tp1, lra = v1.medir(p_fin)
        if abs(i1 + 14) <= 0.3 and tp1 <= -1.5: break
        gan *= 10 ** ((-14.0 - i1) / 20)
    print(f'audio {M.corte}: {i1:.1f} LUFS, pico real {tp1:.1f} dBTP, LRA {lra:.1f}')
    return p_fin, (i1, tp1, lra)


# ================================================================ VÍDEO
Y_4x5 = 90
NOMBRE = {'regalo': 'anuncio_regalo', 'sinregalo': 'anuncio_sinregalo'}


def _trabajador(g, corte, f0, f1, destino):
    os.sched_setaffinity(0, {2, 3}) if hasattr(os, 'sched_setaffinity') else None
    M = Montaje(g, corte)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', *v1.X264, '-threads', '1', destino]
    pr_ = subprocess.Popen(cmd, stdin=subprocess.PIPE); t0 = time.time()
    for k in range(f0, f1):
        pr_.stdin.write(M.fotograma(k / FPS).tobytes())
        if (k - f0) % 150 == 0: print(f'  [{corte} {os.path.basename(destino)}] {k - f0}/{f1 - f0} ({time.time() - t0:.0f} s)', flush=True)
    pr_.stdin.close(); pr_.wait()


def hacer_video(g, corte, trabajadores=2):
    import multiprocessing as mp
    M = Montaje(g, corte)
    for est in ('pelado', 'nuevo', 'cerca', 'doblado', 'roto'): cable_macro(est)       # cache en disco antes de repartir
    tmp = os.path.join(TRABAJO, corte, 'render'); os.makedirs(tmp, exist_ok=True); os.makedirs(SALIDA, exist_ok=True)
    print(f'vídeo {corte}: {M.dur:.2f} s, {M.nf} fotogramas')
    trozos = np.linspace(0, M.nf, trabajadores + 1).astype(int)
    segs = [os.path.join(tmp, f'seg{k}.mp4') for k in range(trabajadores)]
    ps = [mp.get_context('fork').Process(target=_trabajador, args=(g, corte, trozos[k], trozos[k + 1], segs[k])) for k in range(trabajadores)]
    for p_ in ps: p_.start()
    master, medida = hacer_audio(M, os.path.join(TRABAJO, corte, 'audio'))
    for p_ in ps: p_.join()
    lista = os.path.join(tmp, 'lista.txt'); open(lista, 'w').write(''.join(f"file '{s_}'\n" for s_ in segs))
    v916 = os.path.join(SALIDA, NOMBRE[corte] + '_9x16.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-f', 'concat', '-safe', '0', '-i', lista, '-i', master,
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                    '-movflags', '+faststart', '-shortest', v916], check=True)
    v45 = os.path.join(SALIDA, NOMBRE[corte] + '_4x5.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', v916, '-vf', f'crop=1080:1350:0:{Y_4x5}', *v1.X264[:6],
                    '-crf', '16', *v1.X264[8:], '-threads', '2', '-c:a', 'copy', '-movflags', '+faststart', v45], check=True)
    return M, [v916, v45], medida


def t_portada(M):
    """Fotograma del gancho entero: titular, cable roto y el anillo dorado ya cerrado (se cierra en «así?» - 0,05 s +
    0,35 s) y sin el golpe de zoom; antes del corte a «PELADO.». QA 25/12: a 0,98 s el anillo estaba a dos tercios."""
    L1, L2 = M.T['L01'], M.T['L02']
    t = min(L1.w(3) + 0.40, L2.w(0) - 0.10)
    return math.floor(t * FPS) / FPS


def portadas(g):
    M = Montaje(g, 'regalo'); tp = t_portada(M); im = M.fotograma(tp)
    print(f'portada: fotograma de {tp:.3f} s')
    p1 = os.path.join(SALIDA, 'portada_9x16.jpg'); im.save(p1, quality=93, subsampling=0)
    p2 = os.path.join(SALIDA, 'portada_4x5.jpg'); im.crop((0, Y_4x5, W, Y_4x5 + 1350)).save(p2, quality=93, subsampling=0)
    return [p1, p2]


def hoja_contactos(video, destino, cols=8):
    """1 fotograma por segundo, con el tiempo; respeta la proporción (9:16 o 4:5)."""
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video],
                               capture_output=True, text=True).stdout)
    filas = math.ceil(dur / cols)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-i', video, '-vf',
                    f"fps=1,scale=300:-2,drawtext=fontfile={v1.FUENTES}/Archivo.ttf:text='%{{pts\\:hms}}':x=6:y=6:fontsize=18:"
                    f"fontcolor=white:box=1:boxcolor=black@0.5,tile={cols}x{filas}:padding=6:color=white", '-frames:v', '1', '-update', '1',
                    destino], check=True)


# ================================================================ TEXTOS PARA META, GUION Y FUENTES
URL_SEGURIDAD = 'https://support.apple.com/es-es/guide/iphone/iph301fc905/ios'
CITA_LITERAL = ('Deja de usar el adaptador de corriente y todos los cables en cualquiera de los siguientes casos: [...] '
                'El cable de carga está deshilachado o presenta algún otro desperfecto.')
ENLACE = 'https://pillatumovil.com/collections/packs'


def utm(corte):
    return (f'utm_source=meta&utm_medium=paid&utm_campaign=cable-roto-2026-12&utm_content=VCR-{corte}'
            '&utm_term={{placement}}&utm_id={{ad.id}}')


def textos_meta(corte):
    reg = corte == 'regalo'
    pt = ['¿Su cable está así? Pelado, doblado o roto en la punta.',
          'Apple lo dice en el manual de uso del iPhone: si el cable de carga «está deshilachado o presenta algún otro '
          'desperfecto», hay que dejar de usarlo.',
          'Cámbielo por un pack original de Apple: adaptador de 20 W + cable de 1 m (USB-C o Lightning), nuevos y en su caja '
          'sellada, por 19,99 €.',
          'Y a ese precio, ponga uno en cada sitio: uno para la mesilla, otro para el trabajo y otro para el salón. '
          '3 packs: 45,99 € (15,33 € cada uno). 2 packs: 33,99 €. Puede combinar USB-C y Lightning con la opción «1 pack».']
    if reg:
        pt += ['🎁 Con 2 o 3 packs, 1 cable de regalo por pedido hasta el 6 de enero.',
               f'En Apple, adaptador + cable: 38,00 € (precio del {APPLE_FECHA} en la web de Apple; se venden por separado).']
    pt += ['Envío gratis. Tienda online independiente, no afiliada a Apple Inc.']
    corto = ('¿Su cable está así? Cámbielo por un pack original de Apple (adaptador de 20 W + cable) por 19,99 €. '
             'Y ponga uno en cada sitio: 3 packs, 45,99 € (15,33 € cada uno).' +
             (' Cable de regalo con 2 o 3 packs hasta el 6 de enero.' if reg else '') +
             ' Envío gratis. Tienda online independiente, no afiliada a Apple Inc.')
    titulares = ['¿Su cable está así?', 'Uno en cada sitio · 3 packs: 45,99 €', 'Adaptador 20 W + cable originales · 19,99 €']
    desc = 'Envío gratis · Cable de regalo con 2 o 3 packs hasta el 6 de enero' if reg else 'Envío gratis · USB-C o Lightning'
    social = ['¿Su cable está así? Pelado, doblado o roto en la punta 👀',
              'Según el manual de uso del iPhone de Apple, si el cable de carga «está deshilachado o presenta algún otro '
              'desperfecto», hay que dejar de usarlo.',
              'Pack original de Apple (adaptador de 20 W + cable de 1 m, USB-C o Lightning), nuevo y en su caja sellada: 19,99 €. '
              'Uno para la mesilla, otro para el trabajo y otro para el salón: 3 packs, 45,99 € (15,33 € cada uno).']
    if reg: social.append('Con 2 o 3 packs, cable de regalo hasta el 6 de enero. Envío gratis.')
    else: social.append('Envío gratis.')
    social += ['Lo tiene en pillatumovil.com (enlace en la biografía).', 'Tienda online independiente, no afiliada a Apple Inc.']
    tags = '#iPhone #cable #cableroto #cargador #cargadoriPhone #USBC #Lightning #accesoriosiPhone #pillatumovil'
    return {'primario': '\n'.join(pt), 'corto': corto, 'titulares': titulares, 'descripcion': desc, 'social': '\n'.join(social),
            'hashtags': tags}


def coma(x, d=1): return f'{x:.{d}f}'.replace('.', ',')


def escribe_textos(g, durs):
    L = ['# Textos — «¿Su cable está así?» (vídeo VCR)', '',
         f'Generado por `tools/video_cable_roto.py` el {time.strftime("%d/%m/%Y")}. Nada publicado ni subido: lo publica el dueño.', '',
         '| Archivo | Final | Formato | Duración | Cuándo |', '|---|---|---|---|---|']
    for corte, cuando in (('regalo', 'hasta el 06/01/2027 a las 23:59 (hora peninsular)'), ('sinregalo', 'desde el 07/01/2027')):
        for fmt, uso in (('9x16', 'Reels, Historias y TikTok'), ('4x5', 'Feeds')):
            L.append(f'| `{NOMBRE[corte]}_{fmt}.mp4` | {corte} | {fmt.replace("x", ":")} ({uso}) | {coma(durs[corte])} s | {cuando} |')
    L += ['', 'Portadas (el gancho del primer segundo, igual en los dos finales): `portada_9x16.jpg` y `portada_4x5.jpg`.', '',
          '## Calendario y reglas', '',
          '- **Final «regalo»**: solo hasta el **06/01/2027 a las 23:59** (poner esa fecha de fin al anuncio; lo activa el dueño). Dice «cable de regalo '
          'hasta el 6 de enero» y lleva el precio de Apple con su fecha.',
          '- **Final «sin regalo»**: desde el **07/01/2027** (lo activa el dueño). No dice ninguna fecha ni regalo y no compara con el precio de Apple.',
          f'- Precio de Apple comprobado en apple.com/es el {APPLE_FECHA}: adaptador USB-C de 20 W (MD3J4ZM/A) 19,00 €; cable de carga '
          'USB-C de 60 W, 1 m (MW493ZM/A) 19,00 €; cable de USB-C a Lightning, 1 m (MUQ93ZM/A) 19,00 €. Volver a mirarlo antes de activar '
          'y una vez por semana: si cambia, pausar el final «regalo» y rehacerlo con la fecha nueva.',
          '- Ningún plazo de entrega. Si preguntan en comentarios, no dar fechas que no se puedan cumplir.',
          '- Mejoras automáticas de Advantage+ apagadas (que no reescriban el texto ni recorten el vídeo). Sin enlaces dentro del texto.',
          '- La casilla de contenido generado o alterado de Meta la decide el dueño (el vídeo no lleva ningún rótulo de IA).', '']
    for corte in CORTES:
        mt = textos_meta(corte)
        L += [f'## Meta · final «{corte}» (`{NOMBRE[corte]}_9x16.mp4` en Reels e Historias, `{NOMBRE[corte]}_4x5.mp4` en los Feeds)', '',
              '**Texto principal**', '', '```', mt['primario'], '```', '',
              '**Texto principal corto (alternativa)**', '', '```', mt['corto'], '```', '',
              '**Titulares**', ''] + [f'{i + 1}. `{h}`' for i, h in enumerate(mt['titulares'])] + [
              '', f"**Descripción**: `{mt['descripcion']}`", '',
              f'**Botón**: Comprar. **Enlace** (solo en el campo de URL): `{ENLACE}`', '',
              f'**Parámetros de URL**: `{utm(corte)}`', '']
    for corte in CORTES:
        mt = textos_meta(corte)
        L += [f'## Instagram / TikTok · final «{corte}»', '', '```', mt['social'], '', mt['hashtags'], '```', '']
    L += ['## Notas', '',
          '- Voz sintetizada en local (Kokoro TTS, voz femenina ef_dora). Música y efectos hechos por código, sin derechos de terceros '
          '(en TikTok se puede subir con su propio audio).',
          '- El cable roto, las habitaciones, el adaptador enchufado y los móviles están dibujados por código, sin logotipos. Las cajas '
          'y el cable de regalo son los recortes reales de las fotos del dueño (pack_real y cable_real), nunca una foto en bruto.',
          '- En un pedido mezclado (USB-C + Lightning) se regala el cable USB-C a USB-C, como dice la web desde el 13/12; el vídeo no '
          'dice qué cable es.',
          '- Pendiente del dueño: escucharlo (la voz femenina es nueva) y su visto bueno.', '']
    p = os.path.join(SALIDA, 'textos.md'); open(p, 'w').write('\n'.join(L)); return p


def escribe_guion(g, montajes):
    L = ['# Guion — «¿Su cable está así?» (vídeo VCR)', '',
         f'9:16 (1080x1920) y 4:5 (1080x1350, recorte y 90-1440). Generado por `tools/video_cable_roto.py` el {time.strftime("%d/%m/%Y")}. '
         f'Final «regalo» {coma(montajes["regalo"].dur)} s; final «sin regalo» {coma(montajes["sinregalo"].dur)} s; el cuerpo (0 a '
         f'{coma(montajes["regalo"].T["L08"].ini - 0.10)} s) es idéntico.', '',
         f'Voz: Kokoro ef_dora (femenina), velocidad {coma(VELOCIDAD, 2)} (gancho y problemas a 1,24), de usted. Subtítulos palabra a palabra '
         'con «pop» (en el gancho y en los tres problemas, titular grande en lugar de subtítulo).', '',
         '| # | Tiempo (regalo) | Voz | Qué se ve | Afirmaciones |', '|---|---|---|---|---|']
    M = montajes['regalo']
    for i, l in enumerate(lineas_corte(g, 'regalo')):
        Ld = M.ls[i]; fin = M.ls[i + 1].ini if i + 1 < len(M.ls) else M.dur
        voz = ' '.join(f for f, _ in l['frases'])
        L.append(f"| {i + 1} | {coma(Ld.ini)}-{coma(fin)} s | {voz} | {l['visual']} | {', '.join(l.get('claim_ids', [])) or '—'} |")
    Ms = montajes['sinregalo']
    L += ['', f'Final «sin regalo»: la línea 8 no está; la 9 va de {coma(Ms.T["L09"].ini)} a {coma(Ms.dur)} s y la tarjeta final no lleva '
          'regalo, fechas ni precio de Apple («Elija cable USB-C o Lightning» en su lugar).', '',
          '## Tiempos de cada palabra (subtítulos)', '',
          'Cada frase se sintetiza aparte, así que su inicio en la pista es exacto. Dentro de cada frase, el inicio de cada palabra es la '
          'frontera de fonemas que decide el propio Kokoro antes de generar el audio (duración de cada fonema en tramos de 25 ms, leída del '
          f'modelo), menos {ADELANTO * 1000:.0f} ms; el fotograma lo retrasa luego entre 0 y 33 ms. La medida anterior (DTW de log-mel contra '
          'la misma voz diciendo cada palabra suelta) queda como comprobación: adelantaba hasta 93 ms algunas palabras átonas («para el», '
          '«si»). Whisper también se usa solo para comprobar. Las imágenes `voz/onda_L0x.png` del directorio de trabajo enseñan cada marca '
          'sobre la forma de onda (verde: subtítulo; gris: DTW).', '',
          '| Línea | Palabra | Inicio (s) | DTW (s) | Whisper (s) |', '|---|---|---|---|---|']
    for Ld in M.ls:
        for p in Ld.pal:
            L.append(f"| {Ld.id} | {p['txt']} | {coma(p['t0'], 3)} | {coma(p.get('t0_dtw', p['t0']), 3)} | "
                     f"{coma(p.get('t0_whisper', p['t0']), 3)} |")
    L += ['', '## Afirmaciones y fuentes', '',
          f'- **A1_cable_deshilachado** (Apple, verificado hoy {APPLE_FECHA} a las 20:05 UTC): «Información de seguridad importante para el '
          f'iPhone», Manual de uso del iPhone, {URL_SEGURIDAD}. Texto literal: «{CITA_LITERAL}» En pantalla: «Deje de usar el cable si: '
          '«El cable de carga está deshilachado o presenta algún otro desperfecto.»» con la fuente «Fuente: Apple, Manual de uso del iPhone '
          '(seguridad)»; en la voz: «Según Apple, si está deshilachado, hay que dejar de usarlo.» Condicional («si...»), atribuido a Apple y '
          'sin miedo añadido: no se habla de incendios ni de daños, aunque la página los menciona en otro párrafo.',
          f'- **C21_precio_apple** (solo en el final «regalo»): apple.com/es, adaptador USB-C de 20 W (MD3J4ZM/A) 19,00 €, cable de carga USB-C '
          f'de 60 W 1 m (MW493ZM/A) 19,00 €, cable de USB-C a conector Lightning 1 m (MUQ93ZM/A) 19,00 €: 38,00 € por separado. Comprobado el '
          f'{APPLE_FECHA}. En pantalla con «(precio del {APPLE_FECHA})», sin tachar y sin rojo.',
          '- **Cable 1 m / Adaptador 20 W**: los nombres de los productos en apple.com/es («Adaptador de corriente USB-C de 20 W», «Cable de carga '
          'USB-C de 60 W (1 metro)», «Cable de USB-C a conector Lightning (1 m)»).',
          '- **P1_producto** (datos propios): adaptador de 20 W + cable originales de Apple, nuevos y en caja sellada.',
          '- **P2_precios** (datos propios): 1 pack 19,99 €; 2 packs 33,99 €; 3 packs 45,99 € (45,99 / 3 = 15,33 € cada uno); USB-C y Lightning '
          'se pueden combinar con la opción «1 pack».',
          '- **P3_regalo** (datos propios, solo final «regalo»): con 2 o 3 packs, 1 cable de regalo por pedido, pedidos hasta el 06/01/2027 a '
          'las 23:59 (hora peninsular).',
          '- **P4_envio** (datos propios): envío gratis.', '',
          '## Lo que no dice (a propósito)', '',
          '- Ningún plazo de entrega; la única fecha es la del regalo, y solo en el final «regalo».',
          '- No dice que el cable roto del cliente sea falso ni de otra marca: solo que está roto y que Apple aconseja dejar de usarlo.',
          '- Nada de chips, certificaciones, «distribuidor» ni derechos legales; ninguna otra marca.',
          '- Sin logotipo de Apple dibujado (solo el impreso en las cajas reales) y sin rótulos sobre cómo se ha hecho el vídeo.', '']
    p = os.path.join(SALIDA, 'guion.md'); open(p, 'w').write('\n'.join(L)); return p


# ================================================================ COMPROBACIONES
PROHIBIDAS = v2.PROHIBIDAS + [r'hecho con', r'\bentrega', r'24\s*h', r'antes de reyes', r'quedan', r'oferta']


def comprobar(g, corte, cada=3):
    """Cajas de todo lo dibujado (textos, formas, sprites; con la cámara aplicada) frente a la zona segura, diferencia de píxeles en la
    esquina de iconos y fuera de la zona, texto en pantalla de menos de 26 px, y palabras prohibidas en pantalla y en la voz."""
    M = Montaje(g, corte)
    cajas = []; textos = {}; est_ = {'t': 0.0}
    o_t, o_r, o_c, o_p, o_res, o_esc = Lienzo.texto, Lienzo.rrect, Lienzo.circulo, Lienzo.pega, Lienzo.resplandor, Montaje.escena
    halo = {'h': False}
    def reg(tipo, txt, x0, y0, x1, y1):
        oy = v2.BANDA[0] if v2.FASE['f'] == 'subt' else 0
        cajas.append([est_['t'], v2.FASE['f'], tipo, txt, x0, y0 + oy, x1, y1 + oy])
    def texto(self, x, y, txt, f, col, a=1.0, anchor='la'):
        if a > 0.05 and txt.strip():
            l, t_, r, b = self.d.textbbox((x * S, y * S), txt, font=f, anchor=anchor)
            reg('texto', txt, l / S, t_ / S, r / S, b / S); textos[txt] = min(textos.get(txt, 999), f.size / S)
        return o_t(self, x, y, txt, f, col, a, anchor)
    def rrect(self, x0, y0, x1, y1, r, fill=None, borde=None, grosor=0, a=1.0):
        if a > 0.05: reg('forma', '', x0, y0, x1, y1)
        return o_r(self, x0, y0, x1, y1, r, fill, borde, grosor, a)
    def circulo(self, x, y, r, fill=None, borde=None, grosor=0, a=1.0):
        if a > 0.05: reg('forma', '', x - r, y - r, x + r, y + r)
        return o_c(self, x, y, r, fill, borde, grosor, a)
    def resplandor(self, *a_, **k_):
        halo['h'] = True
        try: return o_res(self, *a_, **k_)
        finally: halo['h'] = False
    bbs = {}
    def pega(self, sp, x, y, a=1.0, ex=1.0, ey=None):
        if a > 0.3 and not halo['h'] and getattr(sp, 'key', ('',))[0] not in ('sombra',):
            if id(sp) not in bbs: bbs[id(sp)] = (sp, sp.a.point(lambda v: 255 if v > 110 else 0).getbbox())
            bb = bbs[id(sp)][1]; ey_ = ex if ey is None else ey
            if bb: reg('sprite', str(getattr(sp, 'key', ('?',))[0]), x + (bb[0] - sp.ax) * ex / S, y + (bb[1] - sp.ay) * ey_ / S,
                       x + (bb[2] - sp.ax) * ex / S, y + (bb[3] - sp.ay) * ey_ / S)
        return o_p(self, sp, x, y, a, ex, ey)
    def escena(self, i, t):
        n0 = len(cajas); im = o_esc(self, i, t); k, cx, cy = self.cam
        for c in cajas[n0:]:
            if c[1] == 'mundo':
                c[4], c[6] = cx + (c[4] - cx) * k, cx + (c[6] - cx) * k; c[5], c[7] = cy + (c[5] - cy) * k, cy + (c[7] - cy) * k
        return im
    Lienzo.texto, Lienzo.rrect, Lienzo.circulo, Lienzo.pega, Lienzo.resplandor, Montaje.escena = texto, rrect, circulo, pega, resplandor, escena
    fuera = []; esquina_max = 0.0; pix_fuera = []
    zona = np.zeros((H, W), bool); zona[280:1241, 90:991] = True; zona[1127:, 828:] = False      # rampa de la esquina incluida
    try:
        for kf in range(0, M.nf, cada):
            t = kf / FPS; est_['t'] = t; n0 = len(cajas)
            im = np.asarray(M.fotograma(t), np.float32)
            esquina_max = max(esquina_max, float(np.abs(im[1152:, 853:] - M.bg1[1152:, 853:]).max()))
            dif = (np.abs(im - M.bg1).max(2) > 14) & ~zona          # QA 25/12: antes > 40 no veía el halo de la lámpara (35)
            if dif.any():
                ys, xs = np.nonzero(dif); pix_fuera.append((round(t, 2), int(dif.sum()), int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())))
            if any(c - 0.10 <= t < c + 0.10 for c, fn, tipo in M.esc if tipo == 'latigo'): continue
            for t_, f_, tipo, txt, x0, y0, x1, y1 in cajas[n0:]:
                if tipo == 'sprite' and txt in ('macro',): continue           # los primeros planos se funden (foco): los mira el control de píxeles
                if x0 < 89.5 or x1 > 990.5 or y0 < 279.5 or y1 > 1240.5 or (x1 > 828 and y1 > 1127):
                    fuera.append((round(t_, 2), f_, tipo, txt, round(x0), round(y0), round(x1), round(y1)))
    finally:
        Lienzo.texto, Lienzo.rrect, Lienzo.circulo, Lienzo.pega, Lienzo.resplandor, Montaje.escena = o_t, o_r, o_c, o_p, o_res, o_esc
    voz = ' '.join(' '.join(f for f, _ in l['frases']) for l in lineas_corte(g, corte))
    mt = textos_meta(corte)
    todo = '\n'.join(sorted(textos)) + '\n' + voz + '\n' + '\n'.join([mt['primario'], mt['corto'], mt['descripcion'], mt['social'], *mt['titulares']])
    prohib = {pat: re.findall(pat, todo, flags=0 if pat == r'\bIA\b' else re.I) for pat in PROHIBIDAS}
    prohib = {k: v for k, v in prohib.items() if v}
    pequenos = {t_: s_ for t_, s_ in textos.items() if s_ < 26}
    fechas = re.findall(r'\d{1,2}/\d{2}/\d{4}|de enero|6 de enero|25/12', '\n'.join(textos) + voz)
    grupos = {}
    for t_, f_, tipo, txt, x0, y0, x1, y1 in fuera:
        k_ = f'{f_}|{tipo}|{txt}'; gq = grupos.setdefault(k_, {'n': 0, 't': [t_, t_], 'caja_max': [x0, y0, x1, y1]})
        gq['n'] += 1; gq['t'][1] = t_; b = gq['caja_max']; gq['caja_max'] = [min(b[0], x0), min(b[1], y0), max(b[2], x1), max(b[3], y1)]
    en_latigo = lambda tt: any(c - 0.10 <= tt < c + 0.10 for c, fn, tipo in M.esc if tipo == 'latigo')
    pix_sin_latigo = [p_ for p_ in pix_fuera if not en_latigo(p_[0])]
    return {'corte': corte, 'cajas_revisadas': len(cajas), 'n_fuera': len(fuera), 'fuera_de_zona': grupos,
            'pixeles_fuera_fuera_de_latigos': pix_sin_latigo,
            'esquina_iconos_dif_max': round(esquina_max, 1), 'pixeles_fuera_de_zona': pix_fuera, 'n_fotogramas_con_pixeles_fuera': len(pix_fuera),
            'texto_menor_de_26px': pequenos, 'prohibidas': prohib, 'fechas_en_pantalla_o_voz': sorted(set(fechas)),
            'textos_en_pantalla': sorted(textos)}


def comprobar_voz(corte):
    """Transcripción del audio final sin pista del guion y desfase entre los subtítulos y lo que oye Whisper (informativo)."""
    v = os.path.join(SALIDA, NOMBRE[corte] + '_9x16.mp4')
    v2.TRABAJO = TRABAJO
    txt, pal = v2.transcribir(v)
    return {'transcripcion_sin_pista': txt, 'subtitulos_vs_whisper': v2.comprobar_subtitulos(corte, pal), 'audio_master': v1.medir(v)}


# ================================================================ MAIN
if __name__ == '__main__':
    orden, guion = sys.argv[1], sys.argv[2]
    G = json.load(open(guion, encoding='utf8'))
    APPLE_FECHA = G.get('apple_fecha', APPLE_FECHA)
    cortes = [c for c in os.environ.get('CORTES', ','.join(CORTES)).split(',') if c]
    if orden == 'voz':
        hacer_voz(G); hacer_tiempos(G); afina_onda(G); afina_kokoro(G)
    elif orden == 'onda':
        hacer_tiempos(G); afina_onda(G); afina_kokoro(G)
    elif orden == 'kokoro':
        afina_kokoro(G)
    elif orden == 'fotos':
        fotos_prueba(G, sys.argv[3], sys.argv[4:], os.environ.get('PRUEBAS', os.path.join(TRABAJO, 'pruebas')))
    elif orden == 'video':
        hojas = os.environ.get('HOJAS', TRABAJO); os.makedirs(hojas, exist_ok=True)
        for corte in cortes:
            t0 = time.time(); M, vids, medida = hacer_video(G, corte)
            for v in vids: hoja_contactos(v, os.path.join(hojas, os.path.basename(v).replace('.mp4', '_hoja.png')))
            print(f'{corte} listo en {time.time() - t0:.0f} s: {vids} ({M.dur:.2f} s; audio {medida})')
        print('portadas:', portadas(G))
    elif orden == 'textos':
        ms = {c: Montaje(G, c) for c in CORTES}
        print(escribe_textos(G, {c: m.dur for c, m in ms.items()}), escribe_guion(G, ms))
    elif orden == 'comprobar':
        res = []
        for corte in cortes:
            r = comprobar(G, corte)
            if os.path.exists(os.path.join(SALIDA, NOMBRE[corte] + '_9x16.mp4')): r.update(comprobar_voz(corte))
            res.append(r); print(json.dumps({k: v_ for k, v_ in r.items() if k != 'textos_en_pantalla'}, ensure_ascii=False, indent=1)[:6000])
        json.dump(res, open(os.path.join(TRABAJO, 'comprobacion.json'), 'w'), ensure_ascii=False, indent=1)
    elif orden == 'audio':
        for corte in cortes:
            M = Montaje(G, corte); master, medida = hacer_audio(M, os.path.join(TRABAJO, corte, 'audio'))
            for v in (NOMBRE[corte] + '_9x16.mp4', NOMBRE[corte] + '_4x5.mp4'):
                pv = os.path.join(SALIDA, v); tmp = pv + '.tmp.mp4'
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-i', pv, '-i', master, '-map', '0:v', '-map', '1:a',
                                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', tmp], check=True)
                os.replace(tmp, pv); print('audio nuevo en', pv, medida)
