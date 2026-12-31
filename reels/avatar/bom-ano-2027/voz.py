#!/usr/bin/env python3
"""Prepara a gravação do Dr. Miguel para o filme de Bom Ano 2027.

Uso: python3 voz.py GRAVACAO [--janela 98.5-129.5] [--leitura 2] [--limiar 27] [--pausa 0.32]
                   [--grupos 1,1,1,1,1,1,1,3] [--cortes "a-b,c-d,..."] [--igualar voz-referencia.json] [--forte] [--saida PASTA]

A gravação tem as 8 frases do guião (ver textos.md), uma ou mais leituras seguidas, com uma pausa entre frases.
O programa:
  1. escolhe o melhor canal do telemóvel (não soma os dois: somados, a voz fica oca);
  2. tira o ruído de fundo (perfil tirado dos silêncios da própria gravação) e os graves de manuseamento;
  3. encontra os troços de fala e junta-os por frase segundo --grupos: por omissão, as frases 1 a 7 são um troço cada e a
     8 (o fecho) são três («Mas, se algum dia precisares de mim…» | «que ainda vás a tempo.» | «Bom ano!»);
  4. guarda cada frase INTEIRA, com as pausas dele lá dentro e o fim de cada palavra a apagar-se devagar (não corta entre
     palavras: era isso que dava falhas), e só encurta a pausa entre frases;
  5. iguala o volume das frases e comprime ao de leve, sem mexer na velocidade nem no timbre.
Escreve na pasta de saída:
  narracao.wav  frases 1 a 7 (vai por cima das cenas)
  fecho.wav     frase 8 (vai por cima da fotografia) e fecho.mp3 (para carregar no HeyGen como áudio, se for o caso)
  tempos.txt    os tempos para --tempos, os --cortes do fecho e o instante do acorde final da música
--janela a-b usa só os troços entre esses segundos (uma das leituras). Se o número de troços não bater com --grupos,
mostra os troços e pára: afinar --limiar/--pausa, mudar --grupos ou dar --cortes (inícios e fins da fala, em segundos).
Precisa de: pip install noisereduce (além de numpy, scipy e ffmpeg).
"""
import argparse, os, subprocess, sys, tempfile
import numpy as np
import scipy.io.wavfile as wf
from scipy.signal import butter, sosfiltfilt
import noisereduce as nr

ap = argparse.ArgumentParser(); ap.add_argument('gravacao'); ap.add_argument('--leitura', type=int, default=0)
ap.add_argument('--janela'); ap.add_argument('--limiar', type=float, default=27.0); ap.add_argument('--pausa', type=float, default=0.32)
ap.add_argument('--grupos', default='1,1,1,1,1,1,1,3'); ap.add_argument('--cortes'); ap.add_argument('--saida', default='.')
ap.add_argument('--reducao', type=float, default=0.9, help='quanto do ruído de fundo se tira (0 a 1)')
ap.add_argument('--entre-frases', default='0.40-0.60', help='pausa mínima e máxima entre frases, em segundos')
ap.add_argument('--igualar', help='ficheiro de referência (voz-referencia.json): acerta o timbre médio desta gravação pelo da referência, com um filtro fixo (sem portas nem cortes no tempo)')
ap.add_argument('--esses', type=float, default=-7.0, help='com --forte: quanto descem os «s» e «ch» acima dos 3,6 kHz, em dB (telemóvel perto de mais da boca)')
ap.add_argument('--forte', action='store_true', help='limpeza mais forte, para gravações com mais sopro ou eco da sala: tira mais ruído, baixa o que fica entre as palavras e amacia os agudos')
a = ap.parse_args(); os.makedirs(a.saida, exist_ok=True)
G = [int(x) for x in a.grupos.split(',')]; NF = len(G) - 1   # frases de narração; a última é o fecho
N = sum(G); SR = 48000; H = SR // 100                          # passo de 10 ms


def env(x, jan=0.03):
    """Energia em dB, de 10 em 10 ms."""
    j = int(jan * SR); c = np.concatenate(([0.0], np.cumsum(x * x))); i = np.arange(0, len(x) - j, H)
    return 10 * np.log10((c[i + j] - c[i]) / j + 1e-12)


def rms(x):
    return 10 * np.log10(np.mean(x * x) + 1e-12)


# 1) ler e escolher o canal
tmp = tempfile.mkdtemp(); bruto = os.path.join(tmp, 'bruto.wav')
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', a.gravacao, '-ar', str(SR), '-c:a', 'pcm_s16le', bruto])
_, x = wf.read(bruto); x = x.astype(np.float64) / 32768
if x.ndim == 2:
    q = []
    for c in range(x.shape[1]):
        e = env(x[:, c]); q.append(np.percentile(e, 92) - np.percentile(e, 8))
    c = int(np.argmax(q)); print(f'canais: {x.shape[1]}; uso o {c + 1} (voz {q[c]:.0f} dB acima do fundo)'); x = x[:, c]
tot = len(x) / SR

# 2) ruído de fundo: perfil tirado dos silêncios mais longos; depois, corte dos graves abaixo dos 80 Hz
e = env(x); piso = np.percentile(e, 10); calmo = e < piso + 4; amostra = []; i = 0
while i < len(calmo):
    if calmo[i]:
        j = i
        while j < len(calmo) and calmo[j]:
            j += 1
        if j - i >= 30:
            amostra.append(x[(i + 3) * H:(j - 3) * H])
        i = j
    else:
        i += 1
ruido = np.concatenate(amostra) if amostra else x[:SR]
y = nr.reduce_noise(y=x, sr=SR, y_noise=ruido[:SR * 20], stationary=True, prop_decrease=max(a.reducao, 0.97) if a.forte else a.reducao, n_fft=2048,
                    n_std_thresh_stationary=1.5, time_mask_smooth_ms=60, freq_mask_smooth_hz=400)
y = sosfiltfilt(butter(4, 105, 'highpass', fs=SR, output='sos'), y) if a.forte else sosfiltfilt(butter(2, 80, 'highpass', fs=SR, output='sos'), y)
if a.igualar:
    # timbre igual ao da gravação de referência: compara-se o espetro médio da fala (só nos troços usados) com o da
    # referência e aplica-se a diferença como um filtro fixo, suave (1/6 de oitava), entre -14 e +4 dB
    import json
    from scipy.signal import stft, firwin2, fftconvolve
    R = json.load(open(a.igualar, encoding='utf-8')); cs = np.array(R['hz']); alvo_db = np.array(R['db'])
    if a.cortes:
        jan = [tuple(float(v) for v in c.split('-')) for c in a.cortes.split(',')]; base = np.concatenate([y[int(u * SR):int(v * SR)] for u, v in jan])
    elif a.janela:
        u, v = [float(k) for k in a.janela.split('-')]; base = y[int(u * SR):int(v * SR)]
    else:
        base = y
    fq, _, Z = stft(base, SR, nperseg=4096, noverlap=3072); P = np.abs(Z) ** 2
    tt = P[(fq >= 150) & (fq < 4000)].sum(axis=0); S = P[:, tt > np.percentile(tt, 95) * 10 ** (-2.5)].mean(axis=1)
    cur = np.array([10 * np.log10(S[(fq >= c * 2 ** (-1 / 12)) & (fq < c * 2 ** (1 / 12))].mean() + 1e-20) for c in cs]); cur -= cur[(cs >= 200) & (cs <= 1500)].mean()
    gdb = np.clip(alvo_db - cur, -14.0, 4.0); gdb = np.convolve(np.pad(gdb, 2, mode='edge'), np.ones(5) / 5, mode='valid'); gdb[cs < 150] = 0.0
    print('igualar (Hz:dB):', ' '.join(f'{c:.0f}:{v:+.0f}' for c, v in zip(cs[::3], gdb[::3])))
    ff = np.concatenate(([0.0], cs, [SR / 2])); gg = 10 ** (np.concatenate(([0.0], gdb, [gdb[-1]])) / 20)
    h = firwin2(2049, ff, gg, fs=SR); y = fftconvolve(y, h, mode='full')[1024:1024 + len(y)]
if a.forte:
    # sopro agarrado à voz (só existe enquanto ele fala, por isso o perfil dos silêncios não o apanha): nos instantes de
    # vogal, o que está acima dos 5 kHz é quase só sopro e desce 14 dB; nos «s» e «ch», que vivem aí, não se mexe
    from scipy.signal import stft, istft
    fq, _, Z = stft(y, SR, nperseg=1024, noverlap=768); P = np.abs(Z) ** 2
    Lb = 10 * np.log10(P[(fq >= 150) & (fq < 1000)].sum(axis=0) + 1e-14); Hb = 10 * np.log10(P[(fq >= 5000) & (fq < 14000)].sum(axis=0) + 1e-14)
    g = np.interp(Hb - Lb, [-26.0, -9.0], [-22.0, a.esses]); g = np.convolve(g, np.ones(7) / 7, mode='same')   # vogais -22 dB; «s» e «ch» também descem (--esses)
    cruz = np.clip((fq - 3600.0) / 1400.0, 0.0, 1.0)[:, None]                      # entra aos 3,6 kHz, inteiro aos 5 kHz
    Z = Z * 10 ** (cruz * g[None, :] / 20); _, y2 = istft(Z, SR, nperseg=1024, noverlap=768); y = y2[:len(y)] if len(y2) >= len(y) else np.pad(y2, (0, len(y) - len(y2)))
wf.write(os.path.join(a.saida, 'limpo.wav'), SR, (np.clip(y, -1, 1) * 32767).astype(np.int16))
e2 = env(y); fala = np.percentile(e2[e2 > e2.max() - 40], 60)
print(f'fundo: {piso:.1f} dB antes, {np.percentile(e2, 10):.1f} dB depois; fala a {fala:.1f} dB')

# 3) troços de fala
if a.cortes:
    fal = [tuple(float(v) for v in c.split('-')) for c in a.cortes.split(',')]
else:
    at = e2 > fala - a.limiar; fal = []; i = 0; n = len(at); gap = int(a.pausa * 100)
    while i < n:
        if at[i]:
            j = i; ult = i
            while j < n and j - ult <= gap:
                if at[j]:
                    ult = j
                j += 1
            if ult - i >= 12:
                fal.append((i / 100, ult / 100 + 0.03))
            i = ult + 1
        else:
            i += 1
    baixo = fala - a.limiar - 14; af = []   # alarga cada troço até a voz se apagar de facto (fins de palavra fracos)
    for k, (s, f) in enumerate(fal):
        i = int(s * 100); lim = max(i - 12, int(fal[k - 1][1] * 100) + 2 if k else 0)
        while i > lim and e2[i - 1] > baixo:
            i -= 1
        j = int(f * 100); lim = min(j + 45, int(fal[k + 1][0] * 100) - 2 if k + 1 < len(fal) else n - 1); mn = e2[min(j, n - 1)]
        while j < lim and e2[j] > baixo and e2[j] < mn + 4:   # segue a voz a apagar-se; pára se o som voltar a subir (inspiração)
            mn = min(mn, e2[j]); j += 1
        af.append((i / 100, j / 100))
    fal = af
    if a.janela:
        j0, j1 = [float(v) for v in a.janela.split('-')]; fal = [t for t in fal if t[0] >= j0 and t[1] <= j1]
print('troços de fala:', ' | '.join(f'{i + 1}: {s:.2f}-{f:.2f} ({f - s:.2f} s)' for i, (s, f) in enumerate(fal)))
if len(fal) == 2 * N:
    fal = fal[N:] if a.leitura != 1 else fal[:N]; print('duas leituras: uso a', 'primeira' if a.leitura == 1 else 'segunda')
if len(fal) != N:
    sys.exit(f'encontrei {len(fal)} troços em vez de {N}: afinar --limiar/--pausa, mudar --grupos, dar --janela ou indicar --cortes')

# 4) uma peça por frase (as três partes do fecho são peças separadas, para as letras entrarem com cada uma)
PRE, POS = 0.07, 0.16       # ar antes da primeira sílaba e depois da última, com entrada e saída suaves
PAUSA_DENTRO = 0.55         # dentro de uma frase, a pausa dele fica como está até este limite


def peca(trocos):
    """Devolve o som de uma frase inteira e os instantes, dentro dela, em que começa e acaba a fala."""
    ini = max(trocos[0][0] - PRE, 0); fim = min(trocos[-1][1] + POS, tot)
    partes = [y[int(ini * SR):int(trocos[0][1] * SR)].copy()]
    for k in range(1, len(trocos)):
        p0, p1 = trocos[k - 1][1], trocos[k][0]
        if p1 - p0 > PAUSA_DENTRO:      # pausa comprida: tira-se o meio da pausa (nunca a palavra), com fusão de 40 ms
            m = int(0.04 * SR); meio = PAUSA_DENTRO / 2; r = np.linspace(0, 1, m)
            A = y[int(p0 * SR):int((p0 + meio) * SR) + m].copy(); B = y[int((p1 - meio) * SR):int(trocos[k][1] * SR)].copy()
            A[-m:] = A[-m:] * (1 - r) + B[:m] * r; partes += [A, B[m:]]
        else:
            partes.append(y[int(p0 * SR):int(trocos[k][1] * SR)].copy())
    cauda = y[int(trocos[-1][1] * SR):int(fim * SR)].copy(); partes.append(cauda)
    som = np.concatenate(partes); m = int(0.02 * SR); som[:m] *= np.sin(np.linspace(0, np.pi / 2, m)) ** 2
    m = len(cauda); som[-m:] *= np.cos(np.linspace(0, np.pi / 2, m)) ** 2
    return som, trocos[0][0] - ini, (len(som) - len(cauda)) / SR


grupos = []; k = 0
for g in G[:NF]:
    grupos.append(fal[k:k + g]); k += g
fecho = [[t] for t in fal[k:]]                       # cada parte do fecho é uma peça
pecas = [peca(g) for g in grupos + fecho]
# volume: cada frase ao mesmo nível (medido só onde há fala), com correção máxima de 4 dB
niv = []
for som, _, _ in pecas:
    ee = env(som); niv.append(10 * np.log10(np.mean(10 ** (ee[ee > ee.max() - 25] / 10))))
alvo = float(np.median(niv))
pecas = [(som * 10 ** (np.clip(alvo - nv, -4, 4) / 20), t0, t1) for (som, t0, t1), nv in zip(pecas, niv)]
ganho = 10 ** ((-21.0 - alvo) / 20)                  # fala a cerca de -21 dB antes da compressão
gmin, gmax = [float(v) for v in a.entre_frases.split('-')]


def monta(ps, orig, entrada, pmin, pmax):
    """Põe as peças em fila: entre o fim da fala de uma e o início da fala da seguinte fica a pausa dele, entre pmin e pmax."""
    ini = []; t = entrada; fins = []
    for k, (som, t0, t1) in enumerate(ps):
        if k:
            t = fins[-1] + min(max(orig[k][0][0] - orig[k - 1][-1][1], pmin), pmax) - t0
        ini.append(t); fins.append(t + t1)
    dur_ = max(i + len(p[0]) / SR for i, p in zip(ini, ps)); out = np.zeros(int(dur_ * SR) + 2)
    for i, (som, _, _) in zip(ini, ps):
        p = int(i * SR); out[p:p + len(som)] += som
    return out * ganho, ini, [i + p[1] for i, p in zip(ini, ps)], fins


# limpeza forte: o que fica abaixo de -44 dB (sala, respiração) desce para metade; corte suave acima dos 12 kHz
FORTE = 'agate=threshold=-44dB:ratio=1.8:range=0.2:attack=4:release=200:knee=4,lowpass=f=10000,lowpass=f=10000,' if a.forte else ''


COMP_LEVE = 'acompressor=threshold=-22dB:ratio=1.5:attack=8:release=200:knee=5:makeup=1.5,'   # comprimir puxa os «s» e a respiração para cima: com --forte comprime-se menos


def grava(som, nome):
    """Compressão leve (2,2:1 acima de -24 dB) e tecto a -3 dB; devolve a duração."""
    cru = os.path.join(tmp, 'cru.wav'); wf.write(cru, SR, (np.clip(som, -1, 1) * 32767).astype(np.int16))
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', cru, '-af',
                           FORTE + (COMP_LEVE if a.forte else 'acompressor=threshold=-24dB:ratio=2.2:attack=6:release=160:knee=5:makeup=2.2,') + 'alimiter=limit=0.7:level=false',
                           '-ar', str(SR), '-c:a', 'pcm_s16le', os.path.join(a.saida, nome)])
    return len(som) / SR


nar, ini, fi, ff = monta(pecas[:NF], grupos, 0.0, gmin, gmax); dn = grava(nar, 'narracao.wav')
# no fecho, a pausa antes de «que ainda vás a tempo» e antes de «Bom ano!» pode respirar um pouco mais
fe, ia, fa, fb = monta(pecas[NF:], fecho, 0.45, 0.45, 0.80); da = grava(fe, 'fecho.wav')
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(a.saida, 'fecho.wav'), '-b:a', '192k', os.path.join(a.saida, 'fecho.mp3')])
AVANCO = 0.30                                        # a voz entra 0,3 s depois do primeiro fotograma
# cada cena muda 0,12 s antes de começar a frase seguinte; a última dura até a voz acabar, mais 0,45 s
pf = [0.0] + [fi[i] - 0.12 for i in range(1, NF)]
T = [(pf[i + 1] if i < NF - 1 else ff[-1] + 0.45) - (pf[i] if i else -AVANCO) for i in range(NF)]
T.append(fb[-1] + 2.4)                               # depois do «Bom ano!», o ecrã final fica mais 2,4 s e a música acaba com ele
final = sum(T[:NF])
if len(fa) >= 3:
    c0 = fa[1] - 0.12; c1 = fa[2] - 0.15             # entra «que ainda vás a tempo.»; entra o ecrã final com «Bom ano!»
else:
    c0 = 0.45 * da; c1 = da
open(os.path.join(a.saida, 'tempos.txt'), 'w').write(','.join(f'{v:.2f}' for v in T) + f'\ncortes={c0:.2f},{c1:.2f}\nacorde_final={final:.2f}\nnarracao={dn:.2f}\nfecho={da:.2f}\n'
    f'musica=python3 reels/avatar/audio/musica-filme-bom-ano.py musica.wav {final + 0.5:.2f} {T[-1] + 1.2:.2f}   # com 0,5 s de capa; a cauda passa 1,2 s do fim para a música não se calar antes do filme\n')
print('tempos:', ','.join(f'{v:.2f}' for v in T), f'| cortes {c0:.2f},{c1:.2f} | filme {sum(T):.1f} s | acorde final aos {final:.2f} s | fecho {da:.2f} s')
