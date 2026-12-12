# -*- coding: utf-8 -*-
"""Anuncios estáticos de Navidad y Reyes de Pillatumovil (conceptos 2, 3 y 4 del plan de diciembre).

Plan: anuncios/2026-12/plan-diciembre.md (12/12/2026). Textos para Meta: anuncios/2026-12/estaticos/textos_meta.md.

Uso (desde cualquier carpeta):
  python3 tools/anuncio_regalo_dic.py                       -> todos los anuncios en los 3 formatos + hoja de contactos
  python3 tools/anuncio_regalo_dic.py --anuncios A2,A3 --formatos 4x5,reels
  opciones: --salida DIR (por defecto anuncios/2026-12/estaticos)   --trabajo DIR (comprobaciones, fuera del repo)
            --apple-fecha 12/12/2026 --apple-precio 38.00 (precio de Apple, adaptador 19,00 + cable 19,00, con fecha)
            --precio-1 19.99 --precio-2 33.99 --precio-3 45.99   --fin "6 de enero" (fin real del regalo)
            --textos FICHERO.json (cambia cualquier texto de cualquier anuncio: {"A3": {"sub": "..."}})
            --guias (copias con las zonas de Meta dibujadas, en --trabajo)   --sin-hoja (sin hoja de contactos)

Anuncios (ver ANUNCIOS abajo; en los textos, *así* va en oro y «\n» parte la línea):
  A2   «Uno para el iPhone que regala. Otro para el suyo.»: 2 packs 33,99 € + cable de regalo. Hasta el 6/1.
  A2b  el mismo con «El 2.º pack, 14,00 € más» en vez de «17,00 € cada pack» (para probar una contra otra).
  A3   «Si regala un iPhone, regale también el cargador.» sin fecha de entrega (el de reserva, hasta el 6/1).
  A3n  el mismo con «Pida hasta el miércoles 16/12 / y le llega antes del jueves 24/12 (península)».
  A3r  «Para Reyes: …» con «Para Reyes, pida hasta el domingo 27/12 (península)».
       A3n y A3r llevan _SOLO-SI-CORREOS-DIARIO en el nombre: solo valen si el dueño lleva los paquetes a Correos
       cada día laborable (si no, las fechas no son verdad). Sin ese compromiso se usa A3.
  A4p  «¿Estrena iPhone?» con el regalo (del 25/12 al 06/01).
  A4e  «¿Le han regalado un iPhone?» sin regalo y sin precio de Apple (desde el 07/01).

Formatos (1080 de ancho):
  4x5    1080x1350, Feed. Todo dentro de un margen de 72 px.
  (En 9x16 no hay logo: la cabecera de Historias y Reels ya enseña el nombre y la foto de la página.)
  9x16   1080x1920, Historias. Todo el TEXTO en x 90-990, y 280-1240, y ningún texto en x >= 853 con y >= 1152
         (la letra pequeña va a la izquierda, como el titular). En A3 y A4 la foto del pack va debajo,
         sola y sin rótulos (y 1262-1556, por encima del botón y la barra de respuesta de Historias); en A2 el
         producto lleva rótulos («×2», «De regalo»), así que va dentro de 280-1240 como en Reels.
  reels  1080x1920, Reels. TODO (texto y foto) en x 90-990, y 280-1240, y nada en la columna de iconos
         (x >= 853 con y >= 1152).

Producto: SOLO fotos reales del dueño, con correcciones de foto normales (enderezar la perspectiva, balance de
blancos, luz pareja), nada generado con IA:
  - las dos cajas precintadas: fotos/reales/cajas-frente-usb-c.jpg (las dos cajas de arriba). Frontal enderezado
    con las esquinas medidas a mano de tools/caja3d_texturas.py, sin superresolución; pestaña de colgar recortada
    de la misma foto con su ojal (hueco). Proporciones reales: cargador 79 x 85,6 mm, cable 67 x 65 mm.
  - el cable de regalo: fotos/recortes/cable.png (recorte de fotos/reales/cable-usb-c-enrollado.jpg), quitando la
    madera de la mesa que se veía por dentro del rollo.
  NO se usan fotos/estudio/ ni estudio-ia/ (Higgsfield), fotos/estudio-pro/ (Higgsfield) ni fotos/cine/ (cajas mal).

Reglas del dueño que cumple (revisar_textos() y comprobar() lo miran en cada imagen; si algo falla, sale con
código 1): de usted; sin «antes» ni precios tachados; precio
de Apple siempre con «precio del <fecha>»; sin «24-48 h» ni plazos en los anuncios sin fecha; sin «Vídeo hecho con
IA»; sin «mismo adaptador y mismo cable» ni nada de compras o márgenes; la garantía y las devoluciones no se venden.
Letra mínima, para que se lea en el móvil: comparación con Apple ≥ 27 px y letra pequeña 25 px (en 1080 de ancho).
Se dibuja a 2x y se reduce con LANCZOS.
"""
import argparse
import json
import os
import re
import sys
import tempfile
from decimal import Decimal, ROUND_HALF_UP

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))   # pillatumovil/
FOTO_CAJAS = f'{RAIZ}/fotos/reales/cajas-frente-usb-c.jpg'
FOTO_CABLE = f'{RAIZ}/fotos/recortes/cable.png'
FUENTES = f'{RAIZ}/tools/fuentes'
SALIDA = f'{RAIZ}/anuncios/2026-12/estaticos'

NOCHE = (11, 15, 26)
MARFIL = (244, 241, 234)
ORO = (214, 180, 112)
ORO_G = [(0.0, (248, 232, 187)), (0.5, (220, 187, 118)), (1.0, (169, 132, 62))]
ORO_CLARO = (240, 214, 150)
TARJETA = (21, 26, 39)
TARJETA_BORDE = (58, 64, 82)
K = 2

# =====================================================================================================
# ANUNCIOS. Marcadores: {p1} 1 pack, {t2} 2 packs, {t3} 3 packs, {c2} cada pack con 2, {mas2} lo que añade el
# 2.º pack, {apple} precio de Apple, {fecha} día de la comprobación, {fin} fin del regalo.
# pildora / extra: (icono, texto); icono: regalo, calendario, envio o None. Un «\n» parte la píldora en dos líneas
# donde se diga; si no, un « · » en una píldora larga la parte en dos.
# =====================================================================================================
APPLE_LINEA = 'En Apple, adaptador + cable: {apple} (precio del {fecha})'
REGALO_LINEA = 'Con 2 o 3 packs, cable de regalo · hasta el {fin}'
BARRA = 'pillatumovil.com · tienda online'
LEGAL = 'Precios con IVA. Tienda independiente, no afiliada a Apple Inc.'

ANUNCIOS = {
    'A2': dict(
        tipo='regalo2', archivo='A2_uno-para-el-iphone-que-regala',
        titular='Uno para el iPhone\nque regala.\n*Otro para el suyo.*',
        sub='La caja del iPhone no trae cargador.',
        precio=('2 packs: ', '{t2}'), precio_sub='{c2} cada pack',
        pildora=('regalo', '+ 1 cable original de Apple de regalo'),
        lineas=['Puede combinar USB-C y Lightning', 'Regalo hasta el {fin}'],
        apple=APPLE_LINEA),
    'A2b': dict(
        tipo='regalo2', archivo='A2b_uno-para-el-iphone-que-regala_segundo-pack',
        titular='Uno para el iPhone\nque regala.\n*Otro para el suyo.*',
        sub='La caja del iPhone no trae cargador.',
        precio=('2 packs: ', '{t2}'), precio_sub='El 2.º pack, {mas2} más',
        pildora=('regalo', '+ 1 cable original de Apple de regalo'),
        lineas=['Puede combinar USB-C y Lightning', 'Regalo hasta el {fin}'],
        apple=APPLE_LINEA),
    'A3': dict(
        tipo='texto', archivo='A3_si-regala-un-iphone_sin-fecha',
        titular='Si regala un iPhone, regale también el *cargador.*',
        sub='La caja del iPhone no lo trae.', sub_grande=False,
        producto='Cargador 20 W + cable\noriginales de Apple', precio='{p1}', apple=APPLE_LINEA,
        pildora=('regalo', REGALO_LINEA), extra=None),
    'A3n': dict(
        tipo='texto', archivo='A3n_si-regala-un-iphone_navidad-hasta-16-12_SOLO-SI-CORREOS-DIARIO',
        titular='Si regala un iPhone, regale también el *cargador.*',
        sub='La caja del iPhone no lo trae.', sub_grande=False,
        producto='Cargador 20 W + cable\noriginales de Apple', precio='{p1}', apple=APPLE_LINEA,
        pildora=('calendario', 'Pida hasta el miércoles 16/12\ny le llega antes del jueves 24/12 (península)'),
        extra=('regalo', REGALO_LINEA)),
    'A3r': dict(
        tipo='texto', archivo='A3r_si-regala-un-iphone_reyes-hasta-27-12_SOLO-SI-CORREOS-DIARIO',
        titular='Para Reyes: si regala un iPhone, regale también el *cargador.*',
        sub='La caja del iPhone no lo trae.', sub_grande=False,
        producto='Cargador 20 W + cable\noriginales de Apple', precio='{p1}', apple=APPLE_LINEA,
        pildora=('calendario', 'Para Reyes, pida hasta el domingo 27/12 (península)'),
        extra=('regalo', REGALO_LINEA)),
    'A4p': dict(
        tipo='texto', archivo='A4p_estrena-iphone_del-25-12-al-06-01',
        titular='¿Estrena iPhone?',
        sub='La caja trae cable, pero no *adaptador.*', sub_grande=True,
        producto='Adaptador 20 W + cable\noriginales de Apple', precio='{p1}', apple=APPLE_LINEA,
        pildora=('regalo', REGALO_LINEA), extra=None),
    'A4e': dict(
        tipo='texto', archivo='A4e_le-han-regalado-un-iphone_desde-07-01',
        titular='¿Le han regalado un iPhone?',
        sub='La caja no trae *adaptador.*', sub_grande=True,
        producto='Adaptador 20 W + cable\noriginales de Apple', precio='{p1}', apple=None,
        pildora=('envio', 'Envío gratis'), extra=None),
}

# Zonas (px 1x). flujo: donde va el texto; legal: línea pequeña; foto: dónde puede ir el producto grande (Historias).
FORMATOS = {
    '4x5': dict(W=1080, H=1350, nombre='4x5', zona=(72, 72, 1008, 1278), x0=80, x1=1000,
                flujo=(84, 1214), legal_y=1262, legal_x='centro', hero=None),
    '9x16': dict(W=1080, H=1920, nombre='9x16_historias', zona=(90, 280, 990, 1600), x0=96, x1=984,
                 flujo=(290, 1197), legal_y=1233, legal_x='izquierda', hero=(1262, 1556), texto_max_y=1240,
                 iconos_texto=(853, 1152)),
    'reels': dict(W=1080, H=1920, nombre='9x16_reels', zona=(90, 280, 990, 1240), x0=96, x1=984,
                  flujo=(290, 1150), legal_y=1203, legal_x='izquierda', hero=None, texto_max_y=1240,
                  iconos=(853, 1152)),
}

ELEMENTOS = []          # (tipo, texto, caja en px 1x) de todo lo dibujado, para comprobar las zonas


# ------------------------------------------------------------------------------------------- dinero
def eur(v):
    v = Decimal(v).quantize(Decimal('0.01'), ROUND_HALF_UP)
    e, c = f'{v:.2f}'.split('.')
    return f'{e},{c} €'


def valores(a):
    p1, t2, t3 = Decimal(a.precio_1), Decimal(a.precio_2), Decimal(a.precio_3)
    return dict(p1=eur(p1), t2=eur(t2), t3=eur(t3), c2=eur(t2 / 2), mas2=eur(t2 - p1),
                apple=eur(a.apple_precio), fecha=a.apple_fecha, fin=a.fin)


# ------------------------------------------------------------------------------------------- letras
_cache = {}


def fuente(path, size, peso, ancho=None):
    key = (path, round(size * K), peso, ancho)
    if key not in _cache:
        f = ImageFont.truetype(path, round(size * K))
        f.set_variation_by_axes([peso] if ancho is None else [peso, ancho])
        _cache[key] = f
    return _cache[key]


def U(size, peso=800):
    return fuente(f'{FUENTES}/Unbounded.ttf', size, peso)


def A(size, peso=600, ancho=100):
    return fuente(f'{FUENTES}/Archivo.ttf', size, peso, ancho)


def largo(t, f):
    return f.getlength(t) / K


def gradiente_oro(w, h):
    t = np.linspace(0, 1, max(h, 2))[:, None]
    out = np.zeros((max(h, 2), max(w, 1), 3), np.float32)
    for i in range(len(ORO_G) - 1):
        t0, c0 = ORO_G[i]
        t1, c1 = ORO_G[i + 1]
        k = np.clip((t - t0) / (t1 - t0), 0, 1)
        sel = (t >= t0) & (t <= t1)
        col = np.array(c0, np.float32) * (1 - k) + np.array(c1, np.float32) * k
        out = np.where(sel[..., None], np.broadcast_to(col[:, None, :], out.shape), out)
    return out[:h, :w]


def pegar_color(lienzo, mascara, color=None, oro=False, alpha=1.0, caja_oro=None):
    bb = mascara.getbbox()
    if bb is None:
        return None
    if alpha < 1:
        mascara = mascara.point(lambda v: int(v * alpha))
    if oro:
        x0, y0, x1, y1 = caja_oro or bb
        g = gradiente_oro(int(x1 - x0), int(y1 - y0))
        relleno = Image.new('RGB', lienzo.size, ORO)
        relleno.paste(Image.fromarray(g.astype(np.uint8)), (int(x0), int(y0)))
    else:
        relleno = Image.new('RGB', lienzo.size, color)
    lienzo.paste(relleno, (0, 0), mascara)
    return bb


def texto(lienzo, xy, t, f, color=MARFIL, anchor='ls', oro=False, alpha=1.0, tipo='texto', caja_oro=None):
    capa = Image.new('L', lienzo.size, 0)
    ImageDraw.Draw(capa).text((xy[0] * K, xy[1] * K), t, font=f, fill=255, anchor=anchor)
    bb = pegar_color(lienzo, capa, color, oro, alpha, caja_oro)
    if bb is None:
        return None
    bb = tuple(v / K for v in bb)
    ELEMENTOS.append((tipo, t, bb))
    return bb


def redondeado(lienzo, box, r, fill=None, outline=None, width=0, oro=False, alpha=1.0):
    ELEMENTOS.append(('forma', '', tuple(box)))
    b = [v * K for v in box]
    if oro or fill is not None:
        capa = Image.new('L', lienzo.size, 0)
        ImageDraw.Draw(capa).rounded_rectangle(b, r * K, fill=255)
        pegar_color(lienzo, capa, fill, oro, alpha)
    if outline is not None and width:
        borde = Image.new('L', lienzo.size, 0)
        ImageDraw.Draw(borde).rounded_rectangle(b, r * K, outline=255, width=round(width * K))
        pegar_color(lienzo, borde, None if outline == 'oro' else outline, oro=(outline == 'oro'))


# ------------------------------------------------------------------------------------------- iconos
def icono(lienzo, tipo, x, y, s, color=None, oro=False, fondo=NOCHE):
    """Iconos en una rejilla de 40 (x, y = esquina superior izquierda, s = lado, px 1x).
    regalo: el mismo dibujo que icono() de tools/video_dependienta_dic.py."""
    S = 4
    n = int(round(s * K * S)) + 8
    m = Image.new('L', (n, n), 0)
    d = ImageDraw.Draw(m)
    k = s * K * S / 40
    R = lambda p, q, r, t: (4 + p * k, 4 + q * k, 4 + r * k, 4 + t * k)   # noqa: E731
    if tipo == 'regalo':
        d.rounded_rectangle(R(1, 11, 39, 19), radius=2 * k, fill=255)
        d.rounded_rectangle(R(4, 21, 36, 39), radius=2 * k, fill=255)
        d.rectangle(R(17.5, 11, 22.5, 39), fill=0)
        d.ellipse(R(8, 1, 20, 12), outline=255, width=max(2, round(3.2 * k)))
        d.ellipse(R(20, 1, 32, 12), outline=255, width=max(2, round(3.2 * k)))
    elif tipo == 'calendario':
        d.rounded_rectangle(R(2, 6, 38, 38), radius=5 * k, fill=255)
        d.rounded_rectangle(R(6, 16, 34, 34), radius=2 * k, fill=0)
        d.rounded_rectangle(R(9, 1, 14, 11), radius=2 * k, fill=255)
        d.rounded_rectangle(R(26, 1, 31, 11), radius=2 * k, fill=255)
        for cx, cy in ((12, 21), (20, 21), (28, 21), (12, 28), (20, 28)):
            d.rounded_rectangle(R(cx - 2.6, cy - 2.4, cx + 2.6, cy + 2.4), radius=1 * k, fill=255)
    elif tipo == 'envio':
        d.rounded_rectangle(R(1, 8, 25, 29), radius=2.5 * k, fill=255)
        d.polygon([R(27, 13, 0, 0)[:2], R(34, 13, 0, 0)[:2], R(39, 21, 0, 0)[:2], R(39, 29, 0, 0)[:2],
                   R(27, 29, 0, 0)[:2]], fill=255)
        d.polygon([R(29, 16, 0, 0)[:2], R(33, 16, 0, 0)[:2], R(36, 21, 0, 0)[:2], R(29, 21, 0, 0)[:2]], fill=0)
        for cx in (9, 31):
            d.ellipse(R(cx - 6, 26, cx + 6, 38), fill=0)
            d.ellipse(R(cx - 4.2, 27.8, cx + 4.2, 36.2), fill=255)
    m = m.resize((n // S, n // S), Image.LANCZOS)
    capa = Image.new('L', lienzo.size, 0)
    capa.paste(m, (round(x * K - 1), round(y * K - 1)))
    pegar_color(lienzo, capa, color, oro)
    ELEMENTOS.append(('icono', tipo, (x, y, x + s, y + s)))


# ------------------------------------------------------------------------------------------- logo
def logo(lienzo, x, y_base, size):
    """Logo de la web (el de anuncios/2026-11/imagen-packs/hacer.py): móvil como asta de la P dorada +
    «pilla·tu·movil» (tu en oro), Unbounded 700."""
    f = U(size, 700)
    alto = size * 1.20
    w = alto * 0.40
    y1 = y_base + size * 0.10
    y0 = y1 - alto
    s = 6
    ancho_total = w * 2.05
    Wc, Hc = int(ancho_total * K * s) + 8, int(alto * K * s) + 8
    m = Image.new('L', (Wc, Hc), 0)
    d = ImageDraw.Draw(m)
    g = w * 0.42 * K * s
    r = alto * 0.245 * K * s
    cx = w * 0.98 * K * s
    yt = g / 2 + 4
    yb = yt + 2 * r
    cy = (yt + yb) / 2
    d.ellipse((cx - r - g / 2, cy - r - g / 2, cx + r + g / 2, cy + r + g / 2), fill=255)
    d.ellipse((cx - r + g / 2, cy - r + g / 2, cx + r - g / 2, cy + r - g / 2), fill=0)
    d.rectangle((0, 0, cx, Hc), fill=0)
    d.rectangle((w * 0.5 * K * s, yt - g / 2, cx, yt + g / 2), fill=255)
    d.rectangle((w * 0.5 * K * s, yb - g / 2, cx, yb + g / 2), fill=255)
    m = m.resize((Wc // s, Hc // s), Image.LANCZOS)
    capa = Image.new('L', lienzo.size, 0)
    capa.paste(m, (round(x * K), round(y0 * K)))
    pegar_color(lienzo, capa, oro=True)
    for col, ww in (((176, 182, 196), 0), ((16, 21, 36), w * 0.085)):
        m = Image.new('L', (Wc, Hc), 0)
        e = ww * K * s
        ImageDraw.Draw(m).rounded_rectangle((4 + e, 4 + e, w * K * s - e, alto * K * s - e),
                                            radius=w * 0.30 * K * s - e, fill=255)
        m = m.resize((Wc // s, Hc // s), Image.LANCZOS)
        capa = Image.new('L', lienzo.size, 0)
        capa.paste(m, (round(x * K), round(y0 * K)))
        pegar_color(lienzo, capa, col)
    redondeado(lienzo, (x + w * 0.34, y0 + alto * 0.075, x + w * 0.66, y0 + alto * 0.075 + w * 0.10), w * 0.05,
               fill=(60, 66, 82))
    cx1 = x + ancho_total + size * 0.28
    for t, c in (('pilla', MARFIL), ('tu', None), ('movil', MARFIL)):
        texto(lienzo, (cx1, y_base), t, f, c, oro=(c is None), tipo='logo')
        cx1 += largo(t, f)
    ELEMENTOS.append(('logo', 'pillatumovil', (x, y0, cx1, y1)))
    return cx1


# ------------------------------------------------------------------------------------------- producto (fotos reales)
# Esquinas del frontal (TL TR BR BL, px de la foto) medidas a mano en tools/caja3d_texturas.py; pestañas medidas
# aquí sobre la misma foto (cuadrilátero de la pestaña y su ojal, en proporción del ancho de la pestaña).
CAJAS = {
    'cargador': dict(mm=(79.0, 79.0 / 0.923), frente=[(298, 475), (1042, 457), (1040, 1243), (421, 1250)],
                     pestana=dict(q=[(503, 364), (905, 353), (906, 433), (476, 444)], ancho=0.574, alto=0.42,
                                  r=0.09, s0=0.125, s1=0.87, sy=0.42, sh=0.07, bx=0.495, by=0.39, br=0.106)),
    'cable': dict(mm=(67.0, 67.0 / 1.03), frente=[(1126, 702), (1784, 700), (1724, 1305), (1126, 1306)],
                  pestana=dict(q=[(1250, 548), (1597, 548), (1597, 690), (1250, 690)], ancho=0.527, alto=0.41,
                               r=0.09, s0=0.09, s1=0.885, sy=0.48, sh=0.076, bx=0.485, by=0.48, br=0.109)),
}
HUECO_MM = 5.0
PX_MM = 10          # resolución a la que se enderezan las caras (la foto tiene ~9,5 px/mm)
_foto = {}


def _foto_cajas():
    if 'cajas' not in _foto:
        _foto['cajas'] = cv2.cvtColor(cv2.imread(FOTO_CAJAS), cv2.COLOR_BGR2RGB).astype(np.float32)
    return _foto['cajas']


def _enderezar(q, w, h):
    M = cv2.getPerspectiveTransform(np.float32(q), np.float32([(0, 0), (w, 0), (w, h), (0, h)]))
    return cv2.warpPerspective(_foto_cajas(), M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def _luz_plana(f, papel_obj, mascara=None):
    """Luz pareja y papel neutro (método de tools/caja3d_texturas.py: superficie de grado 3 por canal ajustada solo
    con el papel, que es lo más claro de cada zona). La impresión conserva su contraste."""
    h, w = f.shape[:2]
    pw = 240
    p = cv2.resize(f, (pw, max(2, int(pw * h / w))), interpolation=cv2.INTER_AREA)
    ph = p.shape[0]
    gris = p.mean(2)
    tope = cv2.dilate(gris, np.ones((35, 35), np.uint8))
    papel = gris > tope * 0.93
    if mascara is not None:
        papel &= cv2.resize(mascara, (pw, ph), interpolation=cv2.INTER_AREA) > 0.99
    yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float64)
    base = lambda x, y: np.stack([x ** i * y ** j for i in range(4) for j in range(4 - i)], -1)   # noqa: E731
    Am = base(xx[papel] / pw * 2 - 1, yy[papel] / ph * 2 - 1)
    YY, XX = np.mgrid[0:h, 0:w].astype(np.float32)
    B = base(XX / w * 2 - 1, YY / h * 2 - 1)
    out = np.empty_like(f)
    for c in range(3):
        coef, *_ = np.linalg.lstsq(Am, p[..., c][papel].astype(np.float64), rcond=None)
        out[..., c] = f[..., c] / np.maximum(B @ coef.astype(np.float32), 1) * papel_obj[c]
    return np.clip(out, 0, 255)


def _mascara_pestana(w, h, p):
    S = 4
    m = Image.new('L', (w * S, h * S), 0)
    d = ImageDraw.Draw(m)
    r = p['r'] * w * S
    d.rounded_rectangle((0, 0, w * S - 1, h * S + 2 * r), radius=r, fill=255)
    cy = p['sy'] * h * S
    hh = p['sh'] * w * S
    d.rounded_rectangle((p['s0'] * w * S, cy - hh, p['s1'] * w * S, cy + hh), radius=hh, fill=0)
    br, bx, by = p['br'] * w * S, p['bx'] * w * S, p['by'] * h * S
    d.ellipse((bx - br, by - br, bx + br, by + br), fill=0)
    return np.asarray(m.resize((w, h), Image.LANCZOS)).astype(np.float32) / 255


def caja_real(nombre):
    """RGBA float (0-255, alfa 0-1) de una caja: frontal enderezado + pestaña, a PX_MM px/mm, de frente."""
    c = CAJAS[nombre]
    wmm, hmm = c['mm']
    W, H = int(round(wmm * PX_MM)), int(round(hmm * PX_MM))
    m = 0.006                                    # fuera el filo de la arista (como caja3d_texturas.py)
    mx, my = int(W * m) + 1, int(H * m) + 1
    cara = _enderezar(c['frente'], W + 2 * mx, H + 2 * my)[my:my + H, mx:mx + W]
    cara = _luz_plana(cara, (240, 239, 236))
    # luz de estudio suave: algo más clara arriba y a la izquierda, sin quemar el papel
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    luz = 1.015 - 0.055 * (yy / H) - 0.025 * (xx / W)
    borde = np.minimum.reduce([xx, W - 1 - xx, yy, H - 1 - yy]) / (0.012 * W)
    luz *= 0.93 + 0.07 * np.clip(borde, 0, 1)          # arista algo más oscura: la caja no parece una pegatina
    cara = np.clip(cara * luz[..., None], 0, 255)
    p = c['pestana']
    pw = int(round(W * p['ancho']))
    ph = int(round(pw * p['alto']))
    pest = _enderezar(p['q'], pw, ph)
    pm = _mascara_pestana(pw, ph, p)
    pest = _luz_plana(pest, (233, 232, 229), pm)
    pest *= (0.99 - 0.05 * np.linspace(0, 1, ph))[:, None, None]
    out = np.zeros((H + ph, W, 4), np.float32)
    px0 = (W - pw) // 2
    out[:ph, px0:px0 + pw, :3] = pest
    out[:ph, px0:px0 + pw, 3] = pm
    out[ph:, :, :3] = cara
    # esquinas del frontal apenas redondeadas (cartón)
    r = 0.7 * PX_MM
    em = Image.new('L', (W * 4, H * 4), 0)
    ImageDraw.Draw(em).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), radius=r * 4, fill=255)
    out[ph:, :, 3] = np.asarray(em.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
    return out, ph


def pack_real():
    """Las dos cajas de un pack, de frente y apoyadas en la misma línea. Devuelve RGBA y la y de apoyo."""
    if 'pack' in _foto:
        return _foto['pack']
    a, pa = caja_real('cargador')
    b, pb = caja_real('cable')
    hueco = int(round(HUECO_MM * PX_MM))
    H = max(a.shape[0], b.shape[0])
    W = a.shape[1] + hueco + b.shape[1]
    out = np.zeros((H, W, 4), np.float32)
    out[H - a.shape[0]:, :a.shape[1]] = a
    out[H - b.shape[0]:, a.shape[1] + hueco:] = b
    cajas = [(0, a.shape[1], H - a.shape[0] + pa), (a.shape[1] + hueco, W, H - b.shape[0] + pb)]
    _foto['pack'] = (out, cajas)
    return _foto['pack']


def cable_real():
    """Cable de regalo: recorte de la foto real, sin la madera de la mesa que asomaba por dentro del rollo."""
    if 'cable' in _foto:
        return _foto['cable']
    c = np.asarray(Image.open(FOTO_CABLE).convert('RGBA')).astype(np.float32)
    rgb, al = c[..., :3], c[..., 3] / 255
    hsv = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
    Hh, S = hsv[..., 0] * 2, hsv[..., 1] / 255
    madera = ((Hh > 5) & (Hh < 48) & (S > 0.22)).astype(np.uint8)
    madera = cv2.morphologyEx(madera, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(madera)
    grande = np.zeros_like(madera)
    for i in range(1, n):
        if st[i, 4] > 1500:
            grande[lab == i] = 1
    grande = cv2.morphologyEx(grande, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8))
    cnts, _ = cv2.findContours(grande, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    hueco = np.zeros_like(grande)
    cv2.drawContours(hueco, cnts, -1, 1, -1)
    hueco = cv2.GaussianBlur(cv2.dilate(hueco, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 1.2)
    al = al * (1 - hueco)
    resto = madera.astype(np.float32) * (1 - (hueco > 0.5))
    al = al * (1 - cv2.GaussianBlur(resto, (0, 0), 1.0) * 0.9)
    # motas sueltas que quedan dentro del hueco
    sol = (al > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(sol)
    if n > 2:
        mayor = 1 + int(np.argmax(st[1:, 4]))
        al = al * ((lab == mayor) | (cv2.dilate((lab == mayor).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0))
    # balance de blancos: el cartón y el cable, blancos neutros (la foto tira a azul)
    claro = (al > 0.95) & (rgb.mean(2) > np.percentile(rgb.mean(2)[al > 0.95], 80))
    ref = rgb[claro].mean(0)
    rgb = np.clip(rgb * (np.array([236, 235, 232], np.float32) / ref), 0, 255)
    ys, xs = np.nonzero(al > 0.02)
    rgb, al = rgb[ys.min():ys.max() + 1, xs.min():xs.max() + 1], al[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    _foto['cable'] = np.dstack([rgb, al])
    return _foto['cable']


def _escalar(rgba, w, h):
    rgb, a = rgba[..., :3], rgba[..., 3:]
    pm = cv2.resize(rgb * a, (w, h), interpolation=cv2.INTER_AREA if w < rgba.shape[1] else cv2.INTER_LANCZOS4)
    aa = cv2.resize(a[..., 0], (w, h), interpolation=cv2.INTER_AREA if w < rgba.shape[1] else cv2.INTER_LANCZOS4)
    aa = np.clip(aa, 0, 1)
    rgb2 = np.where(aa[..., None] > 1e-3, pm / np.maximum(aa[..., None], 1e-3), 0)
    return np.dstack([np.clip(rgb2, 0, 255), aa])


def poner_foto(img, rgba, x, y, reflejo=0.12, sombra=True, apoyos=None, tipo='foto', nombre='', contacto=True):
    """Pega un RGBA (px de lienzo 2x) con la esquina superior izquierda en (x, y) y, si se pide, su reflejo en el
    suelo y la sombra de contacto. apoyos: [(x0, x1)] tramos que tocan el suelo (por defecto todo el ancho)."""
    H, W = img.shape[:2]
    h, w = rgba.shape[:2]
    x, y = int(round(x)), int(round(y))
    base = y + h
    if sombra:
        som = np.zeros((H, W), np.float32)
        for a0, a1 in (apoyos or [(0, w)]):
            cv2.rectangle(som, (x + a0 + int(0.02 * (a1 - a0)), base - 3), (x + a1 - int(0.02 * (a1 - a0)), base + 2), 1.0, -1)
        ancha = cv2.GaussianBlur(som, (0, 0), max(2.0, 0.035 * w))
        cerca = cv2.GaussianBlur(som, (0, 0), max(1.0, 0.006 * w))
        osc = np.clip(cerca * 0.75 + ancha * 0.55, 0, 0.85) if contacto else np.clip(ancha * 0.45, 0, 0.6)
        img *= (1 - osc[..., None])
    if reflejo:
        n = int(h * 0.22)
        ref = rgba[::-1][:n].copy()
        fade = (np.clip(1 - np.arange(n, dtype=np.float32) / n, 0, 1) ** 1.8)[:, None]
        ref[..., 3] *= fade * reflejo
        ref = cv2.GaussianBlur(ref, (0, 0), 1.5)
        _componer(img, ref, x, base + 2)
    _componer(img, rgba, x, y)
    ys, xs = np.nonzero(rgba[..., 3] > 0.5)
    ELEMENTOS.append((tipo, nombre, ((x + xs.min()) / K, (y + ys.min()) / K, (x + xs.max()) / K, (y + ys.max()) / K)))


def _componer(img, rgba, x, y):
    H, W = img.shape[:2]
    h, w = rgba.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    sub = rgba[y0 - y:y1 - y, x0 - x:x1 - x]
    a = sub[..., 3:4]
    img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - a) + sub[..., :3] * a


def poner_pack(img, ancho_px, cx, base_y, nombre='pack'):
    """El pack (las dos cajas) de ancho_px (px lienzo) centrado en cx con la base en base_y. Devuelve la caja."""
    pk, cajas = pack_real()
    esc = ancho_px / pk.shape[1]
    w, h = int(round(pk.shape[1] * esc)), int(round(pk.shape[0] * esc))
    r = _escalar(pk, w, h)
    x, y = cx - w / 2, base_y - h
    poner_foto(img, r, x, y, apoyos=[(int(a0 * esc), int(a1 * esc)) for a0, a1, _ in cajas], nombre=nombre)
    return (x, y, x + w, base_y), [(x + a0 * esc, y + t * esc, x + a1 * esc) for a0, a1, t in cajas]


def poner_cable(img, ancho_px, cx, base_y):
    c = cable_real()
    esc = ancho_px / c.shape[1]
    w, h = int(round(c.shape[1] * esc)), int(round(c.shape[0] * esc))
    r = _escalar(c, w, h)
    x, y = cx - w / 2, base_y - h
    poner_foto(img, r, x, y, reflejo=0.0, apoyos=[(int(0.12 * w), int(0.88 * w))], nombre='cable de regalo',
               contacto=False)
    return (x, y, x + w, base_y)


# ------------------------------------------------------------------------------------------- fondo
def fondo(W, H, halos):
    """Noche con halos de luz suaves (cx, cy, rx, ry, color, fuerza en px de lienzo), viñeta y grano fino."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.array(NOCHE, np.float32)
    img = np.broadcast_to(base, (H, W, 3)).copy()
    for cx, cy, rx, ry, col, f in halos:
        d = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
        img += np.exp(-d * 1.4)[..., None] * np.array(col, np.float32) * f
    v = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.45) / (H * 0.75)) ** 2)
    k = 0.35 * np.clip(v - 0.6, 0, 1)
    img = img * (1 - k[..., None]) + base * k[..., None]
    img += np.random.default_rng(7).normal(0, 1.2, (H, W, 1)).astype(np.float32)
    return np.clip(img, 0, 255)


# ------------------------------------------------------------------------------------------- texto con marcas
def trozos(s):
    """«uno *dos tres* cuatro» -> [(palabra, oro)], con saltos de línea forzados como ('\n', None)."""
    out = []
    oro = False
    for parte in re.split(r'(\*|\n)', s):
        if parte == '*':
            oro = not oro
        elif parte == '\n':
            out.append(('\n', None))
        else:
            for p in parte.split(' '):
                if p:
                    out.append((p, oro))
    return out


def partir(s, f, ancho):
    """Reparte las palabras en líneas que caben en `ancho` (px 1x). Devuelve [[(palabra, oro)]]."""
    lineas, act = [], []
    esp = largo(' ', f)
    for p, oro in trozos(s):
        if p == '\n':
            lineas.append(act)
            act = []
            continue
        prueba = sum(largo(q, f) for q, _ in act) + esp * len(act) + largo(p, f)
        if act and prueba > ancho:
            lineas.append(act)
            act = []
        act.append((p, oro))
    if act:
        lineas.append(act)
    return lineas


def ancho_linea(lin, f):
    return sum(largo(q, f) for q, _ in lin) + largo(' ', f) * (len(lin) - 1)


def ajustar(s, hacer_fuente, ancho, t_max, t_min, max_lineas):
    """Tamaño mayor (≤ t_max) con el que el texto cabe en `ancho` en ≤ max_lineas líneas, sin partir palabras."""
    t = t_max
    while True:
        f = hacer_fuente(t)
        lin = partir(s, f, ancho)
        if (len(lin) <= max_lineas and all(ancho_linea(li, f) <= ancho for li in lin)) or t <= t_min:
            return t, f, lin
        t -= 1


def pintar_lineas(lienzo, x, y_base, lineas, f, interlinea, color=MARFIL, alinear='izquierda', ancho=None,
                  alpha=1.0, color_oro=None):
    """Dibuja líneas de palabras; las marcadas van en oro (degradado). y_base = línea base de la primera."""
    esp = largo(' ', f)
    y = y_base
    for lin in lineas:
        w = ancho_linea(lin, f)
        xx = x if alinear == 'izquierda' else (x + (ancho - w) / 2 if alinear == 'centro' else x + ancho - w)
        # agrupa palabras seguidas del mismo color (así el degradado del oro es el mismo en toda la línea)
        grupos = []
        for p, oro in lin:
            if grupos and grupos[-1][1] == oro:
                grupos[-1][0].append(p)
            else:
                grupos.append(([p], oro))
        asc, desc = f.getmetrics()
        caja_oro = (0, (y * K) - asc, 0, (y * K) + desc * 0.3)
        for ps, oro in grupos:
            t = ' '.join(ps)
            if oro and color_oro is None:
                bb = (xx * K, caja_oro[1], (xx + largo(t, f)) * K + 2, caja_oro[3])
                texto(lienzo, (xx, y), t, f, oro=True, alpha=alpha, caja_oro=tuple(int(v) for v in bb))
            else:
                texto(lienzo, (xx, y), t, f, color_oro if oro else color, alpha=alpha)
            xx += largo(t, f) + esp
        y += interlinea


def alto_bloque(n, f, interlinea):
    asc, desc = f.getmetrics()
    return (asc / K) * 0.78 + (n - 1) * interlinea + (desc / K) * 0.35


# ------------------------------------------------------------------------------------------- piezas
def pildora(lienzo, x0, x1, y_top, ic, t, tam, estilo='borde', alinear='centro'):
    """Píldora con icono. estilo 'lleno' (oro, texto noche) o 'borde' (tarjeta noche con borde oro, texto marfil).
    Si no cabe en una línea, se parte por « · » en dos. Devuelve el alto."""
    f = A(tam, 750)
    ancho_max = x1 - x0
    ic_s = tam * 1.05 if ic else 0
    pad_x, gap = tam * 0.95, tam * 0.5
    lineas = [t]
    if '\n' in t:                               # partida a mano (fechas de entrega: dos líneas, letra grande)
        lineas = t.split('\n')
    elif ' · ' in t and len(t) > 60:            # frases largas con « · »: en dos líneas, con letra grande
        lineas = t.split(' · ', 1)
    elif largo(t, f) + ic_s + gap + 2 * pad_x > ancho_max and ' · ' in t:
        # primero, algo más pequeña (hasta un 6 %) en una línea; si no cabe, en dos líneas
        def ancho_pild(tt):
            return largo(t, A(tt, 750)) + (1.55 * tt if ic else 0) + 1.9 * tt
        t1 = tam
        while ancho_pild(t1) > ancho_max and t1 > tam * 0.94:
            t1 -= 0.5
        if ancho_pild(t1) <= ancho_max:
            tam = t1
            f = A(tam, 750)
            ic_s = tam * 1.05 if ic else 0
            pad_x, gap = tam * 0.95, tam * 0.5
        else:
            a, b = t.split(' · ', 1)
            lineas = [a, b]
    while max(largo(li, f) for li in lineas) + ic_s + gap + 2 * pad_x > ancho_max and tam > 18:
        tam -= 1
        f = A(tam, 750)
        ic_s = tam * 1.05 if ic else 0
        pad_x, gap = tam * 0.95, tam * 0.5
    il = tam * 1.28
    alto = tam * 1.95 + (len(lineas) - 1) * il
    w = max(largo(li, f) for li in lineas) + (ic_s + gap if ic else 0) + 2 * pad_x
    bx0 = x0 if alinear == 'izquierda' else x0 + (ancho_max - w) / 2
    radio = alto / 2 if len(lineas) == 1 else tam * 0.9
    if estilo == 'lleno':
        redondeado(lienzo, (bx0, y_top, bx0 + w, y_top + alto), radio, oro=True)
        col = NOCHE
    else:
        redondeado(lienzo, (bx0, y_top, bx0 + w, y_top + alto), radio, fill=TARJETA, outline='oro', width=2)
        col = MARFIL
    tx = bx0 + pad_x + (ic_s + gap if ic else 0)
    if ic:
        icono(lienzo, ic, bx0 + pad_x, y_top + alto / 2 - ic_s / 2 - tam * 0.04, ic_s,
              color=NOCHE if estilo == 'lleno' else None, oro=(estilo != 'lleno'))
    asc = f.getmetrics()[0] / K
    y0 = y_top + alto / 2 - ((len(lineas) - 1) * il) / 2 + asc * 0.36
    for i, li in enumerate(lineas):
        texto(lienzo, (tx, y0 + i * il), li, f, col if (i == 0 or estilo == 'lleno') else (226, 223, 216))
    return alto


def barra(lienzo, x0, x1, y_top, alto, t):
    redondeado(lienzo, (x0, y_top, x1, y_top + alto), alto / 2, oro=True)
    tam = alto * 0.40
    f = U(tam, 700)
    while largo(t, f) > (x1 - x0) - alto and tam > 14:
        tam -= 1
        f = U(tam, 700)
    texto(lienzo, ((x0 + x1) / 2, y_top + alto / 2 + alto * 0.02), t, f, NOCHE, anchor='mm')


def precio_grande(lienzo, x, y_base, valor, size, alinear='izquierda', ancho=None, prefijo=None, f_pref=None):
    """«19,99 €» con el € más pequeño, en oro. prefijo opcional en marfil («2 packs: »)."""
    num = valor.replace(' €', '')
    fn = U(size, 800)
    fe = U(size * 0.62, 700)
    gap = size * 0.10
    wp = largo(prefijo, f_pref) if prefijo else 0
    total = wp + largo(num, fn) + gap + largo('€', fe)
    if alinear == 'centro':
        x = x + (ancho - total) / 2
    if prefijo:
        texto(lienzo, (x, y_base), prefijo, f_pref, MARFIL)
        x += wp
    asc = fn.getmetrics()[0]
    texto(lienzo, (x, y_base), num, fn, oro=True)
    texto(lienzo, (x + largo(num, fn) + gap, y_base), '€', fe, oro=True)
    return total


def insignia(lienzo, cx, cy, r, t):
    """Círculo dorado con «×2»."""
    S = 4
    n = int(2 * r * K * S) + 8
    m = Image.new('L', (n, n), 0)
    ImageDraw.Draw(m).ellipse((4, 4, n - 4, n - 4), fill=255)
    m = m.resize((n // S, n // S), Image.LANCZOS)
    capa = Image.new('L', lienzo.size, 0)
    capa.paste(m, (round((cx - r) * K), round((cy - r) * K)))
    pegar_color(lienzo, capa, oro=True)
    borde = Image.new('L', lienzo.size, 0)
    ImageDraw.Draw(borde).ellipse(((cx - r) * K, (cy - r) * K, (cx + r) * K, (cy + r) * K), outline=255,
                                  width=round(3 * K))
    pegar_color(lienzo, borde, NOCHE)
    texto(lienzo, (cx, cy + r * 0.04), t, U(r * 0.82, 800), NOCHE, anchor='mm')
    ELEMENTOS.append(('forma', t, (cx - r, cy - r, cx + r, cy + r)))


def etiqueta_regalo(lienzo, x, y, tam):
    """Etiqueta dorada «Regalo» con el icono (se pega sobre el cable)."""
    f = A(tam, 800)
    t = 'De regalo'
    ic = tam * 1.05
    pad = tam * 0.7
    w = pad + ic + tam * 0.4 + largo(t, f) + pad
    h = tam * 1.9
    redondeado(lienzo, (x, y, x + w, y + h), h / 2, oro=True)
    icono(lienzo, 'regalo', x + pad, y + h / 2 - ic / 2 - tam * 0.04, ic, color=NOCHE)
    texto(lienzo, (x + pad + ic + tam * 0.4, y + h / 2 + 0.36 * f.getmetrics()[0] / K), t, f, NOCHE)
    return w, h


# ------------------------------------------------------------------------------------------- composición
def componer(clave, fmt, V, trabajo, guias=False):
    ad = ANUNCIOS[clave]
    F = FORMATOS[fmt]
    W1, H1 = F['W'], F['H']
    x0, x1 = F['x0'], F['x1']
    ancho = x1 - x0
    T = {k: (v.format(**V) if isinstance(v, str) else v) for k, v in ad.items()}
    for k in ('pildora', 'extra'):
        if T.get(k):
            T[k] = (T[k][0], T[k][1].format(**V))
    if T.get('precio') and isinstance(T['precio'], tuple):
        T['precio'] = tuple(p.format(**V) for p in T['precio'])
    if T.get('lineas'):
        T['lineas'] = [li.format(**V) for li in T['lineas']]
    ELEMENTOS.clear()
    es_reels, es_hist = fmt == 'reels', fmt == '9x16'
    y_ini, y_fin = F['flujo']

    # ---- piezas de texto: (alto nominal, función de dibujo) con escala e
    def p_logo(e):
        t = 30 * e
        return t * 1.25, lambda L, y: logo(L, x0, y + t * 1.12, t)

    def p_titular(e):
        tmax = {'4x5': 92, '9x16': 92, 'reels': 82}[fmt] * e
        if ad['tipo'] == 'regalo2':
            tmax = {'4x5': 78, '9x16': 84, 'reels': 70}[fmt] * e
        elif len(T['titular']) < 30:
            tmax *= 1.12                       # titular corto («¿Estrena iPhone?»): más grande
        tt, f, lin = ajustar(T['titular'], lambda t: U(t, 800), ancho, tmax, 30, 4)
        il = tt * 1.13
        h = alto_bloque(len(lin), f, il)
        return h, lambda L, y: pintar_lineas(L, x0, y + (f.getmetrics()[0] / K) * 0.78, lin, f, il)

    def p_sub(e):
        if T.get('sub_grande'):
            tmax = {'4x5': 50, '9x16': 52, 'reels': 46}[fmt] * e
            tt, f, lin = ajustar(T['sub'], lambda t: U(t, 700), ancho, tmax, 24, 2)
            il = tt * 1.2
            return alto_bloque(len(lin), f, il), lambda L, y: pintar_lineas(
                L, x0, y + (f.getmetrics()[0] / K) * 0.78, lin, f, il)
        tmax = {'4x5': 42, '9x16': 44, 'reels': 38}[fmt] * e
        if ad['tipo'] == 'regalo2':
            tmax = {'4x5': 36, '9x16': 40, 'reels': 32}[fmt] * e
        tt, f, lin = ajustar(T['sub'], lambda t: A(t, 600), ancho, tmax, 20, 2)
        il = tt * 1.2
        return alto_bloque(len(lin), f, il), lambda L, y: pintar_lineas(
            L, x0, y + (f.getmetrics()[0] / K) * 0.78, lin, f, il, alpha=0.92)

    def p_pildora(e, cual='pildora'):
        ic, t = T[cual]
        tam = {'4x5': 30, '9x16': 32, 'reels': 28}[fmt] * e
        if cual == 'extra':
            tam *= 0.86
        estilo = 'lleno' if cual == 'pildora' else 'borde'
        # alto: se mide dibujando en un lienzo de prueba (mismo código, sin efectos)
        prueba = Image.new('RGB', (W1 * K, 400 * K))
        n = len(ELEMENTOS)
        h = pildora(prueba, x0, x1, 10, ic, t, tam, estilo)
        del ELEMENTOS[n:]
        return h, lambda L, y: pildora(L, x0, x1, y, ic, t, tam, estilo)

    def p_barra(e):
        h = {'4x5': 68, '9x16': 72, 'reels': 62}[fmt] * e
        return h, lambda L, y: barra(L, x0, x1, y, h, BARRA)

    def p_lineas(e):
        tam = max({'4x5': 29, '9x16': 31, 'reels': 28}[fmt] * e, 28)     # por encima de la línea de Apple
        f = A(tam, 650)
        sep = '   ·   '
        t = sep.join(T['lineas'])
        if largo(t, f) <= ancho:
            filas = [t]
        else:
            filas = T['lineas']
        il = tam * 1.35
        h = alto_bloque(len(filas), f, il)

        def dib(L, y):
            yb = y + (f.getmetrics()[0] / K) * 0.78
            for i, fl in enumerate(filas):
                texto(L, (x0 + ancho / 2, yb + i * il), fl, f, MARFIL, anchor='ms', alpha=0.95)
        return h, dib

    def p_apple(e, alinear='centro', ancho_col=None, tam0=None):
        # comparación con Apple: con fecha y legible en el móvil (≥ 27 px en 1080 de ancho, unos 9,5 pt)
        tam = max((tam0 or {'4x5': 27, '9x16': 29, 'reels': 26}[fmt]) * e, 27)
        f = A(tam, 500)
        aw = ancho_col or ancho
        t = T['apple']
        filas = [t] if largo(t, f) <= aw else [t[:t.index(' (')], t[t.index(' (') + 1:]]
        while max(largo(fl, f) for fl in filas) > aw and tam > 20:
            tam -= 0.5
            f = A(tam, 500)
        il = tam * 1.3
        h = alto_bloque(len(filas), f, il)

        def dib(L, y, xx=None):
            yb = y + (f.getmetrics()[0] / K) * 0.78
            for i, fl in enumerate(filas):
                if alinear == 'centro':
                    texto(L, ((xx if xx is not None else x0) + aw / 2, yb + i * il), fl, f, MARFIL, anchor='ms', alpha=0.85)
                else:
                    texto(L, (xx if xx is not None else x0, yb + i * il), fl, f, MARFIL, alpha=0.85)
        return h, dib

    def p_precio2(e):
        tam = {'4x5': 84, '9x16': 92, 'reels': 74}[fmt] * e
        pref, val = T['precio']
        fp = U(tam * 0.62, 800)
        f = U(tam, 800)
        while largo(pref, fp) + largo(val, f) > ancho and tam > 40:
            tam -= 1
            fp, f = U(tam * 0.62, 800), U(tam, 800)
        asc = f.getmetrics()[0] / K
        return asc * 0.80, lambda L, y: precio_grande(L, x0, y + asc * 0.80, val, tam, 'centro', ancho, pref, fp)

    def p_precio_sub(e):
        tam = max({'4x5': 30, '9x16': 33, 'reels': 30}[fmt] * e, 29)
        f = A(tam, 650)
        asc = f.getmetrics()[0] / K
        return asc * 0.78, lambda L, y: texto(L, (x0 + ancho / 2, y + asc * 0.78), T['precio_sub'], f, MARFIL,
                                              anchor='ms', alpha=0.92)

    # ---- bloque central de los anuncios de texto: producto + precio a la izquierda y pack a la derecha
    def p_medio(e):
        tam_p = max({'4x5': 33, '9x16': 38, 'reels': 30}[fmt] * e, 28)
        tam_n = {'4x5': 112, '9x16': 132, 'reels': 98}[fmt] * e
        lado = not es_hist
        col = ancho * (0.53 if lado else 1.0)
        tam_n = tam_n if lado else tam_n * 0.92
        fp = A(tam_p, 650)
        filas = T['producto'].split('\n')
        while max(largo(fl, fp) for fl in filas) > col and tam_p > 18:
            tam_p -= 1
            fp = A(tam_p, 650)
        ilp = tam_p * 1.25
        fn = U(tam_n, 800)
        while largo(T['precio'], fn) > col and tam_n > 40:
            tam_n -= 1
            fn = U(tam_n, 800)
        h_prod = alto_bloque(len(filas), fp, ilp)
        asc_n = fn.getmetrics()[0] / K
        h_num = asc_n * 0.80
        tam_a = {'4x5': 29, '9x16': 31, 'reels': 27}[fmt]
        h_ap, dib_ap = (p_apple(e, 'izquierda' if lado else 'centro', col, tam_a) if T.get('apple') else (0, None))
        g1, g2 = tam_p * 0.75, tam_n * 0.30
        h = h_prod + g1 + h_num + (g2 + h_ap if h_ap else 0)

        def dib(L, y, img_ref):
            cx = x0 if lado else x0
            yb = y + (fp.getmetrics()[0] / K) * 0.78
            for i, fl in enumerate(filas):
                if lado:
                    texto(L, (cx, yb + i * ilp), fl, fp, MARFIL if i == 0 else ORO_CLARO)
                else:
                    texto(L, (x0 + ancho / 2, yb + i * ilp), fl, fp, MARFIL if i == 0 else ORO_CLARO, anchor='ms')
            yn = y + h_prod + g1 + h_num
            precio_grande(L, cx, yn, T['precio'], tam_n, 'izquierda' if lado else 'centro', ancho)
            if dib_ap:
                dib_ap(L, yn + g2, cx)
        return h, dib

    # ---- bloque del producto de A2 (pack x2 + cable de regalo)
    def p_visual(e):
        h = {'4x5': 330, '9x16': 300, 'reels': 250}[fmt] * e
        return h, 'visual'

    if ad['tipo'] == 'texto':
        piezas = [('logo', p_logo, 0), ('titular', p_titular, 30), ('sub', p_sub, 30), ('medio', p_medio, 46),
                  ('pildora', p_pildora, 40)]
        if T.get('extra') and not es_reels:      # en Reels no cabe con letra grande: el regalo va en el texto
            piezas.append(('extra', lambda e: p_pildora(e, 'extra'), 16))
        piezas.append(('barra', p_barra, 34))
    else:
        piezas = [('logo', p_logo, 0), ('titular', p_titular, 28), ('sub', p_sub, 16)]
        piezas.append(('visual', p_visual, 26))
        piezas += [('precio', p_precio2, 34 if not es_hist else 50), ('precio_sub', p_precio_sub, 16),
                   ('pildora', p_pildora, 26), ('lineas', p_lineas, 22)]
        if T.get('apple'):
            piezas.append(('apple', p_apple, 16))
        piezas.append(('barra', p_barra, 30))

    if H1 == 1920:
        # en Historias y Reels la cabecera de Meta ya enseña el nombre y la foto de la página: sin logo, más aire
        piezas = [pz for pz in piezas if pz[0] != 'logo']
    disp = y_fin - y_ini

    def medir(e):
        hs = [(n, *fn(e), g * e) for n, fn, g in piezas]
        return sum(h + g for _, h, _, g in hs), hs

    e = 1.0
    while True:
        tot, hs = medir(e)
        if tot <= disp or e < 0.6:
            break
        e -= 0.02
    sobra = disp - tot
    # lo que sobra: más aire entre piezas (como mucho el doble) y el resto, arriba y abajo a partes iguales
    huecos = sum(g for *_, g in hs[1:])
    extra_g = min(sobra * 0.85, huecos * 1.0)
    hero = F['hero'] if ad['tipo'] == 'texto' else None
    margen_arriba = (sobra - extra_g) / 2 if hero is None else 0
    if hero is not None:
        extra_g = min(sobra, huecos * 1.0)

    # ---- fondo y producto
    W, H = W1 * K, H1 * K
    posiciones = {}
    y = y_ini + margen_arriba
    for i, (n, h, dib, g) in enumerate(hs):
        if i > 0:
            y += g + (extra_g * g / huecos if huecos else 0)
        posiciones[n] = (y, h, dib)
        y += h

    halos = []
    pack_plan = None
    cable_plan = None
    if ad['tipo'] == 'texto':
        ym, hm, _ = posiciones['medio']
        pk, _ = pack_real()
        rp = pk.shape[0] / pk.shape[1]                     # alto / ancho del pack, con la pestaña
        if es_hist:
            y0h, y1h = F['hero']
            base = y1h - 4
            aw = min(760, (base - y0h) / rp)
            pack_plan = (aw, W1 / 2, base)
        else:
            colx = x0 + ancho * 0.56
            base = ym + hm + 6
            aw = min(x1 - colx, (hm + 40) / rp)
            pack_plan = (aw, x1 - aw / 2, base)
        halos.append((pack_plan[1] * K, (pack_plan[2] - pack_plan[0] * rp * 0.5) * K, pack_plan[0] * 0.95 * K,
                      pack_plan[0] * 0.6 * K, (30, 28, 30), 1.0))
    else:
        yv, hv, _ = posiciones['visual']
        base = yv + hv - 0.13 * hv
        alto_vis = hv * 0.87
        # pack a la izquierda, «+», cable a la derecha; el pack es ~0,62 de alto por ancho, el cable ~0,82
        pk, _ = pack_real()
        rp = pk.shape[0] / pk.shape[1]
        cb = cable_real()
        rc = cb.shape[0] / cb.shape[1]
        aw_p = alto_vis / rp
        aw_c = alto_vis * 0.80 / rc
        hueco_mas = alto_vis * 0.30
        total = aw_p + hueco_mas + aw_c
        if total > ancho - 20:
            s = (ancho - 20) / total
            aw_p, aw_c, hueco_mas = aw_p * s, aw_c * s, hueco_mas * s
            total = ancho - 20
        xi = x0 + (ancho - total) / 2
        pack_plan = (aw_p, xi + aw_p / 2, base)
        cable_plan = (aw_c, xi + aw_p + hueco_mas + aw_c / 2, base, xi + aw_p + hueco_mas / 2)
        halos.append((W1 / 2 * K, (base - alto_vis * 0.45) * K, total * 0.70 * K, alto_vis * 0.75 * K, (30, 28, 30), 1.0))
        halos.append((cable_plan[1] * K, (base - alto_vis * 0.4) * K, aw_c * 0.8 * K, alto_vis * 0.6 * K, (26, 18, 6), 1.0))
    img = fondo(W, H, halos)
    pack_caja, cajas = poner_pack(img, pack_plan[0] * K, pack_plan[1] * K, pack_plan[2] * K)
    cable_caja = None
    if cable_plan:
        cable_caja = poner_cable(img, cable_plan[0] * K, cable_plan[1] * K, cable_plan[2] * K)
    lienzo = Image.fromarray(np.clip(img + 0.5, 0, 255).astype(np.uint8))

    # ---- adornos del producto de A2
    if ad['tipo'] == 'regalo2':
        px0, py0, px1, py1 = [v / K for v in pack_caja]
        r = max(26, (px1 - px0) * 0.105)
        # «×2» sobre la esquina de la caja del cable
        _, ytop_cable, xr_cable = [v / K for v in cajas[1]]
        insignia(lienzo, xr_cable - r * 0.35, ytop_cable + r * 0.15, r, '×2')
        cx0, cy0, cx1, cy1 = [v / K for v in cable_caja]
        fm = U(r * 1.5, 800)
        texto(lienzo, (cable_plan[3], (py0 + py1) / 2 + r * 0.2), '+', fm, oro=True, anchor='mm')
        tam_e = r * 0.62
        ew = tam_e * 0.7 * 2 + tam_e * 1.05 + tam_e * 0.4 + largo('De regalo', A(tam_e, 800))
        eh = tam_e * 1.9
        etiqueta_regalo(lienzo, min(cx1 - ew * 0.55, x1 - ew), cy0 - eh * 0.55, tam_e)

    # ---- texto
    for n, (y, h, dib) in posiciones.items():
        if dib == 'visual':
            continue
        if n == 'medio':
            dib(lienzo, y, img)
        else:
            dib(lienzo, y)

    # ---- letra pequeña
    tl = 25                                     # 25 px en 1080 de ancho: legible en el móvil
    fl = A(tl, 500)
    if H1 == 1350:
        texto(lienzo, (W1 / 2, F['legal_y']), LEGAL, fl, MARFIL, anchor='ms', alpha=0.75)
    elif largo(LEGAL, fl) <= 853 - x0 - 4:
        # 9:16: alineada con el titular, a la izquierda de la columna de iconos (x < 853) y por encima de y 1240
        texto(lienzo, (x0, F['legal_y']), LEGAL, fl, MARFIL, alpha=0.75)
    else:
        a, b = LEGAL.split('. ', 1)
        texto(lienzo, (x0, F['legal_y'] - tl * 1.3), a + '.', fl, MARFIL, alpha=0.75)
        texto(lienzo, (x0, F['legal_y']), b, fl, MARFIL, alpha=0.75)

    # ---- comprobaciones de zonas
    problemas = comprobar(F, clave)
    nombre = f"{ad['archivo']}_{F['nombre']}.png"
    final = lienzo.resize((W1, H1), Image.LANCZOS)
    os.makedirs(trabajo, exist_ok=True)
    if guias:
        g = final.copy()
        d = ImageDraw.Draw(g)
        if H1 == 1920:
            for yy in (269, 1248):
                d.line([(0, yy), (W1, yy)], fill=(255, 0, 0), width=3)
            d.rectangle((853, 1152, W1, H1), outline=(255, 128, 0), width=3)
            d.rectangle((90, 280, 990, 1240), outline=(0, 200, 255), width=2)
        else:
            d.rectangle(F['zona'], outline=(0, 200, 255), width=2)
        g.save(os.path.join(trabajo, 'guias_' + nombre))
    final.resize((360, H1 // 3), Image.LANCZOS).save(os.path.join(trabajo, 'movil360_' + nombre))
    return final, nombre, problemas, e


def comprobar(F, clave):
    """Todo lo dibujado dentro de su zona: texto en la zona de texto, foto en la zona (o en la de Historias),
    nada en la columna de iconos de Reels y ningún texto en esa misma esquina en Historias."""
    malos = []
    zx0, zy0, zx1, zy1 = F['zona']
    tmax = F.get('texto_max_y', zy1)
    for tipo, t, (a, b, c, d) in ELEMENTOS:
        if tipo in ('foto',):
            if a < zx0 - 0.5 or c > zx1 + 0.5 or b < zy0 - 0.5 or d > zy1 + 0.5:
                malos.append((tipo, t, (round(a), round(b), round(c), round(d))))
        else:
            if a < zx0 - 0.5 or c > zx1 + 0.5 or b < zy0 - 0.5 or d > tmax + 0.5:
                malos.append((tipo, t, (round(a), round(b), round(c), round(d))))
        if 'iconos' in F:
            ix, iy = F['iconos']
            if c > ix and d > iy:
                malos.append(('columna de iconos', t, (round(a), round(b), round(c), round(d))))
        if 'iconos_texto' in F and tipo not in ('foto', 'forma'):      # Historias: ningún texto en esa esquina
            ix, iy = F['iconos_texto']
            if c > ix and d > iy:
                malos.append(('texto en la columna de iconos', t, (round(a), round(b), round(c), round(d))))
    return malos


# Palabras y frases que no pueden salir en ningún anuncio (reglas del dueño) y las que solo valen con fecha.
PROHIBIDO = [r'\bantes\b(?!\s+del\s+(lunes|martes|miércoles|jueves|viernes|sábado|domingo))', r'24\s*[-–]\s*48', r'hecho con IA', r'mismo adaptador', r'mismo cable', r'compramos',
             r'ganamos', r'garant', r'devoluci', r'\btú\b', r'\btu\b(?!movil)', r'\btienes\b', r'\bpide\b']
SOLO_CON_FECHA = [r'le llega', r'pida hasta', r'\b24 h\b', r'sale en']


def revisar_textos(clave, V):
    ad = ANUNCIOS[clave]
    todo = []
    for k, v in ad.items():
        if k in ('tipo', 'archivo'):
            continue
        if isinstance(v, str):
            todo.append(v)
        elif isinstance(v, (tuple, list)):
            todo += [x for x in v if isinstance(x, str)]
    todo += [BARRA, LEGAL]
    s = ' '.join(todo).format(**V)
    malos = [p for p in PROHIBIDO if re.search(p, s, re.I)]
    if 'SOLO-SI-CORREOS-DIARIO' not in ad['archivo']:
        malos += [p for p in SOLO_CON_FECHA if re.search(p, s, re.I)]
    if '38,00' in s and 'precio del' not in s:
        malos.append('precio de Apple sin fecha')
    return malos


def hoja_contactos(rutas, destino, columnas=7):
    """Hoja de contactos: todas las imágenes a 300 px de ancho con su nombre."""
    ims = [(os.path.basename(r), Image.open(r)) for r in rutas]
    cw = 300
    filas = []
    for i in range(0, len(ims), columnas):
        filas.append(ims[i:i + columnas])
    alto_f = [max(int(im.height * cw / im.width) for _, im in f) + 70 for f in filas]
    H = sum(alto_f) + 30
    Wt = columnas * (cw + 20) + 20
    hoja = Image.new('RGB', (Wt, H), (36, 40, 52))
    d = ImageDraw.Draw(hoja)
    f = ImageFont.truetype(f'{FUENTES}/Archivo.ttf', 15)
    f.set_variation_by_axes([600, 100])
    y = 20
    for fila, af in zip(filas, alto_f):
        for j, (n, im) in enumerate(fila):
            x = 20 + j * (cw + 20)
            t = im.resize((cw, int(im.height * cw / im.width)), Image.LANCZOS)
            hoja.paste(t, (x, y))
            nn = n.replace('.png', '')
            partes = [nn[k:k + 34] for k in range(0, len(nn), 34)][:3]
            for k, p in enumerate(partes):
                d.text((x, y + t.height + 6 + 17 * k), p, font=f, fill=(230, 230, 230))
        y += af
    hoja.save(destino, optimize=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--anuncios', default=','.join(ANUNCIOS))
    ap.add_argument('--formatos', default=','.join(FORMATOS))
    ap.add_argument('--salida', default=SALIDA)
    ap.add_argument('--trabajo', default=os.path.join(tempfile.gettempdir(), 'anuncio_regalo_dic'))
    ap.add_argument('--apple-fecha', default='12/12/2026')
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
        for k, cambios in json.load(open(a.textos, encoding='utf-8')).items():
            ANUNCIOS.setdefault(k, {}).update({kk: (tuple(v) if isinstance(v, list) and kk in ('pildora', 'extra', 'precio') else v)
                                               for kk, v in cambios.items()})
    V = valores(a)
    os.makedirs(a.salida, exist_ok=True)
    rutas, fallos = [], 0
    for clave in a.anuncios.split(','):
        malos_t = revisar_textos(clave, V)
        if malos_t:
            print(f'{clave}: TEXTO NO PERMITIDO {malos_t} (no se genera)')
            fallos += 1
            continue
        for fmt in a.formatos.split(','):
            im, nombre, malos, e = componer(clave, fmt, V, a.trabajo, a.guias)
            ruta = os.path.join(a.salida, nombre)
            im.save(ruta, optimize=True)
            rutas.append(ruta)
            print(f'{nombre}: escala {e:.2f}', 'zonas OK' if not malos else f'FUERA DE ZONA {malos}')
            fallos += bool(malos)
    if not a.sin_hoja and len(rutas) > 1:
        hoja = os.path.join(a.salida, 'hoja_contactos.png')
        hoja_contactos(rutas, hoja)
        print('hoja de contactos:', hoja)
    sys.exit(1 if fallos else 0)


if __name__ == '__main__':
    main()
