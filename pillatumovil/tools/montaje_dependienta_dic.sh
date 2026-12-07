#!/usr/bin/env bash
# Montaje de diciembre (07/12/2026) del vídeo con dependienta v4, el que más vendió en noviembre.
# Mismos planos y misma voz que v4, con dos cambios:
#   - 14,92-17,71 s: «Aquí, diecinueve noventa y nueve» (antes «dieciocho noventa y nueve»). La voz es nueva, de la
#     misma voz Elena (voz-dic.mp3, job d57a507b de Higgsfield, 0,45 créditos), así que la boca no coincidiría: en ese
#     tramo sale la chica enseñando las dos cajas (clipA, fotogramas 54-121), sin hablar.
#   - 24,33-28,92 s: «Y con dos o tres packs, le regalamos un cable. Hasta el seis de enero» sustituye a «Dese prisa:
#     este precio acaba el 30 de noviembre», sobre el plano de la entrega en el mostrador (clipC, ahora 2-112, 1 s más).
#     El último plano («Toque Comprar») y su voz van 1 s más tarde que en v4.
# Uso (desde pillatumovil/anuncios/2026-11/video-persona):
#   bash ../../../tools/montaje_dependienta_dic.sh CARPETA_4K     -> 2160x3840, clip-dependienta-dic-4k.mp4
# CARPETA_4K tiene los planos donde habla la chica mejorados con tools/mejorar_4k.py desde clip-intone.mp4:
#   1.mp4 (--ini 0 --fin 117), 3.mp4 (--ini 283 --fin 358 --recorte 472:840:124:0), 4.mp4 (--ini 425 --fin 584),
#   6.mp4 (--ini 659).
# Después: python3 ../../../tools/video_persona.py clip-dependienta-dic-4k.mp4 ../../../tools/fuentes SALIDA.mp4 dic 0 2
set -euo pipefail
K4=${1:?falta CARPETA_4K}
T=$(mktemp -d)
A=2160; B=3840; SAL=clip-dependienta-dic-4k.mp4
E="-an -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -r 24"
f() { ffmpeg -y -loglevel error "$@"; }
for i in 1 3 4 6; do f -i "$K4/$i.mp4" -vf "setpts=PTS-STARTPTS,setsar=1" $E $T/$i.mp4; done
KL="scale=-2:$B:flags=lanczos,crop=$A:$B,setsar=1"          # planos Kling (1080x1912 o 1080x1920)
f -i broll/clipA.mp4 -vf "trim=start_frame=0:end_frame=54,setpts=PTS-STARTPTS,$KL" $E $T/2a.mp4
f -i broll/clipB.mp4 -vf "trim=start_frame=0:end_frame=112,setpts=PTS-STARTPTS,$KL" $E $T/2b.mp4
f -i broll/clipA.mp4 -vf "trim=start_frame=54:end_frame=121,setpts=PTS-STARTPTS,$KL" $E $T/3b.mp4
f -i broll/clipC.mp4 -vf "trim=start_frame=2:end_frame=112,setpts=PTS-STARTPTS,$KL" $E $T/5.mp4
for i in 1 2a 2b 3 3b 4 5 6; do echo "file '$T/$i.mp4'" >> $T/l.txt; done
f -f concat -safe 0 -i $T/l.txt -c copy $T/v.mp4
# voz: la de v4 (clip-intone-30nov-chica.mp4) con las dos frases nuevas; los cortes caen en silencios medidos
f -i clip-intone-30nov-chica.mp4 -vn -ac 2 -ar 44100 $T/v4.wav
f -i voz-dic.mp3 -ac 2 -ar 44100 $T/nueva.wav
python3 - "$T" <<'PY'
import sys, wave, numpy as np
T = sys.argv[1]; SR = 44100
def lee(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32)
v4, nv = lee(f'{T}/v4.wav'), lee(f'{T}/nueva.wav')
s = lambda t: int(round(t * SR))
rms = lambda x: np.sqrt(np.mean(x ** 2))
L1, L2 = nv[:s(2.15)], nv[s(2.53):]                     # «Aquí, diecinueve noventa y nueve» | «Y con dos o tres packs…»
g = rms(v4[s(15.22):s(17.50)]) / rms(L1)                 # mismo volumen que la frase que sustituye
L1, L2 = L1 * g, L2 * g
def fundido(x, n=int(0.01 * SR)):
    x = x.copy(); r = np.linspace(0, 1, n)[:, None]; x[:n] *= r; x[-n:] *= r[::-1]; return x
out = np.zeros((s(v4.shape[0] / SR + 1.0) + 1, 2), np.float32)
def pon(x, t): out[s(t):s(t) + len(x)] += fundido(x)
pon(v4[:s(15.15)], 0)
pon(L1, 15.22)
pon(v4[s(17.55):s(24.36)], 17.55)
pon(L2, 24.40)
pon(v4[s(27.90):], 28.90)
w = wave.open(f'{T}/voz.wav', 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(np.clip(out, -32768, 32767).astype(np.int16).tobytes()); w.close()
print(f'voz: ganancia {20 * np.log10(g):+.1f} dB, {len(out) / SR:.2f} s')
PY
f -i $T/v.mp4 -i $T/voz.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest $SAL
echo ok $SAL
