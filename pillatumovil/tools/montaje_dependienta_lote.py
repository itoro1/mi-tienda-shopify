#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Montaje en lote de los vídeos con dependienta: con el clip generado y su ficha, un comando por anuncio.

26/12/2026. El anuncio que trae clientes es el de la dependienta (A1, pedido #1031). Cuando se recarguen créditos y
salgan clips nuevos de Higgsfield (9:16, con su propio audio, como el guion de
anuncios/2026-12/nuevo-tema/dependienta-que-cable/guion.md), esto los deja listos para Meta en local y sin créditos.

USO (siempre con taskset -c 2,3: la máquina es compartida)
---------------------------------------------------------------------------------------------------------------------
  0) Precio de Apple de hoy, con sus fuentes (solo para el final «regalo»):
       taskset -c 2,3 python3 tools/montaje_dependienta_lote.py apple CARPETA
     Baja con curl (agente por defecto, nada más) las fichas de apple.com/es del adaptador de 20 W MD3J4ZM/A y de
     los cables MW493ZM/A (USB-C) y MUQ93ZM/A (USB-C a Lightning) y escribe CARPETA/fuentes-apple-AAAA-MM-DD.json
     con URL, cita y la suma adaptador + cable. La ficha lo usa con "apple": {"fuentes": "ruta/al/json"}.

  1) Montaje (lo normal: un comando por clip):
       taskset -c 2,3 python3 tools/montaje_dependienta_lote.py montar FICHA.json
     Para cada final ("regalo" hasta el 06/01/2027 y "sinregalo" desde el 07/01) deja en
     anuncios/2026-12/dependienta-lote/<slug>/ (o en --salida DIR):
       pillatumovil_dependienta_<slug>_<final>_9x16.mp4   1080x1920, h264 + aac 48 kHz, -14 LUFS  -> Reels e Historias
       pillatumovil_dependienta_<slug>_<final>_4x5.mp4    1080x1350, igual                       -> feeds
       portada_<slug>_<final>_9x16.jpg y portada_<slug>_<final>_4x5.jpg
       textos_<slug>.json   todo lo que sale escrito en pantalla, por final, con tiempos y cajas (para revisarlo)
     y después lo comprueba solo (ver 2). Si algo no cumple, no escribe nada o sale con código 1.
     Opciones: --clip CLIP.mp4 (si no va en la ficha)   --finales regalo,sinregalo   --salida DIR
               --trabajo DIR (temporales, informes y hojas de contactos; por defecto /tmp/montaje_dependienta_lote/<slug>)
               --crf 18   --hilos 1 (hilos de x264 por cada uno de los dos codificadores)   --sin-comprobar

  2) Comprobar lo ya montado:   ... comprobar FICHA.json [--salida DIR] [--trabajo DIR] [--finales ...]
     Duración, tamaño, códecs y fotogramas por segundo (ffprobe); sonoridad (-14 ± 0,5 LUFS, pico real <= -1 dBTP);
     zona segura medida en los fotogramas DECODIFICADOS (lo que cambia frente al clip limpio o al fondo de la tarjeta
     tiene que estar en x 90-990, y 280-1240 y nada en la columna de iconos x >= 853, y >= 1152; en el 4:5, dentro de
     x 60-1020, y 40-1310 y sin perder nada del 9:16); sello de la web desde el fotograma 0; textos prohibidos.
     Deja hojas de contactos (1 por segundo + tarjeta) en --trabajo: hay que MIRARLAS antes de enseñarlo al dueño.

  3) Fotos de prueba, sin vídeo (para colocar los textos):
       ... fotos FICHA.json 0 3.5 12.9 [--final regalo] [--guias]      -> PNG 1080x1920 y 1080x1350 en --trabajo

FICHA (JSON, o YAML si acaba en .yaml). Tiempos en segundos del vídeo final (el clip ya recortado con clip_desde).
Coordenadas en 1080x1920 (las del 9:16). Ejemplo:
  {
    "slug": "que-cable",
    "clip": "/ruta/al/clip_generado.mp4",
    "clip_desde": 0.0, "clip_hasta": null,              recorte opcional del clip (s)
    "finales": ["regalo", "sinregalo"],
    "fuentes": ["anuncios/.../fuentes-apple-2026-12-25.json"],   obligatorio si algún texto afirma algo de iPhone,
                                                         cables, adaptador o caja: el JSON con URL y cita de apple.com/es
    "sello": {"x": 720, "y": 600},                      marca desde el fotograma 0 hasta la tarjeta. Forma "sello"
                                                         (tarjeta de 260 px, como el A1): en «regalo», «Cable de regalo /
                                                         con 2 o 3 packs» + «pillatumovil.com / tienda online»; en
                                                         «sinregalo», solo la web. Con "forma": "pastilla", una línea
                                                         «pillatumovil.com · tienda online» centrada en x (y debajo, en
                                                         «regalo», la pastilla del regalo).
    "subtitulos": {"y": 940, "lineas": [["¿Qué cable necesita", 0.10, 1.00], ["su iPhone?", 1.00, 1.90, 960]]},
                                                         [texto, desde, hasta, y opcional]: estilo del A1 (Unbounded 800
                                                         blanco con borde negro, 58 px, se encoge hasta 44 si no cabe)
    "chips": [{"chip": "pack", "desde": 2.0, "hasta": 7.4, "x": 255, "y": 600, "ancla": "centro"}],
    "rotulos": [{"texto": "iPhone 15 o posterior → USB-C", "sub": "también 16e, 17e, Air y Duo",
                 "desde": 2.0, "hasta": 4.8, "x": 300, "y": 700, "solo": "regalo"}],    texto libre, revisado
    "tarjeta": {"desde": 12.8, "minimo": 2.5, "fundido": 0.25, "fondo": "clip"},   "fondo": "clip" (último fotograma
                                                         desenfocado y oscurecido, como el A1) o "noche"
    "apple": {"fuentes": "ruta/fuentes-apple-AAAA-MM-DD.json"}   o   {"precio": "38,00", "fecha": "26/12/2026"},
    "recorte_4x5": [[0.0, 200], [8.0, 160]],            y de arriba del recorte 4:5 (en 1080x1920), por tiempos,
                                                         con transición suave entre puntos
    "portada": 0.0                                       segundo de la portada (por defecto el fotograma 0)
  }
  Chips (el texto lo pone la herramienta, con los precios de PRECIOS: un precio nunca se escribe a mano):
    pack        «19,99 €» / «el pack · envío gratis»
    pack_apple  lo mismo + «En Apple, adaptador + cable: 38,00 €» / «(precio del DD/MM/AAAA)»   (en «sinregalo» -> pack)
    packs       «2 packs · 33,99 €» / «3 packs · 45,99 €»
    tres        «3 packs · 45,99 €» / «15,33 € cada uno»
    regalo      regalo + «Cable de regalo» / «con 2 o 3 packs» / «1 por pedido · hasta el 6 de enero»  (en «sinregalo» -> packs)
    envio       «Envío gratis»
    originales  «Adaptador 20 W + cable 1 m» / «originales de Apple»
    combinar    «Puede combinar» / «USB-C y Lightning»
  "solo": "regalo" (o "sinregalo") en un chip o rótulo lo deja solo en ese final.

TARJETA FINAL (la dibuja la herramienta; no se toca en la ficha): logo, las cajas REALES recortadas y enderezadas
(pack_real() de tools/anuncio_regalo_dic.py, vía pack_sprite() de video_original_generico_v2.py), «19,99 € el pack ·
envío gratis», «Adaptador 20 W + cable 1 m · originales de Apple», «2 packs 33,99 € · 3 packs 45,99 €», botón
«pillatumovil.com» y «Tienda online independiente, no afiliada a Apple Inc.». En «regalo», además, «En Apple, adaptador +
cable: 38,00 € (precio del DD/MM/AAAA)» y la pastilla «1 cable de regalo con 2 o 3 packs · hasta el 6 de enero». En
«sinregalo», ninguna fecha, ningún regalo y ningún precio de Apple. El 4:5 lleva su propia tarjeta, dibujada a 1080x1350.

REGLAS QUE CUMPLE POR DISEÑO (y que la comprobación vuelve a mirar): de usted; la voz no dice precios ni fechas (si un
subtítulo trae €, una fecha, un mes o «regalo», no monta: el clip tiene que servir después de la promoción); precios
solo en chips y tarjeta, con los de PRECIOS; precio de Apple solo en «regalo», siempre con «precio del DD/MM/AAAA»
(comprobado hace 7 días o menos), nunca tachado ni en rojo; nada de «antes», plazos de entrega, escasez, MFi,
«distribuidor oficial», chips ni otras marcas; la garantía y la devolución no se venden; NUNCA «hecho con IA» (la
casilla de IA de Meta la marca el dueño); el final «regalo» no se monta después del 06/01/2027. Todo el texto en la
zona segura de Reels (x 90-990, y 280-1240) y nada en la columna de iconos. No llama a ningún servicio de pago ni
publica nada: solo ffmpeg, numpy, OpenCV y Pillow en local.

Piezas que importa (no copia): tools/video_original_generico.py (fuentes Unbounded/Archivo a 2x, Lienzo, logo, colores
de la marca, medir() de sonoridad, ajustes de x264), tools/video_original_generico_v2.py (cajas reales con sombra de
contacto y reflejo: pack_sprite(); icono del regalo; botón), tools/video_cable_roto.py (línea legal que no entra en la
columna de iconos). El estilo del sello, de las tarjetitas de precio y de los subtítulos es el de
tools/video_dependienta_dic.py (que no se puede importar: monta al cargarse), con las mismas medidas.
"""
import argparse
import datetime
import json
import math
import os
import re
import subprocess
import sys
import time
from fractions import Fraction

import numpy as np
import cv2
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)                                   # carpeta pillatumovil/
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import video_original_generico as v1                          # noqa: E402
import video_original_generico_v2 as v2                       # noqa: E402
import video_cable_roto as CR                                 # noqa: E402
from video_original_generico import S, Lienzo, fuente, ancho, alpha, NOCHE, ORO, ORO_T, MARFIL, GRIS_CL  # noqa: E402

cv2.setNumThreads(2)

# ------------------------------------------------------------------------------------------------ constantes
W9, H9, W4, H4 = 1080, 1920, 1080, 1350
ZONA = (90, 280, 990, 1240)                 # Reels/Historias: todo el texto aquí (x0, y0, x1, y1) en 1080x1920
ICONOS = (853, 1152)                        # columna de iconos de Reels: nada con x >= 853 e y >= 1152
ZONA_4x5 = (60, 40, 1020, 1310)             # 4:5: nada pegado al borde
MARGEN_4x5 = ZONA_4x5[1]                    # margen mínimo de un texto al borde del recorte 4:5 (= ZONA_4x5)
SR = v1.SR                                  # 48 kHz
LUFS, TP_MAX = -14.0, -1.5
PRECIOS = dict(p1='19,99 €', p2='33,99 €', p3='45,99 €', c3='15,33 €')       # tienda, 26/12/2026
FIN_REGALO = datetime.date(2027, 1, 6)      # cable de regalo con 2 o 3 packs: pedidos hasta el 06/01/2027 23:59
DIAS_APPLE = 7                              # el precio de Apple se vuelve a mirar cada semana
MARCA = 'pillatumovil.com · tienda online'
LEGAL = CR.LEGAL                            # 'Tienda online independiente, no afiliada a Apple Inc.'
REGALO_LINEA = '1 cable de regalo con 2 o 3 packs · hasta el 6 de enero'
FINALES = ('regalo', 'sinregalo')
SALIDA_BASE = os.path.join(REPO, 'anuncios', '2026-12', 'dependienta-lote')
APPLE_PIEZAS = [
    ('adaptador', 'MD3J4ZM/A', 'https://www.apple.com/es/shop/product/md3j4zm/a/adaptador-de-corriente-usb-c-de-20-w'),
    ('cable_usbc', 'MW493ZM/A', 'https://www.apple.com/es/shop/product/mw493zm/a/cable-de-carga-usb-c-de-60-w-1-metro'),
    ('cable_lightning', 'MUQ93ZM/A', 'https://www.apple.com/es/shop/product/muq93zm/a/cable-de-usb-c-a-conector-lightning-1-m'),
]
DOMINIOS_FUENTE = ('https://www.apple.com/es/', 'https://support.apple.com/es-es/')

# textos que no pueden salir nunca (además de v1.PROHIBIDAS: 24-48 h, «antes», IA, MFi, distribuidor, garantía,
# devolución, otras marcas, «se agota», tuteo...)
PROHIBIDAS = v1.PROHIBIDAS + [
    r'hecho con', r'\bllega', r'\bentrega', r'\bma[ñn]ana\b', r'\bhoras?\b', r'laborable', r'en (su )?casa',
    r'[uú]ltim[oa]s', r'\bquedan\b', r'solo hoy', r'\boficial', r'\bchips?\b', r'tachad', r'rese[ñn]a', r'opini',
    r'testimon', r'\bcompr[eé]\b', r'me encanta', r'\bhuawei\b', r'\boppo\b', r'\bmotorola\b', r'\bamazon\b',
    r'aliexpress', r'\bgoogle\b', r'\bvideo hecho\b', r'v[ií]deo hecho', r'inteligencia', r'\bAI\b']
SIN_REGALO_PROHIBIDAS = [r'regal', r'enero', r'\d{1,2}/\d{1,2}', r'precio del', r'en apple', r'hasta el']
LIBRE_PROHIBIDAS = [r'€', r'\beuros?\b', r'\d+[,.]\d{2}', r'\d{1,2}/\d{1,2}', r'regal',
                    r'enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre']
AFIRMACION = r'iphone|usb-?c|lightning|\d+\s*w\b|vatios|compatib|caja|cargador|incluye|viene|sirve|\bcarga'


class Fallo(Exception):
    pass


def hoy():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo('Europe/Madrid')).date()
    except Exception:
        return datetime.date.today()


def suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def coma(x, d=2):
    return f'{x:.{d}f}'.replace('.', ',')


def norm_final(s):
    s = str(s).lower().replace('_', '').replace(' ', '').replace('-', '')
    if s not in FINALES:
        raise Fallo(f'final desconocido «{s}»: usa regalo o sinregalo')
    return s


# ------------------------------------------------------------------------------------------------ ficha
def leer_ficha(ruta):
    txt = open(ruta, encoding='utf-8').read()
    if ruta.lower().endswith(('.yaml', '.yml')):
        import yaml
        f = yaml.safe_load(txt)
    else:
        f = json.loads(txt)
    if not isinstance(f, dict) or not f.get('slug'):
        raise Fallo('la ficha necesita al menos "slug"')
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', f['slug']):
        raise Fallo('slug: solo minúsculas, números y guiones')
    f['_dir'] = os.path.dirname(os.path.abspath(ruta))
    return f


def ruta_rel(f, p):
    """Rutas de la ficha: absolutas, relativas a la ficha o relativas a pillatumovil/."""
    if os.path.isabs(p):
        return p
    for base in (f['_dir'], REPO, os.getcwd()):
        q = os.path.join(base, p)
        if os.path.exists(q):
            return q
    return os.path.join(f['_dir'], p)


def precio_apple(f, final):
    """{'precio': '38,00 €', 'fecha': 'DD/MM/AAAA', 'fuente': ...} para «regalo»; None en «sinregalo»."""
    if final != 'regalo':
        return None
    a = f.get('apple') or {}
    fuente_j = None
    if a.get('fuentes'):
        fuente_j = ruta_rel(f, a['fuentes'])
        j = json.load(open(fuente_j, encoding='utf-8'))
        precio, fecha = j['precio_total'], j['fecha_es']
    else:
        precio, fecha = a.get('precio'), a.get('fecha')
    if not precio or not fecha:
        raise Fallo('el final «regalo» necesita el precio de Apple con su fecha ("apple" en la ficha; ver la orden apple)')
    m = re.fullmatch(r'\s*(\d+)(?:[,.](\d{1,2}))?\s*(?:€)?\s*', str(precio))
    if not m:
        raise Fallo(f'precio de Apple raro: {precio!r}')
    precio = f'{int(m.group(1))},{(m.group(2) or "00").ljust(2, "0")} €'
    try:
        d = datetime.datetime.strptime(fecha, '%d/%m/%Y').date()
    except ValueError:
        raise Fallo(f'fecha del precio de Apple: {fecha!r} (tiene que ser DD/MM/AAAA)')
    if d > hoy():
        raise Fallo(f'la fecha del precio de Apple ({fecha}) es posterior a hoy')
    if (hoy() - d).days > DIAS_APPLE:
        raise Fallo(f'el precio de Apple es del {fecha}: hay que volver a mirarlo (orden apple) antes de montar')
    return {'precio': precio, 'fecha': fecha, 'fuente': fuente_j}


# ------------------------------------------------------------------------------------------------ dibujo
def capa_mate(dibujo, w, h):
    """Dibuja con las piezas de v1/v2 (Lienzo a 2x) sobre negro y sobre blanco y saca la capa premultiplicada por
    diferencia (alfa = 1 - (blanco - negro)/255): así sirven tal cual precio_grande(), pack_sprite(), los textos con
    fundido, etc., que pegan con máscara sobre un fondo opaco. Devuelve (rgb premultiplicado, alfa, caja) recortado."""
    lzn = Lienzo(Image.new('RGB', (w * S, h * S), (0, 0, 0)))
    lzb = Lienzo(Image.new('RGB', (w * S, h * S), (255, 255, 255)))
    dibujo(lzn)
    dibujo(lzb)
    n = np.asarray(lzn.final(), np.float32)
    b = np.asarray(lzb.final(), np.float32)
    al = np.clip(1.0 - (b - n).mean(2, keepdims=True) / 255.0, 0.0, 1.0)
    ys, xs = np.nonzero(al[..., 0] > 1.5 / 255)
    if not len(ys):
        raise Fallo('capa vacía')
    x0, y0, x1, y1 = int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1
    al = al[y0:y1, x0:x1]
    rgb = np.minimum(n[y0:y1, x0:x1], al * 255.0)
    return rgb, al, (x0, y0, x1, y1)


def caja_texto(lz, x, y, lineas, ancla='centro', icono=False, borde=False, pad=22, r=28):
    """Tarjetita oscura con líneas centradas (estilo de la del precio del A1). lineas: [(texto, fam, px, peso, color)].
    (x, y): x del centro (o borde, según ancla) y y de arriba. Devuelve la caja (1x)."""
    fs = [(t, fuente(fam, px, wg), px, fam, col) for t, fam, px, wg, col in lineas]
    wt = max(ancho(t, f) for t, f, *_ in fs)
    w = wt + 2 * pad
    alto = [px * (1.12 if fam == 'U' else 1.30) for _, _, px, fam, _ in fs]
    h = pad * 0.75 + (44 if icono else 0) + sum(alto) + pad * 0.75
    x0 = x - w / 2 if ancla == 'centro' else x if ancla == 'izquierda' else x - w
    lz.rrect(x0, y, x0 + w, y + h, r, fill=alpha(NOCHE, 245), borde=ORO if borde else None, grosor=2)
    yy = y + pad * 0.75
    if icono:
        v2.icono_regalo(lz, x0 + w / 2 - 19, yy, 38, ORO_T)
        yy += 44
    for (t, f, px, fam, col), a in zip(fs, alto):
        lz.texto(x0 + w / 2, yy + a / 2, t, f, col, anchor='mm')
        yy += a
    return (x0, y, x0 + w, y + h)


def lineas_chip(nombre, final, apple):
    P = PRECIOS
    if final == 'sinregalo':
        nombre = {'pack_apple': 'pack', 'regalo': 'packs'}.get(nombre, nombre)
    pack = [(P['p1'], 'U', 50, 800, ORO_T), ('el pack · envío gratis', 'A', 27, 650, MARFIL)]
    if nombre == 'pack':
        return pack, False, False
    if nombre == 'pack_apple':
        return pack + [(f'En Apple, adaptador + cable: {apple["precio"]}', 'A', 27, 560, MARFIL),
                       (f'(precio del {apple["fecha"]})', 'A', 27, 560, MARFIL)], False, False
    if nombre == 'packs':
        return [(f'2 packs · {P["p2"]}', 'A', 34, 760, MARFIL), (f'3 packs · {P["p3"]}', 'A', 34, 760, MARFIL)], False, False
    if nombre == 'tres':
        return [(f'3 packs · {P["p3"]}', 'A', 34, 760, MARFIL), (f'{P["c3"]} cada uno', 'A', 27, 650, ORO_T)], False, False
    if nombre == 'regalo':
        return [('Cable de regalo', 'U', 38, 800, ORO_T), ('con 2 o 3 packs', 'A', 30, 720, MARFIL),
                ('1 por pedido · hasta el 6 de enero', 'A', 25, 650, MARFIL)], True, True
    if nombre == 'envio':
        return [('Envío gratis', 'A', 34, 760, MARFIL)], False, False
    if nombre == 'originales':
        return [('Adaptador 20 W + cable 1 m', 'A', 30, 720, MARFIL), ('originales de Apple', 'A', 30, 720, ORO_T)], False, False
    if nombre == 'combinar':
        return [('Puede combinar', 'A', 30, 720, MARFIL), ('USB-C y Lightning', 'A', 30, 720, ORO_T)], False, False
    raise Fallo(f'chip desconocido «{nombre}» (pack, pack_apple, packs, tres, regalo, envio, originales, combinar)')


def dibujar_sello(lz, final, x, y):
    """Sello de la marca desde el fotograma 0, como el del A1 (--sello-web de video_dependienta_dic.py): 260 px de
    ancho, opaco. En «regalo» lleva encima el regalo."""
    cx = x + 130
    if final == 'regalo':
        lz.rrect(x, y, x + 260, y + 256, 28, fill=NOCHE, borde=ORO, grosor=2)
        v2.icono_regalo(lz, cx - 18, y + 14, 36, ORO_T)
        f = fuente('U', 40, 700)
        lz.texto(cx, y + 52, 'Cable de', f, ORO_T, anchor='ma')
        lz.texto(cx, y + 94, 'regalo', f, ORO_T, anchor='ma')
        lz.texto(cx, y + 140, 'con 2 o 3 packs', fuente('A', 26, 700), MARFIL, anchor='ma')
        lz.linea([(x + 40, y + 180), (x + 220, y + 180)], ORO, 1.5)
        y2 = y + 188
    else:
        lz.rrect(x, y, x + 260, y + 92, 28, fill=NOCHE, borde=ORO, grosor=2)
        y2 = y + 18
    lz.texto(cx, y2, 'pillatumovil.com', fuente('A', 27 if final != 'regalo' else 26, 700), MARFIL, anchor='ma')
    lz.texto(cx, y2 + (33 if final != 'regalo' else 31), 'tienda online', fuente('A', 27 if final != 'regalo' else 26, 700),
             ORO_T, anchor='ma')


def dibujar_pastilla_marca(lz, final, cx, y):
    f = fuente('A', 28, 700)
    w = ancho(MARCA, f) + 52
    lz.rrect(cx - w / 2, y, cx + w / 2, y + 52, 26, fill=NOCHE, borde=ORO, grosor=2)
    lz.texto(cx, y + 26, MARCA, f, MARFIL, anchor='mm')
    if final == 'regalo':
        t = 'Cable de regalo con 2 o 3 packs'
        fg = fuente('A', 27, 720)
        wg = ancho(t, fg) + 48 + 38
        x0 = cx - wg / 2
        lz.rrect(x0, y + 62, x0 + wg, y + 110, 24, fill=ORO)
        v2.icono_regalo(lz, x0 + 22, y + 72, 28, NOCHE)
        lz.texto(x0 + 22 + 28 + 12, y + 86, t, fg, NOCHE, anchor='lm')


def dibujar_sub(lz, txt, y):
    """Subtítulo del A1: Unbounded 800 blanco con borde negro de 6 px, 58 px, 8 px más entre palabras, centrado y con
    846 px como mucho (se encoge de 2 en 2 hasta 44)."""
    pal = txt.split(' ')
    t = 58
    while True:
        f = fuente('U', t, 800)
        esp = ancho(' ', f) + 8
        tot = sum(ancho(p, f) for p in pal) + esp * (len(pal) - 1)
        if tot + 12 <= 846 or t <= 44:
            break
        t -= 2
    if tot + 12 > 846:
        raise Fallo(f'subtítulo demasiado largo, pártalo en dos: «{txt}»')
    x = 540 - tot / 2
    for p in pal:
        lz.d.text((x * S, y * S), p, font=f, fill=(255, 255, 255), stroke_width=round(6 * S), stroke_fill=(0, 0, 0))
        x += ancho(p, f) + esp


def dibujar_tarjeta(lz, fmt, final, apple, textos):
    """Tarjeta final con las cajas reales. fmt '9x16' (todo en y 300-1226, nada en la columna de iconos) o '4x5'
    (y 70-1280 de 1350). Apila las filas y reparte el aire."""
    b0, b1 = (300, 1226) if fmt == '9x16' else (78, 1272)
    sp = v2.pack_sprite(440 if fmt == '9x16' else 500)
    hp = -sp.p['cuerpo'][1]
    logo = v1.logo(300)
    hl = logo.im.height / S
    filas = [(hl, lambda y: lz.pega(logo, 540, y + hl / 2)),
             (hp + 16, lambda y: lz.pega(sp, 540, y + hp))]

    def precio(y):
        f_p = fuente('U', 92, 800)
        wp = ancho(PRECIOS['p1'], f_p)
        f_s = fuente('A', 32, 700)
        ws = max(ancho('el pack', f_s), ancho('envío gratis', f_s))
        x0 = 540 - (wp + 24 + ws) / 2
        yc = y + 50
        v1.precio_grande(lz, x0 + wp / 2, yc, PRECIOS['p1'], 92)
        lz.texto(x0 + wp + 24, yc - 18, 'el pack', f_s, MARFIL, anchor='lm')
        lz.texto(x0 + wp + 24, yc + 20, 'envío gratis', f_s, ORO_T, anchor='lm')
    filas.append((100, precio))
    textos.append(f'{PRECIOS["p1"]} el pack · envío gratis')
    t_or = 'Adaptador 20 W + cable 1 m · originales de Apple'
    filas.append((38, lambda y: lz.texto(540, y + 19, t_or, fuente('A', 31, 620), MARFIL, anchor='mm')))
    textos.append(t_or)
    runs = [('2 packs ', MARFIL), (PRECIOS['p2'], ORO_T), (' · 3 packs ', MARFIL), (PRECIOS['p3'], ORO_T)]
    filas.append((42, lambda y: v1.texto_rico(lz, 540, y + 21, runs, fuente('A', 32, 700), anchor_y='m')))
    textos.append(''.join(t for t, _ in runs))
    if final == 'regalo':
        fa = fuente('A', 27, 540)
        ta = f'En Apple, adaptador + cable: {apple["precio"]} (precio del {apple["fecha"]})'
        textos.append(ta)
        if ancho(ta, fa) <= 880:
            filas.append((34, lambda y: lz.texto(540, y + 17, ta, fa, MARFIL, anchor='mm')))
        else:
            ta1, ta2 = f'En Apple, adaptador + cable: {apple["precio"]}', f'(precio del {apple["fecha"]})'
            filas.append((66, lambda y: (lz.texto(540, y + 16, ta1, fa, MARFIL, anchor='mm'),
                                         lz.texto(540, y + 50, ta2, fa, MARFIL, anchor='mm'))))

        def regalo(y):
            fg = fuente('A', 27, 720)
            wg = ancho(REGALO_LINEA, fg) + 48 + 38
            x0 = 540 - wg / 2
            lz.rrect(x0, y, x0 + wg, y + 48, 24, fill=ORO)
            v2.icono_regalo(lz, x0 + 22, y + 10, 28, NOCHE)
            lz.texto(x0 + 22 + 28 + 12, y + 25, REGALO_LINEA, fg, NOCHE, anchor='lm')
        filas.append((48, regalo))
        textos.append(REGALO_LINEA)
    filas.append((62, lambda y: v2.boton(lz, 540, y + 31, 'pillatumovil.com', 0.0)))
    textos.append('pillatumovil.com')
    filas.append((30, lambda y: CR.legal(lz, y + 15)))
    textos.append(LEGAL)
    total = sum(h for h, _ in filas)
    gap = min(44.0, max(10.0, (b1 - b0 - total) / (len(filas) - 1)))
    y = b0 + max(0.0, (b1 - b0 - total - gap * (len(filas) - 1)) / 2)
    for h, fn in filas:
        fn(y)
        y += h + gap
    if y - gap > b1 + 1:
        raise Fallo(f'la tarjeta {fmt} no cabe ({y - gap:.0f} > {b1})')


# ------------------------------------------------------------------------------------------------ elementos
class Elem:
    def __init__(self, tipo, texto, capa, t0, t1, fundido=0.0):
        self.tipo, self.texto = tipo, texto
        self.rgb, self.al, self.caja = capa
        self.t0, self.t1, self.fundido = t0, t1, fundido

    def k(self, t, dt):
        if t < self.t0 - 1e-6 or t >= self.t1 - 1e-6:
            return 0.0
        if self.fundido <= 0:
            return 1.0
        return max(0.0, min(1.0, (t - self.t0 + dt) / self.fundido, (self.t1 - t) / self.fundido))


def pegar(fr, rgb, al, caja, k=1.0):
    x0, y0, x1, y1 = caja
    sub = fr[y0:y1, x0:x1]
    if k >= 0.999:
        fr[y0:y1, x0:x1] = sub * (1.0 - al) + rgb
    else:
        fr[y0:y1, x0:x1] = sub * (1.0 - al * k) + rgb * k


def sondear(ruta):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries',
                        'stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,duration,'
                        'sample_rate,channels,pix_fmt:format=duration', '-of', 'json', ruta],
                       capture_output=True, text=True, check=True)
    j = json.loads(r.stdout)
    v = next((s for s in j['streams'] if s['codec_type'] == 'video'), None)
    a = next((s for s in j['streams'] if s['codec_type'] == 'audio'), None)
    return j, v, a


class Montaje:
    """Geometría, tiempos, capas y fotogramas de un final."""

    def __init__(self, f, final, clip=None, avisos=None):
        self.f, self.final = f, final
        self.avisos = avisos if avisos is not None else []
        self.clip = ruta_rel(f, clip or f.get('clip') or '')
        if not os.path.isfile(self.clip):
            raise Fallo(f'no encuentro el clip: {self.clip}')
        if final == 'regalo' and hoy() > FIN_REGALO:
            raise Fallo('el cable de regalo acabó el 06/01/2027: monta solo el final «sinregalo»')
        j, v, a = sondear(self.clip)
        if v is None or a is None:
            raise Fallo('el clip tiene que traer vídeo y su propio audio')
        self.fps_q = Fraction(v['r_frame_rate']).limit_denominator(1001)
        self.fps = float(self.fps_q)
        if v.get('avg_frame_rate') and v['avg_frame_rate'] != '0/0' and abs(float(Fraction(v['avg_frame_rate'])) - self.fps) > 0.05:
            self.avisos.append(f'el clip parece de fotogramas variables ({v["avg_frame_rate"]} frente a {v["r_frame_rate"]})')
        n_clip = int(v.get('nb_frames') or round(float(v.get('duration') or j['format']['duration']) * self.fps))
        rel = v['width'] / v['height']
        if abs(rel - 9 / 16) > 0.02:
            self.avisos.append(f'el clip no es 9:16 ({v["width"]}x{v["height"]}): se recorta al centro')
        if v['height'] < H9:
            self.avisos.append(f'el clip es de {v["width"]}x{v["height"]}: se amplía a 1080x1920 (se ve mejor si antes se '
                               'pasa por tools/mejorar_4k.py, en local y sin créditos)')
        self.v_start = float(v.get('start_time') or 0.0)        # si el audio no empieza a la vez que el vídeo,
        self.a_start = float(a.get('start_time') or 0.0)        # hacer_audio lo compensa
        self.src_info = {'ancho': v['width'], 'alto': v['height'], 'fps': str(self.fps_q), 'fotogramas': n_clip,
                         'audio_hz': int(a.get('sample_rate', 0)), 'inicio_video_s': self.v_start,
                         'inicio_audio_s': self.a_start}
        self.n0 = int(round(float(f.get('clip_desde') or 0) * self.fps))
        n_fin = n_clip if f.get('clip_hasta') in (None, '') else min(n_clip, int(math.floor(float(f['clip_hasta']) * self.fps + 1e-6)))
        self.n_vivo = n_fin - self.n0
        if self.n_vivo < self.fps * 2:
            raise Fallo('el clip recortado dura menos de 2 s')
        tj = f.get('tarjeta') or {}
        self.nc = int(round(float(tj.get('desde', self.n_vivo / self.fps - 2.0)) * self.fps))
        self.nf = max(1, int(round(float(tj.get('fundido', 0.25)) * self.fps)))
        self.n_total = max(self.n_vivo, self.nc + int(round(float(tj.get('minimo', 2.5)) * self.fps)))
        if self.nc + self.nf > self.n_vivo:
            raise Fallo(f'la tarjeta empieza a los {self.nc / self.fps:.2f} s y el clip recortado acaba a los '
                        f'{self.n_vivo / self.fps:.2f} s: no hay vídeo para el fundido')
        self.tc = self.nc / self.fps
        self.dur = self.n_total / self.fps
        self.fondo = tj.get('fondo', 'clip')
        self.apple = precio_apple(f, final)
        self.recorte = self._recorte(f.get('recorte_4x5', 200))
        self.portada = min(self.n_total - 1, max(0, int(round(float(f.get('portada', 0.0)) * self.fps))))
        self.textos = []                         # (tipo, texto, desde, hasta, caja)
        self.elems = self._elementos()
        self.card = self._capas_tarjeta()        # el fondo se añade al llegar al fotograma de la tarjeta

    # -- recorte 4:5
    def _recorte(self, r):
        if isinstance(r, (int, float)):
            r = [[0.0, r]]
        pts = sorted((float(t), int(y)) for t, y in r)
        for _, y in pts:
            if not 0 <= y <= H9 - H4:
                raise Fallo(f'recorte_4x5: y {y} fuera de 0-{H9 - H4}')
        return pts

    def y4(self, t):
        p = self.recorte
        if t <= p[0][0]:
            return p[0][1]
        for (ta, ya), (tb, yb) in zip(p, p[1:]):
            if t < tb:
                return int(round(ya + (yb - ya) * suave((t - ta) / max(1e-6, tb - ta))))
        return p[-1][1]

    # -- capas del tramo con la dependienta
    def _elementos(self):
        f, fin = self.f, self.final
        E = []
        tfin = (self.nc + self.nf) / self.fps                   # después, ya solo se ve la tarjeta
        se = f.get('sello') or {}
        if se.get('forma', 'sello') == 'pastilla':
            cx, y = float(se.get('x', 540)), float(se.get('y', 296))
            capa = capa_mate(lambda lz: dibujar_pastilla_marca(lz, fin, cx, y), W9, H9)
        else:
            x, y = float(se.get('x', 720)), float(se.get('y', 300))
            capa = capa_mate(lambda lz: dibujar_sello(lz, fin, x, y), W9, H9)
        txt_sello = (f'Cable de regalo con 2 o 3 packs · {MARCA}' if fin == 'regalo' else MARCA)
        E.append(Elem('sello', txt_sello, capa, 0.0, tfin))
        sub = f.get('subtitulos') or {}
        y_def = float(sub.get('y', 900))
        for ln in sub.get('lineas', []):
            if isinstance(ln, dict):
                t, a, b, y = ln['texto'], float(ln['desde']), float(ln['hasta']), float(ln.get('y', y_def))
            else:
                t, a, b = ln[0], float(ln[1]), float(ln[2])
                y = float(ln[3]) if len(ln) > 3 else y_def
            if b <= a:
                raise Fallo(f'subtítulo «{t}»: hasta <= desde')
            if b > self.tc + 1e-6:
                self.avisos.append(f'el subtítulo «{t}» sigue después de que entre la tarjeta ({self.tc:.2f} s)')
            E.append(Elem('subtitulo', t, capa_mate(lambda lz, t=t, y=y: dibujar_sub(lz, t, y), W9, H9), a, min(b, tfin)))
        for c in f.get('chips', []):
            if c.get('solo') and norm_final(c['solo']) != fin:
                continue
            lineas, icono, borde = lineas_chip(c['chip'], fin, self.apple)
            x, y, anc = float(c['x']), float(c['y']), c.get('ancla', 'centro')
            capa = capa_mate(lambda lz: caja_texto(lz, x, y, lineas, anc, icono, borde), W9, H9)
            E.append(Elem('chip', ' / '.join(l[0] for l in lineas), capa, float(c['desde']),
                          min(float(c['hasta']), tfin), float(c.get('fundido', 0.12))))
        for r in f.get('rotulos', []):
            if r.get('solo') and norm_final(r['solo']) != fin:
                continue
            lineas = [(r['texto'], 'A', int(r.get('px', 32)), 760, MARFIL)]
            if r.get('sub'):
                lineas.append((r['sub'], 'A', 25, 600, GRIS_CL))
            x, y, anc = float(r['x']), float(r['y']), r.get('ancla', 'centro')
            capa = capa_mate(lambda lz: caja_texto(lz, x, y, lineas, anc, False, bool(r.get('borde'))), W9, H9)
            e = Elem('rotulo', ' / '.join(l[0] for l in lineas), capa, float(r['desde']),
                     min(float(r['hasta']), tfin), float(r.get('fundido', 0.12)))
            e.fuente = r.get('fuente')
            E.append(e)
        for e in E:
            self.textos.append((e.tipo, e.texto, round(e.t0, 3), round(e.t1, 3), list(e.caja)))
        return E

    def validar(self):
        """Zona segura de cada capa en el 9:16 y dentro del recorte 4:5 mientras se ve. Lista de fallos."""
        mal = []
        for e in self.elems:
            x0, y0, x1, y1 = e.caja
            if x0 < ZONA[0] or y0 < ZONA[1] or x1 > ZONA[2] or y1 > ZONA[3]:
                mal.append(f'{e.tipo} «{e.texto}» sale de la zona segura: caja {e.caja}, zona {ZONA}')
            if x1 > ICONOS[0] and y1 > ICONOS[1]:
                sub = e.al[max(0, ICONOS[1] - y0):, max(0, ICONOS[0] - x0):]
                if sub.size and sub.max() > 0.02:
                    mal.append(f'{e.tipo} «{e.texto}» entra en la columna de iconos (x>={ICONOS[0]}, y>={ICONOS[1]})')
            n_a, n_b = int(math.ceil(e.t0 * self.fps - 1e-6)), int(math.ceil(e.t1 * self.fps - 1e-6))
            for n in range(n_a, max(n_a + 1, n_b)):
                y4 = self.y4(n / self.fps)
                if y0 < y4 + MARGEN_4x5 or y1 > y4 + H4 - MARGEN_4x5:
                    mal.append(f'{e.tipo} «{e.texto}» queda cortado en el 4:5 a los {n / self.fps:.2f} s '
                               f'(caja y {y0}-{y1}, recorte y {y4}-{y4 + H4})')
                    break
            if e.t1 > e.t0 and e.t0 > self.tc + 1e-6:
                self.avisos.append(f'{e.tipo} «{e.texto}» empieza cuando ya está la tarjeta: no se ve')
        if self.card:
            for fmt, (rgb, al, caja) in (('9x16', self.card['capa9']), ('4x5', self.card['capa4'])):
                z = ZONA if fmt == '9x16' else ZONA_4x5
                x0, y0, x1, y1 = caja
                if x0 < z[0] or y0 < z[1] or x1 > z[2] or y1 > z[3]:
                    mal.append(f'tarjeta {fmt}: caja {caja} fuera de {z}')
                if fmt == '9x16' and x1 > ICONOS[0] and y1 > ICONOS[1]:
                    sub = al[max(0, ICONOS[1] - y0):, max(0, ICONOS[0] - x0):]
                    if sub.size and sub.max() > 0.02:
                        mal.append('tarjeta 9x16: algo entra en la columna de iconos')
        return mal

    # -- tarjeta final
    def _capas_tarjeta(self):
        """Textos y cajas reales de la tarjeta (9:16 y 4:5), como capas: no dependen del clip."""
        t9, t4 = [], []
        capa9 = capa_mate(lambda lz: dibujar_tarjeta(lz, '9x16', self.final, self.apple, t9), W9, H9)
        capa4 = capa_mate(lambda lz: dibujar_tarjeta(lz, '4x5', self.final, self.apple, t4), W4, H4)
        t9 = list(dict.fromkeys(t9))             # capa_mate dibuja dos veces (sobre negro y sobre blanco)
        if t9 != list(dict.fromkeys(t4)):
            raise Fallo('la tarjeta 4:5 no lleva los mismos textos que la 9:16')
        for t in t9:
            self.textos.append(('tarjeta', t, round(self.tc, 3), round(self.dur, 3), list(capa9[2])))
        return {'capa9': capa9, 'capa4': capa4, 'textos': t9}

    def construir_fondo(self, fr):
        """Fondo de la tarjeta. fr: fotograma de la dependienta (uint8 1080x1920) cuando entra la tarjeta."""
        if self.fondo == 'noche':
            bg = np.asarray(v1.fondo_base().reduce(S), np.float32)
        else:
            bg = cv2.GaussianBlur(fr.astype(np.float32), (0, 0), 16)     # que no se lea nada del fondo (neón)
            bg = bg * 0.28 + np.array(NOCHE[:3], np.float32) * 0.72
            bg += np.random.default_rng(0).normal(0, 0.8, (H9, W9, 1)).astype(np.float32)   # grano: sin escalones
        y4 = self.y4(self.tc)
        self.card['bg9'] = np.clip(bg, 0, 255)
        self.card['bg4'] = np.clip(bg[y4:y4 + H4], 0, 255).copy()

    def fondo_tarjeta(self, n, fmt):
        bg = self.card['bg9'] if fmt == '9x16' else self.card['bg4']
        h, w = bg.shape[:2]
        u = (n - self.nc) / max(1, self.n_total - 1 - self.nc)
        s = 1 + 0.03 * suave(u)                    # acercamiento lento del fondo; los textos quedan quietos
        M = np.array([[s, 0, (1 - s) * w / 2], [0, s, (1 - s) * h / 2]], np.float64)
        return cv2.warpAffine(bg, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    def tarjeta(self, n, fmt):
        z = self.fondo_tarjeta(n, fmt)
        rgb, al, caja = self.card['capa9'] if fmt == '9x16' else self.card['capa4']
        pegar(z, rgb, al, caja)
        return z

    # -- lectura del clip
    def lector(self):
        vf = (f'trim=start_frame={self.n0},setpts=PTS-STARTPTS,'
              f'scale={W9}:{H9}:force_original_aspect_ratio=increase:flags=lanczos+accurate_rnd+full_chroma_int:'
              f'in_color_matrix=bt709:in_range=tv,crop={W9}:{H9},setsar=1,format=rgb24')
        return subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-threads', '2', '-i', self.clip, '-an', '-vf', vf,
                                 '-frames:v', str(self.nc + self.nf), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                                stdout=subprocess.PIPE)

    def componer(self, fr, n):
        """Fotograma n del tramo vivo con sus capas (float32)."""
        t, dt = n / self.fps, 1 / self.fps
        out = fr.astype(np.float32)
        for e in self.elems:
            k = e.k(t, dt)
            if k > 0:
                pegar(out, e.rgb, e.al, e.caja, k)
        return out

    def fotogramas(self, solo=None):
        """Genera (n, salida 9:16 float, salida 4:5 float). solo: conjunto de n que interesan (fotos)."""
        pr = self.lector()
        vivo = None
        try:
            for n in range(self.n_total):
                if n < self.nc + self.nf:
                    b = pr.stdout.read(W9 * H9 * 3)
                    if len(b) < W9 * H9 * 3:
                        raise Fallo(f'el clip se acaba en el fotograma {n}')
                    fr = np.frombuffer(b, np.uint8).reshape(H9, W9, 3)
                    if n == self.nc and 'bg9' not in self.card:
                        self.construir_fondo(fr)
                    if solo is not None and n not in solo:
                        continue
                    vivo = self.componer(fr, n)
                elif solo is not None and n not in solo:
                    continue
                y4 = self.y4(n / self.fps)
                if n < self.nc:
                    o9 = vivo
                    o4 = vivo[y4:y4 + H4]
                else:
                    c9, c4 = self.tarjeta(n, '9x16'), self.tarjeta(n, '4x5')
                    if n < self.nc + self.nf:
                        a = (n - self.nc + 1) / (self.nf + 1)
                        o9 = vivo * (1 - a) + c9 * a
                        o4 = vivo[y4:y4 + H4] * (1 - a) + c4 * a
                    else:
                        o9, o4 = c9, c4
                yield n, o9, o4
        finally:
            pr.kill()
            pr.wait()


# ------------------------------------------------------------------------------------------------ textos
def revisar_textos(M, f):
    """Reglas de contenido sobre todo lo que sale escrito (y sobre los subtítulos, que son la voz)."""
    mal = []
    todos = [(tipo, t) for tipo, t, *_ in M.textos]
    for tipo, t in todos:
        for p in PROHIBIDAS:
            if re.search(p, t, re.I):
                mal.append(f'{tipo} «{t}»: texto prohibido ({p})')
        if M.final == 'sinregalo':
            for p in SIN_REGALO_PROHIBIDAS:
                if re.search(p, t, re.I):
                    mal.append(f'{tipo} «{t}»: en «sinregalo» no puede haber regalo, fechas ni precio de Apple ({p})')
    libres = [(tipo, t) for tipo, t in todos if tipo in ('subtitulo', 'rotulo')]
    for tipo, t in libres:
        for p in LIBRE_PROHIBIDAS:
            if re.search(p, t, re.I):
                mal.append(f'{tipo} «{t}»: la voz y los rótulos libres no llevan precios, fechas ni el regalo ({p}); '
                           'eso va en los chips y en la tarjeta')
    fuentes = [ruta_rel(f, p) for p in (f.get('fuentes') or [])]
    urls_ok = []
    for p in fuentes:
        if not os.path.isfile(p):
            mal.append(f'fuentes: no existe {p}')
            continue
        urls_ok += [h.get('url', '') for h in json.load(open(p, encoding='utf-8')).get('hechos', [])
                    if str(h.get('url', '')).startswith(DOMINIOS_FUENTE)]
    for e in M.elems:
        if e.tipo == 'rotulo' and re.search(AFIRMACION, e.texto, re.I):
            fu = getattr(e, 'fuente', None)
            if not fu or not str(fu).startswith(DOMINIOS_FUENTE):
                mal.append(f'rótulo «{e.texto}»: afirma algo de producto y necesita "fuente" de apple.com/es o '
                           'support.apple.com/es-es')
    if any(re.search(AFIRMACION, t, re.I) for tipo, t in libres) and not urls_ok:
        mal.append('los subtítulos afirman algo de iPhone, cables, adaptador o caja: falta "fuentes" en la ficha '
                   '(JSON con URL y cita de apple.com/es o support.apple.com/es-es, comprobado)')
    nec = [LEGAL, f'{PRECIOS["p1"]} el pack · envío gratis', f'2 packs {PRECIOS["p2"]} · 3 packs {PRECIOS["p3"]}']
    if M.final == 'regalo':
        nec += [REGALO_LINEA]
        if not any(re.search(r'^En Apple, adaptador \+ cable: \d+,\d{2} € \(precio del \d{2}/\d{2}/\d{4}\)$', t) for _, t in todos):
            mal.append('regalo: falta «En Apple, adaptador + cable: … (precio del DD/MM/AAAA)» en la tarjeta')
    for t in nec:
        if not any(x == t for _, x in todos):
            mal.append(f'falta en la tarjeta: «{t}»')
    if not any(tipo == 'sello' and MARCA in t for tipo, t in todos):
        mal.append(f'falta el sello «{MARCA}»')
    return mal


# ------------------------------------------------------------------------------------------------ audio
def ambiente(a, n):
    """n muestras de ambiente con el color y el nivel del propio clip, sin trozos de voz ni bucles que se oigan: ruido
    con el espectro medio de los tramos de 20 ms más tranquilos del clip (el 8 % más bajo que no sea silencio digital,
    entre palabras), a su nivel y como mucho a -45 dBFS. Si el clip no tiene ningún tramo así, ruido rosa a -62 dBFS."""
    m = a.mean(1).astype(np.float64)
    L = int(0.02 * SR)
    k = len(m) // L
    rng = np.random.default_rng(7)
    info = {}
    esp = None
    if k >= 10:
        fr = m[:k * L].reshape(k, L)
        rms = np.sqrt((fr ** 2).mean(1))
        ok = np.nonzero(rms > 10 ** (-90 / 20))[0]
        if len(ok) >= 5:
            umbral = np.percentile(rms[ok], 8)
            sel = ok[rms[ok] <= umbral]
            nivel = float(np.sqrt((rms[sel] ** 2).mean()))
            N = 2048
            pot = np.zeros(N // 2 + 1)
            for i in sel:                                       # espectro medio (ventana de 2048 centrada en el tramo)
                c = i * L + L // 2
                seg = m[max(0, c - N // 2):max(0, c - N // 2) + N]
                if len(seg) == N:
                    pot += np.abs(np.fft.rfft(seg * np.hanning(N))) ** 2
            if pot.any():
                esp = np.sqrt(pot / pot.max())
                nivel_db = 20 * math.log10(nivel + 1e-12)
                destino = 10 ** (min(nivel_db, -45.0) / 20)
                info = {'tramos_20ms': int(len(sel)), 'nivel_clip_dbfs': round(nivel_db, 1),
                        'nivel_ambiente_dbfs': round(20 * math.log10(destino), 1)}
    if esp is None:
        f_ = np.fft.rfftfreq(2048, 1 / SR)
        esp = 1 / np.sqrt(np.maximum(f_, 40.0))
        destino = 10 ** (-62 / 20)
        info = {'tramos_20ms': 0, 'nivel_ambiente_dbfs': -62.0}
    M_ = 1 << int(math.ceil(math.log2(n + 4096)))
    f_n = np.fft.rfftfreq(M_, 1 / SR)
    env = np.interp(f_n, np.fft.rfftfreq(2048, 1 / SR), esp)
    out = np.zeros((n, 2), np.float32)
    for c in range(2):                                           # dos canales independientes: suena a sala, no a mono
        X = np.fft.rfft(rng.standard_normal(M_)) * env
        x = np.fft.irfft(X, M_)[:n]
        out[:, c] = x / (np.sqrt((x ** 2).mean()) + 1e-12) * destino
    return out, info


def hacer_audio(M, carpeta):
    """Audio del clip recortado (+ ambiente del propio clip si la tarjeta dura más que el clip) -> -14 LUFS, pico real
    <= -1,5 dBTP, fundido final de 0,45 s. Devuelve la ruta del máster WAV y lo medido."""
    os.makedirs(carpeta, exist_ok=True)
    t0, dvivo = M.n0 / M.fps, M.n_vivo / M.fps
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-threads', '2', '-i', M.clip, '-vn', '-af', f'aresample={SR}',
                          '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    todo = np.frombuffer(raw, np.float32).reshape(-1, 2)
    ini = int(round((t0 + M.v_start - M.a_start) * SR))      # muestra de audio que va con el primer fotograma usado
    if ini < 0:
        todo = np.concatenate([np.zeros((-ini, 2), np.float32), todo])
        ini = 0
    a = todo[ini:ini + int(round(dvivo * SR))].copy()
    n = int(round(M.dur * SR))
    info = {'clip_s': round(len(a) / SR, 3)}
    if len(a) < n:
        amb, ia = ambiente(a, n - len(a) + int(0.08 * SR))
        x = int(0.08 * SR)                                  # 80 ms de fundido de igual potencia en la junta
        ga = np.cos(np.linspace(0, np.pi / 2, x))[:, None].astype(np.float32)
        gb = np.sin(np.linspace(0, np.pi / 2, x))[:, None].astype(np.float32)
        j = min(x, len(a))
        cola = a[len(a) - j:] * ga[-j:] + amb[:j] * gb[-j:]
        a = np.concatenate([a[:len(a) - j], cola, amb[j:]])[:n]
        info['ambiente'] = ia
        info['ambiente_s'] = round((n - info['clip_s'] * SR) / SR, 3)
    a = a[:n]
    if len(a) < n:
        a = np.concatenate([a, np.zeros((n - len(a), 2), np.float32)])
    p_mix = os.path.join(carpeta, f'mezcla_{M.final}.wav')
    v1.escribir_wav(p_mix, a)
    i0, tp0, _ = v1.medir(p_mix)
    info['clip_lufs'] = i0
    gan = 10 ** ((LUFS - i0) / 20)
    p_fin = os.path.join(carpeta, f'master_{M.final}.wav')
    for _ in range(6):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-threads', '2', '-i', p_mix, '-af',
                        f'volume={gan:.5f},alimiter=limit=0.75:attack=3:release=60:level=false,'
                        f'afade=t=in:d=0.005,afade=t=out:st={M.dur - 0.45:.3f}:d=0.45',
                        '-c:a', 'pcm_s24le', p_fin], check=True)
        i1, tp1, lra = v1.medir(p_fin)
        if abs(i1 - LUFS) <= 0.15 and tp1 <= TP_MAX:          # el AAC luego mueve ~0,1 LU
            break
        gan *= 10 ** ((LUFS - i1) / 20)
    info.update({'master_lufs': i1, 'master_tp': tp1, 'master_lra': lra})
    return p_fin, info


# ------------------------------------------------------------------------------------------------ montaje
def nombres(slug, final, salida):
    b = os.path.join(salida, f'pillatumovil_dependienta_{slug}_{final}')
    return {'9x16': b + '_9x16.mp4', '4x5': b + '_4x5.mp4',
            'portada9': os.path.join(salida, f'portada_{slug}_{final}_9x16.jpg'),
            'portada4': os.path.join(salida, f'portada_{slug}_{final}_4x5.jpg')}


def x264(crf):
    x = list(v1.X264)
    x[x.index('-crf') + 1] = str(crf)
    return x


def codificador(ruta, w, h, M, master, crf, hilos):
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}',
           '-r', f'{M.fps_q.numerator}/{M.fps_q.denominator}', '-i', '-', '-i', master, '-map', '0:v', '-map', '1:a',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p',
           *x264(crf), '-threads', str(hilos), '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), '-ac', '2',
           '-t', f'{M.dur:.4f}', '-movflags', '+faststart', ruta]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)


def u8(x):
    return np.clip(x + 0.5, 0, 255).astype(np.uint8)


def montar_final(f, final, args, salida, trabajo):
    avisos = []
    t_ini = time.time()
    M = Montaje(f, final, args.clip, avisos)
    mal = M.validar() + revisar_textos(M, f)
    if mal:
        raise Fallo('no se monta «%s»:\n  - %s' % (final, '\n  - '.join(mal)))
    master, ainfo = hacer_audio(M, trabajo)
    rutas = nombres(f['slug'], final, salida)
    os.makedirs(salida, exist_ok=True)
    tmp = {k: rutas[k] + '.tmp.mp4' for k in ('9x16', '4x5')}
    e9 = codificador(tmp['9x16'], W9, H9, M, master, args.crf, args.hilos)
    e4 = codificador(tmp['4x5'], W4, H4, M, master, args.crf, args.hilos)
    try:
        for n, o9, o4 in M.fotogramas():
            b9, b4 = u8(o9), u8(o4)
            e9.stdin.write(b9.tobytes())
            e4.stdin.write(b4.tobytes())
            if n == M.portada:
                Image.fromarray(b9).save(rutas['portada9'], quality=93, subsampling=0)
                Image.fromarray(b4).save(rutas['portada4'], quality=93, subsampling=0)
            if n % 120 == 0:
                print(f'  [{final}] {n}/{M.n_total} ({time.time() - t_ini:.0f} s)', flush=True)
    except BaseException:
        for e in (e9, e4):
            e.kill()
        raise
    for e in (e9, e4):
        e.stdin.close()
        e.wait()
        if e.returncode:
            raise Fallo('ffmpeg falló al codificar')
    for k in ('9x16', '4x5'):
        os.replace(tmp[k], rutas[k])
    print(f'  [{final}] hecho en {time.time() - t_ini:.0f} s: {rutas["9x16"]}')
    return M, rutas, ainfo, avisos


# ------------------------------------------------------------------------------------------------ comprobación
def leer_salida(ruta, w, h):
    return subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-threads', '2', '-i', ruta, '-an', '-vf',
                             'scale=flags=accurate_rnd+full_chroma_int:in_color_matrix=bt709:in_range=tv,format=rgb24',
                             '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)


def cambios(out, ref):
    """Máscara de lo que cambia de verdad entre la salida decodificada y la referencia (sin ruido de compresión)."""
    a = cv2.GaussianBlur(out, (0, 0), 1.2).astype(np.int16)
    b = cv2.GaussianBlur(ref, (0, 0), 1.2).astype(np.int16)
    m = (np.abs(a - b).max(2) > 40).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    k, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    if k > 1:
        chicos = np.nonzero(st[1:, 4] < 25)[0] + 1
        if len(chicos):
            m[np.isin(lab, chicos)] = 0
    return m


def caja_mascara(m):
    ys, xs = np.nonzero(m)
    if not len(ys):
        return None
    return (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)


def hoja(fotos, destino, cols, ancho_m, guias=None):
    """fotos: [(t, imagen uint8)]. guias: rectángulos (en px de la imagen original) que se dibujan finos."""
    if not fotos:
        return
    h0, w0 = fotos[0][1].shape[:2]
    e = ancho_m / w0
    hm = int(round(h0 * e))
    filas = int(math.ceil(len(fotos) / cols))
    im = Image.new('RGB', (cols * (ancho_m + 6) + 6, filas * (hm + 6) + 6), (255, 255, 255))
    d = ImageDraw.Draw(im)
    for i, (t, fr) in enumerate(fotos):
        x, y = 6 + (i % cols) * (ancho_m + 6), 6 + (i // cols) * (hm + 6)
        im.paste(Image.fromarray(fr).resize((ancho_m, hm), Image.LANCZOS), (x, y))
        for g in guias or []:
            d.rectangle((x + g[0] * e, y + g[1] * e, x + g[2] * e, y + g[3] * e), outline=(255, 40, 40), width=1)
        d.rectangle((x, y, x + 58, y + 18), fill=(0, 0, 0))
        d.text((x + 4, y + 3), f'{t:5.2f} s', fill=(255, 255, 255))
    im.save(destino, quality=90)


def comprobar_final(f, final, args, salida, trabajo, M=None):
    fallos, datos = [], {}
    if M is None:
        M = Montaje(f, final, args.clip)
    rutas = nombres(f['slug'], final, salida)
    esperado = M.n_total / M.fps
    for fmt, (w, h) in (('9x16', (W9, H9)), ('4x5', (W4, H4))):
        r = rutas[fmt]
        if not os.path.isfile(r):
            fallos.append(f'no existe {r}')
            continue
        j, v, a = sondear(r)
        d = {'ancho': v['width'], 'alto': v['height'], 'video': v['codec_name'], 'pix_fmt': v['pix_fmt'],
             'fps': v['r_frame_rate'], 'fotogramas': int(v.get('nb_frames') or 0),
             'dur_video': float(v.get('duration') or 0), 'audio': a and a['codec_name'],
             'audio_hz': a and int(a['sample_rate']), 'canales': a and a['channels'],
             'dur_audio': a and float(a.get('duration') or 0), 'dur_total': float(j['format']['duration'])}
        i, tp, lra = v1.medir(r)
        d.update({'lufs': i, 'pico_real_dbtp': tp, 'lra': lra})
        datos[fmt] = d
        if (d['ancho'], d['alto']) != (w, h):
            fallos.append(f'{fmt}: {d["ancho"]}x{d["alto"]} en vez de {w}x{h}')
        if d['video'] != 'h264' or d['pix_fmt'] != 'yuv420p' or d['audio'] != 'aac':
            fallos.append(f'{fmt}: códecs {d["video"]}/{d["pix_fmt"]}/{d["audio"]}')
        if d['audio_hz'] != SR or d['canales'] != 2:
            fallos.append(f'{fmt}: audio {d["audio_hz"]} Hz, {d["canales"]} canales')
        if d['fotogramas'] != M.n_total:
            fallos.append(f'{fmt}: {d["fotogramas"]} fotogramas en vez de {M.n_total}')
        if abs(d['dur_video'] - esperado) > 1.01 / M.fps or abs(d['dur_audio'] - esperado) > 0.05:
            fallos.append(f'{fmt}: duración vídeo {d["dur_video"]:.3f} s / audio {d["dur_audio"]:.3f} s, '
                          f'esperado {esperado:.3f} s')
        if abs(i - LUFS) > 0.5 or tp > -1.0:
            fallos.append(f'{fmt}: sonoridad {i:.1f} LUFS, pico real {tp:.1f} dBTP')
    if fallos:
        return fallos, datos
    # zona segura en los fotogramas decodificados
    paso = max(1, int(getattr(args, 'paso', 2)))
    p9, p4 = leer_salida(rutas['9x16'], W9, H9), leer_salida(rutas['4x5'], W4, H4)
    pr_ref = M.lector()                                    # referencia: el clip limpio y el fondo de la tarjeta
    cajas9, cajas4, fotos9, fotos4 = [], [], [], []
    muestras = set(int(round(s * M.fps)) for s in np.arange(0, M.dur, 1.0)) | {M.nc + M.nf + 2, M.n_total - 1, M.portada}
    sello = next(e for e in M.elems if e.tipo == 'sello')
    vistos = 0
    try:
        for n in range(M.n_total):
            o9 = np.frombuffer(p9.stdout.read(W9 * H9 * 3), np.uint8)
            o4 = np.frombuffer(p4.stdout.read(W4 * H4 * 3), np.uint8)
            if o9.size < W9 * H9 * 3 or o4.size < W4 * H4 * 3:
                fallos.append(f'la salida se acaba en el fotograma {n}')
                break
            o9, o4 = o9.reshape(H9, W9, 3), o4.reshape(H4, W4, 3)
            ref = None
            if n < M.nc + M.nf:
                ref = np.frombuffer(pr_ref.stdout.read(W9 * H9 * 3), np.uint8).reshape(H9, W9, 3)
                if n == M.nc and 'bg9' not in M.card:
                    M.construir_fondo(ref)
            if n in muestras:
                fotos9.append((n / M.fps, o9.copy()))
                fotos4.append((n / M.fps, o4.copy()))
            if n % paso and n not in (0, M.nc - 1):
                continue
            y4 = M.y4(n / M.fps)
            if n < M.nc:
                r9, r4 = ref, ref[y4:y4 + H4]
            elif n >= M.nc + M.nf:
                r9, r4 = u8(M.fondo_tarjeta(n, '9x16')), u8(M.fondo_tarjeta(n, '4x5'))
            else:
                continue                                    # fundido: no hay referencia limpia
            m9, m4 = cambios(o9, r9), cambios(o4, r4)
            vistos += 1
            c9, c4 = caja_mascara(m9), caja_mascara(m4)
            if c9:
                cajas9.append((n, c9))
                if c9[0] < ZONA[0] - 4 or c9[1] < ZONA[1] - 4 or c9[2] > ZONA[2] + 4 or c9[3] > ZONA[3] + 4:
                    fallos.append(f'9x16 fotograma {n} ({n / M.fps:.2f} s): texto fuera de la zona segura {c9}')
                if m9[ICONOS[1] + 4:, ICONOS[0] + 4:].any():
                    fallos.append(f'9x16 fotograma {n}: algo en la columna de iconos')
            if c4:
                cajas4.append((n, c4))
                z = ZONA_4x5
                if c4[0] < z[0] - 4 or c4[1] < z[1] - 4 or c4[2] > z[2] + 4 or c4[3] > z[3] + 4:
                    fallos.append(f'4x5 fotograma {n} ({n / M.fps:.2f} s): texto pegado al borde {c4}')
            if n < M.nc:
                tot = int(m9.sum())
                dentro = int(m9[y4:y4 + H4].sum())
                if tot and dentro < 0.995 * tot:
                    fallos.append(f'4x5 fotograma {n}: el recorte pierde {100 * (1 - dentro / tot):.1f} % de los textos')
            if n in (0, M.nc - 1):
                x0, y0, x1, y1 = sello.caja
                cubre = m9[y0:y1, x0:x1].mean()
                datos.setdefault('sello_cobertura', {})[str(n)] = round(float(cubre), 3)
                if cubre < 0.15:
                    fallos.append(f'fotograma {n}: no se ve el sello «{MARCA}» ({cubre:.2f})')
    finally:
        for p in (p9, p4, pr_ref):
            p.kill()
            p.wait()
    if len(set(fallos)) != len(fallos):
        fallos = list(dict.fromkeys(fallos))
    if len(fallos) > 12:
        fallos = fallos[:12] + [f'... y {len(fallos) - 12} más']
    def union(cs):
        if not cs:
            return None
        return [min(c[0] for _, c in cs), min(c[1] for _, c in cs), max(c[2] for _, c in cs), max(c[3] for _, c in cs)]
    datos['zona'] = {'fotogramas_mirados': vistos, 'caja_textos_9x16': union(cajas9), 'caja_textos_4x5': union(cajas4),
                     'zona_9x16': list(ZONA), 'zona_4x5': list(ZONA_4x5)}
    os.makedirs(trabajo, exist_ok=True)
    h9 = os.path.join(trabajo, f'hoja_{f["slug"]}_{final}_9x16.jpg')
    h4 = os.path.join(trabajo, f'hoja_{f["slug"]}_{final}_4x5.jpg')
    hoja(fotos9, h9, 6, 250, guias=[ZONA])
    hoja(fotos4, h4, 6, 250)
    datos['hojas'] = [h9, h4]
    return fallos, datos


# ------------------------------------------------------------------------------------------------ órdenes
def orden_apple(args):
    """Precio de hoy de las tres piezas en apple.com/es (curl normal) -> fuentes-apple-AAAA-MM-DD.json."""
    d = hoy()
    hechos, precios = [], {}
    for clave, parte, url in APPLE_PIEZAS:
        html = subprocess.run(['curl', '-s', '-L', '--max-time', '40', url], capture_output=True, text=True).stdout
        m = re.search(r'"partNumber":"%s"[^{}]*?"taxInclusivePrice":([\d.]+)' % re.escape(parte), html)
        t = re.search(r'<title>([^<]*)</title>', html)
        if not m:
            raise Fallo(f'no encuentro el precio de {parte} en {url} (¿ha cambiado la página?)')
        precios[clave] = float(m.group(1))
        nombre = re.sub(r'^Compra (el|la|los|las) |\s*-\s*Apple \(ES\)$', '', t.group(1).strip()) if t else parte
        nombre = nombre[:1].upper() + nombre[1:]
        hechos.append({'id': f'precio_{clave}', 'hecho_es': f'{nombre} ({parte}): {coma(precios[clave])} € '
                       f'(IVA incluido)', 'url': url, 'cita': m.group(0)[:60] + ' … ' + f'"taxInclusivePrice":{m.group(1)}'})
    tot_c = precios['adaptador'] + precios['cable_usbc']
    tot_l = precios['adaptador'] + precios['cable_lightning']
    if abs(tot_c - tot_l) > 0.001:
        raise Fallo(f'en Apple los dos packs no cuestan lo mismo (USB-C {coma(tot_c)} €, Lightning {coma(tot_l)} €): '
                    'decide qué se compara antes de montar')
    fecha_es = d.strftime('%d/%m/%Y')
    out = {'fecha_comprobacion': d.isoformat(), 'fecha_es': fecha_es,
           'metodo': 'curl con su agente por defecto (tools/montaje_dependienta_lote.py apple)',
           'precio_total': coma(tot_c), 'apple_linea': f'En Apple, adaptador + cable: {coma(tot_c)} € (precio del {fecha_es})',
           'hechos': hechos + [{'id': 'precio_adaptador_mas_cable', 'hecho_es': f'Adaptador de 20 W + cable de 1 m en '
                                f'Apple: {coma(tot_c)} € (los dos cables cuestan lo mismo)', 'url': APPLE_PIEZAS[0][2],
                                'cita': 'suma de las tres fichas de arriba'}]}
    os.makedirs(args.carpeta, exist_ok=True)
    p = os.path.join(args.carpeta, f'fuentes-apple-{d.isoformat()}.json')
    json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(out['apple_linea'])
    print(p)


def carpetas(f, args):
    salida = args.salida or os.path.join(SALIDA_BASE, f['slug'])
    trabajo = args.trabajo or os.path.join(os.environ.get('TRABAJO') or '/tmp/montaje_dependienta_lote', f['slug'])
    return salida, trabajo


def finales_de(f, args):
    lista = args.finales.split(',') if args.finales else (f.get('finales') or list(FINALES))
    return [norm_final(x) for x in lista]


def orden_montar(args):
    f = leer_ficha(args.ficha)
    salida, trabajo = carpetas(f, args)
    os.makedirs(trabajo, exist_ok=True)
    informe = {'ficha': os.path.abspath(args.ficha), 'fecha': hoy().isoformat(), 'finales': {}}
    textos = {}
    malos = 0
    for final in finales_de(f, args):
        print(f'== {f["slug"]} · {final}')
        M, rutas, ainfo, avisos = montar_final(f, final, args, salida, trabajo)
        textos[final] = [{'tipo': tp, 'texto': t, 'desde': a, 'hasta': b, 'caja': c} for tp, t, a, b, c in M.textos]
        inf = {'salidas': rutas, 'duracion_s': round(M.dur, 3), 'fotogramas': M.n_total, 'fps': str(M.fps_q),
               'tarjeta_desde_s': round(M.tc, 3), 'clip': M.clip, 'clip_info': M.src_info, 'audio': ainfo,
               'avisos': avisos, 'apple': M.apple}
        if not args.sin_comprobar:
            fallos, datos = comprobar_final(f, final, args, salida, trabajo, M)
            inf.update({'comprobacion': datos, 'fallos': fallos})
            malos += bool(fallos)
            print(f'  [{final}] comprobación: ' + ('OK' if not fallos else 'FALLOS:\n    - ' + '\n    - '.join(fallos)))
        for a in avisos:
            print(f'  [{final}] aviso: {a}')
        informe['finales'][final] = inf
    pt = os.path.join(salida, f'textos_{f["slug"]}.json')
    json.dump({'slug': f['slug'], 'hecho': hoy().isoformat(), 'nota': 'Todo lo que sale escrito en pantalla, por final. '
               'Tiempos en segundos; cajas en px de 1080x1920 (la tarjeta: caja de todo el bloque).', 'finales': textos},
              open(pt, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    pi = os.path.join(trabajo, f'informe_{f["slug"]}.json')
    json.dump(informe, open(pi, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    print(f'textos: {pt}\ninforme: {pi}')
    sys.exit(1 if malos else 0)


def orden_comprobar(args):
    f = leer_ficha(args.ficha)
    salida, trabajo = carpetas(f, args)
    malos = 0
    res = {}
    for final in finales_de(f, args):
        fallos, datos = comprobar_final(f, final, args, salida, trabajo)
        res[final] = {'fallos': fallos, 'comprobacion': datos}
        malos += bool(fallos)
        print(f'{final}: ' + ('OK' if not fallos else 'FALLOS:\n  - ' + '\n  - '.join(fallos)))
        for fmt in ('9x16', '4x5'):
            d = datos.get(fmt)
            if d:
                print(f'  {fmt}: {d["ancho"]}x{d["alto"]} {d["dur_video"]:.3f} s, {d["lufs"]:.1f} LUFS, '
                      f'{d["pico_real_dbtp"]:.1f} dBTP')
    os.makedirs(trabajo, exist_ok=True)
    p = os.path.join(trabajo, f'comprobacion_{f["slug"]}.json')
    json.dump(res, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    print(p)
    sys.exit(1 if malos else 0)


def orden_fotos(args):
    f = leer_ficha(args.ficha)
    _, trabajo = carpetas(f, args)
    os.makedirs(trabajo, exist_ok=True)
    final = norm_final(args.final)
    M = Montaje(f, final, args.clip)
    for m in M.validar() + revisar_textos(M, f):
        print('FALLO:', m)
    quiero = {min(M.n_total - 1, int(round(float(t) * M.fps))) for t in args.tiempos}
    for n, o9, o4 in M.fotogramas(solo=quiero):
        if n not in quiero:
            continue
        im9, im4 = Image.fromarray(u8(o9)), Image.fromarray(u8(o4))
        if args.guias:
            d = ImageDraw.Draw(im9)
            d.rectangle(ZONA, outline=(255, 0, 0), width=3)
            d.rectangle((ICONOS[0], ICONOS[1], W9 - 1, H9 - 1), outline=(255, 140, 0), width=3)
            y4 = M.y4(n / M.fps)
            d.rectangle((0, y4, W9 - 1, y4 + H4 - 1), outline=(0, 200, 255), width=3)
            ImageDraw.Draw(im4).rectangle(ZONA_4x5, outline=(255, 0, 0), width=3)
        p9 = os.path.join(trabajo, f'foto_{final}_{n:04d}_9x16.png')
        p4 = os.path.join(trabajo, f'foto_{final}_{n:04d}_4x5.png')
        im9.save(p9)
        im4.save(p4)
        print(p9, p4)
    for a in M.avisos:
        print('aviso:', a)


def main():
    ap = argparse.ArgumentParser(description='Montaje en lote de los vídeos con dependienta (ver el principio del archivo).')
    sub = ap.add_subparsers(dest='orden', required=True)
    a = sub.add_parser('apple')
    a.add_argument('carpeta')
    for nombre in ('montar', 'comprobar', 'fotos'):
        p = sub.add_parser(nombre)
        p.add_argument('ficha')
        p.add_argument('--clip')
        p.add_argument('--salida')
        p.add_argument('--trabajo')
        p.add_argument('--finales')
        p.add_argument('--paso', type=int, default=2, help='comprobar la zona segura cada N fotogramas')
        if nombre == 'montar':
            p.add_argument('--crf', type=int, default=18)
            p.add_argument('--hilos', type=int, default=1)
            p.add_argument('--sin-comprobar', action='store_true')
        if nombre == 'fotos':
            p.add_argument('tiempos', nargs='+')
            p.add_argument('--final', default='regalo')
            p.add_argument('--guias', action='store_true')
    args = ap.parse_args()
    try:
        {'apple': orden_apple, 'montar': orden_montar, 'comprobar': orden_comprobar, 'fotos': orden_fotos}[args.orden](args)
    except Fallo as e:
        print(f'ERROR: {e}', file=sys.stderr)
        sys.exit(2)


if __name__ == '__main__':
    main()
