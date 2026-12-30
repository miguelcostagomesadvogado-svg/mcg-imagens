#!/usr/bin/env python3
"""Prepara a gravação do Dr. Miguel para o filme de Bom Ano 2027.

Uso: python3 voz.py GRAVACAO [--leitura 2] [--ruido -34] [--pausa 0.32] [--cortes "a-b,c-d,..."] [--saida PASTA]

A gravação tem as 7 frases do guião (ver textos.md), uma ou duas leituras seguidas, com uma pausa entre frases.
O programa encontra as frases pelos silêncios e escreve na pasta de saída:
  narracao.wav  frases 1 a 5, com as pausas dele limitadas a 0,45 s (vai por cima das cenas)
  avatar.mp3    frases 6 e 7 (carrega-se no HeyGen como áudio da cena, sem espelhar a voz)
  tempos.txt    os 7 tempos para --tempos e o instante do acorde final da música
Se o número de frases encontradas não for 7 (ou 14), mostra os troços e pára: afina --ruido/--pausa ou dá --cortes.
Não altera a velocidade nem o timbre: só limpa o início e o fim e iguala o volume.
"""
import argparse, os, re, subprocess, sys

ap = argparse.ArgumentParser(); ap.add_argument('gravacao'); ap.add_argument('--leitura', type=int, default=0)
ap.add_argument('--ruido', type=float, default=-34.0); ap.add_argument('--pausa', type=float, default=0.32)
ap.add_argument('--cortes'); ap.add_argument('--saida', default='.')
a = ap.parse_args(); os.makedirs(a.saida, exist_ok=True)
wav = os.path.join(a.saida, 'limpo.wav')
# mono, 44,1 kHz, corte dos graves de manuseamento e volume igualado (sem mexer na velocidade)
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', a.gravacao, '-ac', '1', '-ar', '44100',
                       '-af', 'highpass=f=70,afftdn=nf=-28,loudnorm=I=-17:TP=-1.5:LRA=11', wav])
tot = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav], capture_output=True, text=True).stdout)
if a.cortes:
    fal = [tuple(float(x) for x in c.split('-')) for c in a.cortes.split(',')]
else:
    err = subprocess.run(['ffmpeg', '-hide_banner', '-i', wav, '-af', f'silencedetect=noise={a.ruido}dB:d={a.pausa}', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', err)]; fim = [float(x) for x in re.findall(r'silence_end: (-?[\d.]+)', err)]
    sil = list(zip(ini, fim + [tot] * (len(ini) - len(fim)))); fal = []; t = 0.0
    for s, e in sil:
        if s - t > 0.25: fal.append((max(t - 0.05, 0), min(s + 0.08, tot)))
        t = e
    if tot - t > 0.25: fal.append((max(t - 0.05, 0), tot))
print('troços de fala:', ' | '.join(f'{i + 1}: {s:.2f}-{e:.2f} ({e - s:.2f} s)' for i, (s, e) in enumerate(fal)))
if len(fal) == 14:
    fal = fal[7:] if a.leitura != 1 else fal[:7]; print('duas leituras: uso a', 'primeira' if a.leitura == 1 else 'segunda')
if len(fal) != 7:
    sys.exit(f'encontrei {len(fal)} troços em vez de 7: afinar --ruido/--pausa ou indicar --cortes')
PAUSA = 0.45


def junta(trocos, saida, extra=(), entrada=0.0):
    """Junta troços com as pausas originais limitadas a PAUSA; devolve o instante em que começa cada troço."""
    filt = []; ent = []; t = 0.0; ini = []
    for i, (s, e) in enumerate(trocos):
        p = entrada if i == 0 else min(max(s - trocos[i - 1][1], 0.12), PAUSA)
        filt.append(f'[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={e - s - 0.03:.3f}:d=0.03,adelay={int(p * 1000)}[a{i}]')
        ent.append(f'[a{i}]'); t += p; ini.append(t); t += e - s
    filt.append(''.join(ent) + f'concat=n={len(trocos)}:v=0:a=1[o]')
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-filter_complex', ';'.join(filt), '-map', '[o]'] + list(extra) + [saida])
    return ini, t


ini, dn = junta(fal[:5], os.path.join(a.saida, 'narracao.wav'))
ia, da = junta(fal[5:], os.path.join(a.saida, 'avatar.mp3'), ('-b:a', '192k'), entrada=0.30)  # o avatar aparece e só depois fala
AVANCO = 0.30   # a voz entra 0,3 s depois do primeiro fotograma
T = [(ini[i + 1] if i < 4 else dn + 0.35) - (ini[i] if i else -AVANCO) for i in range(5)]
T += [ia[1] + 0.0, da - ia[1] + 0.30]
final = sum(T[:5])
open(os.path.join(a.saida, 'tempos.txt'), 'w').write(','.join(f'{x:.2f}' for x in T) + f'\nacorde_final={final:.2f}\nnarracao={dn:.2f}\navatar={da:.2f}\n')
print('tempos:', ','.join(f'{x:.2f}' for x in T), f'| filme {sum(T):.1f} s | acorde final aos {final:.2f} s | avatar {da:.2f} s')
