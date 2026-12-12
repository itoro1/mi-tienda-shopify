"""Vídeo pro 9:16 (10/11/2026): clip Kling + textos exactos + cierre con precio y web.
Uso: python3 video_pro.py CLIP.mp4 FUENTES_DIR SALIDA.mp4 [PLAZO]
Guion (lo que funciona en Reels/TikTok: gancho en 1 s, una idea por plano, cierre con CTA):
 0-2,5 s  «¿Su iPhone vino sin cargador?»          (gancho: el problema)
 2,5-6 s  «Originales de Apple · Precintados»        (confianza)
 6-10 s   «18,99 €  ·  En Apple, 38,00 €» + envío    (precio ancla)
 10-12,5 s cierre fijo: plazo real + botón pillatumovil.com
"""
import os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

clip, fuentes, salida = sys.argv[1:4]
# 12/11: el plazo se amplió al 30/11; se puede pasar otro como 4.º argumento.
PLAZO = sys.argv[4] if len(sys.argv) > 4 else 'hasta el 30 de noviembre'
# 29/11: para diciembre el precio, la fecha del precio de Apple y la franja del cierre
# se pasan por variables de entorno (por defecto, la versión de noviembre):
#   PRECIO='19,99 €' APPLE_PRECIO='38,00 €' APPLE_FECHA='01/12/2026' PILDORA='2 packs: 33,99 € · 3 packs: 45,99 €'
#   PILDORA_FONDO=marfil (o rojo) ENVIO='Envío gratis · llega en 24-48 h laborables'
# 12/12 (V2 de diciembre), también opcionales; sin ellas el vídeo sale igual que antes:
#   CIERRE_DY=-280      sube la tarjeta final (en px) para que quede en la zona que no tapan Reels e Historias (y 280-1240) y fuera
#                       de la columna de iconos (x>=853, y>=1152): con -280, del 294 al 1150. El fondo se desenfoca más
#                       (22 px en vez de 6) para que el neón no se lea detrás del título
#   LUFS=-12            sonoridad del audio (ganancia medida + limitador a -2 dBFS; el sonido del clip se apaga en sus
#                       últimos 0,3 s, antes de la tarjeta, que es muda); sin ella, el audio del clip tal cual
#   SALIDA_4X5=ruta.mp4 además, la versión 4:5 (1080x1350) para el feed: recorte en y 285 durante el clip y, en la
#                       tarjeta, en y 327+CIERRE_DY (la tarjeta queda centrada: con -280, letras del 247 al 1103); el
#                       cambio de recorte cae en el primer fotograma de la tarjeta, que sale de negro
PRECIO = os.environ.get('PRECIO', '18,99 €')
APPLE = f"En Apple, {os.environ.get('APPLE_PRECIO', '38,00 €')} (precio del {os.environ.get('APPLE_FECHA', '01/11/2026')})"
PILDORA = os.environ.get('PILDORA', 'Precio de lanzamiento · ' + PLAZO)
ENVIO = os.environ.get('ENVIO', 'Envío gratis · llega a su casa en 24-48 h')
ENVIO_CORTO = os.environ.get('ENVIO_CORTO', 'Envío gratis · 24-48 h')
DY = int(os.environ.get('CIERRE_DY', '0'))
W, H = 1080, 1920
NOCHE = (11, 15, 26); ORO = (214, 180, 112); MARFIL = (244, 241, 234); ROJO = (196, 38, 46)
def unb(t, w=700):
    f = ImageFont.truetype(f'{fuentes}/Unbounded.ttf', t); f.set_variation_by_axes([w]); return f
def arc(t, w=600):
    f = ImageFont.truetype(f'{fuentes}/Archivo.ttf', t); f.set_variation_by_axes([w, 100]); return f

def capa(lineas, y, sombra=True):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if sombra:
        s = Image.new('L', (W, H), 0); ImageDraw.Draw(s).rectangle((0, y - 60, W, y + 70 * len(lineas) + 90), fill=150)
        im.paste((0, 0, 0, 255), (0, 0), s.filter(ImageFilter.GaussianBlur(50)).point(lambda v: v * 0.8))
        d = ImageDraw.Draw(im)
    for txt, f, col in lineas:
        tw = d.textlength(txt, font=f); d.text(((W - tw) / 2, y), txt, font=f, fill=col); y += f.size + 26
    return im

def cierre(fondo_png):
    # con CIERRE_DY el título cae sobre el neón del fondo: con desenfoque 6 se leía un segundo «pillatumovil» detrás
    bg = Image.open(fondo_png).convert('RGB').filter(ImageFilter.GaussianBlur(22 if DY else 6))
    bg = Image.blend(bg, Image.new('RGB', bg.size, NOCHE), .55)
    d = ImageDraw.Draw(bg)
    def c(y, t, f, col): d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=col)
    c(560 + DY, 'pillatumovil', unb(84), MARFIL)
    c(700 + DY, 'Cargador 20 W + cable · originales de Apple', arc(34), MARFIL)
    c(790 + DY, PRECIO, unb(170), ORO)
    c(1010 + DY, APPLE, arc(30, 500), MARFIL)
    marfil = os.environ.get('PILDORA_FONDO', 'rojo') == 'marfil'
    d.rounded_rectangle((90, 1100 + DY, W - 90, 1180 + DY), radius=40, fill=MARFIL if marfil else ROJO)
    c(1122 + DY, PILDORA, arc(30, 800), NOCHE if marfil else (255, 255, 255))
    c(1220 + DY, ENVIO, arc(34, 700), MARFIL)
    d.rounded_rectangle((110, 1320 + DY, W - 110, 1430 + DY), radius=55, fill=ORO)
    c(1352 + DY, 'pillatumovil.com  →', unb(46), NOCHE)
    return bg

tmp = tempfile.mkdtemp()
capas = [
    (capa([('¿Su iPhone vino', unb(78), MARFIL), ('sin cargador?', unb(78), MARFIL)], 660), 0.0, 2.6),
    (capa([('Originales de Apple', unb(64), MARFIL), ('Precintados · en su caja', arc(44), ORO)], 680), 2.6, 6.0),
    (capa([(PRECIO, unb(140), ORO), (APPLE, arc(32, 500), MARFIL), (ENVIO_CORTO, arc(40, 700), MARFIL)], 600), 6.0, 10.0),
]
for i, (im, a, b) in enumerate(capas): im.save(f'{tmp}/c{i}.png')
# último fotograma del clip -> fondo del cierre
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-sseof', '-0.1', '-i', clip, '-frames:v', '1', '-vf', f'scale={W}:{H}', f'{tmp}/ult.png'], check=True)
cierre(f'{tmp}/ult.png').save(f'{tmp}/cierre.png')
ins = ['-i', clip] + sum([['-i', f'{tmp}/c{i}.png'] for i in range(len(capas))], [])
fc = f'[0:v]scale={W}:{H},setsar=1,format=yuv420p[v0];'
for i, (_, a, b) in enumerate(capas):
    # 12/12: intervalos semiabiertos [a, b): con between() el fotograma de t = 6,0 s (exacto a 24 fps) llevaba a la vez
    # «Originales de Apple» y «19,99 €» montados; el último rótulo sigue cerrado para que el fotograma final no quede sin texto
    en = f'between(t,{a},{b})' if i == len(capas) - 1 else f'gte(t,{a})*lt(t,{b})'
    fc += f"[v{i}][{i+1}:v]overlay=0:0:enable='{en}'[v{i+1}];"
fc = fc.rstrip(';')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', fc, '-map', f'[v{len(capas)}]', '-map', '0:a?',
                '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '160k', '-r', '30', f'{tmp}/a.mp4'], check=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-t', '2.5', '-i', f'{tmp}/cierre.png', '-f', 'lavfi', '-t', '2.5', '-i', 'anullsrc=r=44100:cl=stereo',
                '-vf', 'format=yuv420p,fade=in:0:8', '-c:v', 'libx264', '-crf', '18', '-r', '30', '-c:a', 'aac', '-shortest', f'{tmp}/b.mp4'], check=True)
open(f'{tmp}/l.txt', 'w').write(f"file '{tmp}/a.mp4'\nfile '{tmp}/b.mp4'\n")
af = []
if os.environ.get('LUFS'):                      # medir la sonoridad integrada y llevarla al objetivo
    def medir(f):                               # el limitador baja algo la sonoridad: se mide otra vez y se corrige
        m = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/l.txt', '-vn',
                            '-af', f + 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m)[-1])
    fa = float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=duration',
                               '-of', 'csv=p=0', f'{tmp}/a.mp4'], capture_output=True, text=True).stdout)
    lim = lambda g: (f'volume={g:.2f}dB,alimiter=limit=0.794:attack=1:release=80:level=0:latency=1,'
                     f'afade=t=out:st={fa - 0.3:.3f}:d=0.3,')     # el ambiente, ya más alto, se apaga antes de la tarjeta
    gan = float(os.environ['LUFS']) - medir('')
    for _ in range(2): gan += float(os.environ['LUFS']) - medir(lim(gan))
    af = ['-af', lim(gan).rstrip(',')]
fin = ['-c:v', 'libx264', '-crf', '19', *af, '-c:a', 'aac', '-movflags', '+faststart']
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/l.txt', *fin, salida], check=True)
if os.environ.get('SALIDA_4X5'):
    nf = lambda f: int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries',
                                       'stream=nb_read_frames', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
    na = nf(salida) - nf(f'{tmp}/b.mp4')        # al unir se repite el último fotograma del clip: se cuenta desde el final
    yc = 285 if not DY else min(570, max(0, 327 + DY))   # con CIERRE_DY, tarjeta centrada: letras de 574+DY a 1430+DY
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/l.txt',
                    '-vf', f"crop=1080:1350:0:'if(lt(n,{na}),285,{yc})'", *fin, os.environ['SALIDA_4X5']], check=True)
    print('ok', os.environ['SALIDA_4X5'], f'(tarjeta desde el fotograma {na})')
print('ok', salida)
