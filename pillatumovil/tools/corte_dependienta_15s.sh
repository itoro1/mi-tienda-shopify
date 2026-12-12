#!/usr/bin/env bash
# Corte de 15,25 s del vídeo de diciembre con dependienta («Dependienta · regalo», plan del 12/12/2026), a partir del
# máster 4K de video_dependienta_dic.py (791 fotogramas a 24 fps, audio de 32,958 s):
#   python3 video_dependienta_dic.py clip-dic4-4k.mp4 fuentes MASTER_4K.mp4 --apple 12/12/2026 --sello-web \
#     --envio 'Envío gratis · tienda online' --hilos 2
# Se quedan tres tramos (fotogramas inclusivos del máster):
#   0-116    plano 1: «¿Su iPhone vino sin cargador? Normal, Apple ya no lo pone.», con el sello del regalo y la web
#   358-427  plano 3b: las dos cajas y la tarjeta del precio («Aquí, diecinueve noventa y nueve.»)
#   584-762  planos 5 y 6 («Y con dos o tres packs, le regalamos un cable. Hasta el seis de enero.» «Toque Comprar.»),
#            fundido a la tarjeta final (721-726) y 1,5 s de tarjeta entera (727-762)
# Fuera queda el plano 4 («Compramos por cantidad…» y «Envío gratis en 24-48 h laborables»). Los cortes caen en silencio
# (medido el 12/12 en el máster: -58 a -62 dBFS de media en ±10 ms) y llevan fundidos de audio de 10 ms; el final se
# apaga en 0,5 s, como el vídeo largo. Ningún subtítulo ni tarjeta pasa de un tramo a otro.
# Salidas (en CARPETA_DESTINO):
#   pillatumovil_video_dependienta_regalo_15s_4k.mp4    2160x3840, crf 22  -> Reels, Historias y feed de Instagram
#   pillatumovil_video_dependienta_regalo_15s_9x16.mp4  1080x1920, crf 19  -> para verlo en el móvil o subirlo más rápido
#   pillatumovil_video_dependienta_regalo_15s_4x5.mp4   1440x1800, crf 18  -> feed de Facebook. Recorte por plano, como
#       salidas_dependienta_dic.sh: y 285 en el plano 1, 200 en el 3b y el 5, 125 en el 6 y la tarjeta (coord. 1080x1920)
#   miniatura-dependienta-regalo-15s.jpg y miniatura-dependienta-regalo-15s-4x5.jpg   el fotograma 0, de BT.709 a BT.601
# Uso: bash corte_dependienta_15s.sh MASTER_4K.mp4 CARPETA_DESTINO
set -euo pipefail
M=${1:?falta el máster}; D=${2:?falta la carpeta}
SR=$(ffprobe -v error -select_streams a -show_entries stream=sample_rate -of csv=p=0 "$M")
NF=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$M")
[ "$NF" = 791 ] || { echo "el máster tiene $NF fotogramas, no 791" >&2; exit 1; }
s() { python3 -c "print(round($1 * $SR / 24))"; }               # fotograma -> muestra de audio
FC="[0:v]trim=start_frame=0:end_frame=117,setpts=PTS-STARTPTS[v1];\
[0:v]trim=start_frame=358:end_frame=428,setpts=PTS-STARTPTS[v2];\
[0:v]trim=start_frame=584:end_frame=763,setpts=PTS-STARTPTS[v3];\
[0:a]atrim=start_sample=0:end_sample=$(s 117),asetpts=PTS-STARTPTS,afade=t=out:st=$(python3 -c 'print(117/24-.01)'):d=0.01[a1];\
[0:a]atrim=start_sample=$(s 358):end_sample=$(s 428),asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=$(python3 -c 'print(70/24-.01)'):d=0.01[a2];\
[0:a]atrim=start_sample=$(s 584):end_sample=$(s 763),asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=$(python3 -c 'print(179/24-.5)'):d=0.5[a3];\
[v1][a1][v2][a2][v3][a3]concat=n=3:v=1:a=1[v][a]"
f() { ffmpeg -y -loglevel error -threads 2 -filter_complex_threads 2 -filter_threads 2 "$@"; }
C="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart"
X="-c:v libx264 -preset slow -pix_fmt yuv420p -threads 2 -c:a aac -b:a 192k"
O=$D/pillatumovil_video_dependienta_regalo_15s
f -i "$M" -filter_complex "$FC" -map '[v]' -map '[a]' $X -crf 22 $C "${O}_4k.mp4"
f -i "$M" -filter_complex "$FC;[v]scale=1080:1920:flags=lanczos[w]" -map '[w]' -map '[a]' $X -crf 19 $C "${O}_9x16.mp4"
f -i "$M" -filter_complex "$FC;[v]crop=2160:2700:0:'2*if(lt(n,117),285,if(lt(n,297),200,125))',scale=1440:1800:flags=lanczos[w]" \
  -map '[w]' -map '[a]' $X -crf 18 $C "${O}_4x5.mp4"
J="flags=lanczos+accurate_rnd+full_chroma_int:in_color_matrix=bt709:in_range=tv:out_color_matrix=bt601:out_range=pc,format=yuvj444p"
f -i "$M" -frames:v 1 -update 1 -vf "scale=1080:1920:$J" -q:v 2 "$D/miniatura-dependienta-regalo-15s.jpg"
f -i "$M" -frames:v 1 -update 1 -vf "crop=2160:2700:0:570,scale=1440:1800:$J" -q:v 2 "$D/miniatura-dependienta-regalo-15s-4x5.jpg"
ls -la "${O}"_* "$D"/miniatura-dependienta-regalo-15s*.jpg
