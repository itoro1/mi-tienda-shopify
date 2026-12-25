"""Referencias limpias para el vídeo «¿Qué cable necesita su iPhone?» (25/12/2026; revisado el mismo día). Local, sin
créditos.

- Adaptador y cable USB-C: caja_real() de tools/anuncio_regalo_dic.py (las mismas que pack_real()).
- Cable Lightning: desde la foto real del dueño (fotos/reales/cajas-frente-lightning.jpg). Se endereza el frontal
  (esquinas medidas, las mismas que scripts-v6/tex_lightning.py) directamente a 10 px/mm, SIN ampliar con
  clear_reality_x4: la ampliación x4 se inventaba letras («Cable» salía como «Cetble»). La pestaña se recorta donde
  está en la foto (x 136-510 del frontal enderezado) y la ranura «euro» se mide sobre ella, para que no quede una
  segunda ranura fantasma. Luz igualada con _luz_plana(). Medidas: 67 x 65 mm, como el cable USB-C.
- Dependienta: cabeza, cuello y camiseta de video-persona/fotograma-dependienta-real-v7.png (la del vídeo que vendió),
  cortada por encima del móvil que tiene en la mano y con el fondo de tienda física (expositor de iPhones con logotipo,
  tarjetas de precio, madera) cambiado por un gris liso con GrabCut de OpenCV (sin modelos ni créditos).
Uso: taskset -c 2,3 python3 hacer_referencias.py CARPETA_SALIDA
"""
import os, sys, importlib.util
import cv2, numpy as np
from PIL import Image, ImageDraw

RAIZ = '/home/user/mi-tienda-shopify/pillatumovil'
SAL = sys.argv[1]
os.makedirs(SAL, exist_ok=True)
cv2.setNumThreads(2)
spec = importlib.util.spec_from_file_location('ard', f'{RAIZ}/tools/anuncio_regalo_dic.py')
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
PX = R.PX_MM
PAPEL = (243, 241, 236)          # papel #F3F1EC de la marca, fondo neutro para el generador


def caja_lightning():
    im = cv2.cvtColor(cv2.imread(f'{RAIZ}/fotos/reales/cajas-frente-lightning.jpg'), cv2.COLOR_BGR2RGB)
    q = np.float32([(575.0, 810.5), (921.3, 806.3), (933.0, 1170.0), (578.0, 1169.0)])   # frontal
    W, H = int(67.0 * PX), int(65.0 * PX)
    ph = int(round(W * 0.543 * 0.34))                            # alto de la pestaña (124 px)
    M = cv2.getPerspectiveTransform(q, np.float32([(0, ph), (W, ph), (W, ph + H), (0, ph + H)]))
    big = cv2.warpPerspective(im, M, (W, ph + H), flags=cv2.INTER_LANCZOS4,
                              borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    m = int(W * 0.006) + 1
    frente = cv2.resize(big[ph + m:ph + H - m, m:W - m], (W, H), interpolation=cv2.INTER_CUBIC)
    # enfoque suave (la foto tiene ~5 px/mm y se pasa a 10): sin inventar nada, solo devuelve el contraste del borde
    frente = np.clip(frente * 1.6 - cv2.GaussianBlur(frente, (0, 0), 1.4) * 0.6, 0, 255)
    frente = R._luz_plana(frente, (240, 239, 236))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    luz = 1.015 - 0.055 * (yy / H) - 0.025 * (xx / W)
    borde = np.minimum.reduce([xx, W - 1 - xx, yy, H - 1 - yy]) / (0.012 * W)
    luz *= 0.93 + 0.07 * np.clip(borde, 0, 1)
    frente = np.clip(frente * luz[..., None], 0, 255)
    # pestaña: donde está en la foto (no centrada a ojo) y ranura medida sobre ella
    x0, pw = 136, 374
    pest = big[:ph, x0:x0 + pw].copy()
    pest = np.clip(pest * 1.6 - cv2.GaussianBlur(pest, (0, 0), 1.4) * 0.6, 0, 255)
    pm = R._mascara_pestana(pw, ph, dict(r=0.15, s0=0.118, s1=0.898, sy=0.544, sh=0.0655, bx=0.50, by=0.548,
                                         br=0.091))
    pm[:2] = 0                                                   # el borde de arriba de la pestaña está en y = 1-2
    pest = R._luz_plana(pest, (233, 232, 229), pm)
    pest *= (0.99 - 0.05 * np.linspace(0, 1, ph))[:, None, None]
    out = np.zeros((H + ph, W, 4), np.float32)
    out[:ph, x0:x0 + pw, :3] = pest; out[:ph, x0:x0 + pw, 3] = pm
    out[ph:, :, :3] = frente
    r = 0.7 * PX
    em = Image.new('L', (W * 4, H * 4), 0)
    ImageDraw.Draw(em).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), radius=r * 4, fill=255)
    out[ph:, :, 3] = np.asarray(em.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
    return out


def dependienta():
    """Cabeza, cuello y camiseta negra, por encima del móvil (empieza en y~660), con el fondo en gris liso."""
    v7 = cv2.imread(f'{RAIZ}/anuncios/2026-11/video-persona/fotograma-dependienta-real-v7.png')
    x0, y0, x1, y1 = 180, 360, 572, 652
    c = v7[y0:y1, x0:x1].copy()
    H, W = c.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.full((H, W), cv2.GC_PR_BGD, np.uint8)
    cab = ((xx - 205) / 80.0) ** 2 + ((yy - 150) / 105.0) ** 2 <= 1
    hombros = (yy > 258) & (np.abs(xx - 205) < 50 + (yy - 258) * 5.0)
    g[cab | hombros] = cv2.GC_PR_FGD
    g[(((xx - 205) / 60.0) ** 2 + ((yy - 140) / 85.0) ** 2) <= 1] = cv2.GC_FGD          # cara
    g[(yy > 255) & (np.abs(xx - 200) < 60)] = cv2.GC_FGD                                # cuello
    g[(yy > 268) & (np.abs(xx - 205) < 62 + (yy - 268) * 0.6)] = cv2.GC_FGD             # camiseta
    g[(yy > 255) & ((xx < 122) | (xx > 296))] = cv2.GC_BGD      # tarjetas de precio y madera del expositor
    g[(yy < 150) & ((xx < 70) | (xx > W - 70))] = cv2.GC_BGD
    g[yy < 20] = cv2.GC_BGD
    g[(xx > 288) & (yy < 268)] = cv2.GC_BGD                       # iPhone negro del expositor y balda
    g[(xx < 122) & (yy < 262)] = cv2.GC_BGD                       # expositor de la izquierda
    g[(xx < 165) & (yy > 200) & (yy < 262)] = cv2.GC_BGD          # madera junto al cuello
    g[(xx > 266) & (yy > 196) & (yy < 262)] = cv2.GC_BGD
    bg = np.zeros((1, 65), np.float64); fg = np.zeros((1, 65), np.float64)
    cv2.grabCut(c, g, None, bg, fg, 8, cv2.GC_INIT_WITH_MASK)
    a = np.where((g == cv2.GC_FGD) | (g == cv2.GC_PR_FGD), 1.0, 0.0).astype(np.float32)
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0).astype(np.uint8))
    a = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.float32)
    a = cv2.GaussianBlur(cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), (0, 0), 1.2)
    rgb = cv2.cvtColor(c, cv2.COLOR_BGR2RGB).astype(np.float32)
    rgb = rgb * a[..., None] + np.array((230, 228, 224), np.float32) * (1 - a[..., None])
    return np.asarray(Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))
                      .resize((W * 3 // 2, H * 3 // 2), Image.LANCZOS))


def sobre_papel(rgba, margen=0.12, sombra=True):
    h, w = rgba.shape[:2]
    mx, my = int(w * margen), int(h * margen)
    lz = np.full((h + 2 * my, w + 2 * mx, 3), PAPEL, np.float32)
    if sombra:
        a = np.zeros(lz.shape[:2], np.float32); a[my:my + h, mx:mx + w] = rgba[..., 3]
        s = cv2.GaussianBlur(np.roll(a, int(0.01 * h), 0), (0, 0), 0.02 * w)
        lz *= (1 - 0.18 * s[..., None])
    al = rgba[..., 3:4]
    lz[my:my + h, mx:mx + w] = lz[my:my + h, mx:mx + w] * (1 - al) + rgba[..., :3] * al
    return np.clip(lz, 0, 255).astype(np.uint8)


def guarda(arr, nombre):
    Image.fromarray(arr).save(f'{SAL}/{nombre}', optimize=True)
    print(nombre, arr.shape[1], 'x', arr.shape[0])


ad, _ = R.caja_real('cargador')
us, _ = R.caja_real('cable')
li = caja_lightning()
guarda(sobre_papel(ad), 'ref-3-caja-adaptador-20w.png')
guarda(sobre_papel(us), 'ref-4-caja-cable-usb-c.png')
guarda(sobre_papel(li), 'ref-5-caja-cable-lightning.png')
# las tres juntas, a escala real y apoyadas en la misma línea (adaptador en medio)
hueco = int(8 * PX)
Hm = max(a.shape[0] for a in (us, ad, li))
Wt = us.shape[1] + ad.shape[1] + li.shape[1] + 2 * hueco
fila = np.zeros((Hm, Wt, 4), np.float32); x = 0
for a in (us, ad, li):
    fila[Hm - a.shape[0]:, x:x + a.shape[1]] = a; x += a.shape[1] + hueco
guarda(sobre_papel(fila, 0.08), 'ref-2-tres-cajas-escala-real.png')
guarda(dependienta(), 'ref-1-dependienta.png')
