"""Vídeo de diciembre con dependienta (08/12/2026): rótulos fotograma a fotograma sobre el montaje limpio.

Uso (desde pillatumovil/anuncios/2026-11/video-persona, después de montaje_dependienta_dic.sh):
  python3 ../../../tools/video_dependienta_dic.py clip-dependienta-dic-4k.mp4 ../../../tools/fuentes SALIDA.mp4
  opciones: --k 2 (4K nativo; 1 = 1080x1920)   --d4 0.08 (adelanto de la voz del plano 4 que se usó en el montaje)
            --apple 08/12/2026 (día en que se comprobó el precio de Apple)   --crf 16 --preset medium --hilos 3
            --fotos 0,117,300 (solo esos fotogramas, en JPG 1080x1920 dentro de la carpeta SALIDA)   --guias (con zonas de Meta)
            --sello-web (12/12: el sello del regalo lleva debajo «pillatumovil.com» y «tienda online», a 26 px como
              «con 2 o 3 packs», para que se lean en el móvil; crece 72 px y en el plano 1 sube 22 px, para no acercarse
              a los subtítulos)
            --envio 'Envío gratis · tienda online' (12/12: la línea del envío de la tarjeta final; sin ella, la de siempre)

Qué hace (revisión profesional del 08/12, cambios 2-7, 9-11):
- El cable de regalo se ve desde el primer fotograma: sello a la derecha de la cabeza, en la pared (planos 1, 2a, 2b y
  4 abierto). En el plano 5 crece a tarjeta en la misma columna, y en el cierre va en la pastilla.
- Todo el texto queda dentro de lo que se ve en Reels, Historias, el inicio y el recorte 4:5: x 100-980, y 297-1151
  (coordenadas 1080x1920).
- Precio: tira de una línea sobre el neón desenfocado en el plano 3; tarjeta pequeña junto a la cara en el 3b.
- Subtítulos con el mismo estilo (Unbounded 800 blanco con borde negro) a 58 px, bajo la barbilla en cada plano y
  con los tiempos de la voz. No hay subtítulo donde una tarjeta ya dice lo mismo (planos 3, 3b y 5).
- Los cambios van fotograma a fotograma: nada se sale a otro plano. Fundido cruzado de 6 fotogramas a la tarjeta
  final (sin negro), que se acerca despacio un 2,5 %. Acercamiento lento del 6 % en el plano 2b.
- Nunca pone «Vídeo hecho con IA»: la casilla de IA de Meta la marca el dueño.
"""
import argparse, os, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument('clip'); ap.add_argument('fuentes'); ap.add_argument('salida')
ap.add_argument('--k', type=int, default=2)
ap.add_argument('--d4', type=float, default=0.08)
ap.add_argument('--apple', default='08/12/2026')
ap.add_argument('--fotos', default='')
ap.add_argument('--guias', action='store_true')
ap.add_argument('--sello-web', action='store_true')
ap.add_argument('--envio', default='Envío gratis · llega en 24-48 h laborables')
ap.add_argument('--crf', default=None); ap.add_argument('--preset', default='medium'); ap.add_argument('--hilos', default='3')
a = ap.parse_args()
cv2.setNumThreads(2)
K = a.k; W, H, FPS = 1080 * K, 1920 * K, 24
N_VIVO, N_TOTAL = 727, 791                      # 30,292 s de vídeo + tarjeta final hasta 32,958 s
NOCHE, ORO, MARFIL, BLANCO = (11, 15, 26), (214, 180, 112), (244, 241, 234), (255, 255, 255)

# planos (fotogramas, inclusivos): cortes en 117/166/283/358/433/497/584/694
PLANOS = [('1', 0, 116), ('2a', 117, 165), ('2b', 166, 282), ('3', 283, 357), ('3b', 358, 432),
          ('4a', 433, 496), ('4c', 497, 583), ('5', 584, 693), ('6', 694, N_VIVO - 1)]
def plano(n): return next(p for p, i, f in PLANOS if i <= n <= f)

# subtítulos: texto del guion y fotogramas (inclusivos), medidos sobre la voz del montaje
SUBS = [('¿Su iPhone vino', 0, 25), ('sin cargador?', 26, 54), ('Normal,', 55, 76), ('Apple ya no lo pone.', 77, 116),
        ('Aquí tiene los dos:', 117, 152), ('adaptador', 153, 165), ('de 20 W', 166, 191), ('y cable,', 192, 213),
        ('originales de Apple,', 214, 246), ('en su caja sin abrir.', 247, 282)]
SUBS += ([('Compramos', 433, 441), ('por cantidad', 442, 464), ('y ganamos menos.', 465, 496),
          ('Envío gratis', 502, 525), ('en 24-48 h laborables.', 526, 583)] if a.d4 >= 0.04 else
         [('Compramos', 433, 443), ('por cantidad', 444, 466), ('y ganamos menos.', 467, 496),
          ('Envío gratis', 504, 527), ('en 24-48 h laborables.', 528, 583)])
SUBS += [('Toque «Comprar».', 701, 720)]          # la voz va del 705 al 720; no se cruza con el botón del cierre
Y_SUB = {'1': 852, '2a': 852, '2b': 742, '4a': 902, '4c': 1068, '6': 1068}
Y_SELLO = {'1': 588, '2a': 462, '2b': 318, '4a': 520}      # sello del regalo, x 720-980
if a.sello_web: Y_SELLO['1'] = 566                           # 256 px de alto: acaba en 822; las letras del subtítulo, en 862
X_SELLO = 720


# ---- dibujo (todo en coordenadas 1080x1920). z() pasa a píxeles de salida; zd() a píxeles de dibujo: las capas se
#      dibujan al doble (SS) y se reducen promediando, para que esquinas, bordes y el icono salgan suaves en 4K.
SS = 2; E = K * SS
def z(v): return v * K
def zd(v): return v * E
def unb(t, w=700):
    f = ImageFont.truetype(f'{a.fuentes}/Unbounded.ttf', round(t * E)); f.set_variation_by_axes([w]); return f
def arc(t, w=600):
    f = ImageFont.truetype(f'{a.fuentes}/Archivo.ttf', round(t * E)); f.set_variation_by_axes([w, 100]); return f
def lienzo(): im = Image.new('RGBA', (1080 * E, 1920 * E), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def reducir(im): return im.convert('RGBa').resize((W, H), Image.BOX)       # premultiplicado: sin halos en los bordes
def ctext(d, cx, y, t, f, col, **kw): d.text((zd(cx) - d.textlength(t, font=f) / 2, zd(y)), t, font=f, fill=col, **kw)
def caja(d, x0, y0, x1, y1, r, fondo, borde=None):
    d.rounded_rectangle((zd(x0), zd(y0), zd(x1), zd(y1)), radius=zd(r), fill=fondo,
                        outline=borde, width=max(1, round(zd(2))) if borde else 0)

def icono(d, x, y, s, col, fondo):
    """Regalo en una rejilla de 40: tapa, caja (con una raya del fondo entre las dos), cinta central y lazo."""
    k = zd(s) / 40; X, Y = zd(x), zd(y)
    R = lambda p, q, r, t: (X + p * k, Y + q * k, X + r * k, Y + t * k)
    d.rounded_rectangle(R(1, 11, 39, 19), radius=2 * k, fill=col)
    d.rounded_rectangle(R(4, 21, 36, 39), radius=2 * k, fill=col)
    d.rectangle(R(17.5, 11, 22.5, 39), fill=fondo)
    d.ellipse(R(8, 1, 20, 12), outline=col, width=max(2, round(3.2 * k)))
    d.ellipse(R(20, 1, 32, 12), outline=col, width=max(2, round(3.2 * k)))

def capa(im):
    """PIL RGBA al tamaño de dibujo -> recorte al tamaño de salida (rgb premultiplicado, alfa, x, y)."""
    im = reducir(im); bb = im.getbbox(); x0, y0, x1, y1 = bb
    arr = np.asarray(im.crop(bb), dtype=np.float32) / 255.0
    return arr[..., :3] * 255.0, arr[..., 3:], x0, y0

def pegar(fr, c, dy=0):
    rgb, al, x, y = c; y += dy; h, w = al.shape[:2]
    sub = fr[y:y + h, x:x + w].astype(np.float32)
    fr[y:y + h, x:x + w] = np.clip(sub * (1 - al) + rgb + 0.5, 0, 255).astype(np.uint8)

def c_sello():                                  # opaco: con alfa 240 se transparentaba el borde de la balda
    im, d = lienzo(); x0, y0 = X_SELLO, 0; cx = x0 + 130
    caja(d, x0, y0, x0 + 260, y0 + (256 if a.sello_web else 184), 28, NOCHE + (255,), ORO + (255,))
    icono(d, cx - 18, y0 + 16, 36, ORO + (255,), NOCHE + (255,))
    ctext(d, cx, y0 + 52, 'Cable de', unb(40), ORO)
    ctext(d, cx, y0 + 94, 'regalo', unb(40), ORO)
    ctext(d, cx, y0 + 140, 'con 2 o 3 packs', arc(26, 700), MARFIL)
    if a.sello_web:                             # la marca y «tienda online» desde el fotograma 0 (la tienda del vídeo es IA)
        d.line((zd(x0 + 40), zd(y0 + 180), zd(x0 + 220), zd(y0 + 180)), fill=ORO + (255,), width=round(zd(1.5)))
        ctext(d, cx, y0 + 188, 'pillatumovil.com', arc(26, 700), MARFIL)     # 205 px de ancho; letras del 192 al 216
        ctext(d, cx, y0 + 219, 'tienda online', arc(26, 700), ORO)           # letras del 223 al 242; 14 px hasta el borde
    return capa(im)

def c_tira():                                   # plano 3: tira del precio sobre el neón desenfocado
    im, d = lienzo()
    caja(d, 120, 300, 960, 420, 36, NOCHE + (245,))
    d.text((zd(152), zd(291)), '19,99 €', font=unb(100), fill=ORO)
    d.text((zd(640), zd(322)), 'En Apple, 38,00 €', font=arc(27, 600), fill=MARFIL)
    d.text((zd(640), zd(358)), f'precio del {a.apple}', font=arc(27, 600), fill=MARFIL)
    return capa(im)

def c_precio_lado():                            # plano 3b: tarjeta pequeña junto a la cara
    im, d = lienzo(); cx = 843
    caja(d, 706, 470, 980, 666, 28, NOCHE + (245,))
    ctext(d, cx, 490, '19,99 €', unb(50), ORO)
    ctext(d, cx, 572, 'En Apple, 38,00 €', arc(27, 600), MARFIL)
    ctext(d, cx, 610, f'precio del {a.apple}', arc(24, 500), MARFIL)
    return capa(im)

def c_regalo():                                 # plano 5: el sello crece a tarjeta en la misma columna
    im, d = lienzo(); cx = 805
    caja(d, 630, 465, 980, 816, 32, NOCHE + (245,), ORO + (255,))
    icono(d, cx - 21, 485, 42, ORO + (255,), NOCHE + (245,))
    ctext(d, cx, 533, 'Cable de', unb(50), ORO)
    ctext(d, cx, 587, 'regalo', unb(50), ORO)
    ctext(d, cx, 657, 'con 2 packs · 33,99 €', arc(30, 700), MARFIL)
    ctext(d, cx, 695, 'o 3 packs · 45,99 €', arc(30, 700), MARFIL)
    ctext(d, cx, 739, 'del mismo tipo que su pack', arc(24, 600), MARFIL)
    ctext(d, cx, 771, 'hasta el 6 de enero', arc(26, 700), ORO)
    return capa(im)

def c_sub(txt, y):
    """Palabra a palabra, con 8 px más entre palabras: con el borde de 6 px, las palabras se juntaban."""
    im, d = lienzo(); t = 58; pal = txt.split(' ')
    while True:
        f = unb(t, 800); esp = d.textlength(' ', font=f) + zd(8)
        ancho = sum(d.textlength(p, font=f) for p in pal) + esp * (len(pal) - 1)
        if ancho + zd(12) <= zd(846) or t <= 44: break
        t -= 2
    x = zd(540) - ancho / 2
    for p in pal:
        d.text((x, zd(y)), p, font=f, fill=BLANCO, stroke_width=round(zd(6)), stroke_fill=(0, 0, 0))
        x += d.textlength(p, font=f) + esp
    return capa(im)

def cierre(ult):
    """Tarjeta final sobre el último fotograma desenfocado; todo en x 100-980, y 310-1140."""
    bg = Image.fromarray(ult).filter(ImageFilter.GaussianBlur(z(6)))
    bg = np.asarray(Image.blend(bg, Image.new('RGB', bg.size, NOCHE), .55), np.float32)
    bg += np.random.default_rng(0).normal(0, 0.8, (H, W, 1))                 # grano fino: sin escalones en lo oscuro
    bg = Image.fromarray(np.clip(bg + .5, 0, 255).astype(np.uint8)).convert('RGBA')
    im, d = lienzo()
    ctext(d, 540, 296, 'pillatumovil', unb(84), MARFIL)
    ctext(d, 540, 436, 'Cargador 20 W + cable · originales de Apple', arc(34, 600), MARFIL)
    ctext(d, 540, 522, '19,99 €', unb(170), ORO)
    ctext(d, 540, 742, f'En Apple, 38,00 € (precio del {a.apple})', arc(30, 500), MARFIL)
    caja(d, 110, 822, 970, 902, 40, MARFIL)                                   # mismo ancho que el botón
    t = 'Cable de regalo con 2 o 3 packs · hasta el 6 de enero'; f = arc(30, 800)
    gw = zd(34) + zd(14) + d.textlength(t, font=f); gx = (zd(1080) - gw) / 2
    icono(d, gx / E, 845, 34, NOCHE, MARFIL)
    d.text((gx + zd(34) + zd(14), zd(842)), t, font=f, fill=NOCHE)
    ctext(d, 540, 942, a.envio, arc(34, 700), MARFIL)
    caja(d, 110, 1030, 970, 1140, 55, ORO)
    ctext(d, 540, 1062, 'pillatumovil.com  →', unb(46), NOCHE)
    bg.alpha_composite(reducir(im).convert('RGBA'))
    return np.asarray(bg.convert('RGB')).copy()

SELLO, TIRA, PRECIO_LADO, REGALO = c_sello(), c_tira(), c_precio_lado(), c_regalo()
SUB_CAPAS = [(c_sub(t, Y_SUB[plano(i)]), i, f) for t, i, f in SUBS]
for t, i, f in SUBS: assert plano(i) == plano(f), f'el subtítulo «{t}» cruza un corte'


# ---- tratamientos de imagen
def suave(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def acercar(fr, s, cx, cy):
    M = np.array([[s, 0, (1 - s) * z(cx)], [0, s, (1 - s) * z(cy)]], np.float64)
    return cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

Y_NEON, Y_NEON_FIN = round(z(380)), round(z(440))
MASCARA_NEON = np.clip((Y_NEON_FIN - np.arange(Y_NEON_FIN, dtype=np.float32)) / (Y_NEON_FIN - Y_NEON), 0, 1)[:, None, None]
def neon_desenfocado(fr):
    """Plano 3: la pared y el neón (con la «a» mal hecha) desenfocados, como el fondo de los otros primeros planos."""
    zona = fr[:Y_NEON_FIN].astype(np.float32)
    bl = cv2.GaussianBlur(zona, (0, 0), z(14)) * 0.92
    fr[:Y_NEON_FIN] = np.clip(zona * (1 - MASCARA_NEON) + bl * MASCARA_NEON + .5, 0, 255).astype(np.uint8)

def sin_sombra_p(fr):
    """Plano 3: la sombra del palo de la «p» del neón asomaba bajo la tira como una mancha; se tapa con la pared de al lado."""
    x0, x1, y0, y1, dx = z(140), z(190), z(421), z(500), z(50)
    yy = np.linspace(0, 1, y1 - y0)[:, None]; xx = np.linspace(0, 1, x1 - x0)[None, :]
    m = (np.clip(np.minimum(xx, 1 - xx) / .25, 0, 1) * np.clip((1 - yy) / .25, 0, 1))[..., None]
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - m) + fr[y0:y1, x0 + dx:x1 + dx] * m + .5).astype(np.uint8)

def componer(fr, n):
    p = plano(n)
    if p == '2b': fr = acercar(fr, 1 + 0.06 * (n - 166) / (282 - 166), 540, 865)
    if p == '3': neon_desenfocado(fr); sin_sombra_p(fr); pegar(fr, TIRA)
    if p == '3b': pegar(fr, PRECIO_LADO)
    if p == '5': pegar(fr, REGALO)
    if p in Y_SELLO: pegar(fr, SELLO, round(z(Y_SELLO[p])))
    for c, i, f in SUB_CAPAS:
        if i <= n <= f: pegar(fr, c)
    return fr

N_FUNDIDO = 721                                  # 721-726: fundido cruzado; 727-790: solo la tarjeta
def tarjeta(CARD, n):
    u = min(1.0, max(0.0, (n - N_FUNDIDO) / (N_TOTAL - 1 - N_FUNDIDO)))
    s = 1 + 0.025 * (0.5 * suave(u) + 0.5 * u)
    return acercar(CARD, s, 540, 960)

def guias(fr):
    im = Image.fromarray(fr); d = ImageDraw.Draw(im)
    for y in (269, 1248): d.line([(0, z(y)), (W, z(y))], fill=(255, 0, 0), width=round(z(3)))
    d.rectangle((z(853), z(1152), W, H), outline=(255, 128, 0), width=round(z(3)))
    return np.asarray(im).copy()


# ---- lectura y escritura (BT.709 en las dos puntas, redondeo exacto: la imagen no cambia de color)
def lector():
    vf = f'scale={W}:{H}:flags=lanczos+accurate_rnd+full_chroma_int:in_color_matrix=bt709:in_range=tv,format=rgb24'
    return subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-threads', '2', '-i', a.clip, '-vf', vf,
                             '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
def leer(pr):
    b = pr.stdout.read(W * H * 3)
    return np.frombuffer(b, np.uint8).reshape(H, W, 3).copy() if len(b) == W * H * 3 else None

fotos = sorted(int(v) for v in a.fotos.split(',')) if a.fotos else []
if fotos: os.makedirs(a.salida, exist_ok=True)
enc = None if fotos else subprocess.Popen(
    ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
     '-i', '-', '-i', a.clip, '-map', '0:v', '-map', '1:a',
     '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p',
     '-c:v', 'libx264', '-preset', a.preset, '-crf', a.crf or ('16' if K > 1 else '18'), '-threads', a.hilos,
     '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
     '-c:a', 'copy', '-t', f'{N_TOTAL / FPS:.4f}', '-movflags', '+faststart', a.salida], stdin=subprocess.PIPE)

def salida(fr, n):
    if fotos:
        if n in fotos:
            im = Image.fromarray(guias(fr) if a.guias else fr)
            im.resize((1080, 1920), Image.LANCZOS).save(f'{a.salida}/n{n:03d}.jpg', quality=92)
    else: enc.stdin.write(fr.tobytes())

pr = lector(); CARD = None; vivos = []
for n in range(N_VIVO):
    fr = leer(pr); assert fr is not None, f'el clip acaba en el fotograma {n}'
    if n == N_VIVO - 1: CARD = cierre(fr)                          # fondo: el último fotograma, sin textos
    out = componer(fr, n)
    if n >= N_FUNDIDO: vivos.append((n, out)); continue           # el fundido necesita la tarjeta
    salida(out, n)
pr.kill()
for n, out in vivos:
    al = (n - N_FUNDIDO + 1) / 7
    salida((out.astype(np.float32) * (1 - al) + tarjeta(CARD, n).astype(np.float32) * al + .5).astype(np.uint8), n)
for n in range(N_VIVO, N_TOTAL): salida(tarjeta(CARD, n), n)
if enc: enc.stdin.close(); enc.wait()
print('ok', a.salida, f'{N_TOTAL} fotogramas')
