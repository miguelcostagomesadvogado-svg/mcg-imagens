"""Legendas palavra a palavra (branco, palavra ativa a dourado) para os vídeos HeyGen.

Sem reconhecimento de fala: o texto é o guião exato. Os tempos saem das pausas do áudio
(silencedetect): cada frase do guião fica num troço de fala e, dentro dele, cada palavra
recebe um tempo proporcional ao número de letras.

Uso: python3 legendas.py VIDEO.mp4 "Guião exato." SAIDA.mov ["0.1-0.9,1.2-3.8,..." (troço de cada frase, se o vídeo tiver cortes)]
"""
import os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kit'))
import marca  # noqa: E402

W, H = 1080, 1920
Y = 1640  # centro da linha (fica acima da zona da legenda do Instagram e abaixo do botão Seguir)


def falas(video, n):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', video, '-af', 'silencedetect=n=-35dB:d=0.1', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    fim = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video]))
    sil = list(zip(ini, fim + [dur] * (len(ini) - len(fim))))
    # silêncio inicial e final
    a = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    b = sil[-1][0] if sil and sil[-1][1] >= dur - 0.05 else dur
    meio = [s for s in sil if s[0] > a + 0.05 and s[1] < b - 0.05]
    meio = sorted(sorted(meio, key=lambda s: s[1] - s[0], reverse=True)[:n - 1])
    seg, cur = [], a
    for s, e in meio:
        seg.append((cur, s)); cur = e
    seg.append((cur, b))
    while len(seg) < n:  # poucas pausas: parte o troço mais longo
        i = max(range(len(seg)), key=lambda k: seg[k][1] - seg[k][0])
        s, e = seg[i]; m = (s + e) / 2
        seg[i:i + 1] = [(s, m), (m, e)]
    return seg


def tempos(video, texto, troços=None):
    frases = [f.strip() for f in re.split(r'(?<=[.?!,;])\s+', texto.strip()) if f.strip()]
    if troços:  # tempos dados à mão: "0.1-0.9,1.2-3.8" (um troço por frase)
        seg = [tuple(float(x) for x in t.split('-')) for t in troços.split(',')]
        assert len(seg) == len(frases), f'{len(frases)} frases, {len(seg)} troços'
    else:
        seg = falas(video, len(frases))
    pal = []
    for f, (s, e) in zip(frases, seg):
        ws = f.split(); pesos = [max(len(re.sub(r'\W', '', w)), 2) for w in ws]; tot = sum(pesos); t = s
        grupo = []
        for w, p in zip(ws, pesos):
            d = (e - s) * p / tot; grupo.append([w, t, t + d]); t += d
        pal.append(grupo)
    return pal


def quadro(linha, ativa):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = marca._f('x', 66)
    esp = d.textlength(' ', font=f)
    larg = sum(d.textlength(w, font=f) for w in linha) + esp * (len(linha) - 1)
    x = (W - larg) / 2
    for i, w in enumerate(linha):
        cor = marca.GOLD if i == ativa else marca.WHITE
        d.text((x, Y), w, font=f, fill=cor, anchor='lm', stroke_width=7, stroke_fill=(0, 0, 0))
        x += d.textlength(w, font=f) + esp
    return im


def main(video, texto, saida, troços=None, max_pal=3):
    pal = tempos(video, texto, troços)
    tmp = tempfile.mkdtemp(); lista = []; vazio = os.path.join(tmp, 'vazio.png')
    Image.new('RGBA', (W, H), (0, 0, 0, 0)).save(vazio)
    t_ant = 0.0; k = 0
    for frase in pal:
        for i in range(0, len(frase), max_pal):
            linha = frase[i:i + max_pal]
            for j, (w, s, e) in enumerate(linha):
                if s > t_ant + 0.01:
                    lista.append((vazio, s - t_ant))
                p = os.path.join(tmp, f'{k:04d}.png'); k += 1
                quadro([x[0] for x in linha], j).save(p)
                lista.append((p, e - s)); t_ant = e
    with open(os.path.join(tmp, 'l.txt'), 'w') as fh:
        for p, d in lista:
            fh.write(f"file '{p}'\nduration {d:.3f}\n")
        fh.write(f"file '{vazio}'\nduration 2\nfile '{vazio}'\n")
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(tmp, 'l.txt'),
                           '-vf', 'fps=25,format=argb', '-c:v', 'qtrle', saida])
    for fr in pal:
        print(' '.join(f'{w}@{s:.2f}' for w, s, e in fr))


if __name__ == '__main__':
    main(*sys.argv[1:5])
