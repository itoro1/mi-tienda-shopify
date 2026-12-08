#!/usr/bin/env bash
# Montaje de diciembre (07/12/2026) del vídeo con dependienta v4, el que más vendió en noviembre.
# Mismos planos y misma voz que v4, con dos cambios:
#   - «Aquí, diecinueve noventa y nueve» (antes «dieciocho noventa y nueve»). La voz es nueva, de la misma voz Elena
#     (voz-dic.mp3, job d57a507b de Higgsfield, 0,45 créditos), así que la boca no coincidiría: en ese tramo sale la
#     chica enseñando las dos cajas (clipA), sin hablar.
#   - «Y con dos o tres packs, le regalamos un cable. Hasta el seis de enero» sustituye a «Dese prisa: este precio
#     acaba el 30 de noviembre», sobre el plano de la entrega en el mostrador (clipC 2-111).
# 08/12 (revisión profesional, cambios 1 y 8):
#   - Cortes en los fotogramas 117/166/283/358/433/497/584/694. El 2a acaba antes del giro borroso de la caja, el 2b y
#     el 3b duran más y el plano 4 empieza 8 fotogramas más tarde (antes movía la boca en silencio).
#   - Voz: las dos frases nuevas, ecualizadas para que suenen como la grabación de v4 y con la «Y» entera; ambiente de
#     la tienda en los huecos y bajo la tarjeta final.
#   - Vídeo de 727 fotogramas y audio de 32,958 s (791 fotogramas); la tarjeta final la pone video_dependienta_dic.py.
# Uso (desde pillatumovil/anuncios/2026-11/video-persona):
#   bash ../../../tools/montaje_dependienta_dic.sh CARPETA_4K [ADELANTO_VOZ_PLANO4_S]  -> 2160x3840, clip-dependienta-dic-4k.mp4
# CARPETA_4K tiene los planos donde habla la chica mejorados con tools/mejorar_4k.py desde clip-intone.mp4:
#   1.mp4 (--ini 0 --fin 117), 3.mp4 (--ini 283 --fin 358 --recorte 472:840:124:0), 4.mp4 (--ini 425 --fin 584),
#   6.mp4 (--ini 659).
# Después: python3 ../../../tools/video_dependienta_dic.py clip-dependienta-dic-4k.mp4 ../../../tools/fuentes SALIDA.mp4
set -euo pipefail
K4=${1:?falta CARPETA_4K}
D4=${2:-0.08}                                               # voz del plano 4 adelantada (medido el 08/12)
T=$(mktemp -d)
A=2160; B=3840; SAL=clip-dependienta-dic-4k.mp4
E="-an -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -r 24"
f() { ffmpeg -y -loglevel error "$@"; }
for i in 1 3 6; do f -i "$K4/$i.mp4" -vf "setpts=PTS-STARTPTS,setsar=1" $E $T/$i.mp4; done
f -i "$K4/4.mp4" -vf "trim=start_frame=8,setpts=PTS-STARTPTS,setsar=1" $E $T/4.mp4        # Intone 433-583
KL="scale=-2:$B:flags=lanczos,crop=$A:$B,setsar=1"          # planos Kling (1080x1912 o 1080x1920)
f -i broll/clipA.mp4 -vf "trim=start_frame=0:end_frame=49,setpts=PTS-STARTPTS,$KL" $E $T/2a.mp4
f -i broll/clipB.mp4 -vf "trim=start_frame=0:end_frame=117,setpts=PTS-STARTPTS,$KL" $E $T/2b.mp4
f -i broll/clipA.mp4 -vf "trim=start_frame=46:end_frame=121,setpts=PTS-STARTPTS,$KL" $E $T/3b.mp4
f -i broll/clipC.mp4 -vf "trim=start_frame=2:end_frame=112,setpts=PTS-STARTPTS,$KL" $E $T/5.mp4
for i in 1 2a 2b 3 3b 4 5 6; do echo "file '$T/$i.mp4'" >> $T/l.txt; done
f -f concat -safe 0 -i $T/l.txt -frames:v 727 -c copy $T/v.mp4
# voz: la de v4 (clip-intone-30nov-chica.mp4) con las dos frases nuevas; los cortes caen en silencios medidos
f -i clip-intone-30nov-chica.mp4 -vn -ac 2 -ar 44100 $T/v4.wav
# frase 1 «Aquí, diecinueve noventa y nueve» (0-2,15 s) y frase 2 «Y con dos o tres packs…» (desde 2,45 s, con la
# «Y»): menos graves y menos brillo, como la voz de v4 (medido en 125-400 Hz y 6-10 kHz)
f -i voz-dic.mp3 -af "atrim=0:2.15,asetpts=PTS-STARTPTS,lowshelf=f=400:g=-5:t=s:w=0.7,equalizer=f=8000:t=q:w=1:g=-10,volume=2.8dB" -ac 2 -ar 44100 $T/L1.wav
f -i voz-dic.mp3 -af "atrim=start=2.45,asetpts=PTS-STARTPTS,equalizer=f=4500:t=q:w=1.2:g=-5,equalizer=f=8000:t=q:w=0.9:g=-14,lowshelf=f=200:g=-4:t=s:w=0.7,volume=1.8dB" -ac 2 -ar 44100 $T/L2.wav
python3 - "$T" "$D4" <<'PY'
import sys, wave, numpy as np
T, D4 = sys.argv[1], float(sys.argv[2]); SR = 44100
def lee(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32)
v4, L1, L2 = lee(f'{T}/v4.wav'), lee(f'{T}/L1.wav'), lee(f'{T}/L2.wav')
s = lambda t: int(round(t * SR))
out = np.zeros((s(791 / 24), 2), np.float32)            # vídeo + tarjeta final
hay = np.zeros(len(out), np.float32)
def fundido(x, ent=0.01, sal=0.01):
    x = x.copy(); a, b = int(ent * SR), int(sal * SR)
    x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]; return x
def pon(x, t, ent=0.01):
    i = s(t); x = x[:len(out) - i]; out[i:i + len(x)] += fundido(x, ent); hay[i:i + len(x)] = 1
pon(v4[:s(15.15)], 0)
pon(L1, 15.22)
pon(v4[s(17.55):s(24.36)], 17.55 - D4)
pon(L2, 24.32, 0.015)                                    # la voz empieza a 24,40 s, como antes
pon(v4[s(27.95):], 28.90)                                # v4 es cero digital hasta 27,95 s: así el hueco se rellena
# ambiente de la tienda, solo donde no hay nada y bajo la tarjeta final (los últimos 0,5 s se apagan): tres pausas de v4
# sin voz (1,95-2,40, 3,00-3,27 y 11,55-11,80 s +4 dB, entre -60 y -56 dBFS) unidas y en bucle con fundidos de 50 ms,
# para que no se note una repetición cada 0,4 s
X = s(0.05); r = np.linspace(0, 1, X)[:, None]
def unir(a, b):
    a, b = a.copy(), b.copy(); a[-X:] = a[-X:] * r[::-1] + b[:X] * r; return np.concatenate([a, b[X:]])
lazo = unir(unir(v4[s(1.95):s(2.40)], v4[s(3.00):s(3.27)]), v4[s(11.55):s(11.80)] * 10 ** (4 / 20)); n = len(lazo)
tono = np.zeros((len(out) + n, 2), np.float32)
for i in range(0, len(out), n - X):
    t = lazo.copy(); t[:X] *= r; t[-X:] *= r[::-1]; tono[i:i + n] += t
g = np.convolve(1 - hay, np.ones(X) / X, mode='same')[:, None]   # 1 en los huecos, rampa de 50 ms en los bordes
fin = np.ones((len(out), 1), np.float32); m = s(0.5); fin[-m:] = np.linspace(1, 0, m)[:, None]
out = (out + tono[:len(out)] * g) * fin
w = wave.open(f'{T}/voz.wav', 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(np.clip(out, -32768, 32767).astype(np.int16).tobytes()); w.close()
bordes = np.flatnonzero(np.diff(np.r_[1, hay, 1]) != 0).reshape(-1, 2)
print(f'voz: {len(out) / SR:.3f} s; ambiente en ' + ', '.join(f'{a / SR:.2f}-{b / SR:.2f}' for a, b in bordes))
PY
f -i $T/v.mp4 -i $T/voz.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k $SAL
echo ok $SAL
