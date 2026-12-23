"""Montagem do Reel de Natal 2026 (voz gravada pelo Dr. Miguel, vídeo curto que acaba com a voz).
Baseado em reels/avatar/reel.py; diferenças pedidas por ele a 23 dez. 2026: texto em «tu», pausas da gravação
mantidas, cartão final durante a última frase, música original da MCG e fim do som com a imagem.
Uso: python3 natal.py RENDER.mp4 MUSICA SAIDA.mp4 [sem-musica]"""
import os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw
REPO = '/home/claude/mcg-imagens'
sys.path.insert(0, os.path.join(REPO, 'reels', 'avatar')); sys.path.insert(0, os.path.join(REPO, 'reels', 'kit'))
import marca, legendas, reel  # noqa: E402
W, H = 1080, 1920
NAVY, GOLD, WHITE = marca.NAVY, marca.GOLD, marca.WHITE
TEXTO = ('Bom Natal para ti e para os teus. Obrigado pela confiança. Todos os dias trabalho a pensar em como te posso ajudar. '
         'Por isso estou a criar ferramentas jurídicas gratuitas, tudo para que possas conhecer melhor os teus direitos. '
         'Comenta, guarda e partilha: é assim que crescemos juntos.')
G1, G2 = 'Bom Natal e obrigado', 'e uma novidade para ti'
ETIQUETA = 'comenta FERRAMENTAS'
CARTAO = 'Comenta FERRAMENTAS ou BOM NATAL e recebe o link'
render, musica, saida = sys.argv[1:4]; sem = len(sys.argv) > 4
tmp = tempfile.mkdtemp(); d = reel.dur(render)

pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', render, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                                   capture_output=True).stdout, dtype=np.int16).astype(np.float32) / 32768
def rms(t0, t1):
    a = pcm[int(t0 * 16000):int(t1 * 16000)]; return float(np.sqrt((a ** 2).mean() + 1e-12))
def vale(t0, t1):  # instante mais silencioso entre t0 e t1 (janelas de 60 ms)
    ts = np.arange(t0, t1, 0.01); return float(ts[int(np.argmin([rms(t, t + 0.06) for t in ts]))]) + 0.03

sil = reel.silencios(render)
# pausas da gravação dele (medidas no render: 4,26-4,65; 6,95-7,25; 10,07-10,24; 13,27-13,66); a fala vai de 0,96 a 17,00
def perto(t0, t1):
    c = [x for x in sil if x[1] > t0 - 0.15 and x[0] < t1 + 0.15]; assert c, (t0, t1)
    return (min(x[0] for x in c), max(x[1] for x in c))
a = [x for x in sil if x[0] < 0.05][0][1]
b = perto(17.00, 17.58)[0]
meio = [perto(4.26, 4.65), perto(6.95, 7.25), perto(10.07, 10.24), perto(13.27, 13.66)]
print('fala', a, b, 'pausas', meio)
blocos, cur = [], a
for s, e in meio:
    blocos.append((cur, s)); cur = e
blocos.append((cur, b))          # 5 blocos de fala: [Natal+Obrigado] [Todos os dias] [Por isso] [tudo para] [Comenta...]
ini = max(a - 0.08, 0); fim = min(b + 0.28, d); total = fim - ini
cortes = [ini] + [(s + e) / 2 for s, e in meio] + [fim]
v, au = [], []
for i in range(5):
    s, e = cortes[i], cortes[i + 1]; p = reel.PLANOS[reel.ORDEM[i]]
    v.append(f'[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS,{p},fps=25,setsar=1[v{i}]')
    au.append(f'[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS[a{i}]')
f = ';'.join(v + au) + ';' + ''.join(f'[v{i}][a{i}]' for i in range(5)) + 'concat=n=5:v=1:a=1[v][a]'
corte = os.path.join(tmp, 'corte.mp4')
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', render, '-filter_complex', f, '-map', '[v]', '-map', '[a]',
                       '-c:v', 'libx264', '-crf', '16', '-c:a', 'aac', '-b:a', '192k', corte])

# legendas: 7 frases (a divisão do legendas.py parte nas vírgulas); duas fronteiras ficam dentro de um bloco de fala
frases = [x for x in re.split(r'(?<=[.?!,;])\s+', TEXTO) if x]; assert len(frases) == 7, frases
L = [len(re.sub(r'\W', '', x)) for x in frases]
def dentro(bl, la, lb):
    s, e = bl; m = s + (e - s) * la / (la + lb); return vale(max(m - 0.45, s + 0.3), min(m + 0.45, e - 0.3))
c1 = dentro(blocos[0], L[0], L[1]); c6 = dentro(blocos[4], L[5], L[6])
troc = [(blocos[0][0], c1), (c1, blocos[0][1]), blocos[1], blocos[2], blocos[3], (blocos[4][0], c6), (c6, blocos[4][1])]
leg = os.path.join(tmp, 'leg.mov')
legendas.main(corte, TEXTO, leg, ','.join(f'{s - ini:.2f}-{e - ini:.2f}' for s, e in troc))

ia = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(ia)
dr.text((W / 2, 52), reel.IA, font=marca._f('s', 19), fill=(255, 255, 255, 150), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, 90))
ia.save(os.path.join(tmp, 'ia.png'))
gi = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(gi)
for txt, y, c in ((G1, 150, WHITE), (G2, 250, GOLD)):
    fo = marca._f('x', 88)
    while dr.textlength(txt, font=fo) > 1000:
        fo = marca._f('x', fo.size - 4)
    dr.text((W / 2, y), txt, font=fo, fill=c, anchor='mm', stroke_width=9, stroke_fill=(0, 0, 0))
fo = marca._f('x', 34); lw = dr.textlength(ETIQUETA, font=fo)
dr.rounded_rectangle((W / 2 - lw / 2 - 30, 318, W / 2 + lw / 2 + 30, 382), radius=32, fill=NAVY + (235,), outline=GOLD + (255,), width=2)
dr.text((W / 2, 350), ETIQUETA, font=fo, fill=WHITE, anchor='mm'); gi.save(os.path.join(tmp, 'gancho.png'))

# cartão final em «tu» (como marca.cartao_comentarios, com «COMENTA» e «Escreve nos comentários»)
x0, x1, topo, pad = 70, 920, 960, 40
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
for tam, entre in ((54, 66), (50, 62), (46, 57), (42, 52)):
    fo = marca._f('x', tam); linhas = marca._partir(dr, CARTAO, fo, x1 - x0 - 2 * pad); fundo = topo + pad + 62 + entre * len(linhas) + pad - 12
    if len(linhas) <= 3 and fundo <= 1308 and not (len(linhas) > 1 and len(linhas[-1].split()) == 1):
        break
dr.rounded_rectangle((x0, topo, x1, fundo), radius=22, fill=NAVY + (225,), outline=GOLD + (255,), width=3)
marca._balao(dr, x0 + pad, topo + pad - 8, GOLD + (255,))
dr.text((x0 + pad + 66, topo + pad - 6), 'COMENTA', font=marca._f('b', 32), fill=GOLD)
y = topo + pad + 62
for ln in linhas:
    dr.text((x0 + pad, y), ln, font=fo, fill=WHITE); y += entre
fp = marca._f('b', 36); txt = 'Escreve nos comentários'; lp = dr.textlength(txt, font=fp); py = fundo + 18
dr.rounded_rectangle((x0, py, x0 + lp + 126, py + 76), radius=38, fill=GOLD + (255,))
dr.text((x0 + 36, py + 38), txt, font=fp, fill=NAVY, anchor='lm'); ax = x0 + lp + 80
dr.line((ax, py + 20, ax, py + 50), fill=NAVY, width=7); dr.polygon([(ax - 15, py + 42), (ax + 15, py + 42), (ax, py + 60)], fill=NAVY)
marca.botao_seguir(im, 40, 1450); fecho = os.path.join(tmp, 'fecho.png'); im.save(fecho)
print('cartão', linhas)

t_cartao = blocos[4][0] - ini - 0.15     # o cartão entra com a última frase («Comenta, guarda e partilha…»)
def vol(args):
    o = subprocess.run(['ffmpeg', '-hide_banner'] + args + ['-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.search(r'mean_volume: (-?[\d.]+)', o).group(1))
vv = vol(['-i', corte]); gv = -16.5 - vv
filt = ("[0:v][1:v]overlay=0:0:eof_action=pass[c];[c][2:v]overlay=0:0:enable='between(t,2.6,5.6)'[v1];"
        "[v1][3:v]overlay=0:0:enable='lt(t,2.6)'[v2];"
        f"[v2][4:v]overlay=0:0:enable='gte(t,{t_cartao:.2f})'[v];")
ent = ['-i', corte, '-i', leg, '-loop', '1', '-i', os.path.join(tmp, 'ia.png'), '-loop', '1', '-i', os.path.join(tmp, 'gancho.png'), '-loop', '1', '-i', fecho]
if sem:
    filt += f"[0:a]volume={gv:.1f}dB,alimiter=limit=0.89,afade=t=out:st={total - 0.12:.2f}:d=0.12[a]"
else:
    mv = vol(['-ss', '1', '-to', f'{total:.2f}', '-i', musica]); gm = (-16.5 - 11.0) - mv
    filt += (f"[5:a]volume={gm:.1f}dB,afade=t=out:st={total - 0.6:.2f}:d=0.6[m];[0:a]volume={gv:.1f}dB[vz];"
             "[vz][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]")
    ent += ['-i', musica]; print(f'voz {vv:.1f} dB (ganho {gv:+.1f}); música {mv:.1f} dB (ganho {gm:+.1f})')
subprocess.check_call(['ffmpeg', '-v', 'error', '-y'] + ent + ['-filter_complex', filt, '-map', '[v]', '-map', '[a]', '-t', f'{total:.3f}', '-r', '30',
                       '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', saida])
capa = os.path.splitext(saida)[0] + '-capa.jpg'
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', render, '-ss', f'{d - 0.35:.2f}', '-frames:v', '1', '-vf', reel.PLANOS['Z'], os.path.join(tmp, 'capa.png')])
im = Image.open(os.path.join(tmp, 'capa.png')).convert('RGBA'); im.alpha_composite(Image.open(os.path.join(tmp, 'gancho.png')).convert('RGBA'), (0, 1080))
im.convert('RGB').save(capa, quality=92)
print('ok', saida, f'{reel.dur(saida):.2f} s; fala {a:.2f}-{b:.2f}; cartão aos {t_cartao:.2f} s; blocos', [(round(s - ini, 2), round(e - ini, 2)) for s, e in troc])
