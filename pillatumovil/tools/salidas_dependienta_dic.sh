#!/usr/bin/env bash
# Archivos finales del vídeo de diciembre con dependienta (08/12/2026), a partir del máster 4K de
# video_dependienta_dic.py (crf 16):
#   pillatumovil_video_dependienta_dic_4k.mp4    2160x3840, crf 22  -> Reels, Historias y feed de Instagram
#   pillatumovil_video_dependienta_dic_9x16.mp4  1080x1920, crf 19  -> para verlo en el móvil o subirlo más rápido
#   pillatumovil_video_dependienta_dic_4x5.mp4   1440x1800, crf 18  -> feed de Facebook (no admite 9:16). El recorte
#       sube y baja en los cortes para no cortar nada: y 285 en el plano 1 (las cajas), 100 en el 2b (los ojos), 200
#       en el 2a y del 3 al 5, y 125 en el 6 y la tarjeta final (centrada) (coordenadas 1080x1920). Todos los textos
#       (y 293-1151) caben siempre.
#   miniatura-dependienta-dic.jpg                el fotograma 0 (chica, neón, cajas, «¿Su iPhone vino» y el regalo), portada
#       de Reels, Historias y el feed de Instagram. Pasada de BT.709 (el vídeo) a BT.601 (JPEG): si no, sale menos cálida.
#   miniatura-dependienta-dic-4x5.jpg            el fotograma 0 del 4:5, portada del feed de Facebook
# Uso: bash salidas_dependienta_dic.sh MASTER_4K.mp4 CARPETA_DESTINO
set -euo pipefail
M=${1:?falta el máster}; D=${2:?falta la carpeta}
f() { ffmpeg -y -loglevel error "$@"; }
C="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart"
f -i "$M" -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p $C -c:a copy "$D/pillatumovil_video_dependienta_dic_4k.mp4"
f -i "$M" -vf "scale=1080:1920:flags=lanczos" -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p $C -c:a copy \
  "$D/pillatumovil_video_dependienta_dic_9x16.mp4"
f -i "$M" -vf "crop=2160:2700:0:'2*if(lt(n,117),285,if(lt(n,166),200,if(lt(n,283),100,if(lt(n,694),200,125))))',scale=1440:1800:flags=lanczos" \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p $C -c:a copy "$D/pillatumovil_video_dependienta_dic_4x5.mp4"
J="flags=lanczos+accurate_rnd+full_chroma_int:in_color_matrix=bt709:in_range=tv:out_color_matrix=bt601:out_range=pc,format=yuvj444p"
f -i "$M" -frames:v 1 -update 1 -vf "scale=1080:1920:$J" -q:v 2 "$D/miniatura-dependienta-dic.jpg"
f -i "$M" -frames:v 1 -update 1 -vf "crop=2160:2700:0:570,scale=1440:1800:$J" -q:v 2 "$D/miniatura-dependienta-dic-4x5.jpg"
ls -la "$D"/pillatumovil_video_dependienta_dic_* "$D"/miniatura-dependienta-dic*.jpg
