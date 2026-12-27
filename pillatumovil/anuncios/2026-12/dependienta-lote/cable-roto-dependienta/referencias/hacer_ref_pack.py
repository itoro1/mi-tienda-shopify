"""ref-6 para el vídeo «¿Su cable está así?» con dependienta (26/12/2026). Local, sin créditos ni modelos.

El pack tal cual se vende (1 adaptador de 20 W + 1 cable USB-C de 1 m), a escala real y apoyados en la misma línea:
adaptador a la izquierda y cable a la derecha, como los lleva la dependienta en el vídeo (adaptador en su mano derecha,
cable en la izquierda). Sale de las mismas cajas reales recortadas que ref-3 y ref-4 y que pack_real():
caja_real('cargador') y caja_real('cable') de tools/anuncio_regalo_dic.py (fotos del dueño, enderezadas, sin ampliar con
IA). Mismo papel y misma sombra que ref-2 (hacer_referencias.py de dependienta-que-cable), pero sin la caja Lightning,
para que el generador no meta una tercera caja.
Uso: taskset -c 2,3 python3 hacer_ref_pack.py CARPETA_SALIDA
"""
import os, sys, importlib.util
import cv2, numpy as np
from PIL import Image

RAIZ = '/home/user/mi-tienda-shopify/pillatumovil'
SAL = sys.argv[1]
os.makedirs(SAL, exist_ok=True)
cv2.setNumThreads(2)
spec = importlib.util.spec_from_file_location('ard', f'{RAIZ}/tools/anuncio_regalo_dic.py')
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
PX = R.PX_MM
PAPEL = (243, 241, 236)          # el mismo papel neutro que ref-2 a ref-5


def sobre_papel(rgba, margen=0.12):
    """Igual que en hacer_referencias.py: papel liso, sombra de contacto suave y la caja encima."""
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
im = sobre_papel(fila, 0.08)
Image.fromarray(im).save(f'{SAL}/ref-6-pack-adaptador-cable-usb-c.png', optimize=True)
print('ref-6-pack-adaptador-cable-usb-c.png', im.shape[1], 'x', im.shape[0])
