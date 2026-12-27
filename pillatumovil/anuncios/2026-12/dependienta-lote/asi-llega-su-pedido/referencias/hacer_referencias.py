"""Referencias nuevas para el vídeo «Así le preparamos su pedido» (27/12/2026). Local, sin créditos.

- ref-6-pack-usb-c-escala-real.png: UN pack (adaptador de 20 W a la izquierda + cable USB-C de 60 W a la derecha), a
  escala real y apoyados en la misma línea, sobre el papel de la marca. Sale de caja_real() de
  tools/anuncio_regalo_dic.py (frontales enderezados de la foto real del dueño fotos/reales/cajas-frente-usb-c.jpg; lo
  mismo que pack_real()). Sin ampliar con IA: las letras son las de la foto. No lleva la caja Lightning (ref-5, que el
  dueño aún no ha mirado), para que el generador no añada una tercera caja al pedido.
- prueba-precinto-traseras.jpg: NO se adjunta al generador. Recorte de la foto real fotos/reales/cajas-traseras-2.jpg
  (tapas de arriba de la caja del cable USB-C y del adaptador): la tira de apertura con la flecha verde está entera.
  Es la prueba de que las cajas que vende la tienda van precintadas (la voz dice «precintados»).
Las referencias 1-4 se reutilizan sin copiarlas de anuncios/2026-12/nuevo-tema/dependienta-que-cable/referencias/.
Uso: taskset -c 2,3 python3 hacer_referencias.py CARPETA_SALIDA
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
PAPEL = (243, 241, 236)          # papel #F3F1EC de la marca (el mismo fondo que ref-2 a ref-5)


def sobre_papel(rgba, margen=0.08):
    """Igual que en dependienta-que-cable/referencias/hacer_referencias.py: papel liso y sombra de contacto suave."""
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
hueco = int(8 * PX)                                  # 8 mm entre las dos cajas
Hm = max(ad.shape[0], us.shape[0])
fila = np.zeros((Hm, ad.shape[1] + hueco + us.shape[1], 4), np.float32)
fila[Hm - ad.shape[0]:, :ad.shape[1]] = ad           # adaptador a la izquierda de la imagen (mano derecha de ella)
fila[Hm - us.shape[0]:, ad.shape[1] + hueco:] = us   # cable USB-C a la derecha de la imagen (mano izquierda)
ref6 = sobre_papel(fila)
Image.fromarray(ref6).save(f'{SAL}/ref-6-pack-usb-c-escala-real.png', optimize=True)
print('ref-6-pack-usb-c-escala-real.png', ref6.shape[1], 'x', ref6.shape[0])

# prueba del precinto (solo para el dueño y la revisión; no es material del anuncio)
im = Image.open(f'{RAIZ}/fotos/reales/cajas-traseras-2.jpg').convert('RGB')
c = im.crop((270, 560, 1000, 760))
c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS)
c.save(f'{SAL}/prueba-precinto-traseras.jpg', quality=90)
print('prueba-precinto-traseras.jpg', c.width, 'x', c.height)
