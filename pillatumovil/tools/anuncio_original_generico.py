# -*- coding: utf-8 -*-
"""Anuncio estático «¿Original o genérico?» de Pillatumovil (Navidad y Reyes: del 21/12/2026 al 06/01/2027).

La misma idea que el vídeo «¿Cable genérico u original?» (tools/video_original_generico.py), en una imagen:
los dos conectores Lightning dibujados con las MISMAS funciones del vídeo (conector(), brillo_contorno(), check(),
equis()), con las tres señales que da Apple para reconocerlos (soporte de Apple, artículo 111103, comprobado el
21/12/2026) y una lupa sobre los contactos; abajo, la oferta con las cajas reales recortadas y enderezadas sobre el
fondo de la marca (pack_real() de tools/anuncio_regalo_dic.py, las mismas de los estáticos de diciembre).

Uso (desde cualquier carpeta):
  python3 tools/anuncio_original_generico.py                 -> los 3 formatos + textos.md + vista de móvil
  python3 tools/anuncio_original_generico.py --formatos 4x5,reels
  opciones: --salida DIR (por defecto anuncios/2026-12/navidad-top/imagen-original-generico)
            --trabajo DIR (comprobaciones y copias con guías, fuera del repo)
            --apple-fecha 21/12/2026 --apple-precio 38.00 (adaptador 19,00 € + cable 19,00 € en apple.com/es)
            --precio-1 19.99 --precio-2 33.99 --precio-3 45.99   --fin "6 de enero" (fin real del cable de regalo)
            --textos FICHERO.json (cambia cualquier texto de TEXTOS: {"sub": "..."})   --guias   --sin-hoja

Formatos (1080 de ancho; los mismos que anuncio_regalo_dic.py):
  4x5    1080x1350, Feed. Todo dentro de un margen de 72 px.
  9x16   1080x1920, Historias. Igual que Reels: TODO (texto, conectores y cajas) en x 90-990, y 280-1240, y nada en
         x >= 853 con y >= 1152 (regla de zonas seguras del encargo para Historias y Reels: las cajas son una imagen
         clave, así que ya no van debajo de y 1240 como en los estáticos A3 y A4). Sale igual que el de Reels.
  reels  1080x1920, Reels. TODO (texto, conectores y cajas) en x 90-990, y 280-1240, y nada en x >= 853 con y >= 1152.
En 4:5 y 9:16 las cajas van a la derecha del precio. Su reflejo cuenta como foto (ningún texto puede quedar encima)
y las cajas se suben lo justo para que el reflejo quede al lado de «Envío gratis» y no debajo del precio de Apple.

Reglas que comprueba (si algo falla, no guarda la imagen y sale con código 1):
  - revisar_textos(): de usted (sin tú/tu/te/ti...), sin plazos ni fechas de entrega (24-48, llega, entrega...),
    sin «antes», sin «IA», sin «MFi», sin «distribuidor», sin garantía ni devoluciones, sin otras marcas, sin «el más
    barato», sin urgencia ni escasez inventadas; el precio de Apple siempre con «precio del <fecha>»; la única otra
    fecha que puede salir es la del regalo («hasta el 6 de enero»). Mira los textos de la imagen y los de textos.md.
  - Letra: nada por debajo de 25 px y la línea del precio de Apple a 27 px o más (en 1080 de ancho).
  - Zonas: cajas de todo lo dibujado (comprobar() de anuncio_regalo_dic.py) y, además, una comprobación por píxeles:
    se compara la imagen con el fondo solo y no puede haber nada fuera de su zona.
  - Sin logotipo de Apple dibujado (las cajas son fotos reales con su impresión), sin precio tachado ni en rojo.
Se dibuja a 2x y se reduce con LANCZOS. Usa 2 hilos como máximo (la máquina es compartida).
"""
import argparse
import json
import os
import re
import sys
import tempfile

import cv2
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import anuncio_regalo_dic as R            # noqa: E402  (letras, fondo, cajas reales, píldoras, logo, zonas)
import video_original_generico as VG      # noqa: E402  (conectores y señales del vídeo)

K = R.K
assert K == VG.S == 2, 'los dos módulos dibujan a 2x'
SALIDA = os.path.join(R.RAIZ, 'anuncios', '2026-12', 'navidad-top', 'imagen-original-generico')
ARCHIVO = 'original-o-generico'

NOCHE, MARFIL, ORO, ORO_CLARO, TARJETA = R.NOCHE, R.MARFIL, R.ORO, R.ORO_CLARO, R.TARJETA
GRIS = (150, 155, 166)          # borde y aro del falso
GRIS_TXT = (196, 199, 207)      # texto del falso (gris claro: se lee, pero no compite con el original)

# =====================================================================================================
# TEXTOS. *así* va en oro. Marcadores: {p1} 1 pack, {t2} 2 packs, {t3} 3 packs, {apple} precio de Apple,
# {fecha} día de la comprobación del precio de Apple, {fin} fin del regalo.
# Afirmaciones: solo las verificadas de claims.json (C05 y C01, soporte de Apple 111103) y datos del producto.
# =====================================================================================================
TEXTOS = {
    'titular': '*¿Original* o genérico?',
    'sub': 'Por fuera se parecen. Fíjese en el conector:',
    'col_orig': 'ORIGINAL',
    'col_gen': 'FALSO O SIN CERTIFICAR',
    'orig': ['Una sola pieza', 'Liso', 'Contactos redondeados'],
    'gen': ['Más de una pieza', 'Áspero o irregular', 'Contactos cuadrados'],
    'fuente': 'Conector Lightning. Según Apple (soporte, art. 111103)',
    'elija': 'Elija el *original:*',
    'precio': '{p1}',
    'producto': 'Adaptador 20 W + cable\nUSB-C o Lightning, *originales de Apple*',
    'envio': 'Envío gratis',
    'apple': 'En Apple, adaptador + cable: {apple} (precio del {fecha})',
    'regalo': 'Cable de regalo con 2 o 3 packs · hasta el {fin}',
}
BARRA = R.BARRA                                           # «pillatumovil.com · tienda online»
LEGAL = 'Precios con IVA. Tienda online independiente, no afiliada a Apple Inc.'

# Texto para Meta (textos.md). Mismas reglas que la imagen.
META = {
    'principal': (
        '¿Original o genérico? Por fuera se parecen.\n\n'
        'Según Apple, el conector Lightning original es de una sola pieza, liso y con contactos redondeados. '
        'Y avisa: si usa un accesorio Lightning falsificado o sin certificación, su iPhone se podría estropear.\n\n'
        'Elija el original: adaptador USB-C de 20 W + cable, originales de Apple, nuevos y en caja sellada, '
        'por {p1}. En la web de Apple, adaptador + cable: {apple} (precio del {fecha}).\n\n'
        'Con 2 o 3 packs ({t2} o {t3}), cable de regalo hasta el {fin}. Puede combinar USB-C y Lightning con la '
        'opción «1 pack». Envío gratis.\n\n'
        'Tienda online independiente, no afiliada a Apple Inc.'),
    'titulares': ['Elija el original: {p1}', 'Adaptador 20 W + cable de Apple: {p1}'],
    'descripcion': 'Envío gratis · Cable de regalo con 2 o 3 packs, hasta el {fin}',
}

FORMATOS = {
    '4x5': dict(W=1080, H=1350, nombre='4x5', zona=(72, 72, 1008, 1278), x0=80, x1=1000,
                flujo=(84, 1214), legal_y=1262, hero=None),
    '9x16': dict(W=1080, H=1920, nombre='9x16_historias', zona=(90, 280, 990, 1240), x0=96, x1=984,
                 flujo=(290, 1146), legal_y=1222, hero=None, texto_max_y=1240, iconos=(853, 1152),
                 iconos_texto=(853, 1152)),
    'reels': dict(W=1080, H=1920, nombre='9x16_reels', zona=(90, 280, 990, 1240), x0=96, x1=984,
                  flujo=(290, 1146), legal_y=1222, hero=None, texto_max_y=1240, iconos=(853, 1152)),
}
REFLEJO_VISIBLE = 0.70     # parte del reflejo de las cajas que ningún texto puede tapar (después, menos de 3 niveles)

LETRA_MIN, APPLE_MIN = 25, 27
TAMANOS = []          # (texto, px) de todo lo escrito, para comprobar la letra mínima


# ------------------------------------------------------------------------------------------- utilidades
def valores(a):
    p1, t2, t3 = R.Decimal(a.precio_1), R.Decimal(a.precio_2), R.Decimal(a.precio_3)
    return dict(p1=R.eur(p1), t2=R.eur(t2), t3=R.eur(t3), apple=R.eur(a.apple_precio), fecha=a.apple_fecha, fin=a.fin)


def escribe(lienzo, xy, t, f, size, color=MARFIL, anchor='ls', oro=False, alpha=1.0, tipo='texto', caja_oro=None):
    TAMANOS.append((t, size))
    return R.texto(lienzo, xy, t, f, color, anchor=anchor, oro=oro, alpha=alpha, tipo=tipo, caja_oro=caja_oro)


def lineas_marcadas(lienzo, x, y_base, s, f, size, il, alinear='izquierda', ancho=None, color=MARFIL, alpha=1.0,
                    color_oro=None):
    """Texto con *oro* y \\n (partir() de anuncio_regalo_dic) y registro del tamaño."""
    lin = R.partir(s, f, ancho or 10 ** 6)
    for li in lin:
        TAMANOS.append((' '.join(p for p, _ in li), size))
    R.pintar_lineas(lienzo, x, y_base, lin, f, il, color=color, alinear=alinear, ancho=ancho, alpha=alpha,
                    color_oro=color_oro)
    return lin


def lz_de(lienzo):
    """Lienzo del vídeo (VG.Lienzo) que pinta directamente sobre nuestra imagen de 2x."""
    lz = VG.Lienzo.__new__(VG.Lienzo)
    lz.im = lienzo
    lz.d = ImageDraw.Draw(lienzo, 'RGBA')
    return lz


def sprite_np(im):
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    return np.dstack([a[..., :3], a[..., 3] / 255])


def recorte_fundido(sp, alto_vis, fundido=0.32, arriba=40):
    """Recorta un sprite del vídeo desde un poco por encima del ancla hasta alto_vis (px 1x) por debajo y lo funde
    con el fondo en la parte de abajo (el conector «sale» del encuadre, como en los planos cortos del vídeo)."""
    rgba = sprite_np(sp.im)
    y0 = max(0, int(sp.ay - arriba * K))
    y1 = min(rgba.shape[0], int(sp.ay + alto_vis * K))
    r = rgba[y0:y1].copy()
    n = r.shape[0]
    yy = (np.arange(n, dtype=np.float32) - (sp.ay - y0)) / (alto_vis * K)
    k = np.clip((yy - (1 - fundido)) / fundido, 0, 1)
    r[..., 3] *= (1 - k * k * (3 - 2 * k))[:, None]
    return r, sp.ax, sp.ay - y0


def disco(r_px, suave=1.0):
    S4 = 4
    n = int(2 * r_px * S4)
    m = Image.new('L', (n, n), 0)
    ImageDraw.Draw(m).ellipse((0, 0, n - 1, n - 1), fill=255)
    m = m.resize((int(2 * r_px), int(2 * r_px)), Image.LANCZOS)
    return np.asarray(m).astype(np.float32) / 255


def aro(lienzo, cx, cy, r, grosor, color=None, oro=False):
    m = Image.new('L', lienzo.size, 0)
    ImageDraw.Draw(m).ellipse(((cx - r) * K, (cy - r) * K, (cx + r) * K, (cy + r) * K), outline=255,
                              width=round(grosor * K))
    R.pegar_color(lienzo, m, color, oro=oro)


def linea(lienzo, pts, grosor, color=None, oro=False, alpha=1.0):
    m = Image.new('L', lienzo.size, 0)
    ImageDraw.Draw(m).line([(x * K, y * K) for x, y in pts], fill=255, width=round(grosor * K), joint='curve')
    R.pegar_color(lienzo, m, color, oro=oro, alpha=alpha)


# ------------------------------------------------------------------------------------------- comparación
# Tamaños de partida (px 1x) por formato; si no cabe, todo se reduce con la misma escala e (la letra, nunca por
# debajo de 25 px). E: escala del conector del vídeo; alto_c: lo que se ve de él (punta, collar y carcasa).
BASE = {
    '4x5': dict(titular=72, sub=31, lab=29, E=1.0, alto_c=272, fila=28, elija=40, precio=108, prod=29, apple=29,
                regalo=29, barra=68,
                gaps=dict(titular=22, sub=12, comp=26, fuente=15, oferta=30, apple=20, regalo=18, barra=22)),
    'reels': dict(titular=62, sub=28, lab=26, E=0.88, alto_c=214, fila=26, elija=34, precio=92, prod=27, apple=28,
                  regalo=26, barra=64,
                  gaps=dict(titular=0, sub=10, comp=20, fuente=12, oferta=22, apple=16, regalo=14, barra=16)),
}
BASE['9x16'] = BASE['reels']          # Historias: la misma composición que Reels (todo dentro de y 280-1240)


def plan_comparacion(e, x0, x1, fmt):
    """Medidas del bloque de los dos conectores (px 1x, relativas a su parte de arriba)."""
    B = BASE[fmt]
    ancho = x1 - x0
    lab = max(B['lab'] * e, LETRA_MIN)
    E = B['E'] * e
    alto_c = B['alto_c'] * e
    fila = max(B['fila'] * e, 25.5)                            # letra de las señales
    fila_h = fila * 1.52
    fila_g = 8 * e
    g1, pre, g2 = 14 * e, 26 * E, 12 * e                       # pre: aire sobre la punta (lupa y brillo)
    y_punta = lab * 0.8 + g1 + pre
    y_filas = y_punta + alto_c * 0.90 + g2                    # el último 10 % del conector ya es casi fondo
    h = y_filas + 3 * fila_h + 2 * fila_g
    return dict(lab=lab, E=E, alto_c=alto_c, fila=fila, fila_h=fila_h, fila_g=fila_g, g1=g1, g2=g2, h=h,
                y_punta=y_punta, y_filas=y_filas, cx=(x0 + x1) / 2, col=ancho / 2)


def dibujar_conectores(img, y, P, T):
    """Pinta (en el array de 2x) los dos conectores, sus halos y las lupas. Devuelve las cajas para los rótulos."""
    E = P['E']
    cx = P['cx']
    y_punta = y + P['y_punta']
    sep = 118 * E / 1.0                                    # distancia de cada conector al centro
    out = {}
    for var, signo, desp, asp in (('orig', -1, 0.0, 0.0), ('gen', 1, 0.25, 1.0)):
        q = round(E, 2)
        sp = VG.conector('L', var, q, 120, desp, asp)
        xc = cx + signo * sep
        if var == 'orig':                                   # filo de luz dorado (como en el vídeo)
            gl = VG.brillo_contorno(sp.key, VG.ORO[:3], 10, 1.4)
            rg, gax, gay = recorte_fundido(gl, P['alto_c'], arriba=70)
            rg[..., 3] *= 0.70
            R._componer(img, rg, int(round(xc * K - gax)), int(round(y_punta * K - gay)))
        rr, ax, ay = recorte_fundido(sp, P['alto_c'])
        R._componer(img, rr, int(round(xc * K - ax)), int(round(y_punta * K - ay)))
        bx = VG.caja_pts(sp, 'contactos', xc, y_punta)
        pz = VG.caja_pts(sp, 'pieza', xc, y_punta)
        cc = VG.caja_pts(sp, 'carcasa', xc, y_punta)
        al = (min(pz[0], cc[0]), pz[1], max(pz[2], cc[2]), y_punta + P['alto_c'] * 0.80)
        R.ELEMENTOS.append(('foto', f'conector {var}', al))
        # lupa sobre los contactos: el mismo conector dibujado 2,4 veces más grande, en un círculo
        rl = 78 * E
        lx = cx + signo * (sep + 200 * E)
        ly = (bx[1] + bx[3]) / 2 + 58 * E
        mag = 2.4
        big = VG.conector('L', var, round(q * mag, 2), 10, desp, asp, sombra=False)
        c = big.p['contactos']
        X = big.ax + (c[0] + c[2]) / 2 * K
        Y = big.ay + (c[1] + c[3]) / 2 * K
        rp = int(rl * K)
        trozo = sprite_np(big.im.crop((int(X - rp), int(Y - rp), int(X - rp) + 2 * rp, int(Y - rp) + 2 * rp)))
        fondo_l = np.dstack([np.broadcast_to(np.array((26, 31, 44), np.float32), trozo.shape[:2] + (3,)),
                             np.ones(trozo.shape[:2], np.float32)])
        a = trozo[..., 3:4]
        mezcla = np.dstack([trozo[..., :3] * a + fondo_l[..., :3] * (1 - a), np.ones(trozo.shape[:2])])
        dm = disco(rp)
        mezcla[..., 3] = dm[:mezcla.shape[0], :mezcla.shape[1]]
        # brillo de cristal arriba a la izquierda
        yy, xx = np.mgrid[0:mezcla.shape[0], 0:mezcla.shape[1]].astype(np.float32) / (2 * rp)
        brillo = np.exp(-(((xx - 0.30) / 0.22) ** 2 + ((yy - 0.22) / 0.12) ** 2)) * 0.22
        mezcla[..., :3] = mezcla[..., :3] * (1 - brillo[..., None]) + 255 * brillo[..., None]
        # sombra de la lupa
        H2, W2 = img.shape[:2]
        som = np.zeros((H2, W2), np.float32)
        cv2.circle(som, (int(lx * K + 6 * K), int(ly * K + 12 * K)), rp, 1.0, -1)
        som = cv2.GaussianBlur(som, (0, 0), 14 * K) * 0.55
        img *= (1 - som[..., None])
        R._componer(img, mezcla, int(round(lx * K - rp)), int(round(ly * K - rp)))
        R.ELEMENTOS.append(('foto', f'lupa {var}', (lx - rl - 3, ly - rl - 3, lx + rl + 3, ly + rl + 3)))
        out[var] = dict(contactos=bx, lupa=(lx, ly, rl), xc=xc, alto=al)
    return out


def rotular_conectores(lienzo, y, P, T, cj):
    lz = lz_de(lienzo)
    cx, col = P['cx'], P['col']
    # rótulos de columna
    yl = y + P['lab'] * 0.8
    f = R.U(P['lab'], 800)
    escribe(lienzo, (cx - col / 2, yl), T['col_orig'], f, P['lab'], anchor='ms', oro=True)
    tam_g = P['lab']
    fg = R.U(tam_g, 800)
    while R.largo(T['col_gen'], fg) > col - 16 and tam_g > LETRA_MIN:
        tam_g -= 0.5
        fg = R.U(tam_g, 800)
    if R.largo(T['col_gen'], fg) > col - 16:
        fg = R.A(tam_g, 800)
    escribe(lienzo, (cx + col / 2, yl), T['col_gen'], fg, tam_g, GRIS_TXT, anchor='ms')
    # línea que separa las dos columnas
    y_a, y_b = y + P['lab'] * 0.8 + P['g1'], y + P['h']
    m = Image.new('L', lienzo.size, 0)
    ImageDraw.Draw(m).line([(cx * K, y_a * K), (cx * K, y_b * K)], fill=255, width=2 * K)
    grad = np.clip(np.minimum((np.arange(lienzo.size[1]) / K - y_a) / 80, (y_b - np.arange(lienzo.size[1]) / K) / 80),
                   0, 1)
    m = Image.fromarray((np.asarray(m).astype(np.float32) * grad[:, None] * 0.35).astype(np.uint8))
    R.pegar_color(lienzo, m, (120, 126, 140))
    # marca sobre los contactos + línea a la lupa + aro de la lupa
    for var in ('orig', 'gen'):
        o = cj[var]
        b = o['contactos']
        lx, ly, rl = o['lupa']
        es_o = var == 'orig'
        pad = 5
        caja = (b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad)
        if es_o:
            R.redondeado(lienzo, caja, 7, outline='oro', width=2.5)
        else:
            R.redondeado(lienzo, caja, 3, outline=GRIS, width=2.5)
        # de la marca a la lupa: desde el lado de la marca que mira a la lupa
        sx = caja[0] if lx < caja[0] else caja[2]
        sy = (caja[1] + caja[3]) / 2
        vx, vy = lx - sx, ly - sy
        d = (vx * vx + vy * vy) ** 0.5
        ex, ey = lx - vx / d * rl, ly - vy / d * rl
        linea(lienzo, [(sx, sy), (ex, ey)], 2.2, color=None if es_o else GRIS, oro=es_o)
        aro(lienzo, lx, ly, rl, 4.5 if es_o else 3.5, color=None if es_o else GRIS, oro=es_o)
    # señales de Apple: 3 filas por columna, píldoras del mismo ancho en cada columna
    y0 = y + P['y_filas']
    for var, lista in (('orig', T['orig']), ('gen', T['gen'])):
        es_o = var == 'orig'
        tam = P['fila']
        f = R.A(tam, 650 if es_o else 600)
        h = P['fila_h']
        r_ic = h * 0.30
        padx = tam * 0.55
        w = max(R.largo(t, f) for t in lista) + 2 * r_ic + tam * 0.45 + 2 * padx
        while w > col - 14 and tam > LETRA_MIN:
            tam -= 0.5
            f = R.A(tam, 650 if es_o else 600)
            w = max(R.largo(t, f) for t in lista) + 2 * r_ic + tam * 0.45 + 2 * padx
        xc = cx - col / 2 if es_o else cx + col / 2
        bx0 = xc - w / 2
        for i, t in enumerate(lista):
            yt = y0 + i * (h + P['fila_g'])
            R.redondeado(lienzo, (bx0, yt, bx0 + w, yt + h), h / 2, fill=TARJETA,
                         outline='oro' if es_o else GRIS, width=2 if es_o else 1.6)
            icx, icy = bx0 + padx + r_ic, yt + h / 2
            if es_o:
                VG.check(lz, icx, icy, r_ic, fondo=ORO + (255,), trazo=NOCHE + (255,))
            else:
                VG.equis(lz, icx, icy, r_ic, fondo=(84, 89, 101, 255), trazo=MARFIL + (255,))
            R.ELEMENTOS.append(('icono', var, (icx - r_ic, icy - r_ic, icx + r_ic, icy + r_ic)))
            asc = f.getmetrics()[0] / K
            escribe(lienzo, (bx0 + padx + 2 * r_ic + tam * 0.45, icy + asc * 0.36), t, f, tam,
                    MARFIL if es_o else GRIS_TXT)


# ------------------------------------------------------------------------------------------- piezas sueltas
def pildora_regalo(lienzo, x0, x1, y_top, t, tam, medir=False):
    """Píldora dorada con el icono de regalo. Una línea si cabe; si no, partida por « · » (sin bajar de 25 px)."""
    ancho_max = x1 - x0
    f = R.A(tam, 750)
    ic = tam * 1.05
    padx, gap = tam * 0.95, tam * 0.5
    lineas = [t]
    if R.largo(t, f) + ic + gap + 2 * padx > ancho_max and ' · ' in t:
        lineas = t.split(' · ', 1)
    while max(R.largo(li, f) for li in lineas) + ic + gap + 2 * padx > ancho_max and tam > LETRA_MIN:
        tam -= 0.5
        f = R.A(tam, 750)
        ic = tam * 1.05
        padx, gap = tam * 0.95, tam * 0.5
    il = tam * 1.28
    alto = tam * 1.95 + (len(lineas) - 1) * il
    if medir:
        return alto
    w = max(R.largo(li, f) for li in lineas) + ic + gap + 2 * padx
    bx0 = x0 + (ancho_max - w) / 2
    R.redondeado(lienzo, (bx0, y_top, bx0 + w, y_top + alto), alto / 2 if len(lineas) == 1 else tam * 0.9, oro=True)
    R.icono(lienzo, 'regalo', bx0 + padx, y_top + alto / 2 - ic / 2 - tam * 0.04, ic, color=NOCHE)
    asc = f.getmetrics()[0] / K
    yb = y_top + alto / 2 - ((len(lineas) - 1) * il) / 2 + asc * 0.36
    for i, li in enumerate(lineas):
        escribe(lienzo, (bx0 + padx + ic + gap, yb + i * il), li, f, tam, NOCHE)
    return alto


def barra(lienzo, x0, x1, y_top, alto, t):
    R.redondeado(lienzo, (x0, y_top, x1, y_top + alto), alto / 2, oro=True)
    tam = max(alto * 0.40, LETRA_MIN)
    f = R.U(tam, 700)
    escribe(lienzo, ((x0 + x1) / 2, y_top + alto / 2 + alto * 0.02), t, f, tam, NOCHE, anchor='mm')


def envio(lienzo, x, y_base, tam, alinear='izquierda', ancho=None):
    f = R.A(tam, 700)
    ic = tam * 1.15
    gap = tam * 0.4
    w = ic + gap + R.largo(TEXTOS_F['envio'], f)
    if alinear == 'centro':
        x = x + (ancho - w) / 2
    asc = f.getmetrics()[0] / K
    R.icono(lienzo, 'envio', x, y_base - asc * 0.72 - ic * 0.12, ic, oro=True)
    escribe(lienzo, (x + ic + gap, y_base), TEXTOS_F['envio'], f, tam, ORO_CLARO)


TEXTOS_F = {}


# ------------------------------------------------------------------------------------------- composición
def componer(fmt, V, trabajo, guias=False):
    F = FORMATOS[fmt]
    W1, H1 = F['W'], F['H']
    x0, x1 = F['x0'], F['x1']
    ancho = x1 - x0
    T = {k: (v.format(**V) if isinstance(v, str) else [x.format(**V) for x in v]) for k, v in TEXTOS.items()}
    TEXTOS_F.clear()
    TEXTOS_F.update(T)
    R.ELEMENTOS.clear()
    TAMANOS.clear()
    y_ini, y_fin = F['flujo']
    lado = F['hero'] is None                  # 4:5, Historias y Reels: precio a la izquierda y cajas a la derecha
    B = BASE[fmt]

    def p_logo(e):
        t = 30
        return t * 1.25, ('texto', lambda L, y: R.logo(L, x0, y + t * 1.12, t))

    def p_titular(e):
        tmax = B['titular'] * e
        tt, f, lin = R.ajustar(T['titular'], lambda t: R.U(t, 800), ancho, tmax, 44, 1)
        if len(lin) > 1 or R.ancho_linea(lin[0], f) > ancho:
            tt, f, lin = R.ajustar(T['titular'], lambda t: R.U(t, 800), ancho, tmax * 1.2, 44, 2)
        il = tt * 1.13
        h = R.alto_bloque(len(lin), f, il)

        def dib(L, y):
            for li in lin:
                TAMANOS.append((' '.join(p for p, _ in li), tt))
            R.pintar_lineas(L, x0, y + (f.getmetrics()[0] / K) * 0.78, lin, f, il, alinear='centro', ancho=ancho)
        return h, ('texto', dib)

    def p_sub(e):
        tmax = max(B['sub'] * e, 26)
        tt, f, lin = R.ajustar(T['sub'], lambda t: R.A(t, 600), ancho, tmax, 26, 2)
        il = tt * 1.22
        h = R.alto_bloque(len(lin), f, il)

        def dib(L, y):
            for li in lin:
                TAMANOS.append((' '.join(p for p, _ in li), tt))
            R.pintar_lineas(L, x0, y + (f.getmetrics()[0] / K) * 0.78, lin, f, il, alinear='centro', ancho=ancho,
                            alpha=0.92)
        return h, ('texto', dib)

    def p_comp(e):
        P = plan_comparacion(e, x0, x1, fmt)
        return P['h'], ('comp', P)

    def p_fuente(e):
        tam = 25
        f = R.A(tam, 500)
        asc = f.getmetrics()[0] / K
        return asc * 0.78, ('texto', lambda L, y: escribe(L, (x0 + ancho / 2, y + asc * 0.78), T['fuente'], f, tam,
                                                          (190, 194, 204), anchor='ms', alpha=0.9))

    def p_oferta(e):
        tam_el = max(B['elija'] * e, 28)
        tam_n = B['precio'] * e
        tam_p = max(B['prod'] * e, 26)
        col = ancho * (0.565 if lado else 1.0)
        fe = R.U(tam_el, 800)
        fn = R.U(tam_n, 800)
        el_txt = T['elija'].replace('*', '')
        if lado:                       # «Elija el original:» encima del precio, en la columna de la izquierda
            while R.largo(el_txt, fe) > col and tam_el > 26:
                tam_el -= 1
                fe = R.U(tam_el, 800)
            while R.largo(T['precio'], fn) > col and tam_n > 50:
                tam_n -= 1
                fn = R.U(tam_n, 800)
        else:                          # «Elija el original: 19,99 €» en una línea, centrada
            def ancho_linea_precio(te, tn):
                return (R.largo(el_txt + ' ', R.U(te, 800)) + R.largo(T['precio'].replace(' €', ''), R.U(tn, 800))
                        + tn * 0.10 + R.largo('€', R.U(tn * 0.62, 700)))
            while ancho_linea_precio(tam_el, tam_n) > ancho and tam_n > 50:
                tam_n -= 1
                tam_el = max(tam_el * 0.99, 28)
            fe, fn = R.U(tam_el, 800), R.U(tam_n, 800)
        fp = R.A(tam_p, 650)
        filas_p = T['producto'].split('\n') if lado else [T['producto'].replace('\n', ' ')]
        while max(R.largo(x.replace('*', ''), fp) for x in filas_p) > col and tam_p > LETRA_MIN:
            tam_p -= 0.5
            fp = R.A(tam_p, 650)
        h_el = R.alto_bloque(1, fe, 0) if lado else 0
        asc_n = fn.getmetrics()[0] / K
        h_num = asc_n * 0.80
        ilp = tam_p * 1.26
        h_prod = R.alto_bloque(len(filas_p), fp, ilp)
        tam_env = tam_p
        h_env = R.alto_bloque(1, R.A(tam_env, 700), 0)
        g1 = tam_el * 0.55 if lado else 0
        g2, g3 = tam_n * 0.24, tam_p * 0.62
        h = h_el + g1 + h_num + g2 + h_prod + g3 + h_env

        def dib(L, y):
            al = 'izquierda' if lado else 'centro'
            yn = y + h_el + g1 + h_num
            if lado:
                yb = y + (fe.getmetrics()[0] / K) * 0.78
                lineas_marcadas(L, x0, yb, T['elija'], fe, tam_el, 0, alinear=al, ancho=col)
                TAMANOS.append((T['precio'], tam_n))
                R.precio_grande(L, x0, yn, T['precio'], tam_n, al, ancho)
            else:
                w_el = R.largo(el_txt + ' ', fe)
                w_pr = (R.largo(T['precio'].replace(' €', ''), fn) + tam_n * 0.10
                        + R.largo('€', R.U(tam_n * 0.62, 700)))
                xi = x0 + (ancho - w_el - w_pr) / 2
                lineas_marcadas(L, xi, yn, T['elija'], fe, tam_el, 0)
                TAMANOS.append((T['precio'], tam_n))
                R.precio_grande(L, xi + w_el, yn, T['precio'], tam_n)
            yp = yn + g2 + (fp.getmetrics()[0] / K) * 0.78
            for i, fl in enumerate(filas_p):
                lineas_marcadas(L, x0, yp + i * ilp, fl, fp, tam_p, ilp, alinear=al, ancho=col if lado else ancho,
                                color_oro=ORO_CLARO)
            ye = y + h_el + g1 + h_num + g2 + h_prod + g3 + (R.A(tam_env, 700).getmetrics()[0] / K) * 0.78
            envio(L, x0, ye, tam_env, al, ancho)
        return h, ('oferta', dib)

    def p_apple(e):
        tam = max(B['apple'] * e, APPLE_MIN + 1)
        f = R.A(tam, 500)
        t = T['apple']
        filas = [t] if R.largo(t, f) <= ancho else [t[:t.index(' (')], t[t.index(' (') + 1:]]
        il = tam * 1.3
        h = R.alto_bloque(len(filas), f, il)

        def dib(L, y):
            yb = y + (f.getmetrics()[0] / K) * 0.78
            for i, fl in enumerate(filas):
                escribe(L, (x0 + ancho / 2, yb + i * il), fl, f, tam, MARFIL, anchor='ms', alpha=0.88)
        return h, ('texto', dib)

    def p_regalo(e):
        tam = max(B['regalo'] * e, 26)
        h = pildora_regalo(None, x0, x1, 0, T['regalo'], tam, medir=True)
        return h, ('texto', lambda L, y: pildora_regalo(L, x0, x1, y, T['regalo'], tam))

    def p_barra(e):
        h = max(B['barra'] * e, 64)
        # en 9:16 el flujo acaba antes de y 1152, así que la barra (hasta x 984) no entra en la columna de iconos
        return h, ('texto', lambda L, y: barra(L, x0, x1, y, h, BARRA))

    G = B['gaps']
    piezas = [('logo', p_logo, 0), ('titular', p_titular, G['titular']), ('sub', p_sub, G['sub']),
              ('comp', p_comp, G['comp']), ('fuente', p_fuente, G['fuente']), ('oferta', p_oferta, G['oferta']),
              ('apple', p_apple, G['apple']), ('regalo', p_regalo, G['regalo']), ('barra', p_barra, G['barra'])]
    if H1 == 1920:
        piezas = [p for p in piezas if p[0] != 'logo']      # la cabecera de Historias/Reels ya enseña la página
    disp = y_fin - y_ini
    pk, _ = R.pack_real()
    rp = pk.shape[0] / pk.shape[1]

    def maquetar():
        """Escala e y posiciones de las piezas (px 1x)."""
        def medir(e):
            hs = [(n, *fn(e), g * e) for n, fn, g in piezas]
            return sum(h + g for _, h, _, g in hs), hs

        e = 1.0
        while True:
            tot, hs = medir(e)
            if tot <= disp or e < 0.6:
                break
            e -= 0.01
        sobra = disp - tot
        if os.environ.get('DEPURA'):
            print(fmt, f'e={e:.2f} disp={disp} total={tot:.0f}',
                  ' '.join(f'{n}:{h:.0f}+{g:.0f}' for n, h, _, g in hs))
        huecos = sum(g for *_, g in hs[1:])
        extra_g = min(sobra * 0.85, huecos * 0.8) if sobra > 0 else 0
        margen = (sobra - extra_g) / 2 if F['hero'] is None else 0
        if F['hero'] is not None:
            extra_g = min(max(sobra, 0), huecos * 1.0)
        pos = {}
        y = y_ini + margen
        for i, (n, h, dib, g) in enumerate(hs):
            if i > 0:
                y += g + (extra_g * g / huecos if huecos else 0)
            pos[n] = (y, h, dib)
            y += h
        return e, pos

    def plan_cajas(pos, subir=0.0):
        """(ancho, centro x, base y) de las cajas, en px 1x. subir: px que se suben las cajas desde la última línea
        de la oferta («Envío gratis») para que su reflejo quede al lado de esa línea y no debajo del precio de Apple."""
        yo, ho, _ = pos['oferta']
        if F['hero'] is not None:
            y0h, y1h = F['hero']
            base = y1h - 4
            aw = min(2 * (845 - W1 / 2), (base - y0h - 8) / rp)   # centrado y sin llegar a x 853
            return aw, W1 / 2, base
        colx = x0 + ancho * 0.585
        base = yo + ho - 2 - subir
        yf, hf, _ = pos['fuente']
        tope = yf + hf + 16                                  # la pestaña no puede tapar la línea de la fuente
        aw = min(x1 - colx, (base - tope) / rp)
        xd = x1
        if H1 == 1920 and base + aw * rp * 0.22 * 0.6 > 1152:   # su reflejo llegaría a la columna de iconos
            xd = 845
            aw = min(aw, xd - colx)
        return aw, min((colx + xd) / 2, xd - aw / 2), base       # centrado en su columna

    def reflejo_visible(pack_plan):
        """Caja (px 1x) de la parte del reflejo de las cajas que se ve (poner_foto: alto 0,22 del de la foto)."""
        aw, cxp, base = pack_plan
        return (cxp - aw / 2, base, cxp + aw / 2, base + 1 + REFLEJO_VISIBLE * 0.22 * aw * rp)

    e, pos = maquetar()
    subir = 0.0
    for _ in range(8):
        pack_plan = plan_cajas(pos, subir)
        if not lado:
            break
        falta = reflejo_visible(pack_plan)[3] + 4 - pos['apple'][0]   # el texto de Apple, 4 px por debajo
        if falta <= 0.25:
            break
        subir += falta
    if os.environ.get('DEPURA'):
        print(fmt, f'cajas: ancho {pack_plan[0]:.0f}, alto {pack_plan[0] * rp:.0f}, base {pack_plan[2]:.0f}, '
                   f'subidas {subir:.0f} px')

    # ---- fondo: halos detrás de cada conector y de las cajas
    W, H = W1 * K, H1 * K
    yc, hc, (_, P) = pos['comp']
    halos = [((P['cx'] - P['col'] / 2) * K, (yc + hc * 0.40) * K, 300 * K, 260 * K, (38, 30, 14), 1.0),
             ((P['cx'] + P['col'] / 2) * K, (yc + hc * 0.40) * K, 280 * K, 240 * K, (20, 24, 32), 1.0)]
    halos.append((pack_plan[1] * K, (pack_plan[2] - pack_plan[0] * rp * 0.5) * K, pack_plan[0] * 0.95 * K,
                  pack_plan[0] * 0.6 * K, (30, 28, 30), 1.0))
    img = R.fondo(W, H, halos)
    fondo_solo = img.copy()
    cj = dibujar_conectores(img, yc, P, T)
    R.poner_pack(img, pack_plan[0] * K, pack_plan[1] * K, pack_plan[2] * K, nombre='cajas reales')
    R.ELEMENTOS.append(('foto', 'reflejo de las cajas', reflejo_visible(pack_plan)))
    lienzo = Image.fromarray(np.clip(img + 0.5, 0, 255).astype(np.uint8))

    # ---- texto y rótulos
    for n, (y, h, (tipo, dib)) in pos.items():
        if tipo == 'comp':
            rotular_conectores(lienzo, y, P, T, cj)
        else:
            dib(lienzo, y)

    # ---- letra pequeña
    tl = LETRA_MIN
    fl = R.A(tl, 500)
    if H1 == 1350:
        escribe(lienzo, (W1 / 2, F['legal_y']), LEGAL, fl, tl, anchor='ms', alpha=0.75)
    elif R.largo(LEGAL, fl) <= 853 - x0 - 4:
        escribe(lienzo, (x0, F['legal_y']), LEGAL, fl, tl, alpha=0.75)
    else:
        a, b = LEGAL.split('. ', 1)
        escribe(lienzo, (x0, F['legal_y'] - tl * 1.3), a + '.', fl, tl, alpha=0.75)
        escribe(lienzo, (x0, F['legal_y']), b, fl, tl, alpha=0.75)

    final = lienzo.resize((W1, H1), Image.LANCZOS)
    solo = Image.fromarray(np.clip(fondo_solo + 0.5, 0, 255).astype(np.uint8)).resize((W1, H1), Image.LANCZOS)
    problemas = (R.comprobar(F, ARCHIVO) + comprobar_pixeles(final, solo, F, fmt) + comprobar_letra()
                 + comprobar_solapes())
    nombre = f'{ARCHIVO}_{F["nombre"]}.png'
    os.makedirs(trabajo, exist_ok=True)
    if guias:
        g = final.copy()
        d = ImageDraw.Draw(g)
        if H1 == 1920:
            for yy in (280, 1240):
                d.line([(0, yy), (W1, yy)], fill=(255, 0, 0), width=2)
            d.rectangle((853, 1152, W1, H1), outline=(255, 128, 0), width=3)
            d.rectangle((90, 280, 990, 1240), outline=(0, 200, 255), width=2)
            if F['hero']:
                d.rectangle((90, F['hero'][0], 990, F['hero'][1]), outline=(120, 255, 120), width=2)
        else:
            d.rectangle(F['zona'], outline=(0, 200, 255), width=2)
        g.save(os.path.join(trabajo, 'guias_' + nombre))
    final.resize((390, round(H1 * 390 / W1)), Image.LANCZOS).save(os.path.join(trabajo, 'movil390_' + nombre))
    return final, nombre, problemas, e


# ------------------------------------------------------------------------------------------- comprobaciones
def comprobar_pixeles(final, solo, F, fmt, umbral=14):
    """Lo que no es fondo (diferencia > umbral con el fondo solo) tiene que estar dentro de su zona."""
    a = np.asarray(final).astype(np.int16)
    b = np.asarray(solo).astype(np.int16)
    m = np.abs(a - b).max(2) > umbral
    malos = []
    H1, W1 = m.shape
    if H1 == 1350:
        zx0, zy0, zx1, zy1 = F['zona']
        fuera = m.copy()
        fuera[zy0:zy1, zx0:zx1] = False
        if fuera.any():
            ys, xs = np.nonzero(fuera)
            malos.append(('píxeles fuera del margen', int(fuera.sum()), (xs.min(), ys.min(), xs.max(), ys.max())))
        return malos
    zona_y1 = 1240                          # Historias y Reels: todo (también las cajas) en y 280-1240
    fuera = m.copy()
    fuera[280:zona_y1 + 1, 90:991] = False
    if fuera.any():
        ys, xs = np.nonzero(fuera)
        malos.append(('píxeles fuera de la zona segura', int(fuera.sum()), (xs.min(), ys.min(), xs.max(), ys.max())))
    esquina = m[1152:, 853:]
    if esquina.any():                       # Reels y también Historias: nada en x >= 853 con y >= 1152
        ys, xs = np.nonzero(esquina)
        malos.append(('píxeles en la columna de iconos', int(esquina.sum()), (xs.min() + 853, ys.min() + 1152)))
    return malos


def comprobar_solapes(tol=3):
    """Ningún texto encima de una foto (cajas, conectores, lupas) ni encima de otro texto."""
    textos = [(t, b) for tipo, t, b in R.ELEMENTOS if tipo in ('texto', 'logo') and t.strip()]
    fotos = [(t, b) for tipo, t, b in R.ELEMENTOS if tipo == 'foto']

    def cruce(a, b):
        return min(a[2], b[2]) - max(a[0], b[0]) > tol and min(a[3], b[3]) - max(a[1], b[1]) > tol
    malos = [('texto sobre foto', t, f) for t, a in textos for f, b in fotos if cruce(a, b)]
    sueltos = [(t, b) for tipo, t, b in R.ELEMENTOS if tipo in ('texto', 'logo') and t.strip()
               and not (tipo == 'logo' and t == 'pillatumovil')]       # la caja del logo entero contiene sus letras
    textos = sueltos
    for i in range(len(textos)):
        for j in range(i + 1, len(textos)):
            if cruce(textos[i][1], textos[j][1]):
                malos.append(('texto sobre texto', textos[i][0], textos[j][0]))
    return malos


def comprobar_letra():
    malos = [('letra pequeña', t, round(s, 1)) for t, s in TAMANOS if s < LETRA_MIN - 1e-6]
    malos += [('precio de Apple pequeño', t, round(s, 1)) for t, s in TAMANOS if '38,00' in t and s < APPLE_MIN]
    return malos


MARCAS = ['samsung', 'xiaomi', 'huawei', 'anker', 'belkin', 'ugreen', 'baseus', 'amazon', 'aliexpress', 'temu',
          'shein', 'google', 'oppo', 'realme', 'motorola', 'mediamarkt', 'media markt', 'fnac', 'el corte inglés',
          'carrefour', 'worten', 'pccomponentes', 'wallapop', 'ebay', 'spigen', 'esr', 'mophie', 'vention', 'tp-link']
PROHIBIDO = [r'24\s*[-–/]\s*48', r'\b\d+\s*h\b', r'\bhoras?\b', r'llega', r'entreg', r'\brecib', r'\bplazo',
             r'\bantes\b', r'inteligencia artificial', r'hecho con', r'\bmfi\b', r'distribuidor',
             r'oficial', r'garant', r'devoluci', r'el más barato', r'más barat', r'\bmejor precio\b', r'tachad',
             r'\btú\b', r'\btu\b', r'\bte\b', r'\bti\b', r'\btus\b', r'contigo', r'\btienes\b', r'\bpuedes\b',
             r'\belige\b', r'\btoca\b', r'\bcompra\b', r'\bpide\b', r'\bmira\b', r'\bfíjate\b', r'\bhazte\b',
             r'últimas? unidades', r'quedan pocas', r'\bsolo hoy\b', r'\bcorre\b', r'agot', r'\burgente',
             r'dañará', r'estropeará', r'solo funciona', r'certificado por nosotros', r'\bchip\b', r'capa interna',
             r'para navidad', r'antes de navidad', r'nochebuena', r'\bmañana\b']
PROHIBIDO_MAYUS = [r'\bIA\b', r'\bI\.A\.']          # «IA» con mayúsculas (en minúsculas es parte de palabras)


def todos_los_textos(V):
    s = []
    for v in TEXTOS.values():
        s += [v] if isinstance(v, str) else list(v)
    s += [BARRA, LEGAL, META['principal'], META['descripcion']] + META['titulares']
    return [x.format(**V).replace('*', '') for x in s]


def revisar_textos(V):
    malos = []
    for t in todos_los_textos(V):
        tl = t.lower()
        malos += [(p, t[:60]) for p in PROHIBIDO if re.search(p, t, re.I)]
        malos += [(p, t[:60]) for p in PROHIBIDO_MAYUS if re.search(p, t)]
        malos += [(m, t[:60]) for m in MARCAS if re.search(r'\b' + re.escape(m) + r'\b', tl)]
        # precio de Apple siempre con su fecha, en la misma frase
        for m in re.finditer(re.escape(V['apple']), t):
            if not re.search(r'precio del ' + re.escape(V['fecha']), t[m.end():m.end() + 60]):
                malos.append(('precio de Apple sin «precio del <fecha>» a continuación', t[:60]))
        # fechas: solo la del precio de Apple y la del fin del regalo
        for m in re.finditer(r'\b\d{1,2}/\d{1,2}(/\d{2,4})?\b', t):
            if not t[max(0, m.start() - 11):m.start()].endswith('precio del '):
                malos.append(('fecha que no es la del precio de Apple', m.group(0)))
        for m in re.finditer(r'\b\d{1,2} de (enero|febrero|diciembre)\b', t):
            if m.group(0) != V['fin'] or not t[max(0, m.start() - 9):m.start()].endswith('hasta el '):
                malos.append(('fecha que no es «hasta el <fin del regalo>»', m.group(0)))
        if re.search(r'[\u2600-\u27BF\U0001F300-\U0001FAFF]', t):
            malos.append(('emoji', t[:40]))
    return malos


def escribir_textos_md(V, ruta, nombres):
    p = META['principal'].format(**V)
    tit = [x.format(**V) for x in META['titulares']]
    des = META['descripcion'].format(**V)
    md = f"""# «¿Original o genérico?» — imagen para Meta (Facebook e Instagram)

Del 21/12/2026 al 06/01/2027 (Reyes). La única fecha del anuncio, aparte de la del precio de Apple, es la del cable de regalo.
Precio de Apple comprobado en apple.com/es el {V['fecha']}: adaptador USB-C de 20 W (MD3J4ZM/A) 19,00 €, cable de
carga USB-C de 60 W de 1 m (MW493ZM/A) 19,00 €, cable de USB-C a Lightning de 1 m (MUQ93ZM/A) 19,00 €.
Señales del conector: soporte de Apple, artículo 111103 (https://support.apple.com/es-es/111103), comprobado el {V['fecha']}.

## Imágenes

| Ubicación | Archivo |
|---|---|
| Feed de Facebook e Instagram (4:5) | `{nombres.get('4x5', '')}` |
| Historias de Facebook e Instagram (9:16) | `{nombres.get('9x16', '')}` |
| Reels de Facebook e Instagram (9:16) | `{nombres.get('reels', '')}` |

Las dos 9:16 son la misma composición: todo (texto, conectores y cajas) dentro de x 90-990, y 280-1240, y nada en la
esquina de los iconos (x 853 o más con y 1152 o más), así que valen para Historias y para Reels.

## Texto principal

{p}

## Titulares (para probar uno contra otro)

1. {tit[0]}
2. {tit[1]}

## Descripción

{des}

## Botón y enlace

- Botón: «Comprar».
- Enlace: https://pillatumovil.com

## Notas

- El precio de Apple va siempre con su fecha y nunca tachado. Si Apple cambia el precio, se vuelve a comprobar y se
  regenera con `python3 tools/anuncio_original_generico.py --apple-fecha DD/MM/AAAA`.
- Las señales (una sola pieza, liso, contactos redondeados / más de una pieza, áspero o irregular, contactos
  cuadrados) son las que da Apple para el conector Lightning. El aviso de Apple es condicional: con un accesorio
  falsificado o sin certificación, el iPhone «se podría estropear». Mantener siempre el condicional.
- Desde el 07/01/2027 el cable de regalo ya no vale: retirar el anuncio (el regalo sale en la imagen, en el texto
  principal y en la descripción).
"""
    open(ruta, 'w', encoding='utf-8').write(md)


def vista_movil(rutas, destino):
    """Las imágenes a 390 px de ancho (lo que ocupan en la pantalla de un móvil), una al lado de otra."""
    ims = [(os.path.basename(r), Image.open(r).convert('RGB')) for r in rutas]
    cw = 390
    hs = [round(im.height * cw / im.width) for _, im in ims]
    Wt = len(ims) * (cw + 24) + 24
    Ht = max(hs) + 80
    hoja = Image.new('RGB', (Wt, Ht), (36, 40, 52))
    d = ImageDraw.Draw(hoja)
    f = R.ImageFont.truetype(f'{R.FUENTES}/Archivo.ttf', 16)
    f.set_variation_by_axes([600, 100])
    for i, ((n, im), h) in enumerate(zip(ims, hs)):
        x = 24 + i * (cw + 24)
        hoja.paste(im.resize((cw, h), Image.LANCZOS), (x, 24))
        d.text((x, 24 + h + 10), n.replace('.png', ''), font=f, fill=(230, 230, 230))
    hoja.save(destino, optimize=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--formatos', default=','.join(FORMATOS))
    ap.add_argument('--salida', default=SALIDA)
    ap.add_argument('--trabajo', default=os.path.join(tempfile.gettempdir(), 'anuncio_original_generico'))
    ap.add_argument('--apple-fecha', default='21/12/2026')
    ap.add_argument('--apple-precio', default='38.00')
    ap.add_argument('--precio-1', default='19.99')
    ap.add_argument('--precio-2', default='33.99')
    ap.add_argument('--precio-3', default='45.99')
    ap.add_argument('--fin', default='6 de enero')
    ap.add_argument('--textos', default=None)
    ap.add_argument('--guias', action='store_true')
    ap.add_argument('--sin-hoja', action='store_true')
    a = ap.parse_args()
    cv2.setNumThreads(2)
    if a.textos:
        TEXTOS.update(json.load(open(a.textos, encoding='utf-8')))
    V = valores(a)
    malos = revisar_textos(V)
    if malos:
        for m in malos:
            print('TEXTO NO PERMITIDO:', m)
        sys.exit(1)
    os.makedirs(a.salida, exist_ok=True)
    rutas, nombres, fallos = [], {}, 0
    for fmt in a.formatos.split(','):
        im, nombre, problemas, e = componer(fmt, V, a.trabajo, a.guias)
        if problemas:
            print(f'{nombre}: escala {e:.2f}  NO SE GUARDA:')
            for p in problemas:
                print('   ', p)
            im.save(os.path.join(a.trabajo, 'MAL_' + nombre))
            fallos += 1
            continue
        ruta = os.path.join(a.salida, nombre)
        im.save(ruta, optimize=True)
        rutas.append(ruta)
        nombres[fmt] = nombre
        print(f'{nombre}: escala {e:.2f}, letra mínima {min(s for _, s in TAMANOS):.1f} px, zonas y píxeles OK')
    if len(nombres) == len(FORMATOS):
        escribir_textos_md(V, os.path.join(a.salida, 'textos.md'), nombres)
        print('textos:', os.path.join(a.salida, 'textos.md'))
    if not a.sin_hoja and rutas:
        hoja = os.path.join(a.salida, 'vista_movil.png')
        vista_movil(rutas, hoja)
        print('vista de móvil:', hoja)
    sys.exit(1 if fallos else 0)


if __name__ == '__main__':
    main()
