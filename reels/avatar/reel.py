"""Reel com avatar HeyGen, do render ao vídeo final (formato aprovado a 21/12/2026).

O render do HeyGen deve vir com: voz «Miguel Costa Gomes - Advogado», motor HeyGen Voice,
velocidade 1,1x, «Gestos e tom: Sem estilo · Sutil». NUNCA acelerar o som aqui (fica artificial).

O script:
  - corta o silêncio inicial e encurta as pausas entre frases (vídeo e som juntos, lábios certos);
  - muda de enquadramento a cada frase (grande plano, plano médio, plano aberto);
  - põe legendas palavra a palavra (legendas.py), o gancho em cima nos primeiros 2,6 s,
    a etiqueta «COM GUIA», a nota de IA (pequena e só de 2,6 s a 5,6 s, depois do gancho, pedido de 21/12), e no fim o cartão do guia com o botão Seguir;
  - música de musica/LISTA.md baixa por baixo.

Uso:
  (também grava SAIDA-capa.jpg, a capa do Reel: campo "capa" na agenda)
  python3 reels/avatar/reel.py RENDER.mp4 SAIDA.mp4 PALAVRA "Guião exato." "Gancho 1" "Gancho 2" musica/mixkit-440.mp3
"""
import os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'kit'))
import marca  # noqa: E402
import legendas  # noqa: E402

W, H = 1080, 1920
NAVY, GOLD, WHITE = marca.NAVY, marca.GOLD, marca.WHITE
PLANOS = {'Z': 'scale=1512:2688,crop=1080:1920:216:40',   # grande plano (1,4x)
          'M': 'scale=1296:2304,crop=1080:1920:108:20',   # plano médio (1,2x)
          'L': 'null'}                                    # plano aberto
ORDEM = 'ZMLZMZ'
IA = 'Vídeo gerado com IA a partir do avatar autorizado de Miguel Costa Gomes'


def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))


def silencios(f):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'silencedetect=n=-35dB:d=0.08', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    fim = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    sil = []
    for s, e in zip(ini, fim + [dur(f)] * (len(ini) - len(fim))):
        if sil and s - sil[-1][1] < 0.05:  # silêncios colados contam como um só
            sil[-1] = (sil[-1][0], e)
        else:
            sil.append((s, e))
    return sil


def escolhe_pausas(cands, frases, a, b):
    """Escolhe as n-1 pausas que separam as frases: a duração de cada troço deve ser proporcional
    ao n.º de letras da frase, e as pausas mais longas são preferidas."""
    n = len(frases); k = n - 1; m = len(cands)
    if m < k:
        return cands
    letras = [len(re.sub(r'\W', '', f)) for f in frases]; C = sum(letras); D = b - a
    from functools import lru_cache

    @lru_cache(None)
    def melhor(i, j, ini):  # frase i começa em ini; escolher pausas a partir do índice j
        if i == n - 1:
            return ((b - ini) / D - letras[i] / C) ** 2, ()
        res = (float('inf'), ())
        for q in range(j, m - (k - i - 1)):
            s, e = cands[q]
            c = ((s - ini) / D - letras[i] / C) ** 2 - 0.02 * (e - s)
            r, esc = melhor(i + 1, q + 1, e)
            if c + r < res[0]:
                res = (c + r, (q,) + esc)
        return res
    return [cands[q] for q in melhor(0, 0, a)[1]]


def frases_render(render, texto):
    frases = [x for x in re.split(r'(?<=[.?!,;])\s+', texto.strip()) if x]
    d = dur(render); sil = silencios(render)
    a = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    b = sil[-1][0] if sil and sil[-1][1] >= d - 0.05 else d
    # os renders do HeyGen acabam muitas vezes com um resto de ruído depois da última palavra: se o último
    # silêncio começa nos 20% finais e o que vem depois é curto, a fala acaba aí (senão as legendas desalinham)
    if b == d and sil and sil[-1][0] > a + 0.8 * (d - a) and d - sil[-1][1] < 1.5:
        b = sil[-1][0]
    meio = [s for s in sil if s[0] > a + 0.05 and s[1] < b - 0.05]
    meio = escolhe_pausas(meio, frases, a, b)
    if len(meio) != len(frases) - 1:
        sys.exit(f'ERRO: {len(frases)} frases mas só {len(meio)} pausas no áudio; rever o guião.')
    seg, cur = [], a
    for s, e in meio:
        seg.append((cur, s)); cur = e
    seg.append((cur, b))
    return frases, seg, meio, d


def main(render, saida, palavra, texto, g1, g2, musica):
    tmp = tempfile.mkdtemp()
    frases, seg, pausas, d = frases_render(render, texto)
    # troços a manter (tempo do render): cada frase com a sua pausa encurtada para ~0,15 s
    cortes = []
    for i, (s, e) in enumerate(seg):
        ini = max(s - 0.08, 0) if i == 0 else None
        fim = min(e + 1.0, d) if i == len(seg) - 1 else None
        cortes.append([ini, fim])
    for i in range(len(seg) - 1):
        p0, p1 = pausas[i]
        meio = (p0 + p1) / 2
        cortes[i][1] = min(p0 + 0.08, meio)
        cortes[i + 1][0] = max(p1 - 0.08, meio)
    v, a, mapa, t = [], [], [], 0.0
    for i, (s, e) in enumerate(cortes):
        p = PLANOS[ORDEM[i % len(ORDEM)]]
        v.append(f'[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS,{p},fps=25,setsar=1[v{i}]')
        a.append(f'[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS[a{i}]')
        mapa.append((s, e, t)); t += e - s
    n = len(cortes)
    f = ';'.join(v + a) + ';' + ''.join(f'[v{i}][a{i}]' for i in range(n)) + \
        f'concat=n={n}:v=1:a=1[vc][ac];[vc]tpad=stop_mode=clone:stop_duration=1.0[v];[ac]apad=pad_dur=1.0[a]'
    corte = os.path.join(tmp, 'corte.mp4')
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', render, '-filter_complex', f, '-map', '[v]', '-map', '[a]',
                           '-c:v', 'libx264', '-crf', '17', '-c:a', 'aac', '-b:a', '192k', corte])

    def o(r):
        for s, e, t0 in mapa:
            if s - 0.02 <= r <= e + 0.02:
                return t0 + r - s
        raise ValueError(r)
    troc = ','.join(f'{o(s):.2f}-{o(e):.2f}' for s, e in seg)
    leg = os.path.join(tmp, 'leg.mov')
    legendas.main(corte, texto, leg, troc)
    total = dur(corte)
    if total > 18.2:
        sys.exit(f'ERRO: {total:.1f} s; o máximo é 18 s.')

    ia = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(ia)
    dr.text((W / 2, 52), IA, font=marca._f('s', 19), fill=(255, 255, 255, 150), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, 90))
    ia.save(os.path.join(tmp, 'ia.png'))
    gi = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(gi)
    for txt, y, c in ((g1, 150, WHITE), (g2, 250, GOLD)):
        fo = marca._f('x', 88)
        while dr.textlength(txt, font=fo) > 1000:
            fo = marca._f('x', fo.size - 4)
        dr.text((W / 2, y), txt, font=fo, fill=c, anchor='mm', stroke_width=9, stroke_fill=(0, 0, 0))
    g = marca.guia_ativo(palavra); fo = marca._f('x', 34); txt = f'COM GUIA · comente {g["palavra"]}'
    lw = dr.textlength(txt, font=fo)
    dr.rounded_rectangle((W / 2 - lw / 2 - 30, 318, W / 2 + lw / 2 + 30, 382), radius=32, fill=NAVY + (235,), outline=GOLD + (255,), width=2)
    dr.text((W / 2, 350), txt, font=fo, fill=WHITE, anchor='mm'); gi.save(os.path.join(tmp, 'gancho.png'))
    fecho = os.path.join(tmp, 'fecho.png'); marca.comentarios_guia(palavra, fecho)
    im = Image.open(fecho).convert('RGBA'); marca.botao_seguir(im, 40, 1450); im.save(fecho)
    fim = total - 2.5
    filt = ("[0:v][1:v]overlay=0:0:eof_action=pass[c];[c][2:v]overlay=0:0:enable='between(t,2.6,5.6)'[v1];"
            "[v1][3:v]overlay=0:0:enable='lt(t,2.6)'[v2];"
            f"[v2][4:v]overlay=0:0:enable='gte(t,{fim:.2f})'[v];"
            f"[5:a]volume=0.10,afade=t=in:d=0.4,afade=t=out:st={total - 1:.2f}:d=1[m];[0:a][m]amix=inputs=2:duration=first:normalize=0[a]")
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', corte, '-i', leg, '-loop', '1', '-i', os.path.join(tmp, 'ia.png'),
                           '-loop', '1', '-i', os.path.join(tmp, 'gancho.png'), '-loop', '1', '-i', fecho, '-stream_loop', '-1', '-i', musica,
                           '-filter_complex', filt, '-map', '[v]', '-map', '[a]', '-t', f'{total:.3f}', '-r', '30', '-c:v', 'libx264',
                           '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', saida])
    # capa (Instagram: cover_url): fotograma do render antes de começar a falar (boca fechada),
    # em grande plano, com o gancho por cima; evita capas com a boca a meio de uma palavra.
    capa = os.path.splitext(saida)[0] + '-capa.jpg'
    t_capa = max(seg[0][0] - 0.4, 0.1)
    # capa: fotograma do fim do render (boca fechada). REGRA (Dr. Miguel, 23 dez. 2026): nunca capas de olhos
    # fechados, a pestanejar ou de boca aberta. Conferir SEMPRE a capa ampliada antes de agendar; se estiver mal,
    # repetir com outra altura: CAPA_T=<segundos antes do fim> python3 reels/avatar/reel.py ...
    t_capa = d - float(os.environ.get('CAPA_T', '0.35'))
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', render, '-ss', f'{t_capa:.2f}', '-frames:v', '1',
                           '-vf', PLANOS['Z'], os.path.join(tmp, 'capa.png')])
    im = Image.open(os.path.join(tmp, 'capa.png')).convert('RGBA')
    # o gancho vai para a altura do peito: a grelha do perfil mostra só o centro 3:4 (y 240 a 1680)
    im.alpha_composite(Image.open(os.path.join(tmp, 'gancho.png')).convert('RGBA'), (0, 1080))
    im.convert('RGB').save(capa, quality=92)
    print('ok', saida, f'{dur(saida):.2f} s', 'troços', troc)


if __name__ == '__main__':
    main(*sys.argv[1:8])
