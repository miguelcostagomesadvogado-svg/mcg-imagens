#!/usr/bin/env python3
"""Filme de Bom Ano 2027 da MCG: cenas reais, narração gravada pelo Dr. Miguel e fecho com o avatar e a ferramenta.

Uso:
  python3 reels/avatar/reel_bom_ano_2027.py SAIDA.mp4 [--narracao narracao.wav] [--avatar RENDER.mp4] [--musica M.wav]
          [--tempos 3.6,3.4,3.0,3.0,3.4,4.2,8.0] [--cortes 2.7,5.5]

--tempos: seis frases de narração e a duração do fecho. --cortes: instantes, dentro do fecho, em que a ferramenta
entra e sai do ecrã. Sem --narracao nem --avatar sai a pré-montagem: tempos estimados, fotografia no lugar do
avatar e só música.
Regras (Dr. Miguel, 30 dez. 2026): filme com as pessoas como protagonistas, com calor e emoção; cada desejo liga a
uma área do escritório; pouco «tu» (fiz, não fiz-te); o Dr. Miguel só aparece no fim; letras de título de cinema na
abertura e na viragem e serifa cheia nas frases do meio; acaba com a voz; sem ecrã preto; botão «Seguir» em baixo à
esquerda; música original da MCG 11 dB abaixo da voz.
"""
import argparse, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'reels', 'kit'))
import marca  # noqa: E402

W, H, FPS = 1080, 1920, 25
NAVY, GOLD, WHITE = marca.NAVY, marca.GOLD, marca.WHITE
FT = os.path.join(REPO, 'reels', 'kit', 'fontes', '%s.ttf')
SEM_LIG = ['-liga', '-dlig', '-clig', '-hlig']
PASTA = os.path.join(AQUI, 'bom-ano-2027')
XF = 0.24  # fusão entre planos, em segundos

# Frases no ecrã (duas linhas). As seis são narração sobre as cenas; o fecho é do avatar.
FRASES = [
    ('Em 2027, desejo', 'que não precises de mim.'),             # abertura
    ('Que chegues sempre a casa,', 'do trabalho e da estrada.'),  # acidentes de trabalho e de viação
    ('Que o trabalho seja pago', 'e respeitado.'),                # trabalho
    ('Que à mesa', 'não falte ninguém.'),                         # família e emigrantes
    ('E que as heranças demorem', 'muitos anos a chegar.'),       # sucessões
    ('Mas, se precisares, desejo', 'que ainda vás a tempo.'),     # viragem, em espelho da abertura
]
ESTILOS = [2, 1, 1, 1, 1, 2]
FECHO = ('Os direitos têm prazo.', 'Por isso fiz uma ferramenta:')
# Planos de cada frase: (id do Mixkit, início no original em s, peso, margem esquerda do corte 0..0.68, brilho)
PLANOS = [
    [('4643', 1.6, 1.0, 0.342, 0.0)],
    [('1436', 2.0, 0.8, 0.20, 0.0), ('8729', 5.8, 1.2, 0.40, 0.0)],
    [('47755', 3.0, 1.0, 0.55, 0.02), ('5559', 6.0, 1.0, 0.27, -0.07)],
    [('27760', 2.0, 0.85, 0.342, 0.0), ('45977', 3.0, 1.15, 0.342, -0.02)],
    [('5383', 2.0, 1.0, 0.342, -0.05)],
    [('6472', 5.6, 1.0, 0.52, 0.04)],
]
TEMPOS = [3.6, 3.4, 3.0, 3.0, 3.4, 3.6, 8.6]  # estimativa; com a voz, medem-se na gravação
CORTES = (2.5, 4.7)
FOTO_FINAL = os.path.join(REPO, 'fotos', 'miguel-oficial-retrato.jpg')  # só na pré-montagem
GRADE = ('eq=contrast=1.06:saturation=0.92:gamma=0.97:brightness={b},'
         'colorbalance=rs=0.01:bs=0.0:rm=0.04:bm=-0.03:rh=0.05:bh=-0.06,'
         'unsharp=5:5:0.5,vignette=angle=PI/6,noise=alls=4:allf=t')


def run(args):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y'] + args, capture_output=True, text=True)
    if r.returncode:
        sys.exit('ffmpeg: ' + r.stderr[-1500:])


def dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                capture_output=True, text=True).stdout)


def origem(idn):
    for p in (os.path.join(REPO, 'fotos', f'2026-12-30-ba-{idn}-orig.mov'), os.path.join(REPO, 'videos', f'2026-12-30-ba-{idn}.mp4')):
        if os.path.exists(p):
            return p
    sys.exit(f'falta a cena {idn}')


def zoom(d, z=0.05):
    return (f"scale=w='trunc({W}*(1+{z}*t/{d:.3f})/2)*2':h='trunc({H}*(1+{z}*t/{d:.3f})/2)*2':eval=frame:flags=bicubic,"
            f"crop={W}:{H}")


def plano(idn, ini, d, esq, brilho, out):
    vf = (f"fps={FPS},crop=ih*9/16:ih:iw*{esq}:0,scale={W}:{H}:flags=lanczos,{zoom(d)},"
          + GRADE.format(b=brilho) + ',format=yuv420p')
    run(['-ss', f'{ini:.3f}', '-t', f'{d:.3f}', '-i', origem(idn), '-an', '-vf', vf, '-r', str(FPS),
         '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', out])


def _f(nome, tam):
    return ImageFont.truetype(FT % nome, tam)


def _larg(d, t, f, tr=0):
    if tr:
        return sum(d.textlength(c, font=f) for c in t) + tr * (len(t) - 1)
    return d.textlength(t, font=f, features=SEM_LIG)


def _escreve(d, x, y, t, f, cor, tr=0, sw=0):
    if not tr:
        d.text((x, y), t, font=f, fill=cor, stroke_width=sw, stroke_fill=cor if sw else None, features=SEM_LIG)
        return
    for c in t:
        d.text((x, y), c, font=f, fill=cor, stroke_width=sw, stroke_fill=cor if sw else None)
        x += d.textlength(c, font=f) + tr


def letras(linhas, saida, estilo=1, topo=1140, k=1.0):
    """Frase em duas linhas, com uma mancha escura suave por trás (sem caixa visível) e sombra.
    Estilo 1: serifa cheia, branco e itálico dourado. Estilo 2: título de cinema (maiúsculas pequenas e itálico grande)."""
    if estilo == 2:
        spec = [(linhas[0].upper().rstrip(',:'), 'montserrat-600-normal', int(40 * k), WHITE, 9),
                (linhas[1], 'cormorant-garamond-700-italic', int(132 * k), GOLD, 0)]; entre = 34
    else:
        spec = [(linhas[0], 'playfair-display-700-normal', int(84 * k), WHITE, 0),
                (linhas[1], 'playfair-display-700-italic', int(90 * k), GOLD, 0)]; entre = 26
    med = ImageDraw.Draw(Image.new('RGBA', (8, 8))); itens = []; y = topo
    for t, nf, tam, cor, tr in spec:
        if not t:
            continue
        f = _f(nf, tam)
        while _larg(med, t, f, tr) > W - 120:
            f = _f(nf, f.size - 2)
        itens.append((t, f, cor, tr, (W - _larg(med, t, f, tr)) / 2, y)); y += f.size + entre
    mancha = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(mancha).rounded_rectangle((40, topo - 110, W - 40, y + 90), radius=160, fill=(6, 10, 20, 150))
    out = mancha.filter(ImageFilter.GaussianBlur(90))
    som = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(som)
    cam = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(cam)
    for t, f, cor, tr, x, yy in itens:
        _escreve(ds, x, yy + 3, t, f, (0, 0, 0, 255), tr, 3)
        _escreve(dc, x, yy, t, f, cor + (255,), tr)
    for desf in (16, 16, 4):
        out = Image.alpha_composite(out, som.filter(ImageFilter.GaussianBlur(desf)))
    Image.alpha_composite(out, cam).save(saida)


def gradiente(saida):
    g = Image.new('L', (1, H), 0)
    for y in range(H):
        if y > 1020:
            g.putpixel((0, y), int(150 * ((y - 1020) / (H - 1020)) ** 1.15))
        elif y < 160:
            g.putpixel((0, y), int(45 * (1 - y / 160)))
    im = Image.new('RGBA', (W, H), (6, 14, 30, 0)); im.putalpha(g.resize((W, H))); im.save(saida)


def ecra(capturas, saida):
    """A ferramenta em ecrã inteiro, durante a frase do fecho: o nome, quantos prazos tem e os ecrãs verdadeiros do
    site (primeiro a pergunta, depois também a resposta). Pouco texto, para se ler em dois segundos."""
    im = Image.new('RGBA', (W, H), (13, 22, 43, 255)); d = ImageDraw.Draw(im)
    f1 = _f('montserrat-600-normal', 34); t1 = '34 PRAZOS DO DIA A DIA'
    _escreve(d, (W - _larg(d, t1, f1, 8)) / 2, 236, t1, f1, WHITE + (215,), 8)
    f2 = _f('playfair-display-700-italic', 96); t2 = 'Ainda vou a tempo?'
    _escreve(d, (W - _larg(d, t2, f2)) / 2, 300, t2, f2, GOLD + (255,))
    lw = 940; x = (W - lw) // 2; y = 520
    for cap in capturas:
        c = Image.open(cap).convert('RGB'); c = c.resize((lw, int(c.height * lw / c.width)), Image.LANCZOS)
        d.rounded_rectangle((x - 5, y - 5, x + lw + 4, y + c.height + 4), radius=40, outline=GOLD + (255,), width=4)
        m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, lw - 1, c.height - 1), radius=36, fill=255)
        im.paste(c, (x, y), m); y += c.height + 48
    im.save(saida)


def cartao(saida):
    """Cartão final, com um só apelo: a ferramenta, a palavra e a assinatura."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = 96, W - 96, 1176, 1420
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=NAVY + (238,), outline=GOLD + (255,), width=3)
    f = _f('playfair-display-700-italic', 58); t = '«Ainda vou a tempo?»'
    _escreve(d, (W - _larg(d, t, f)) / 2, y0 + 26, t, f, GOLD + (255,))
    d.text((W / 2, y0 + 140), 'Comenta BOM ANO para a receber', font=marca._f('s', 38), fill=WHITE + (255,), anchor='mm')
    d.text((W / 2, y0 + 204), 'MIGUEL COSTA GOMES  ·  ADVOGADO  ·  mcgadvogado.pt', font=marca._f('s', 26), fill=GOLD + (235,), anchor='mm')
    im.save(saida)


def nome(saida):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    t = 'MIGUEL COSTA GOMES  ·  ADVOGADO'; f = marca._f('s', 27)
    d.text((W / 2, 1128), t, font=f, fill=(0, 0, 0, 170), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, 120))
    d.text((W / 2, 1128), t, font=f, fill=GOLD + (255,), anchor='mm')
    im.save(saida)


def nota_ia(saida):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W / 2, 52), 'Imagem final gerada com IA · avatar autorizado de Miguel Costa Gomes', font=marca._f('s', 19),
           fill=(255, 255, 255, 160), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, 90))
    im.save(saida)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('saida'); ap.add_argument('--narracao'); ap.add_argument('--avatar')
    ap.add_argument('--musica', default=os.path.join(AQUI, 'audio', 'musica-filme-bom-ano.wav'))
    ap.add_argument('--tempos'); ap.add_argument('--cortes')
    a = ap.parse_args()
    T = [float(x) for x in a.tempos.split(',')] if a.tempos else TEMPOS
    assert len(T) == 7, 'são 7 tempos: 6 frases de narração e o fecho'
    c0, c1 = [float(x) for x in a.cortes.split(',')] if a.cortes else CORTES
    cm = (c0 + c1) / 2
    tmp = tempfile.mkdtemp(); clips = []; durs = []
    # 1) planos das cenas
    for fi, grupo in enumerate(PLANOS):
        soma = sum(p[2] for p in grupo)
        for idn, ini, peso, esq, br in grupo:
            d = T[fi] * peso / soma; out = os.path.join(tmp, f'p{len(clips):02d}.mp4')
            plano(idn, ini, d + XF, esq, br, out); clips.append(out); durs.append(d)
    # 2) fecho: avatar (ou fotografia, na pré-montagem)
    dfim = T[6]; fim = os.path.join(tmp, 'fim.mp4')
    if a.avatar:
        vf = (f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},'
              'eq=contrast=1.03:saturation=0.94,vignette=angle=PI/6,noise=alls=4:allf=t,format=yuv420p')
        run(['-t', f'{dfim:.3f}', '-i', a.avatar, '-an', '-vf', vf, '-r', str(FPS), '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', fim])
    else:
        vf = (f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})/2:0,fps={FPS},{zoom(dfim, 0.04)},'
              + GRADE.format(b=0.0) + ',format=yuv420p')
        run(['-loop', '1', '-t', f'{dfim:.3f}', '-i', FOTO_FINAL, '-vf', vf, '-r', str(FPS), '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', fim])
    clips.append(fim); durs.append(dfim)
    total = sum(durs)
    # 3) junção com fusões
    ent = []; filt = []; prev = '0:v'; ac = 0.0
    for i, c in enumerate(clips):
        ent += ['-i', c]
        if i:
            ac += durs[i - 1]
            filt.append(f'[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={ac:.3f}[x{i}]'); prev = f'x{i}'
    base = os.path.join(tmp, 'base.mp4')
    run(ent + ['-filter_complex', ';'.join(filt), '-map', f'[{prev}]', '-t', f'{total:.3f}', '-r', str(FPS),
               '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', base])
    # 4) camadas: gradiente, frases, nome, ferramenta, cartão, seguir, nota de IA
    cam = []  # (png, início, fim)
    g = os.path.join(tmp, 'grad.png'); gradiente(g); cam.append((g, None, None))
    t0 = 0.0
    for i, fr in enumerate(FRASES):
        p = os.path.join(tmp, f'f{i}.png'); letras(fr, p, ESTILOS[i])
        cam.append((p, t0 + (0.0 if i == 0 else 0.12), t0 + T[i] - 0.05)); t0 += T[i]
    tf = sum(T[:6])
    n = os.path.join(tmp, 'nome.png'); nome(n); cam.append((n, tf + 0.3, tf + c0))
    p = os.path.join(tmp, 'fecho.png'); letras(FECHO, p, 1, topo=1196, k=0.86); cam.append((p, tf + 0.12, tf + c0))
    pa, pb = os.path.join(PASTA, 'ecra-a.png'), os.path.join(PASTA, 'ecra-b.png')
    ca = tf + c0 + 0.38 * (c1 - c0)   # a resposta junta-se à pergunta um pouco antes de meio
    ea = os.path.join(tmp, 'ecra-a.png'); ecra([pa], ea); cam.append((ea, tf + c0, ca + 0.3))
    eb = os.path.join(tmp, 'ecra-b.png'); ecra([pa, pb], eb); cam.append((eb, ca - 0.28, tf + c1))
    c = os.path.join(tmp, 'cartao.png'); cartao(c); cam.append((c, tf + c1 - 0.1, None))
    p = os.path.join(tmp, 'bomano.png'); letras(('', 'Bom ano!'), p, 2, topo=950, k=1.15)
    cam.append((p, min(tf + c1 + 0.9, total - 1.4), None))
    # o botão «Seguir» só aparece no fecho, quando o Dr. Miguel entra, para não quebrar o filme
    s = os.path.join(tmp, 'seguir.png'); marca.seguir(s); cam.append((s, tf + 0.2, None))
    if a.avatar:
        ia = os.path.join(tmp, 'ia.png'); nota_ia(ia); cam.append((ia, tf, None))
    ent = ['-i', base]; filt = []; prev = '0:v'
    for k, (png, ini, fim_) in enumerate(cam, 1):
        ent += ['-loop', '1', '-t', f'{total:.3f}', '-i', png]
        fx = 'format=rgba'
        if ini is not None and ini > 0.01:
            fx += f',fade=t=in:st={ini:.3f}:d=0.28:alpha=1'
        if fim_ is not None:
            fx += f',fade=t=out:st={fim_ - 0.28:.3f}:d=0.28:alpha=1'
        en = ''
        if ini is not None or fim_ is not None:
            en = f":enable='between(t,{(ini or 0):.3f},{(fim_ if fim_ is not None else total + 1):.3f})'"
        filt.append(f'[{k}:v]{fx}[o{k}];[{prev}][o{k}]overlay=0:0{en}[v{k}]'); prev = f'v{k}'
    # 5) som
    nm = len(cam) + 1; ent += ['-i', a.musica]
    if a.narracao:
        def vol(f):
            o = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-vn', '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
            return float(re.search(r'mean_volume: (-?[\d.]+)', o).group(1))
        # voz = narração (entra 0,30 s depois do primeiro fotograma) + som do render do avatar (no início do fecho)
        gv = -16.5 - vol(a.narracao); gm = (-16.5 - 11.0) - vol(a.musica)
        ent += ['-i', a.narracao]; mist = f'[{nm + 1}:a]volume={gv:.1f}dB,adelay=300[n];'; vozes = '[n]'; k = 2
        if a.avatar:
            ga = -16.5 - vol(a.avatar); ent += ['-i', a.avatar]
            mist += f'[{nm + 2}:a]volume={ga:.1f}dB,adelay={int(tf * 1000)}[av];'; vozes += '[av]'; k = 3
        filt.append(f'[{nm}:a]volume={gm:.1f}dB,afade=t=out:st={total - 0.6:.2f}:d=0.6[m];' + mist +
                    f'[m]{vozes}amix=inputs={k}:normalize=0,alimiter=limit=0.89,atrim=0:{total:.3f}[a]')
    else:
        filt.append(f'[{nm}:a]afade=t=out:st={total - 0.6:.2f}:d=0.6,alimiter=limit=0.89,atrim=0:{total:.3f}[a]')
    run(ent + ['-filter_complex', ';'.join(filt), '-map', f'[{prev}]', '-map', '[a]', '-t', f'{total:.3f}', '-r', str(FPS),
               '-c:v', 'libx264', '-crf', '20', '-maxrate', '8M', '-bufsize', '16M', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
               '-movflags', '+faststart', a.saida])
    capa = os.path.splitext(a.saida)[0] + '-capa.jpg'
    run(['-ss', '1.2', '-i', a.saida, '-frames:v', '1', '-q:v', '2', capa])
    print(f'ok {a.saida} {dur(a.saida):.2f} s; planos {[round(x, 2) for x in durs]}')


if __name__ == '__main__':
    main()
