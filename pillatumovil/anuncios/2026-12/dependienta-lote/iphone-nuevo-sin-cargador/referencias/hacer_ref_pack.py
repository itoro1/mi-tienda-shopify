"""Referencia del pack USB-C para el vídeo «¿Estrena iPhone?» (27/12/2026). Local, sin créditos ni modelos.

Las dos cajas REALES del pack que enseña la dependienta, a escala real y apoyadas en la misma línea, en el orden en que
las sostiene ella mirando a cámara: adaptador a la izquierda de la imagen (su mano derecha) y cable USB-C a la derecha
(su mano izquierda). Salen de caja_real() de tools/anuncio_regalo_dic.py, igual que pack_real() y que ref-3/ref-4 de
anuncios/2026-12/nuevo-tema/dependienta-que-cable/referencias/ (mismo enderezado, mismo papel, misma sombra; sin
ampliar con IA). Sin la caja Lightning: en este vídeo no sale.
Uso: taskset -c 2,3 python3 hacer_ref_pack.py [CARPETA_SALIDA]   (por defecto, la carpeta de este archivo)
"""
import os, sys, importlib.util
import cv2, numpy as np
from PIL import Image

RAIZ = '/home/user/mi-tienda-shopify/pillatumovil'
SAL = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
os.makedirs(SAL, exist_ok=True)
cv2.setNumThreads(2)
spec = importlib.util.spec_from_file_location('ard', f'{RAIZ}/tools/anuncio_regalo_dic.py')
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
PX = R.PX_MM
PAPEL = (243, 241, 236)          # el mismo papel que hacer_referencias.py


def sobre_papel(rgba, margen=0.08):
    """Igual que sobre_papel() de dependienta-que-cable/referencias/hacer_referencias.py."""
    h, w = rgba.shape[:2]
    mx, my = int(w * margen), int(h * margen)
    lz = np.full((h + 2 * my, w + 2 * mx, 3), PAPEL, np.float32)
    a = np.zeros(lz.shape[:2], np.float32); a[my:my + h, mx:mx + w] = rgba[..., 3]
    s = cv2.GaussianBlur(np.roll(a, int(0.01 * h), 0), (0, 0), 0.02 * w)
    lz *= (1 - 0.18 * s[..., None])
    al = rgba[..., 3:4]
    lz[my:my + h, mx:mx + w] = lz[my:my + h, mx:mx + w] * (1 - al) + rgba[..., :3] * al
    return np.clip(lz, 0, 255).astype(np.uint8)


ad, _ = R.caja_real('cargador')
us, _ = R.caja_real('cable')
hueco = int(8 * PX)
Hm = max(ad.shape[0], us.shape[0])
fila = np.zeros((Hm, ad.shape[1] + hueco + us.shape[1], 4), np.float32)
fila[Hm - ad.shape[0]:, :ad.shape[1]] = ad
fila[Hm - us.shape[0]:, ad.shape[1] + hueco:] = us
out = sobre_papel(fila)
p = os.path.join(SAL, 'ref-pack-usb-c-escala-real.png')
Image.fromarray(out).save(p, optimize=True)
print(p, out.shape[1], 'x', out.shape[0])
