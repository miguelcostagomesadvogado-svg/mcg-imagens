# Música original da MCG para o filme de Bom Ano 2027: piano em arpejo, cordas a crescer e acorde final.
# Sem direitos de terceiros (gerada por este programa).
# Uso: python3 musica-filme-bom-ano.py SAIDA.wav [instante_do_acorde_final=19.2] [cauda=6.6]
# O acorde final cai quando entra a frase final (o avatar); os oito acordes anteriores repartem-se até lá.
import numpy as np, wave, sys
sr = 44100
final_at = float(sys.argv[2]) if len(sys.argv) > 2 else 19.2
cauda = float(sys.argv[3]) if len(sys.argv) > 3 else 6.6
clen = final_at / 8.0; dur = final_at + cauda; n = int(sr * dur)
D = (38, [50, 57, 62, 66]); A = (37, [49, 57, 61, 64]); Bm = (35, [47, 54, 59, 62]); G = (31, [43, 55, 59, 62])
A2 = (33, [45, 57, 61, 64]); G2 = (31, [43, 55, 59, 67])
seq = [D, A, Bm, G, D, A2, Bm, G2]
rng = np.random.default_rng(7)


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def add(buf, t0, x):
    p0 = int(t0 * sr); L = min(len(x), n - p0)
    if L > 0 and p0 >= 0:
        buf[p0:p0 + L] += x[:L]


def piano(m, d, a):
    """Nota de piano: parciais ligeiramente desafinados, os agudos morrem mais depressa."""
    t = np.arange(int(d * sr)) / sr; f = hz(m); x = np.zeros(len(t))
    for h, amp in ((1, 1.0), (2, 0.52), (3, 0.26), (4, 0.14), (5, 0.07), (6, 0.04)):
        fh = f * h * (1 + 0.00035 * h * h)
        for det in (-0.0009, 0.0011):
            x += amp * np.sin(2 * np.pi * fh * (1 + det) * t + rng.uniform(0, 6.28)) * np.exp(-t * (0.9 + 0.75 * h) * (1 + (m - 50) / 60))
    return x * np.minimum(1, t / 0.006) * a * 0.5


def cordas(notes, d, a):
    seg = int((d + 1.8) * sr); t = np.arange(seg) / sr; p = np.zeros(seg)
    e = np.where(t < 0.9, 0.5 - 0.5 * np.cos(np.pi * t / 0.9), 1.0); rel = t - d
    e = np.where(rel > 0, np.clip(0.5 + 0.5 * np.cos(np.pi * np.clip(rel / 1.7, 0, 1)), 0, 1) * e, e)
    for m in notes:
        f = hz(m); vib = 1 + 0.003 * np.sin(2 * np.pi * 5.1 * t + rng.uniform(0, 6.28)); ph = 2 * np.pi * np.cumsum(f * vib) / sr
        for det in (-0.003, 0.0, 0.003):
            for h, amp in ((1, 1.0), (2, 0.45), (3, 0.22), (4, 0.1), (5, 0.05)):
                p += amp * np.sin(h * ph * (1 + det) + rng.uniform(0, 6.28))
    return p * e * a


pno = np.zeros(n); pad = np.zeros(n); bas = np.zeros(n); mel = np.zeros(n); puls = np.zeros(n)
melodia = [78, 76, 74, 71, 78, 81, 83, 86]
for k, (bass, notes) in enumerate(seq):
    t0 = k * clen; passo = clen / 8.0; f2 = k >= 4
    # arpejo em colcheias: baixo, 5.ª, 8.ª, 3.ª, 5.ª, 3.ª, 8.ª, 5.ª
    ordem = [notes[0], notes[1], notes[2], notes[3], notes[1] + 12, notes[3], notes[2], notes[1]]
    for j, m in enumerate(ordem):
        v = (0.105 if j == 0 else 0.07 if j % 2 == 0 else 0.055) * (1.0 + (0.35 if f2 else 0.0)) * (0.75 + 0.25 * min(1, (t0 + j * passo) / 6))
        add(pno, t0 + j * passo, piano(m, 2.6, v))
        if f2 and j in (0, 4):
            add(pno, t0 + j * passo, piano(m + 12, 2.2, v * 0.55))
    add(pno, t0, piano(bass, 3.2, 0.11))
    add(pad, t0, cordas([notes[0], notes[2], notes[3], notes[2] + 12] + ([notes[3] + 12] if f2 else []), clen, 0.0105))
    tb = np.arange(int((clen + 0.4) * sr)) / sr
    add(bas, t0, np.sin(2 * np.pi * hz(bass) * tb) * np.minimum(1, tb / 0.05) * np.clip((clen + 0.4 - tb) / 0.4, 0, 1) * 0.13)
    # melodia: uma nota longa por acorde, com dobra à oitava no segundo ciclo
    add(mel, t0 + (0.0 if k else passo * 2), piano(melodia[k], 3.4, 0.085 if not f2 else 0.11))
    if f2:
        add(mel, t0, piano(melodia[k] - 12, 3.0, 0.05))
        kt = np.arange(int(0.3 * sr)) / sr; kw = np.sin(2 * np.pi * np.cumsum(42 + 50 * np.exp(-kt * 26)) / sr) * np.exp(-kt * 13)
        add(puls, t0, kw * 0.34); add(puls, t0 + clen / 2, kw * 0.24)
# acorde final: ré maior aberto, com a nona, a soar
for m, a in ((26, 0.16), (38, 0.16), (50, 0.13), (57, 0.11), (62, 0.12), (66, 0.11), (69, 0.09), (74, 0.11), (76, 0.06), (78, 0.08), (86, 0.05)):
    add(pno, final_at + (0.0 if m < 60 else 0.018 * (m - 60) / 6), piano(m, cauda, a))
add(pad, final_at, cordas([50, 57, 62, 66, 74, 78], cauda - 2.6, 0.0125))
tb = np.arange(int(cauda * sr)) / sr
add(bas, final_at, np.sin(2 * np.pi * hz(26) * tb) * np.minimum(1, tb / 0.05) * np.exp(-tb * 0.45) * 0.14)
t = np.arange(n) / sr; cres = np.clip(t / final_at, 0, 1)
out = pno * (0.9 + 0.25 * cres) + pad * (0.35 + 1.25 * cres ** 1.4) + bas * (0.7 + 0.4 * cres) + mel * (0.85 + 0.35 * cres) + puls * cres
# reverberação de sala grande
L = int(2.8 * sr); ir = rng.standard_normal(L) * np.exp(-np.arange(L) / sr * 2.3); ir[:int(0.018 * sr)] *= 0.15
N = 1 << int(np.ceil(np.log2(n + L))); wet = np.fft.irfft(np.fft.rfft(out, N) * np.fft.rfft(ir, N), N)[:n]; wet /= np.abs(wet).max() + 1e-9
mix = out / (np.abs(out).max() + 1e-9) * 0.8 + wet * 0.34
F = np.fft.rfft(mix); fr = np.fft.rfftfreq(n, 1 / sr); F *= 1 / np.sqrt(1 + (fr / 6800) ** 4); F[fr < 28] = 0; mix = np.fft.irfft(F, n)
fi = int(0.05 * sr); fo = int(2.6 * sr); mix[:fi] *= np.linspace(0, 1, fi); mix[-fo:] *= np.linspace(1, 0, fo) ** 2
mix = np.tanh(mix / np.abs(mix).max() * 1.1) * 0.74
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
