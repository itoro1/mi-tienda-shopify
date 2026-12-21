"""Reel «¿Le han regalado un iPhone?» (9:16 y 4:5, 15-20 s) dibujado por código, para el 25/12-06/01.

21/12/2026. Mismo estilo y mismas piezas que tools/video_original_generico.py (fondo noche, objetos semi-3D
dibujados, subtítulos palabra a palabra, voz Kokoro em_alex, música y efectos sintetizados con numpy), pero más
rápido: un golpe visual nuevo cada 1-2 s.

Historia: caja de regalo que salta con un pop -> sale un móvil -> «Abra la caja: el cable, sí. ¿Y el cargador? No.»
(bandeja con móvil, cable y un hueco vacío con «?») -> el adaptador cae en el hueco -> adaptador + cable originales
de Apple, 19,99 € -> en Apple 38,00 € (precio del 21/12/2026) -> cable de regalo hasta el 6 de enero -> tarjeta
final con las cajas REALES recortadas y enderezadas sobre el fondo de marca (las mismas de los estáticos,
tools/anuncio_regalo_dic.py: pack_real() y cable_real()), nunca una foto en bruto con su fondo.

Uso:
  TRABAJO=/ruta/temporal python3 video_estrena_iphone.py voz       GUION.json   # voz + tiempos (faster-whisper)
  TRABAJO=...            python3 video_estrena_iphone.py fotos     GUION.json T1 T2 ...   # PNG de prueba
  TRABAJO=...            python3 video_estrena_iphone.py video     GUION.json   # vídeos, portadas, textos, hoja
  TRABAJO=...            python3 video_estrena_iphone.py comprobar GUION.json   # zonas, palabras, voz, sonoridad
  Variables: SALIDA (carpeta de entrega), FECHA_APPLE (fecha del precio de Apple), HOJA (hoja de contactos).

Reglas que cumple por diseño: de usted; solo afirmaciones verificadas (C15 caja sin cargador, C21-C23 precios y
regalo); precio de Apple siempre con su fecha, nunca tachado ni en rojo, sin «antes»; sin plazos ni fechas de
entrega (la única fecha es la del regalo, «hasta el 6 de enero»); sin etiqueta de IA; sin logotipo de Apple
dibujado; textos y visuales clave en x 90-990, y 280-1240 y nada en x>=853 con y>=1152; 2 hilos como máximo.
"""
import json, math, os, re, subprocess, sys, time, functools, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import video_original_generico as V                     # noqa: E402  (piezas comunes: voz, tiempos, dibujo, audio)
import anuncio_regalo_dic as ARD                         # noqa: E402  (recortes reales de las cajas y del cable)
from video_original_generico import (W, H, FPS, S, NOCHE, ORO, ORO_T, ORO_OSC, MARFIL, GRIS, GRIS_CL, TINTA,  # noqa: E402
                                     BARRA_GRIS, alpha, cl, pr, eo, eio, back, lerp, fuente, ancho, Sprite, Lienzo,
                                     a_sprite, compone, mascara, cilindro, registra, brillo_contorno, adaptador,
                                     rollo_cable, check, pregunta, caja_oro, ficha, rotulo, destellos, estrella,
                                     sombra_suave, pastilla_sprite, precio_grande, flota, discontinuo)

REPO = os.path.dirname(HERE)
FECHA_APPLE = os.environ.get('FECHA_APPLE', '21/12/2026')
TRABAJO = os.environ.get('TRABAJO') or os.path.join('/tmp', 'video_estrena_iphone')
SALIDA = os.environ.get('SALIDA') or os.path.join(REPO, 'anuncios', '2026-12', 'navidad-top', 'video-estrena-iphone')
COLA_FINAL = 1.35
XF = 0.14                                  # fundido entre escenas
DECO = os.environ.get('SIN_DECO') != '1'   # polvo dorado de fondo (se apaga para la comprobación de píxeles)
VELOCIDAD = 1.17           # ~1,15 pedido; 1,17 para que el total quede por debajo de 20 s
LEGAL = 'Tienda online independiente, no afiliada a Apple Inc.'
LINEA_FECHA = f'Precio del {FECHA_APPLE} en la web de Apple'


# ================================================================ VOZ
def preparar_guion(g):
    """La voz dice text_voice_tts cuando existe (números y marca escritos como se dicen)."""
    for l in g['voice_lines']:
        l.setdefault('text_voice_display', l['text_voice'])
        if l.get('text_voice_tts'): l['text_voice'] = l['text_voice_tts']
    return g


# Correcciones de fonemas (comprobadas con faster-whisper sin pista del guion, en seco, con la cadena de voz y con la
# música): «caja» con la «a» corta se oía «queja». «Abra la caja» se oía «abre/abro la caja» (y «abre» sería tuteo):
# por eso el guion dice «Abra usted la caja», que se entiende siempre. «No.» suelto se oía «Note»: va en la misma
# frase que «¿Y el cargador?».
FONEMAS = [('kˈaxa', 'kˈaːxa')]


def config_voz():
    V.PRONUNCIA = [('Apple', 'Ápel'), ('iPhone', 'áifon')]
    V.PAUSA_FRASE = {'caja.': 0.05, 'sí.': 0.12, 'Apple:': 0.12}
    V.PAUSA_LINEA = 0.10
    V.PAUSA_ANTES = {'L06_cta': 0.16}
    V.TRABAJO = TRABAJO
    import kokoro_onnx.tokenizer as KT
    if not getattr(KT.Tokenizer.phonemize, '_pillatu', False):
        orig = KT.Tokenizer.phonemize
        def phonemize(self, text, lang='en-us', norm=True):
            f = orig(self, text, lang, norm)
            for a, b in FONEMAS: f = f.replace(a, b)
            return f
        phonemize._pillatu = True
        KT.Tokenizer.phonemize = phonemize


PAUSA_NO = 0.20


def pausa_antes_del_no(trabajo, pausa=PAUSA_NO):
    """QA 21/12: Kokoro dice «¿Y el cargador? No.» de un tirón (unos 30 ms entre «cargador» y «No», con un soplo de
    ruido en medio), y el golpe del «No.» no llegaba a sonar a golpe. Un «No.» sintetizado aparte se oía «Note», así
    que se sigue sintetizando junto y aquí se abre un silencio de `pausa` s en el valle de energía justo antes de la
    /n/ (con el final del soplo apagado en 50 ms). Corre todos los tiempos de voz/lineas.json que van detrás."""
    import soundfile as sf
    p = os.path.join(trabajo, 'voz', 'voz.wav'); pj = os.path.join(trabajo, 'voz', 'lineas.json')
    info = json.load(open(pj)); a, sr = sf.read(p, dtype='float32')
    if a.ndim > 1: a = a[:, 0]
    sitio = None
    for li, l in enumerate(info['lineas']):
        for fi, fr in enumerate(l['frases']):
            if fr['texto'].rstrip().endswith(' No.'): sitio = (li, fi); break
        if sitio: break
    if not sitio: raise SystemExit('pausa_antes_del_no: no encuentro la frase que acaba en «No.»')
    fr = info['lineas'][sitio[0]]['frases'][sitio[1]]
    hop, win = int(0.0025 * sr), int(0.010 * sr)
    i0, i1 = int((fr['fin'] - 0.55) * sr), int((fr['fin'] - 0.20) * sr)
    rms = [(float(np.sqrt(np.mean(a[i:i + win] ** 2))), i + win // 2) for i in range(i0, i1, hop)]
    corte = min(rms)[1]
    print(f'pausa_antes_del_no: corte a {corte / sr:.3f} s (voz), {20 * np.log10(min(rms)[0] + 1e-9):.1f} dBFS, +{pausa:.2f} s')
    r = int(0.050 * sr); f = int(0.004 * sr)
    izq = a[:corte].copy(); der = a[corte:].copy()
    izq[-r:] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, r))).astype(np.float32)
    der[:f] *= np.linspace(0, 1, f, dtype=np.float32)
    sf.write(p, np.concatenate([izq, np.zeros(int(round(pausa * sr)), np.float32), der]), sr, subtype='PCM_24')
    for li, l in enumerate(info['lineas']):
        if li < sitio[0]: continue
        if li > sitio[0]: l['ini'] = round(l['ini'] + pausa, 3)
        l['fin'] = round(l['fin'] + pausa, 3)
        for fi, x in enumerate(l['frases']):
            if li == sitio[0] and fi < sitio[1]: continue
            if li > sitio[0] or fi > sitio[1]: x['ini'] = round(x['ini'] + pausa, 3)
            x['fin'] = round(x['fin'] + pausa, 3)
    info['duracion'] = round(info['duracion'] + pausa, 3)
    info['pausa_antes_del_no'] = {'corte_s': round(corte / sr, 3), 'pausa_s': pausa}
    json.dump(info, open(pj, 'w'), ensure_ascii=False, indent=1)


def afina_fricativas(g, trabajo):
    """QA 21/12: Whisper pone el inicio de las palabras que empiezan por /s/ al final de la /s/ («sí.» salía ~85 ms
    tarde). Para esas palabras se busca, hasta 150 ms antes, dónde empieza el ruido agudo de la /s/ (banda 3,5-7,9 kHz
    por encima de la grave) y el subtítulo se adelanta ahí. Reescribe voz/tiempos.json."""
    pt = os.path.join(trabajo, 'voz', 'tiempos.json'); tj = json.load(open(pt))
    a = V.leer16k(os.path.join(trabajo, 'voz', 'voz.wav')).astype(np.float64); sr = 16000
    X = np.fft.rfft(a); fq = np.fft.rfftfreq(len(a), 1 / sr)
    def banda(lo, hi):
        Y = X.copy(); Y[(fq < lo) | (fq > hi)] = 0; return np.fft.irfft(Y, len(a))
    agudo, grave = banda(3500, 7900), banda(80, 1000)
    n = int(0.005 * sr)
    def db(x, i): return 20 * np.log10(np.sqrt(np.mean(x[i:i + n] ** 2)) + 1e-9)
    cambios = []
    for l, gl in zip(tj['lineas'], g['voice_lines']):
        dichas = dict(V.tokens_linea(gl))
        for k, p in enumerate(l['palabras']):
            voz = V.norm(dichas.get(p['txt'], [p['txt']])[0])
            if not voz.startswith('s'): continue
            t0 = p['t0'] - V.VOZ_OFFSET
            idx = list(range(int((t0 - 0.15) * sr), int((t0 + 0.03) * sr), n))
            pico = max(db(agudo, i) for i in idx)
            nuevo = None
            for j, i in enumerate(idx[:-2]):
                if all(db(agudo, q) > db(grave, q) + 3 and db(agudo, q) > pico - 12 for q in idx[j:j + 3]):
                    nuevo = i / sr; break
            ant = l['palabras'][k - 1]['t0'] if k else -1
            if nuevo is not None and nuevo + V.VOZ_OFFSET < p['t0'] - 0.02 and nuevo + V.VOZ_OFFSET > ant + 0.04:
                cambios.append((p['txt'], p['t0'], round(nuevo + V.VOZ_OFFSET, 3)))
                p['t0'] = round(nuevo + V.VOZ_OFFSET, 3)
    tj['afinado_fricativas'] = cambios
    json.dump(tj, open(pt, 'w'), ensure_ascii=False, indent=1)
    print('afina_fricativas:', cambios)


# ================================================================ SUBTÍTULOS: dónde se parte la línea
# QA 21/12: el reparto voraz de video_original_generico.py partía «cable de regalo hasta el 6 de / enero.» (la fecha
# en dos líneas) y «Con envío gratis, en / pillatumovil.com.». Cuando una página necesita dos líneas, se elige el
# corte más equilibrado que no deje al final de línea una palabra corta («de», «el», «en», «hasta»…) ni un número
# separado de lo que sigue, y se prefiere cortar tras una coma.
_CORTAS = {'de', 'del', 'el', 'la', 'los', 'las', 'en', 'y', 'o', 'un', 'una', 'a', 'al', 'con', 'por', 'para', 'hasta', 'su'}
_envuelve_voraz = V._envuelve


def _envuelve_mejor(textos, f):
    lineas = _envuelve_voraz(textos, f)
    if len(lineas) != 2: return lineas
    n = len(textos); mejor = None
    for k in range(1, n):
        wa, wb = ancho(' '.join(textos[:k]), f), ancho(' '.join(textos[k:]), f)
        if max(wa, wb) > V.CAP_W: continue
        izq = textos[k - 1]
        coste = abs(wa - wb) / V.CAP_W
        if izq.lower().strip('¿¡') in _CORTAS: coste += 2
        if izq.isdigit(): coste += 2
        if izq.endswith((',', ':', ';')): coste -= 0.5
        if mejor is None or coste < mejor[0]: mejor = (coste, k)
    if mejor is None: return lineas
    return [list(range(mejor[1])), list(range(mejor[1], n))]


V._envuelve = _envuelve_mejor


# ================================================================ DIBUJO: utilidades nuevas
def grad_v(h, w, c0, c1, curva=1.0):
    v = (np.linspace(0, 1, max(1, h), dtype=np.float32) ** curva)[:, None, None]
    c = np.array(c0[:3], np.float32) * (1 - v) + np.array(c1[:3], np.float32) * v
    return np.ascontiguousarray(np.broadcast_to(c, (h, w, 3)))


def elipse_pts(cx, cy, rx, ry, rot=0.0, n=72):
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [(cx + rx * math.cos(a) * ca - ry * math.sin(a) * sa, cy + rx * math.cos(a) * sa + ry * math.sin(a) * ca)
            for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def arco_pts(cx, cy, rx, ry, rot, a0, a1, n=18):
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [(cx + rx * math.cos(a) * ca - ry * math.sin(a) * sa, cy + rx * math.cos(a) * sa + ry * math.sin(a) * ca)
            for a in np.linspace(a0, a1, n)]


def pega_hasta(lz, sp, x, y, y_max, a=1.0):
    """Pega el sprite cortado por debajo de y_max (1x): lo que queda dentro de la caja no se ve."""
    filas = int(round(y_max * S - (y * S - sp.ay)))
    if filas <= 0: return
    if filas >= sp.im.height: lz.pega(sp, x, y, a=a); return
    lz.pega(Sprite(sp.im.crop((0, 0, sp.im.width, filas)), sp.ax, sp.ay), x, y, a=a)


class Tela:
    """Lienzo numpy a 2x para construir sprites: origen local (ox, oy) en px 1x dentro del lienzo."""
    def __init__(self, w1, h1, ox, oy):
        self.Wp, self.Hp = int(round(w1 * S)), int(round(h1 * S)); self.ox, self.oy = ox, oy
        self.lz = np.zeros((self.Hp, self.Wp, 3), np.float32); self.al = np.zeros((self.Hp, self.Wp), np.float32)

    def P(self, x, y): return ((x + self.ox) * S, (y + self.oy) * S)

    def poli(self, pts, col, suave=0.7):
        """col: color (r,g,b) o función (h, w) -> array, aplicada a todo el lienzo."""
        m = mascara(self.Wp, self.Hp, lambda d: d.polygon([self.P(x, y) for x, y in pts], fill=255), suave)
        arr = col(self.Hp, self.Wp) if callable(col) else np.full((self.Hp, self.Wp, 3), col[:3], np.float32)
        compone(self.lz, self.al, arr, m, 0, 0)

    def rrect(self, x0, y0, x1, y1, r, col, suave=0.7):
        m = mascara(self.Wp, self.Hp, lambda d: d.rounded_rectangle([*self.P(x0, y0), *self.P(x1, y1)], radius=r * S, fill=255), suave)
        arr = col(self.Hp, self.Wp) if callable(col) else np.full((self.Hp, self.Wp, 3), col[:3], np.float32)
        compone(self.lz, self.al, arr, m, 0, 0)

    def gv(self, y0, y1, c0, c1, curva=1.0):
        """Degradado vertical entre las y locales y0 (c0) e y1 (c1), para todo el ancho."""
        def f(h, w):
            yy = (np.arange(h, dtype=np.float32) / S - self.oy)[:, None, None]
            v = np.clip((yy - y0) / max(1e-3, (y1 - y0)), 0, 1) ** curva
            return np.ascontiguousarray(np.broadcast_to(np.array(c0[:3], np.float32) * (1 - v) + np.array(c1[:3], np.float32) * v, (h, w, 3)))
        return f

    def sprite(self, sombra=None, puntos=None):
        return a_sprite(self.lz, self.al, self.ox * S, self.oy * S, puntos, sombra=sombra)


def cinta_v(t, x0, x1, y0, y1, k=1.0):
    """Cinta dorada vertical (sombreado de cilindro) entre x0 y x1 (locales)."""
    w = int(round((x1 - x0) * S)); h = int(round((y1 - y0) * S))
    if w < 2 or h < 2: return
    col = cilindro(w, h, ORO, lo=0.62, hi=1.08, brillo=0.38, pos=0.34, anch=0.12, vert=(1.06, 0.88))
    m = mascara(w, h, lambda d: d.rectangle([0, 0, w, h], fill=255), 0)
    px, py = int(round((x0 + t.ox) * S)), int(round((y0 + t.oy) * S))
    compone(t.lz, t.al, col, m, px, py)


def oro_grad(t, y0, y1):
    return t.gv(y0, y1, (246, 222, 160), (150, 112, 48))


# ---------------------------------------------------------------- caja de regalo
CAJA_W, CAJA_H, CAJA_D, CAJA_I = 440, 296, 84, 36          # frente, alto, fondo de la boca, entrante
TAPA_X, TAPA_Y0, TAPA_Y1, TAPA_D, TAPA_I = 14, -22, 58, 92, 40


@functools.lru_cache(maxsize=2)
def caja_frente():
    """Frente de la caja (marfil, con cinta dorada). Origen: centro del borde de arriba del frente."""
    w, h = CAJA_W, CAJA_H
    t = Tela(w + 100, h + 80, (w + 100) / 2, 20)
    t.rrect(-w / 2, 0, w / 2, h, 8, t.gv(0, h, (247, 243, 235), (206, 198, 184)))
    # laterales algo más oscuros (volumen)
    for lado in (-1, 1):
        x0 = w / 2 - 34 if lado > 0 else -w / 2
        def f(hh, ww, lado=lado):
            xx = (np.arange(ww, dtype=np.float32) / S - t.ox)[None, :]
            k = np.clip((np.abs(xx) - (w / 2 - 34)) / 34, 0, 1)[..., None]
            base = t.gv(0, h, (247, 243, 235), (206, 198, 184))(hh, ww)
            return base * (1 - 0.10 * k)
        t.rrect(x0, 0, x0 + 34, h, 8, f, 0.7)
    cinta_v(t, -30, 30, 0, h)
    for x in (-30, 30):      # filo de sombra de la cinta
        t.poli([(x - 1.2, 0), (x + 1.2, 0), (x + 1.2, h), (x - 1.2, h)], (150, 118, 60), 0.6)
    t.poli([(-w / 2 + 6, 0), (w / 2 - 6, 0), (w / 2 - 6, 2.5), (-w / 2 + 6, 2.5)], (255, 252, 246), 0.6)
    return registra(('caja_frente',), t.sprite(sombra=(0, 22, 20, 0.75)))


@functools.lru_cache(maxsize=2)
def caja_boca():
    """Boca de la caja abierta (cara de arriba en perspectiva), oscura por dentro. Mismo origen que el frente."""
    w, d, i = CAJA_W, CAJA_D, CAJA_I
    t = Tela(w + 100, d + 60, (w + 100) / 2, d + 30)
    t.poli([(-w / 2, 0), (w / 2, 0), (w / 2 - i, -d), (-w / 2 + i, -d)], (226, 219, 205))      # canto de las paredes
    g = 9
    t.poli([(-w / 2 + g, -1), (w / 2 - g, -1), (w / 2 - i - g * 0.7, -d + g * 0.8), (-w / 2 + i + g * 0.7, -d + g * 0.8)],
           t.gv(-d, 0, (74, 66, 54), (16, 16, 22)))
    return registra(('caja_boca',), t.sprite())


@functools.lru_cache(maxsize=2)
def lazo_grande(e=1.0):
    """Lazo dorado semi-3D (dos lazadas, nudo y dos cintas). Origen: el nudo."""
    t = Tela(300 * e, 220 * e, 150 * e, 110 * e)
    og = oro_grad(t, -70 * e, 10 * e)
    for lado in (-1, 1):
        rot = -lado * 22
        t.poli([(lado * 10 * e, 4 * e), (lado * 62 * e, 82 * e), (lado * 46 * e, 78 * e), (lado * 40 * e, 96 * e), (lado * -6 * e, 14 * e)],
               t.gv(0, 96 * e, (214, 180, 112), (120, 88, 36)))
        t.poli(elipse_pts(lado * 54 * e, -26 * e, 62 * e, 36 * e, rot), og)
        t.poli(elipse_pts(lado * 50 * e, -24 * e, 34 * e, 13 * e, rot), t.gv(-50 * e, 0, (104, 76, 28), (150, 112, 50)))
        pts = arco_pts(lado * 54 * e, -26 * e, 54 * e, 29 * e, rot, 3.75, 5.65)
        m = mascara(t.Wp, t.Hp, lambda dr: dr.line([t.P(x, y) for x, y in pts], fill=255, width=int(5 * e * S)), 2.5)
        compone(t.lz, t.al, np.full((t.Hp, t.Wp, 3), (255, 240, 200), np.float32), m.point(lambda v: int(v * 0.55)), 0, 0)
    t.rrect(-18 * e, -18 * e, 18 * e, 16 * e, 9 * e, t.gv(-18 * e, 16 * e, (250, 230, 176), (170, 130, 60)))
    return registra(('lazo_grande', e), t.sprite(sombra=(0, 6, 6, 0.45)))


@functools.lru_cache(maxsize=2)
def caja_tapa():
    """Tapa con cinta en cruz y lazo. Mismo origen que el frente (cerrada)."""
    w = CAJA_W + 2 * TAPA_X; d, i, y0, y1 = TAPA_D, TAPA_I, TAPA_Y0, TAPA_Y1
    t = Tela(w + 160, d + (y1 - y0) + 260, (w + 160) / 2, -y0 + d + 160)
    # sombra de la tapa sobre el frente
    m = mascara(t.Wp, t.Hp, lambda dr: dr.rectangle([*t.P(-w / 2 + 8, y1 - 6), *t.P(w / 2 - 8, y1 + 10)], fill=255), 9 * S)
    compone(t.lz, t.al, np.full((t.Hp, t.Wp, 3), (40, 34, 26), np.float32), m.point(lambda v: int(v * 0.55)), 0, 0)
    def hw(f): return w / 2 - i * f
    def yy(f): return y0 - d * f
    t.poli([(-hw(0), yy(0)), (hw(0), yy(0)), (hw(1), yy(1)), (-hw(1), yy(1))], t.gv(yy(1), yy(0), (232, 226, 214), (252, 249, 242)))
    t.rrect(-w / 2, y0, w / 2, y1, 7, t.gv(y0, y1, (252, 249, 243), (224, 217, 204)))
    t.poli([(-w / 2 + 6, y0), (w / 2 - 6, y0), (w / 2 - 6, y0 + 2.5), (-w / 2 + 6, y0 + 2.5)], (255, 255, 250), 0.6)
    cinta_v(t, -30, 30, y0, y1)
    k1 = hw(1) / hw(0)
    t.poli([(-30, yy(0)), (30, yy(0)), (30 * k1, yy(1)), (-30 * k1, yy(1))], oro_grad(t, yy(1), yy(0)))
    fa, fb = 0.40, 0.62
    t.poli([(-hw(fa), yy(fa)), (hw(fa), yy(fa)), (hw(fb), yy(fb)), (-hw(fb), yy(fb))], oro_grad(t, yy(fb), yy(fa)))
    sp = t.sprite()
    lz_ = lazo_grande(1.0)
    kx, ky = int(round(t.ox * S - lz_.ax)), int(round((t.oy + yy(0.5) - 8) * S - lz_.ay))
    sp.im.alpha_composite(lz_.im, (kx, ky)); sp.rgb = sp.im.convert('RGB'); sp.a = sp.im.getchannel('A')
    return registra(('caja_tapa',), sp)


def con_sombra(sp, dx, dy, r, op, pad=70):
    """Sprite con sombra suave en un lienzo con margen (la sombra de a_sprite se cortaba en el borde del lienzo y
    dejaba un rectángulo visible alrededor del objeto)."""
    P_ = int(pad * S)
    base = Image.new('RGBA', (sp.im.width + 2 * P_, sp.im.height + 2 * P_), (0, 0, 0, 0))
    al = Image.new('L', base.size, 0); al.paste(sp.a, (P_, P_))
    sh = al.filter(ImageFilter.GaussianBlur(r * S)).point(lambda v: int(v * op))
    capa = Image.new('RGBA', base.size, (2, 4, 10, 0)); capa.putalpha(sh)
    base.alpha_composite(capa, (int(dx * S), int(dy * S)))
    base.alpha_composite(sp.im, (P_, P_))
    return Sprite(base, sp.ax + P_, sp.ay + P_)


@functools.lru_cache(maxsize=8)
def adaptador_s(esc):
    """Adaptador dibujado de video_original_generico.py, con la sombra en un lienzo con margen."""
    return registra(('adap', esc), con_sombra(adaptador(esc, False), 12 * esc / 0.8, 20 * esc / 0.8, 16 * esc / 0.8 + 4, 0.7))


@functools.lru_cache(maxsize=8)
def movil(w=230, h=450):
    """Móvil genérico de frente, sin logotipo ni muesca: marco metálico y pantalla encendida (noche y oro).
    Origen: centro arriba del cuerpo."""
    t = Tela(w + 60, h + 60, (w + 60) / 2, 30)
    r = w * 0.19
    t.rrect(-w / 2, 0, w / 2, h, r, t.gv(0, h, (196, 198, 204), (112, 116, 126)))
    t.rrect(-w / 2 + 3, 3, w / 2 - 3, h - 3, r - 3, (18, 21, 30))
    g = 9
    def pantalla(hh, ww):
        yy = (np.arange(hh, dtype=np.float32) / S - t.oy)[:, None]; xx = (np.arange(ww, dtype=np.float32) / S - t.ox)[None, :]
        v = np.clip(yy / h, 0, 1)[..., None]
        arriba, medio, abajo = np.array([22, 32, 70], np.float32), np.array([70, 52, 92], np.float32), np.array([214, 160, 86], np.float32)
        base = np.where(v < 0.55, arriba + (medio - arriba) * (v / 0.55), medio + (abajo - medio) * np.clip((v - 0.55) / 0.45, 0, 1) ** 1.3)
        base = np.broadcast_to(base, (hh, ww, 3)).copy()
        for (bx, by, br, bi) in ((-0.24 * w, 0.26 * h, 0.22 * w, 0.75), (0.26 * w, 0.48 * h, 0.26 * w, 0.85), (-0.12 * w, 0.70 * h, 0.30 * w, 0.8),
                                 (0.20 * w, 0.86 * h, 0.22 * w, 0.7), (0.05 * w, 0.14 * h, 0.12 * w, 0.6)):
            dd = np.sqrt((xx - bx) ** 2 + (yy - by) ** 2) / br
            base = base + np.array([255, 214, 140], np.float32) * (np.clip(1 - dd, 0, 1) ** 1.6 * bi)[..., None]
        brillo = np.clip(1 - np.abs((xx * 0.6 + yy) - 0.22 * h) / (0.12 * h), 0, 1) * 0.12
        return np.clip(base * (1 - brillo[..., None]) + 255 * brillo[..., None], 0, 255)
    t.rrect(-w / 2 + g, g, w / 2 - g, h - g, r - g, pantalla)
    return registra(('movil', w, h), con_sombra(t.sprite(), 0, 14, 14, 0.6))


@functools.lru_cache(maxsize=4)
def sprite_real(cual, ancho_1x, reflejo=0.12):
    """Recorte REAL (enderezado y con luz pareja, el mismo de los estáticos) como Sprite a 2x con sombra de
    contacto y reflejo suave. cual: 'pack' (las dos cajas) o 'cable' (cable de regalo). Ancla: centro de la base."""
    if cual == 'pack':
        arr, cajas = ARD.pack_real(); apoyos = [(a0, a1) for a0, a1, _ in cajas]
    else:
        arr = ARD.cable_real(); apoyos = [(0.12 * arr.shape[1], 0.88 * arr.shape[1])]; reflejo = 0.0
    Wt = int(round(ancho_1x * S)); esc = Wt / arr.shape[1]; Ht = int(round(arr.shape[0] * esc))
    r = ARD._escalar(arr, Wt, Ht)
    mx, mtop = int(40 * S), int(20 * S); nref = int(Ht * 0.22) if reflejo else 0
    Wc, Hc = Wt + 2 * mx, Ht + mtop + max(nref, int(40 * S)) + int(10 * S)
    img = np.zeros((Hc, Wc, 3), np.float32); al = np.zeros((Hc, Wc), np.float32)
    base_y = mtop + Ht
    # sombra de contacto (oscura, con alfa)
    som = np.zeros((Hc, Wc), np.float32)
    for a0, a1 in apoyos:
        x0, x1 = mx + int(a0 * esc), mx + int(a1 * esc)
        som[base_y - 3:base_y + 3, x0 + int(0.02 * (x1 - x0)):x1 - int(0.02 * (x1 - x0))] = 1
    import cv2
    ancha = cv2.GaussianBlur(som, (0, 0), max(2.0, 0.035 * Wt)); cerca = cv2.GaussianBlur(som, (0, 0), max(1.0, 0.006 * Wt))
    al = np.clip(cerca * 0.75 + ancha * 0.55, 0, 0.85) if cual == 'pack' else np.clip(ancha * 0.5, 0, 0.6)
    img[:] = (2, 4, 10)
    def sobre(rgba, x, y):
        h, w = rgba.shape[:2]; a = rgba[..., 3]
        img[y:y + h, x:x + w] = img[y:y + h, x:x + w] * (1 - a[..., None]) + rgba[..., :3] * a[..., None]
        al[y:y + h, x:x + w] = a + al[y:y + h, x:x + w] * (1 - a)
    if nref:
        ref = r[::-1][:nref].copy()
        ref[..., 3] *= (np.clip(1 - np.arange(nref, dtype=np.float32) / nref, 0, 1) ** 1.8)[:, None] * reflejo
        ref = cv2.GaussianBlur(ref, (0, 0), 1.5)
        sobre(ref, mx, base_y + 2)
    sobre(r, mx, mtop)
    sp = a_sprite(img, al, Wc / 2, base_y)
    sp.p['alto'] = (Ht / S, 0)
    return registra(('real', cual, ancho_1x), sp)


# ---------------------------------------------------------------- fondo festivo
_rng = np.random.default_rng(11)
POLVO = [(_rng.uniform(50, 1030), _rng.uniform(0, H), _rng.uniform(14, 36), _rng.uniform(1.1, 3.4), _rng.uniform(0, 6.28),
          _rng.uniform(4, 14), _rng.uniform(0.16, 0.46)) for _ in range(40)]


def polvo(lz, t, a=1.0):
    """Polvo dorado que cae despacio y titila (decorado; nunca en la columna de iconos)."""
    if not DECO: return
    for x0, y0, v, r, ph, amp, br in POLVO:
        y = (y0 + v * t) % (H + 40) - 20; x = x0 + amp * math.sin(0.6 * t + ph)
        if x >= 840 and y >= 1140: continue
        op = br * (0.55 + 0.45 * math.sin(2.3 * t + ph * 3)) * a
        if op <= 0.02: continue
        if r > 2.8: estrella(lz, x, y, r * 1.9, ORO_T, a=op)
        else: lz.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=alpha(ORO_T, 255 * op))


@functools.lru_cache(maxsize=4)
def _caida_rayos(largo):
    yy, xx = np.mgrid[0:largo + 20, 0:2 * largo].astype(np.float32)
    return np.clip(1 - np.sqrt((xx - largo) ** 2 + (yy - largo) ** 2) / largo, 0, 1) ** 1.3


def rayos(lz, cx, cy, t, a, n=9, largo=520):
    """Rayos de luz dorada en abanico hacia arriba desde (cx, cy); se apagan con la distancia."""
    if a <= 0.01: return
    capa = Image.new('L', (2 * largo, largo + 20), 0); d = ImageDraw.Draw(capa)
    for k in range(n):
        ang = math.radians(-90 + (k - (n - 1) / 2) * 15 + 3 * math.sin(t * 1.3 + k)); an = math.radians(2.6)
        d.polygon([(largo, largo), (largo + largo * math.cos(ang - an), largo + largo * math.sin(ang - an)),
                   (largo + largo * math.cos(ang + an), largo + largo * math.sin(ang + an))], fill=int(90 * a))
    arr = np.asarray(capa.filter(ImageFilter.GaussianBlur(6)), np.float32) * _caida_rayos(largo)
    m = Image.fromarray(arr.astype(np.uint8)).resize((2 * largo * S, (largo + 20) * S), Image.BILINEAR)
    lz.im.paste(Image.new('RGB', m.size, ORO_T[:3]), (int((cx - largo) * S), int((cy - largo) * S)), m)


def boton_web(lz, t, t_pulso, yb=1172, a=1.0):
    """Botón dorado «pillatumovil.com» con flecha; late dos veces en t_pulso."""
    pul = 0.0
    if t >= t_pulso and t - t_pulso < 0.8: pul = 0.06 * abs(math.sin(math.pi * (t - t_pulso) / 0.4))
    fb = fuente('U', 32, 700); wb = ancho('pillatumovil.com', fb) + 110; hb = 62; k = 1 + pul
    lz.rrect(540 - wb / 2 * k, yb - hb / 2 * k, 540 + wb / 2 * k, yb + hb / 2 * k, hb / 2 * k, fill=ORO, a=a)
    lz.texto(540 - 18 * k, yb + 1, 'pillatumovil.com', fuente('U', round(32 * k * 2) / 2, 700), NOCHE, a=a, anchor='mm')
    bote = 5 * abs(math.sin(2 * math.pi * 1.2 * max(0, t - t_pulso))) if t >= t_pulso else 0
    ax_, ay_ = 540 + wb / 2 * k - 40, yb - 8 + bote
    lz.linea([(ax_ - 9, ay_ - 4), (ax_, ay_ + 5), (ax_ + 9, ay_ - 4)], NOCHE, 3.5, a=a)


def sacudida(t, t0, amp=7.0, dur=0.28, f=21):
    if t < t0 or t > t0 + dur: return 0.0, 0.0
    u = (t - t0) / dur; e = amp * (1 - u) ** 2
    return e * math.sin(2 * math.pi * f * (t - t0)), 0.6 * e * math.cos(2 * math.pi * f * 0.83 * (t - t0))


# ================================================================ ESCENAS
def wt(L, txt, n=1):
    """Instante (t0) de la n-ésima palabra del subtítulo con ese texto."""
    k = 0
    for p in L.pal:
        if p['txt'] == txt:
            k += 1
            if k == n: return p['t0']
    raise KeyError(f'{L.id}: no está «{txt}»')


def esc_L01(lz, t, L, M):
    """Gancho: caja de regalo que salta y suelta un móvil. Titular grande palabra a palabra."""
    t_pop = wt(L, 'regalado') + 0.04; t_sube = wt(L, 'iPhone?') - 0.02
    sx, sy = sacudida(t, t_pop, 8, 0.3)
    temb = 0.0 if t >= t_pop else 2.2 * math.sin(2 * math.pi * 9 * t) * eo(pr(t, 0.05, 0.2))      # tiembla antes del pop
    cx, yf = 540 + sx, 838 + sy
    abierta = t >= t_pop
    lz.resplandor(540, 930, 360, 300, ORO, a=0.16)
    if abierta:
        u = t - t_pop
        # tapa: sube girando (delante) y cae a descansar detrás de la caja, a la derecha
        if u < 0.22:
            k = eo(u / 0.22); tx, ty, ang, delante = 110 * k, -175 * k, -14 * k, True
        else:
            k = cl((u - 0.22) / 0.30)
            caida = k ** 2 if k < 1 else 1.0
            rebote = 0.0 if k < 1 else 10 * math.exp(-(u - 0.52) * 10) * abs(math.sin((u - 0.52) * 18))
            tx, ty, ang, delante = lerp(110, 205, k), lerp(-175, 72, caida) - rebote, lerp(-14, -18, k), False
        tapa = caja_tapa()
        rot = Sprite(tapa.im.rotate(ang, resample=Image.BICUBIC, center=(tapa.ax, tapa.ay)), tapa.ax, tapa.ay)
        if not delante: lz.pega(rot, cx + tx, yf + ty)
        lz.resplandor(cx, yf - 40, 300, 220, ORO_T, a=0.75 * math.exp(-u * 2.2) + 0.25)
        rayos(lz, cx, yf - 40, t, a=min(1.0, u * 6) * (0.55 + 0.45 * math.exp(-u * 1.5)), largo=560)
        lz.pega(caja_boca(), cx, yf)
        ts = pr(t, t_sube, 0.48)
        if ts > 0:
            ym = lerp(yf + 40, 548, back(ts, 0.6))
            mv = movil(230, 450)
            lz.resplandor(cx, ym + 120, 230, 200, ORO_T, a=0.35 * eo(ts))
            pega_hasta(lz, mv, cx, ym, yf + CAJA_H - 6)
        lz.pega(caja_frente(), cx, yf)
        if delante: lz.pega(rot, cx + tx, yf + ty)
        destellos(lz, cx, yf - 40, pr(t, t_pop, 0.9), n=16, radio=260, semilla=4)
        destellos(lz, cx, yf - 60, pr(t, t_pop + 0.12, 0.8), n=10, radio=170, semilla=9)
    else:
        lz.pega(caja_frente(), cx + temb, yf)
        salto = 5 * abs(math.sin(2 * math.pi * 4.5 * t)) * eo(pr(t, 0.05, 0.2))
        lz.pega(caja_tapa(), cx + temb, yf - salto)
    # titular palabra a palabra (sustituye al subtítulo pequeño en el gancho)
    # QA 21/12: el «pop» a 1,32x tapaba a las palabras vecinas («¿Lehan», «hanregalado»). Ahora crece como mucho un
    # 12 % (22 px por lado en «regalado») con un espacio entre palabras de 1,6 espacios (25 px): nunca se tocan.
    lineas = [[0, 1, 2], [3, 4]]; ys = [372, 466]
    for li, idx in enumerate(lineas):
        f = fuente('U', 66, 800)
        txts = [L.pal[i]['txt'] for i in idx]; esp = ancho(' ', f) * 1.6
        tot = sum(ancho(x, f) for x in txts) + esp * (len(txts) - 1); x = 540 - tot / 2
        for i, tx in zip(idx, txts):
            w_ = ancho(tx, f); p0 = L.pal[i]['t0']; e = pr(t, p0 - 0.02, 0.2)
            k = lerp(1.12, 1.0, back(e)) if e > 0 else 1.0
            col = ORO_T if tx.startswith('iPhone') else MARFIL
            fa = fuente('U', round(66 * k * 2) / 2, 800)
            lz.texto(x + w_ / 2, ys[li] + 8 * (1 - eo(e)) * (e > 0), tx, fa, col, a=0.30 + 0.70 * eo(e), anchor='mm')
            x += w_ + esp


# ---------------------------------------------------------------- bandeja (L02 y L03)
BAND = (150, 590, 930, 1130)
COMP_MOVIL = (180, 620, 480, 1100)
COMP_CABLE = (510, 620, 900, 850)
COMP_HUECO = (510, 880, 900, 1100)
HUECO_C = (705, 990)
CAM_C = (700, 960)
ESC_ADAP = 0.44
ESC_ADAP_CAE = 0.9
FICHA_NO = ('No viene en la caja', 34)     # QA 21/12: centrada y más grande (era 28 px, x=640); es la afirmación C15


def bandeja(lz, t, k=1.0, dy=0.0, a=1.0, cable_e=1.0, check_e=0.0, hueco='vacio', preg=0.0, preg_y=0.0, preg_x=0.0, adap=None, sx=0.0, sy=0.0):
    """Bandeja de la caja vista desde arriba. k: zoom alrededor de CAM_C. adap: (y, escala_y, alfa) del adaptador."""
    if a <= 0.004: return
    def C(x, y): return CAM_C[0] + (x - CAM_C[0]) * k + sx, CAM_C[1] + (y - CAM_C[1]) * k + dy + sy
    def R(x0, y0, x1, y1): (a0, b0), (a1, b1) = C(x0, y0), C(x1, y1); return a0, b0, a1, b1
    bx, by = C(540, 880)
    som = sombra_suave(760, 520, 30, 0.75); som.key = ('sombra',)
    lz.pega(som, bx, by + 22 * k, a=a, ex=k)
    lz.rrect(*R(*BAND), 40 * k, fill=(24, 29, 44, 255), borde=alpha(MARFIL, 70), grosor=2.5, a=a)
    lz.rrect(*R(BAND[0] + 14, BAND[1] + 14, BAND[2] - 14, BAND[3] - 14), 30 * k, fill=(15, 19, 30, 255), a=a)
    for c in (COMP_MOVIL, COMP_CABLE):
        lz.rrect(*R(*c), 24 * k, fill=(10, 13, 22, 255), borde=(44, 50, 66, 255), grosor=2, a=a)
    # móvil
    lz.pega(movil(200, 400), *C(330, 660), a=a, ex=k)
    # cable
    if cable_e > 0:
        x_, y_ = C(652, 770)
        lz.pega(rollo_cable(0.52), x_, y_, a=a * eo(min(1, cable_e * 2)), ex=k * back(cable_e))
    if check_e > 0:
        x_, y_ = C(866, 654)
        check(lz, x_, y_, 22 * k, a=a * eo(check_e), e=lerp(1.6, 1.0, back(check_e)))
        destellos(lz, x_, y_, check_e if check_e < 1 else 1.0, n=7, radio=70, semilla=2)
    # hueco del adaptador
    x0, y0, x1, y1 = R(*COMP_HUECO)
    if hueco == 'vacio':
        lz.rrect(x0, y0, x1, y1, 24 * k, fill=(10, 13, 22, 255), a=a)
        discontinuo(lz, x0 + 10 * k, y0 + 10 * k, x1 - 10 * k, y1 - 10 * k, ORO, g=2.8, dash=16, hueco=11, a=a * 0.95)
        hx, hy = C(*HUECO_C)
        lz.pega(adaptador_s(ESC_ADAP), hx, hy, a=a * 0.10, ex=k)
    else:
        lz.rrect(x0, y0, x1, y1, 24 * k, fill=(22, 20, 18, 255), a=a)
        hx, hy = C(*HUECO_C)
        lz.resplandor(hx, hy, 230 * k, 150 * k, ORO, a=a * 0.35)
        caja_oro(lz, x0, y0, x1, y1, a=a, r=24 * k)
    if preg > 0:
        hx, hy = C(*HUECO_C)
        pregunta(lz, hx + preg_x, hy + preg_y, 44 * k, a=a * min(1.0, preg * 3), e=back(min(1.0, preg)))
    if adap is not None:          # (escala extra, aplastado vertical, alfa): cae «desde la cámara» al hueco
        ee, ey, aa = adap
        hx, hy = C(*HUECO_C)
        # QA 21/12: se dibuja desde un sprite grande (0,9) y se reduce; ampliar el de 0,44 hasta 2x lo dejaba borroso
        r_ = ESC_ADAP / ESC_ADAP_CAE
        if aa > 0.004: lz.pega(adaptador_s(ESC_ADAP_CAE), hx, hy - 80 * (ee - 1), a=a * aa, ex=k * ee * (2 - ey) ** 0.5 * r_,
                               ey=k * ee * ey * r_)


def esc_L02(lz, t, L, M):
    e = eo(pr(t, L.ini - 0.14, 0.34))
    t_cab = wt(L, 'cable,'); t_si = wt(L, 'sí.'); t_y = wt(L, '¿Y'); t_no = wt(L, 'No.')
    push = eio(pr(t, t_y - 0.05, 0.55)); k = 1 + 0.08 * push
    cable_e = pr(t, t_cab - 0.06, 0.32); check_e = pr(t, t_si, 0.3)
    preg = pr(t, t_y + 0.05, 0.35)
    tau = max(0.0, t - (t_y + 0.05))
    preg_y = -14 * abs(math.sin(2 * math.pi * 1.4 * tau)) * math.exp(-1.2 * tau) if preg > 0 else 0
    sx = 0.0
    if t >= t_no: sx = 9 * math.sin(2 * math.pi * 7 * (t - t_no)) * math.exp(-5 * (t - t_no))
    bandeja(lz, t, k=k * lerp(0.9, 1.0, e), a=e, cable_e=cable_e, check_e=check_e, preg=preg, preg_y=preg_y, preg_x=sx)
    rotulo(lz, 462, [[('¿QUÉ TRAE ', MARFIL), ('LA CAJA?', ORO_T)]], size=46, a=e, dy=10 * (1 - e))
    ne = eo(pr(t, t_no, 0.25))
    if ne > 0:
        ficha(lz, 540 + sx * 0.5, 1186 + 10 * (1 - ne), FICHA_NO[0], FICHA_NO[1], a=ne, icono='equis', wght=700)


def esc_L03(lz, t, L, M):
    t0 = L.ini - 0.08; t_land = t0 + 0.44
    t_sw = wt(L, 'y') - 0.16; t_or = wt(L, 'originales'); t_pr = wt(L, '19,99 €.')
    # --- golpe A: el adaptador cae en el hueco
    sal = eio(pr(t, t_sw, 0.34))
    if sal < 1:
        kb = 1.08 * (1 - 0.14 * sal)
        sx, sy = sacudida(t, t_land, 7, 0.26)
        u = pr(t, t0, 0.44)
        if t < t_land:
            ee = lerp(1.9, 1.0, u ** 2); ey = 1.0; aa = eo(min(1.0, u * 3.5))
        else:
            tau = t - t_land
            ee = 1.0; ey = 1 - 0.12 * math.exp(-tau * 9) * math.cos(2 * math.pi * 3.2 * tau); aa = 1.0
        lleno = t >= t_land
        preg = 1.0 - pr(t, t0, 0.14)
        bandeja(lz, t, k=kb, a=1 - sal, cable_e=1.0, check_e=1.0, hueco='lleno' if lleno else 'vacio', preg=preg if preg < 1 else 1.0,
                adap=(ee, ey, aa if t >= t0 else 0.0), sx=sx, sy=sy)
        # la ficha «No viene en la caja» de L02 sigue hasta que el adaptador cae en el hueco (antes duraba ~0,4 s)
        nc = (1 - eo(pr(t, t_land - 0.06, 0.22))) * (1 - sal)
        if nc > 0.004: ficha(lz, 540, 1186, FICHA_NO[0], FICHA_NO[1], a=nc, icono='equis', wght=700)
        if lleno:
            hx = CAM_C[0] + (HUECO_C[0] - CAM_C[0]) * kb
            hy = CAM_C[1] + (HUECO_C[1] - CAM_C[1]) * kb
            fl = pr(t, t_land, 0.5)
            if fl < 1: lz.resplandor(hx, hy, 300, 220, ORO_T, a=0.7 * (1 - fl) * (1 - sal))
            destellos(lz, hx, hy, pr(t, t_land, 0.8), n=14, radio=210, semilla=6)
            ce = pr(t, t_land + 0.1, 0.3)
            if ce > 0: check(lz, hx + 168, hy - 92, 22, a=eo(ce) * (1 - sal), e=lerp(1.6, 1.0, back(ce)))
        ra = eo(pr(t, t0, 0.25)) * (1 - eo(pr(t, t_sw - 0.05, 0.2)))
        rotulo(lz, 462, [[('LA ', MARFIL), ('SOLUCIÓN', ORO_T)]], size=50, a=ra, dy=10 * (1 - eo(pr(t, t0, 0.25))))
    # --- golpe B: adaptador + cable, «originales de Apple» y precio
    he = eo(pr(t, t_sw + 0.06, 0.32))
    if he <= 0: return
    baja = eio(pr(t, t_pr - 0.22, 0.4))
    yb = lerp(800, 948, baja); eb = lerp(1.0, 0.74, baja)
    sx, sy = sacudida(t, t_pr + 0.02, 8, 0.3)
    kin = lerp(0.86, 1.0, back(pr(t, t_sw + 0.06, 0.4)))
    ad = adaptador_s(0.66); rc = rollo_cable(0.66)
    xa = lerp(300, 330, baja); xc = lerp(770, 740, baja)
    oe = eo(pr(t, t_or, 0.3))
    lz.resplandor(540, yb, 380 * eb, 230 * eb, ORO, a=(0.12 + 0.18 * oe) * he)
    if oe > 0:
        lz.pega(brillo_contorno(ad.key, ORO[:3], 9, 1.4), xa + sx, yb + sy + flota(t, 0.3, 2.5), a=0.75 * oe * he, ex=eb * kin)
        lz.pega(brillo_contorno(rc.key, ORO[:3], 9, 1.4), xc + sx, yb + sy + flota(t, 1.4, 2.5), a=0.75 * oe * he, ex=eb * kin)
    lz.pega(ad, xa + sx, yb + sy + flota(t, 0.3, 2.5), a=he, ex=eb * kin)
    lz.pega(rc, xc + sx, yb + sy + flota(t, 1.4, 2.5), a=he, ex=eb * kin)
    me = pr(t, t_sw + 0.2, 0.25)
    if me > 0: lz.texto(540 + sx, yb + 6 + sy, '+', fuente('U', 76 * back(me) * eb, 700), ORO_T, a=eo(me) * he, anchor='mm')
    # rótulo del golpe B, fuera antes del precio
    rb = he * (1 - eo(pr(t, t_pr - 0.3, 0.18)))
    rotulo(lz, 462, [[('ADAPTADOR ', MARFIL), ('20 W', ORO_T), (' + CABLE', MARFIL)]], size=46, a=rb, dy=10 * (1 - he))
    # sello «ORIGINALES DE APPLE»
    st = pr(t, t_or - 0.02, 0.26)
    if st > 0:
        y_st = lerp(1012, 1128, baja)
        sp = pastilla_sprite('ORIGINALES DE APPLE', 30, 'U', 800, ORO[:3] + (255,), NOCHE[:3] + (255,))
        kst = lerp(1.5, 1.0, back(st))
        lz.pega(sp, 540 + sx, y_st - 26 * kst + 26 + sy, a=eo(min(1.0, st * 1.5)), ex=kst)
        destellos(lz, 540, y_st + 20, pr(t, t_or, 0.7), n=10, radio=230, semilla=8)
    # precio
    pe = pr(t, t_pr, 0.28)
    if pe > 0:
        fl = pr(t, t_pr, 0.45)
        if fl < 1: lz.resplandor(540, 600, 480, 220, ORO_T, a=0.5 * (1 - fl))
        brillo = pr(t, t_pr + 0.35, 0.6) if t < t_pr + 1.0 else -1
        precio_grande(lz, 540 + sx, 596 + sy, '19,99 €', 150, a=eo(pe), esc=lerp(1.4, 1.0, back(pe)), brillo=brillo)
        lz.texto(540, 706, 'el pack · adaptador + cable', fuente('A', 32, 600), MARFIL, a=eo(pr(t, t_pr + 0.25, 0.3)), anchor='mm')
        destellos(lz, 540, 600, pr(t, t_pr, 0.9), n=18, radio=330, semilla=12)


def esc_L04(lz, t, L, M):
    e = eo(pr(t, L.ini - 0.14, 0.32)); t_38 = wt(L, '38,00 €.')
    rotulo(lz, 462, [[('¿Y EN ', MARFIL), ('APPLE?', ORO_T)]], size=50, a=e, dy=10 * (1 - e))
    x0, wmax, hb = 150, 780, 86
    fl = fuente('A', 30, 600)
    lz.texto(x0, 606, 'En la web de Apple · adaptador + cable', fl, GRIS_CL, a=e, anchor='ls')
    ga = eo(pr(t, L.ini - 0.05, 0.4))
    lz.rrect(x0, 628, x0 + max(hb, wmax * ga), 628 + hb, hb / 2, fill=BARRA_GRIS, a=e)
    te = pr(t, t_38, 0.22)
    if te > 0:
        lz.texto(x0 + wmax - 34, 628 + hb / 2 + 2, '38,00 €', fuente('U', round(46 * lerp(1.25, 1, back(te)) * 2) / 2, 700), MARFIL,
                 a=eo(te), anchor='rm')
    lz.texto(x0, 790, 'En pillatumovil · el pack', fl, ORO_T, a=e, anchor='ls')
    ge = eo(pr(t, t_38 + 0.25, 0.5))
    wo = wmax * 19.99 / 38.0 * ge
    if wo > 2:
        lz.rrect(x0, 812, x0 + max(hb, wo), 812 + hb, hb / 2, fill=ORO, a=e)
        lz.texto(x0 + max(hb, wo) + 22, 812 + hb / 2 + 2, '19,99 €', fuente('U', 46, 800), ORO_T, a=e * eo(ge), anchor='lm')
    ce = pr(t, t_38 + 0.5, 0.28)
    if ce > 0:
        sp = pastilla_sprite('18,01 € menos que en Apple', 34, 'U', 800, ORO[:3] + (255,), NOCHE[:3] + (255,))
        lz.pega(sp, 540, 1060 + 16 * (1 - eo(ce)), a=eo(ce), ex=lerp(1.3, 1.0, back(ce)))
        destellos(lz, 540, 1090, pr(t, t_38 + 0.55, 0.7), n=10, radio=260, semilla=14)
    # fecha siempre con el precio de Apple (desde el primer fotograma), y encima de los destellos (QA 21/12: las
    # estrellitas pasaban por encima de la fecha y de la letra pequeña)
    lz.texto(540, 958, LINEA_FECHA, fuente('A', 30, 500), GRIS_CL, a=e, anchor='mm')
    lz.texto(540, 998, 'Adaptador 19,00 € + cable 19,00 €, se venden por separado', fuente('A', 27, 500), GRIS_CL, a=e, anchor='mm')


def esc_L05(lz, t, L, M):
    e = eo(pr(t, L.ini - 0.14, 0.32)); t_cab = wt(L, 'cable'); t_reg = wt(L, 'regalo'); t_has = wt(L, 'hasta')
    rotulo(lz, 462, [[('CON ', MARFIL), ('2 O 3 PACKS', ORO_T)]], size=46, a=e, dy=10 * (1 - e))
    ent = back(pr(t, L.ini - 0.12, 0.5))
    xf = lerp(660, 540, ent)
    lz.resplandor(540, 800, 330, 240, ORO, a=0.18 * e)
    cab = sprite_real('cable', 440)
    yb = 990 + flota(t, 0.5, 2.5)
    lz.pega(cab, xf, yb, a=e)
    le = pr(t, L.ini + 0.18, 0.3)
    if le > 0:
        lz.pega(lazo_grande(1.0), xf - 150, 680, a=eo(min(1.0, le * 2)), ex=lerp(0.2, 0.62, back(le)))
    te = pr(t, t_cab - 0.05, 0.4)
    if te > 0:
        tau = max(0, t - (t_cab - 0.05))
        ang = 6 * math.exp(-2.6 * tau) * math.cos(2 * math.pi * 1.4 * tau)
        sp = pastilla_sprite('CABLE DE REGALO', 36, 'U', 800, ORO[:3] + (255,), NOCHE[:3] + (255,))
        rot = sp.im.rotate(ang, resample=Image.BICUBIC, center=(sp.ax, sp.ay))
        # QA 21/12: 16 px más abajo; al balancearse casi tocaba el rótulo «CON 2 O 3 PACKS»
        lz.pega(Sprite(rot, sp.ax, sp.ay), 540, lerp(536, 556, eo(te)), a=eo(min(1.0, te * 1.6)))
    destellos(lz, 540, 600, pr(t, t_reg, 0.8), n=14, radio=300, semilla=5)
    he = eo(pr(t, t_has, 0.28))
    ficha(lz, 540, 1052 + 10 * (1 - he), 'Hasta el 6 de enero', 36, a=he, wght=700)
    f = fuente('A', 27, 500)
    lz.texto(540, 1114, '1 cable por pedido de 2 o 3 packs', f, GRIS_CL, a=he, anchor='mm')
    lz.texto(540, 1150, '2 packs: 33,99 € · 3 packs: 45,99 €', f, GRIS_CL, a=he, anchor='mm')


def esc_L06(lz, t, L, M):
    t0 = L.ini - 0.12; t_web = wt(L, 'pillatumovil.com.')
    def en(dt, d=0.35): return eo(pr(t, t0 + dt, d))
    fin_voz = M.fin_voz
    le = eo(pr(t, fin_voz + 0.55, 0.4))
    if le > 0: lz.pega(V.logo(330), 540, 358 + 8 * (1 - le), a=le)
    a = en(0.0, 0.45)
    lz.resplandor(540, 720, 420, 260, ORO, a=0.24 * a)
    pk = sprite_real('pack', 600)
    lz.pega(pk, 540, 890 + 24 * (1 - a), a=a, ex=lerp(0.94, 1.0, a))
    destellos(lz, 540, 700, pr(t, t0 + 0.1, 0.9), n=14, radio=330, semilla=21)
    pa = pr(t, t0 + 0.15, 0.35)
    f_p = fuente('U', 92, 800); wp = ancho('19,99 €', f_p)
    f_s = fuente('A', 30, 700); f_s2 = fuente('A', 26, 500)
    ws = max(ancho('el pack · envío gratis', f_s), ancho('adaptador + cable originales', f_s2))
    x0 = 540 - (wp + 22 + ws) / 2
    precio_grande(lz, x0 + wp / 2, 968, '19,99 €', 92, a=eo(pa), esc=lerp(1.15, 1.0, back(pa)), brillo=pr(t, t0 + 0.6, 0.7) if t < t0 + 1.3 else -1)
    lz.texto(x0 + wp + 22, 953, 'el pack · envío gratis', f_s, MARFIL, a=eo(pa), anchor='lm')
    lz.texto(x0 + wp + 22, 988, 'adaptador + cable originales', f_s2, GRIS_CL, a=eo(pa), anchor='lm')
    fa = fuente('A', 29, 500)
    txt = f'En Apple, adaptador + cable: 38,00 € (precio del {FECHA_APPLE})'
    if ancho(txt, fa) <= 880:
        lz.texto(540, 1044, txt, fa, GRIS_CL, a=en(0.25), anchor='mm'); yg = 1102
    else:
        lz.texto(540, 1034, 'En Apple, adaptador + cable: 38,00 €', fa, GRIS_CL, a=en(0.25), anchor='mm')
        lz.texto(540, 1068, f'(precio del {FECHA_APPLE})', fa, GRIS_CL, a=en(0.25), anchor='mm'); yg = 1112
    ficha(lz, 540, yg, 'Cable de regalo con 2 o 3 packs · hasta el 6 de enero', 27, a=en(0.35), wght=600)
    boton_web(lz, t, t_web, yb=1172 if yg < 1110 else 1176, a=en(0.45))
    lz.texto(540, 1226, LEGAL, fuente('A', 25, 500), GRIS, a=en(0.5), anchor='mm')


ESCENAS = [esc_L01, esc_L02, esc_L03, esc_L04, esc_L05, esc_L06]


# ================================================================ MONTAJE
class Montaje:
    def __init__(self, g):
        self.g = g
        self.ls, self.T = V.carga_tiempos(TRABAJO)
        self.fin_voz = self.ls[-1].fin
        self.dur = round(self.fin_voz + COLA_FINAL, 2)
        self.cortes = V.cortes_escena(self.ls)
        self.pags = V.paginas_subtitulos(self.ls[1:], self.fin_voz)     # el gancho lleva su titular grande
        # QA 21/12: el último subtítulo seguía hasta fin_voz + 0,75 s y el logo entra a fin_voz + 0,55 s en el mismo
        # sitio: se pisaban. Ahora el subtítulo se ha ido del todo a fin_voz + 0,45 s.
        self.pags[-1]['fin'] = min(self.pags[-1]['fin'], self.fin_voz + 0.15)
        self.bg = V.fondo_base()
        self.nf = int(round(self.dur * FPS))

    def escena(self, i, t):
        lz = Lienzo(self.bg)
        polvo(lz, t)
        ESCENAS[i](lz, t, self.ls[i], self)
        return lz

    def fotograma(self, t, subt=True):
        i = max(k for k, c in enumerate(self.cortes) if c <= t)
        lz = self.escena(i, t)
        if i > 0 and t - self.cortes[i] < XF:
            prev = self.escena(i - 1, t)
            lz.im = Image.blend(prev.im, lz.im, eio((t - self.cortes[i]) / XF))
            lz.d = ImageDraw.Draw(lz.im, 'RGBA')
        if subt: V.subtitulos(lz, t, self.pags)
        return lz.final()


def fotos_prueba(g, tiempos, carpeta):
    M = Montaje(g); os.makedirs(carpeta, exist_ok=True); rutas = []
    for tt in tiempos:
        t0 = time.time(); im = M.fotograma(float(tt))
        p = os.path.join(carpeta, f'f_{float(tt):06.2f}.png'); im.save(p); rutas.append(p)
        print(f'{tt}: {time.time() - t0:.2f} s -> {p}')
    return rutas


# ================================================================ AUDIO
SR = V.SR


def _campanilla(f, d=0.9, dec=4.5):
    n = int(d * SR); t = np.arange(n, dtype=np.float32) / SR
    v = (np.sin(2 * np.pi * f * t) + 0.42 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 9)
         + 0.20 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 16)) * np.exp(-t * dec)
    return v * V._env(n, 0.002, 0.04)


def _cascabeles(d=0.09, seed=0, fuerza=1.0):
    n = int(d * SR); t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(seed)
    y = V._filtro_fft(V._ruido(n, seed), lo=5200, hi=11000) * np.exp(-t * 55)
    for _ in range(4):
        f = rng.uniform(5200, 9400); y += 0.25 * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * rng.uniform(35, 70))
    return y * fuerza


def musica_navidad(dur, marcas):
    """Base festiva a 116 ppm en Re: D-Bm-G-A, campanillas en arpegio, cascabeles, bajo y pulso suaves.
    Se recoge (silencio breve) justo antes del precio y vuelve con un brillo de campanas."""
    n = int(dur * SR); bpm = 116; beat = 60 / bpm; bar = 4 * beat
    prog = [[50, 54, 57, 62], [47, 54, 59, 62], [43, 50, 55, 59], [45, 52, 57, 61]]
    pad = np.zeros((n, 2), np.float32); bajo = np.zeros(n, np.float32); camp = np.zeros((n, 2), np.float32)
    casc = np.zeros((n, 2), np.float32); perc = np.zeros(n, np.float32)
    rng = np.random.default_rng(3)
    nb = int(math.ceil(dur / bar)) + 1
    for b in range(nb):
        ac = prog[b % 4]; t0 = b * bar; i0 = int(t0 * SR); i1 = min(n, int((t0 + bar + 0.8) * SR)); m = i1 - i0
        if m <= 0: break
        tt = np.arange(m, dtype=np.float32) / SR; e = V._env(m, 0.25, 0.8)
        for j, nota in enumerate(ac):
            for det, pan in ((-0.06, 0.3), (0.06, 0.7)):
                f = V.midi(nota + 12 + det); ph = rng.uniform(0, 6.28)
                v = (np.sin(2 * np.pi * f * tt + ph) + 0.3 * np.sin(4 * np.pi * f * tt + ph)) * e
                pad[i0:i1, 0] += v * (1 - pan); pad[i0:i1, 1] += v * pan
        for k_, off in enumerate((0, 2 * beat, 3.5 * beat)):
            j0 = int((t0 + off) * SR); L_ = min(n - j0, int(0.6 * SR))
            if L_ <= 0: continue
            t2 = np.arange(L_, dtype=np.float32) / SR; fb = V.midi(ac[0] - 12)
            bajo[j0:j0 + L_] += (np.sin(2 * np.pi * fb * t2) + 0.25 * np.sin(4 * np.pi * fb * t2)) * np.exp(-t2 * 5) * (1.0 if k_ == 0 else 0.7)
        patron = [0, 1, 2, 3, 2, 1, 3, 2]
        for s in range(8):
            ts = t0 + s * beat / 2
            if ts >= dur: break
            nota = ac[patron[s]] + 24 + (12 if s == 3 else 0)
            v = _campanilla(V.midi(nota), 0.7, 5.5) * (0.9 if s % 2 == 0 else 0.6)
            j0 = int(ts * SR); L_ = min(n - j0, len(v)); pan = 0.35 + 0.3 * (s % 2)
            camp[j0:j0 + L_, 0] += v[:L_] * (1 - pan); camp[j0:j0 + L_, 1] += v[:L_] * pan
        for s in range(16):
            ts = t0 + s * beat / 4
            if ts >= dur: break
            fz = (1.0 if s % 4 == 2 else 0.55 if s % 2 == 0 else 0.35)
            v = _cascabeles(0.09, seed=b * 16 + s, fuerza=fz)
            j0 = int(ts * SR); L_ = min(n - j0, len(v)); pan = 0.62 if s % 2 else 0.4
            casc[j0:j0 + L_, 0] += v[:L_] * (1 - pan); casc[j0:j0 + L_, 1] += v[:L_] * pan
        for q in range(4):
            j0 = int((t0 + q * beat) * SR); L_ = min(n - j0, int(0.22 * SR))
            if L_ <= 0: continue
            t2 = np.arange(L_, dtype=np.float32) / SR; f = 55 + 40 * np.exp(-t2 * 35)
            perc[j0:j0 + L_] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t2 * 18) * (1.0 if q % 2 == 0 else 0.6)
            if q % 2 == 1:
                Ls = min(n - j0, int(0.12 * SR)); t3 = np.arange(Ls, dtype=np.float32) / SR
                perc[j0:j0 + Ls] += 0.35 * V._filtro_fft(V._ruido(Ls, 50 + b * 4 + q), lo=1500, hi=6000) * np.exp(-t3 * 32)
    pad = V._filtro_fft(pad, lo=120, hi=2400); bajo = V._filtro_fft(bajo, hi=220); camp = V._filtro_fft(camp, lo=500)
    mix = pad * 0.10 + (bajo * 0.26)[:, None] + camp * 0.21 + casc * 0.14 + (perc * 0.20)[:, None]
    # recogida antes del precio y brillo al volver
    tp = marcas.get('precio')
    if tp:
        gan = np.ones(n, np.float32); a0, a1 = int((tp - 0.42) * SR), int((tp - 0.02) * SR)
        if 0 < a0 < a1 < n:
            gan[a0:a1] = np.linspace(1, 0.15, a1 - a0); gan[a1:a1 + int(0.05 * SR)] = np.linspace(0.15, 1, len(gan[a1:a1 + int(0.05 * SR)]))
        mix *= gan[:, None]
        for j, nota in enumerate([86, 90, 93, 98]):
            v = _campanilla(V.midi(nota), 1.4, 2.6) * 0.12
            j0 = int((tp + j * 0.06) * SR); L_ = min(n - j0, len(v))
            if L_ > 0: mix[j0:j0 + L_, j % 2] += v[:L_]
    for j, nota in enumerate([81, 86, 90, 93, 98]):         # brillo de arranque con el gancho
        v = _campanilla(V.midi(nota), 1.0, 3.5) * 0.09
        j0 = int((0.02 + j * 0.05) * SR); L_ = min(n - j0, len(v)); mix[j0:j0 + L_, j % 2] += v[:L_]
    mix = V._reverb(mix, 1.8, 0.24)
    return mix * V._env(n, 0.01, 0.9)[:, None]


def sfx_pop():
    n = int(0.5 * SR); t = np.arange(n, dtype=np.float32) / SR
    f = 160 + 700 * np.exp(-t * 60)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22) + 0.5 * V._filtro_fft(V._ruido(n, 31), lo=800, hi=6000) * np.exp(-t * 70)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1)


def sfx_pop_s():
    n = int(0.16 * SR); t = np.arange(n, dtype=np.float32) / SR
    f = 380 + 900 * np.exp(-t * 80)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 40)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1)


def sfx_brillo():
    n = int(1.2 * SR); y = np.zeros((n, 2), np.float32)
    for j, nota in enumerate([93, 97, 100, 105, 109]):
        v = _campanilla(V.midi(nota), 0.9, 6); j0 = int(j * 0.035 * SR); L_ = min(n - j0, len(v))
        y[j0:j0 + L_, j % 2] += v[:L_]; y[j0:j0 + L_, (j + 1) % 2] += 0.4 * v[:L_]
    return y / (np.abs(y).max() + 1e-9)


def sfx_boing():
    n = int(0.35 * SR); t = np.arange(n, dtype=np.float32) / SR
    f = 330 * (1 + 0.45 * np.exp(-t * 7) * np.sin(2 * np.pi * 11 * t)) + 120 * t
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * V._env(n, 0.005, 0.05)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y, y], 1)


def sfx_cascabeleo(d=0.5):
    n = int(d * SR); y = np.zeros(n, np.float32)
    for k in range(10):
        v = _cascabeles(0.09, 300 + k, 1 - k / 12); j0 = int(k * d / 10 * SR); L_ = min(n - j0, len(v)); y[j0:j0 + L_] += v[:L_]
    y /= np.abs(y).max() + 1e-9
    return np.stack([y * 0.8, y], 1)


def sfx_boton():
    """Clic + golpe corto. QA 21/12: el golpe se cortaba en seco a los 60 ms (escalón = chasquido a 16,78 s);
    ahora se apaga con una rampa de 25 ms."""
    n = int(0.06 * SR); g = V.sfx_thump()[:n].copy()
    r = int(0.025 * SR); g[-r:] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, r)))[:, None]
    return V.sfx_click(1900, 0.06, 11) + 0.6 * g


def banco_sfx():
    return {'whoosh': V.sfx_whoosh(0.36, 300, 3500, 1), 'whoosh_s': V.sfx_whoosh(0.26, 500, 2600, 3), 'tick': V.sfx_click(3800, 0.035, 5),
            'click_seco': V.sfx_click(1700, 0.04, 8), 'thump': V.sfx_thump(), 'campana': V.sfx_campana((81, 88)),
            'campana_suave': V.sfx_campana((88,), d=0.9), 'subida': V.sfx_subida(0.42), 'pop': sfx_pop(), 'pop_s': sfx_pop_s(),
            'brillo': sfx_brillo(), 'boing': sfx_boing(), 'cascabeleo': sfx_cascabeleo(), 'boton': sfx_boton()}


def eventos_sfx(ls):
    L = {l.id[:3]: l for l in ls}; ev = []
    def add(t, s, g): ev.append((max(0.0, t), s, g))
    l = L['L01']; add(0.12, 'tick', 0.05); add(0.27, 'tick', 0.05); w = lambda x, n=1: wt(l, x, n)
    add(w('regalado') + 0.04, 'pop', 0.24); add(w('regalado') + 0.05, 'brillo', 0.09)
    add(w('regalado') + 0.06, 'cascabeleo', 0.06); add(w('iPhone?') - 0.04, 'subida', 0.06); add(w('iPhone?') + 0.42, 'campana_suave', 0.05)
    l = L['L02']; w = lambda x, n=1: wt(l, x, n)
    add(l.ini - 0.14, 'whoosh', 0.10); add(w('cable,') - 0.04, 'pop_s', 0.11); add(w('sí.'), 'tick', 0.10)
    add(w('¿Y') - 0.05, 'whoosh_s', 0.05); add(w('¿Y') + 0.06, 'boing', 0.06); add(w('No.'), 'thump', 0.16); add(w('No.') + 0.02, 'click_seco', 0.08)
    l = L['L03']; w = lambda x, n=1: wt(l, x, n); t0 = l.ini - 0.08
    add(t0, 'whoosh_s', 0.07); add(t0 + 0.44, 'thump', 0.26); add(t0 + 0.45, 'brillo', 0.09)
    add(w('y') - 0.16, 'whoosh', 0.10); add(w('y') + 0.06, 'tick', 0.07); add(w('originales') - 0.02, 'pop_s', 0.10); add(w('originales'), 'campana_suave', 0.06)
    add(w('19,99 €.') - 0.44, 'subida', 0.06); add(w('19,99 €.') + 0.01, 'thump', 0.26); add(w('19,99 €.') + 0.02, 'campana', 0.11)
    l = L['L04']; w = lambda x, n=1: wt(l, x, n)
    add(l.ini - 0.14, 'whoosh_s', 0.08); add(w('38,00 €.'), 'tick', 0.09); add(w('38,00 €.') + 0.25, 'subida', 0.04)
    add(w('38,00 €.') + 0.5, 'pop_s', 0.10); add(w('38,00 €.') + 0.53, 'brillo', 0.06)
    l = L['L05']; w = lambda x, n=1: wt(l, x, n)
    add(l.ini - 0.14, 'whoosh', 0.10); add(l.ini + 0.18, 'pop_s', 0.09); add(w('cable') - 0.05, 'cascabeleo', 0.07)
    add(w('regalo'), 'campana', 0.09); add(w('hasta'), 'tick', 0.08)
    l = L['L06']; w = lambda x, n=1: wt(l, x, n)
    add(l.ini - 0.14, 'whoosh_s', 0.09); add(l.ini, 'brillo', 0.06); add(w('pillatumovil.com.'), 'boton', 0.12)
    return ev


def hacer_audio(M, carpeta):
    """Voz + música (ducking) + efectos -> master a -14 LUFS, pico real <= -1,5 dBTP."""
    os.makedirs(carpeta, exist_ok=True)
    dur = M.dur; n = int(dur * SR)
    voz = V.leer_wav48(os.path.join(TRABAJO, 'voz', 'voz.wav'))
    pista_voz = np.zeros((n, 2), np.float32); j0 = int(V.VOZ_OFFSET * SR)
    L_ = min(len(voz), n - j0); pista_voz[j0:j0 + L_] = voz[:L_]
    mus = musica_navidad(dur, {'precio': wt(M.T['L03'], '19,99 €.')})
    p_m = os.path.join(carpeta, 'musica_cruda.wav'); V.escribir_wav(p_m, mus)
    i_m, _, _ = V.medir(p_m); mus *= 10 ** ((-20.0 - i_m) / 20)
    env = np.sqrt(np.convolve(pista_voz[:, 0] ** 2, np.ones(int(0.04 * SR)) / int(0.04 * SR), 'same'))
    act = np.clip(env / 0.02, 0, 1).astype(np.float32)
    g = np.zeros(n, np.float32); y = 0.0
    at, re_ = 1 - math.exp(-1 / (0.03 * SR)), 1 - math.exp(-1 / (0.30 * SR)); blk = 240
    for i in range(0, n, blk):
        v = act[i:i + blk].max(); coef = 1 - (1 - (at if v > y else re_)) ** blk
        y = y + (v - y) * coef; g[i:i + blk] = y
    mus_d = mus * (1 - 0.45 * g)[:, None]
    V.escribir_wav(os.path.join(carpeta, 'musica.wav'), mus_d)
    banco = banco_sfx(); fx = np.zeros((n, 2), np.float32)
    for t, nombre, gan in eventos_sfx(M.ls):
        s_ = banco[nombre]; k0 = int(t * SR); L2 = min(len(s_), n - k0)
        if L2 > 0: fx[k0:k0 + L2] += s_[:L2] * gan
    V.escribir_wav(os.path.join(carpeta, 'efectos.wav'), fx)
    p_mix = os.path.join(carpeta, 'mezcla.wav'); V.escribir_wav(p_mix, pista_voz + mus_d + fx)
    i0, _, _ = V.medir(p_mix); gan = 10 ** ((-14.0 - i0) / 20)
    p_fin = os.path.join(carpeta, 'master.wav')
    for _ in range(4):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-i', p_mix, '-af',
                        f'volume={gan:.5f},alimiter=limit=0.75:attack=3:release=60:level=false,'
                        f'afade=t=out:st={dur - 0.45:.3f}:d=0.45', '-c:a', 'pcm_s24le', p_fin], check=True)
        i1, tp1, lra = V.medir(p_fin)
        if abs(i1 + 14) <= 0.3 and tp1 <= -1.5: break
        gan *= 10 ** ((-14.0 - i1) / 20)
    print(f'audio: {i1:.1f} LUFS, pico real {tp1:.1f} dBTP, LRA {lra:.1f}')
    return p_fin, (i1, tp1, lra)


# ================================================================ VÍDEO
Y_4x5 = 90        # recorte 4:5: y 90-1440


def _trabajador(g, f0, f1, destino):
    M = Montaje(g)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', *V.X264, '-threads', '1', destino]
    p_ = subprocess.Popen(cmd, stdin=subprocess.PIPE); t0 = time.time()
    for k in range(f0, f1):
        p_.stdin.write(M.fotograma(k / FPS).tobytes())
        if (k - f0) % 90 == 0: print(f'  [{os.path.basename(destino)}] {k - f0}/{f1 - f0} ({time.time() - t0:.0f} s)', flush=True)
    p_.stdin.close(); p_.wait()


def hacer_video(g, trabajadores=2):
    import multiprocessing as mp
    M = Montaje(g); os.makedirs(TRABAJO, exist_ok=True); os.makedirs(SALIDA, exist_ok=True)
    print(f'vídeo: {M.dur:.2f} s, {M.nf} fotogramas')
    trozos = np.linspace(0, M.nf, trabajadores + 1).astype(int)
    segs = [os.path.join(TRABAJO, f'seg{k}.mp4') for k in range(trabajadores)]
    ps = [mp.get_context('fork').Process(target=_trabajador, args=(g, trozos[k], trozos[k + 1], segs[k])) for k in range(trabajadores)]
    for p_ in ps: p_.start()
    for p_ in ps: p_.join()
    master, medida = hacer_audio(M, os.path.join(TRABAJO, 'audio'))
    lista = os.path.join(TRABAJO, 'lista.txt'); open(lista, 'w').write(''.join(f"file '{s_}'\n" for s_ in segs))
    v916 = os.path.join(SALIDA, 'anuncio_9x16.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-f', 'concat', '-safe', '0', '-i', lista, '-i', master,
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                    '-movflags', '+faststart', '-shortest', v916], check=True)
    v45 = os.path.join(SALIDA, 'anuncio_4x5.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', v916, '-vf', f'crop=1080:1350:0:{Y_4x5}', *V.X264[:6],
                    '-crf', '16', *V.X264[8:], '-threads', '2', '-c:a', 'copy', '-movflags', '+faststart', v45], check=True)
    return M, v916, v45, medida


def momento_portada(M):
    L = M.T['L01']
    return min(M.cortes[1] - 0.04, wt(L, 'iPhone?') + 0.52)


def portadas(M):
    t = momento_portada(M); im = M.fotograma(t)
    p1 = os.path.join(SALIDA, 'portada_9x16.jpg'); im.save(p1, quality=93, subsampling=0)
    p2 = os.path.join(SALIDA, 'portada_4x5.jpg'); im.crop((0, Y_4x5, W, Y_4x5 + 1350)).save(p2, quality=93, subsampling=0)
    return p1, p2, t


def coma(x, d=1): return f'{x:.{d}f}'.replace('.', ',')


def textos(g, M):
    mt = g['meta_texts']
    L = ['# Textos — «¿Le han regalado un iPhone?»', '',
         f'Vídeos: `anuncio_9x16.mp4` (Reels/Historias, también TikTok) y `anuncio_4x5.mp4` (feed). Duración {coma(M.dur)} s.',
         f'Portadas: `portada_9x16.jpg` y `portada_4x5.jpg`.', '',
         '## Calendario', '',
         '- **Activar el 25/12/2026 a las 00:00 y parar el 06/01/2027 a las 23:59** (hora peninsular).',
         '- El vídeo anuncia el cable de regalo «hasta el 6 de enero»: a partir del 07/01/2027 no puede seguir activo.',
         '- No promete plazos de envío ni días concretos. Si alguien pregunta en comentarios, no dar fechas que no se puedan cumplir.',
         f'- Precio de Apple comprobado en apple.com/es el {FECHA_APPLE} (adaptador MD3J4ZM/A 19,00 €; cable MW493ZM/A 19,00 €; cable MUQ93ZM/A 19,00 €). '
         'Volver a mirarlo el mismo día de activar y una vez por semana: si cambia, pausar y rehacer el vídeo con la fecha nueva.', '',
         '## Meta: texto principal', '', '```', mt['primary_text_1'], '```', '',
         '## Meta: texto principal corto (alternativa)', '', '```', mt['primary_text_2_corto'], '```', '',
         '## Meta: titulares', ''] + [f'{i + 1}. `{h}`' for i, h in enumerate(mt['headlines'])] + [
         '', '## Meta: descripción', '', f"`{mt['description']}`", '',
         f"Botón: **{mt['cta_button']}**. Enlace solo en el campo de URL: `{mt['link_field_only_not_in_text']}`", '',
         '## Instagram / TikTok: texto de la publicación', '', '```', mt['social_caption'], '', ' '.join(mt['hashtags']), '```', '',
         '## Notas', '',
         '- Voz sintetizada en local (Kokoro TTS, voz em_alex). El vídeo no lleva ningún rótulo sobre cómo se ha hecho; la casilla '
         'de contenido generado o alterado de Meta/TikTok la decide el dueño.',
         '- Música y efectos generados por código (sin derechos de terceros): se puede subir con su propio audio en TikTok.',
         '- Las cajas y el cable que se ven son los recortes reales de las fotos del dueño (los mismos de los estáticos), '
         'enderezados y sobre el fondo de marca; el resto (caja de regalo, móvil, adaptador, cable) está dibujado, sin logotipos.',
         '- Pendiente del dueño: qué cable se regala en un pedido que mezcla USB-C y Lightning; el vídeo dice solo «cable de regalo».', '']
    p = os.path.join(SALIDA, 'textos.md'); open(p, 'w').write('\n'.join(L)); return p


def guion_md(g, M):
    L = ['# Guion — «¿Le han regalado un iPhone?»', '',
         f'Reel 9:16 y 4:5, {coma(M.dur)} s, para el 25/12/2026 - 06/01/2027. Generado por `tools/video_estrena_iphone.py` '
         f'({time.strftime("%d/%m/%Y")}).', '',
         f'Voz: Kokoro em_alex, velocidad {coma(VELOCIDAD, 2)}, de usted. Subtítulos palabra a palabra (el gancho lleva titular grande).', '',
         '| # | Tiempo | Voz (lo que se dice) | Subtítulo | Qué se ve | Afirmaciones |', '|---|---|---|---|---|---|']
    for i, (l, Ld) in enumerate(zip(g['voice_lines'], M.ls)):
        fin = M.cortes[i + 1] if i + 1 < len(M.cortes) else M.dur
        L.append(f"| {i + 1} | {coma(M.cortes[i])}-{coma(fin)} s | {l.get('text_voice_display', l['text_voice'])} | {' '.join(l['caption_words'])} | {l['visual']} | "
                 f"{', '.join(l.get('claim_ids', [])) or 'gancho'} |")
    L += ['', 'Pronunciación en la voz: «iPhone» = «áifon», «Apple» = «Ápel», «pillatumovil.com» = la marca y «punto com». '
          'Fonemas retocados para que se entienda «Abra usted la caja» («caja» con la «a» larga; comprobado con faster-whisper). '
          f'Silencio de {coma(PAUSA_NO, 2)} s entre «¿Y el cargador?» y «No.» (Kokoro lo decía todo pegado).', '',
          '## Afirmaciones y fuentes', '',
          '- C15: los iPhone ya no incluyen adaptador de corriente en la caja (support.apple.com/es-es/120548 y especificaciones '
          '«Contenido de la caja» de apple.com/es: iPhone + cable de carga USB-C).',
          f'- C21: en apple.com/es, adaptador USB-C de 20 W (MD3J4ZM/A) 19,00 € y cable (MW493ZM/A o MUQ93ZM/A) 19,00 €: '
          f'38,00 € por separado. Comprobado el {FECHA_APPLE} (sin cambios desde el 19/12/2026). En pantalla siempre con '
          f'«precio del {FECHA_APPLE}», sin tachar y sin rojo.',
          '- C22/C23 (datos propios): 1 pack 19,99 €; 2 packs 33,99 €; 3 packs 45,99 €; nuevos, originales y en caja sellada; '
          'hasta el 06/01/2027 a las 23:59, 1 cable de regalo por pedido de 2 o 3 packs; envío gratis. '
          '18,01 € = 38,00 € − 19,99 €.', '',
          '## Lo que no dice (a propósito)', '',
          '- Ningún plazo de envío ni día de recepción. La única fecha es la del regalo (hasta el 6 de enero).',
          '- Ninguna comparación con otras tiendas ni marcas: solo con el precio de Apple, con su fecha.',
          '- Nada sobre lo que llevan dentro los cables ni certificaciones; nada que no esté en claims.json.',
          '- Sin logotipo de Apple dibujado (solo el impreso en las cajas reales) y sin rótulos sobre cómo se ha hecho el vídeo.', '']
    p = os.path.join(SALIDA, 'guion.md'); open(p, 'w').write('\n'.join(L)); return p


# ================================================================ COMPROBACIONES
PROHIBIDAS = V.PROHIBIDAS + [r'\bllega', r'hecho con', r'\bentrega']


def comprobar(g, cada=2):
    """Cajas de todo lo dibujado (textos, formas y sprites) contra la zona segura, y palabras prohibidas."""
    M = Montaje(g)
    cajas = []; textos_ = set(); estado = {'t': 0.0}
    o_texto, o_rrect, o_circ, o_pega, o_res = Lienzo.texto, Lienzo.rrect, Lienzo.circulo, Lienzo.pega, Lienzo.resplandor
    bbox_cache = {}
    def resplandor(self, *a_, **k_):
        estado['halo'] = True
        try: return o_res(self, *a_, **k_)
        finally: estado['halo'] = False
    def texto(self, x, y, txt, f, col, a=1.0, anchor='la'):
        if a > 0.05 and txt.strip():
            l, t_, r, b = self.d.textbbox((x * S, y * S), txt, font=f, anchor=anchor)
            cajas.append((estado['t'], 'texto', txt, l / S, t_ / S, r / S, b / S)); textos_.add(txt)
        return o_texto(self, x, y, txt, f, col, a, anchor)
    def rrect(self, x0, y0, x1, y1, r, fill=None, borde=None, grosor=0, a=1.0):
        if a > 0.05: cajas.append((estado['t'], 'forma', '', x0, y0, x1, y1))
        return o_rrect(self, x0, y0, x1, y1, r, fill, borde, grosor, a)
    def circulo(self, x, y, r, fill=None, borde=None, grosor=0, a=1.0):
        if a > 0.05: cajas.append((estado['t'], 'forma', '', x - r, y - r, x + r, y + r))
        return o_circ(self, x, y, r, fill, borde, grosor, a)
    def pega(self, sp, x, y, a=1.0, ex=1.0, ey=None):
        clave = getattr(sp, 'key', None) or ('sprite',)
        if a > 0.3 and not estado.get('halo') and clave[0] not in ('sombra',):
            c_ = bbox_cache.get(id(sp))
            if c_ is None or c_[0] is not sp:
                c_ = (sp, sp.a.point(lambda v: 255 if v > 96 else 0).getbbox()); bbox_cache[id(sp)] = c_
            bb = c_[1]
            if bb:
                ey_ = ex if ey is None else ey
                cajas.append((estado['t'], 'sprite', str(clave[0]), x + (bb[0] - sp.ax) * ex / S, y + (bb[1] - sp.ay) * ey_ / S,
                              x + (bb[2] - sp.ax) * ex / S, y + (bb[3] - sp.ay) * ey_ / S))
        return o_pega(self, sp, x, y, a, ex, ey)
    Lienzo.texto, Lienzo.rrect, Lienzo.circulo, Lienzo.pega, Lienzo.resplandor = texto, rrect, circulo, pega, resplandor
    try:
        for k in range(0, M.nf, cada):
            estado['t'] = k / FPS; M.fotograma(k / FPS)
    finally:
        Lienzo.texto, Lienzo.rrect, Lienzo.circulo, Lienzo.pega, Lienzo.resplandor = o_texto, o_rrect, o_circ, o_pega, o_res
    fuera = []
    for t, tipo, txt, x0, y0, x1, y1 in cajas:
        if x0 < 89.5 or x1 > 990.5 or y0 < 279.5 or y1 > 1240.5 or (x1 > 853 and y1 > 1152):
            fuera.append((round(t, 2), tipo, txt, round(x0), round(y0), round(x1), round(y1)))
    voz = ' '.join(l['text_voice'] + ' ' + l.get('text_voice_display', '') for l in g['voice_lines'])
    mt = g['meta_texts']
    meta = '\n'.join([mt['primary_text_1'], mt['primary_text_2_corto'], mt['description'], mt['social_caption'], *mt['headlines']])
    extra = ''
    for p in ('textos.md', 'guion.md'):
        if os.path.exists(os.path.join(SALIDA, p)): extra += open(os.path.join(SALIDA, p)).read()
    todo = '\n'.join(sorted(textos_)) + '\n' + voz + '\n' + meta
    todo = todo.replace('Pilla tu móvil', 'pillatumovil')          # la marca dicha en voz alta, no es tuteo
    prohib = {pat: re.findall(pat, todo, flags=0 if pat == r'\bIA\b' else re.I) for pat in PROHIBIDAS}
    prohib = {k: v for k, v in prohib.items() if v}
    # en los .md se permiten las frases que explican lo que NO se dice; se informa aparte
    prohib_md = {pat: re.findall(pat, extra, flags=0 if pat == r'\bIA\b' else re.I) for pat in PROHIBIDAS}
    prohib_md = {k: v for k, v in prohib_md.items() if v}
    return {'cajas_revisadas': len(cajas), 'fuera_de_zona': fuera, 'prohibidas_pantalla_voz_anuncio': prohib,
            'en_md_revisar_contexto': prohib_md, 'textos_en_pantalla': sorted(textos_)}


def comprobar_pixeles(g, cada=6):
    """Con el polvo de fondo apagado: píxeles que cambian respecto al fondo fuera de la zona segura."""
    global DECO
    DECO = False
    M = Montaje(g); bg = np.asarray(M.bg.reduce(S), np.int16)
    zona = np.zeros((H, W), bool); zona[280:1241, 90:991] = True; zona[1152:, 853:] = False
    peores = []
    for k in range(0, M.nf, cada):
        im = np.asarray(M.fotograma(k / FPS), np.int16)
        dif = np.abs(im - bg).max(2) > 40
        fuera = dif & ~zona
        n_ = int(fuera.sum())
        if n_:
            ys, xs = np.nonzero(fuera)
            peores.append((round(k / FPS, 2), n_, int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())))
    DECO = True
    return peores


if __name__ == '__main__':
    orden, guion = sys.argv[1], sys.argv[2]
    G = preparar_guion(json.load(open(guion, encoding='utf8')))
    config_voz()
    if orden in ('voz', 'todo'):
        V.hacer_voz(G, TRABAJO, vel=VELOCIDAD); pausa_antes_del_no(TRABAJO); V.hacer_tiempos(G, TRABAJO)
        afina_fricativas(G, TRABAJO)
    if orden == 'fotos':
        fotos_prueba(G, sys.argv[3:], os.environ.get('PRUEBAS', os.path.join(TRABAJO, 'pruebas')))
    if orden in ('video', 'todo'):
        t0 = time.time()
        M, v916, v45, medida = hacer_video(G)
        p1, p2, tp = portadas(M)
        textos(G, M); guion_md(G, M)
        hoja = os.environ.get('HOJA', os.path.join(TRABAJO, 'hoja.png'))
        V.hoja_contactos(v916, hoja)
        print(f'listo en {time.time() - t0:.0f} s: {v916}, {v45}, {p1}, {p2} (portada t={tp:.2f} s), hoja {hoja}')
    if orden == 'comprobar':
        r = comprobar(G)
        r['pixeles_fuera_de_zona'] = comprobar_pixeles(G)
        v = os.path.join(SALIDA, 'anuncio_9x16.mp4')
        r['subtitulos'] = V.comprobar_subtitulos(TRABAJO, v)
        r['audio_master'] = V.medir(v)
        json.dump(r, open(os.path.join(TRABAJO, 'comprobacion.json'), 'w'), ensure_ascii=False, indent=1)
        print(json.dumps({k: v_ for k, v_ in r.items() if k != 'textos_en_pantalla'}, ensure_ascii=False, indent=1)[:8000])
