#!/usr/bin/env bash
# Archivos finales del vídeo de diciembre con dependienta (08/12/2026), a partir del máster 4K de
# video_dependienta_dic.py (crf 16):
#   pillatumovil_video_dependienta_dic_4k.mp4    2160x3840, crf 22  -> Reels, Historias y feed de Instagram
#   pillatumovil_video_dependienta_dic_9x16.mp4  1080x1920, crf 19  -> para verlo en el móvil o subirlo más rápido
#   pillatumovil_video_dependienta_dic_4x5.mp4   1440x1800, crf 18  -> feed de Facebook (no admite 9:16). El recorte
#       sube y baja en los cortes para no cortar nada: y 285 en el plano 1 (las cajas), 100 en el 2b (los ojos) y
#       200 en el resto (coordenadas 1080x1920). Todos los textos (y 297-1153) caben siempre.
#   miniatura-dependienta-dic.jpg                el fotograma 0 (chica, neón, cajas, «¿Su iPhone vino» y el regalo)
# Uso: bash salidas_dependienta_dic.sh MASTER_4K.mp4 CARPETA_DESTINO
set -euo pipefail
M=${1:?falta el máster}; D=${2:?falta la carpeta}
f() { ffmpeg -y -loglevel error "$@"; }
C="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart"
f -i "$M" -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p $C -c:a copy "$D/pillatumovil_video_dependienta_dic_4k.mp4"
f -i "$M" -vf "scale=1080:1920:flags=lanczos" -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p $C -c:a copy \
  "$D/pillatumovil_video_dependienta_dic_9x16.mp4"
f -i "$M" -vf "crop=2160:2700:0:'2*if(lt(n,117),285,if(lt(n,166),200,if(lt(n,283),100,200)))',scale=1440:1800:flags=lanczos" \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p $C -c:a copy "$D/pillatumovil_video_dependienta_dic_4x5.mp4"
f -i "$M" -frames:v 1 -vf "scale=1080:1920:flags=lanczos" -q:v 2 "$D/miniatura-dependienta-dic.jpg"
ls -la "$D"/pillatumovil_video_dependienta_dic_* "$D/miniatura-dependienta-dic.jpg"
