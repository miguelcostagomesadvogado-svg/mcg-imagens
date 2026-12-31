#!/usr/bin/env python3
"""Filme de Bom Ano 2027 da MCG: cenas reais de pessoas, narração gravada pelo Dr. Miguel e fecho com ele.

Uso:
  python3 reels/avatar/reel_bom_ano_2027.py SAIDA.mp4 [--narracao narracao.wav] [--voz-fecho fecho.mp3 | --avatar RENDER.mp4]
          [--musica M.wav] [--tempos 3.8,3.4,3.2,3.4,3.2,3.4,3.4,9.2] [--cortes 2.6,4.8] [--seguir fecho|sempre] [--com-cartao] [--capa-inicio 0.5]
          [--ecra-final capa|capa-claro|ouro-perola|perola] [--sons]

--tempos: sete frases de narração e a duração do fecho. --cortes: instantes, dentro do fecho, em que entra
«que ainda vás a tempo.» e em que entra o ecrã final. Sem --narracao sai a pré-montagem (tempos estimados, só música).
O fecho usa a fotografia verdadeira do Dr. Miguel (com --voz-fecho, a voz dele por cima) ou, com --avatar, o render.

Regras (Dr. Miguel, 30 e 31 dez. 2026): menos anúncio, mais cinema, mais humanidade: rostos, abraços e luz quente;
cada desejo liga a uma área do escritório; pouco «tu»; o Dr. Miguel só aparece no fim; a ferramenta não entra no filme
(nem demonstração nem apelo «comenta»): fica na legenda e no primeiro comentário; letras de título de cinema na abertura e na viragem e serifa
cheia nas frases do meio; acaba com a voz; sem ecrã preto; sem botão «Seguir» neste filme (volta com --seguir); música original da MCG 11 dB abaixo da voz.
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
XF = 0.30  # fusão entre planos, em segundos
CAPA = os.path.join(AQUI, 'bom-ano-2027', 'capa.jpg')  # capa escolhida pelo Dr. Miguel (31 dez. 2026)

# Frases no ecrã (duas linhas), ditas pela voz do Dr. Miguel sobre as cenas.
FRASES = [
    ('Em 2027, desejo', 'que não precises de mim.'),               # abertura
    ('Que o caminho de volta a casa', 'acabe sempre num abraço.'),  # acidentes de trabalho e de viação
    ('Que o trabalho seja valorizado', 'e os direitos respeitados.'),  # trabalho
    ('Que à mesa', 'nunca falte ninguém.'),                         # família e emigrantes
    ('Que haja muitos anos', 'para abraçar quem se ama.'),          # família
    ('E que as heranças demorem', 'muitos anos a chegar.'),         # sucessões
    ('Que a vida dê mais motivos', 'para sorrir do que para lutar.'),
]
ESTILOS = [2, 1, 1, 1, 1, 1, 1]
FECHO_1 = ('Mas, se algum dia', 'precisares de mim…')
FECHO_2 = ('', 'que ainda vás a tempo.')
# Planos de cada frase: (id do Mixkit, início no original em s, peso, margem esquerda do corte 0..0.68, brilho[, velocidade])
PLANOS = [
    [('4643', 0.3, 0.58, 0.342, 0.0), ('7678', 0.8, 0.42, 0.40, -0.02)],   # abraço à velocidade natural (o rosto sai da imagem depois dos 3,9 s) + pai a levantar a criança ao pôr do sol  # do encontro ao abraço, um pouco mais lento: o rosto fica sempre no enquadramento
    [('18258', 3.0, 0.8, 0.40, -0.04), ('52242', 3.0, 1.2, 0.342, -0.02)],
    [('1436', 2.0, 1.0, 0.20, 0.0), ('4872', 3.0, 1.0, 0.342, -0.02)],
    [('23046', 3.0, 0.8, 0.342, 0.0), ('23095', 3.0, 1.2, 0.342, -0.04)],
    [('21632', 2.0, 0.75, 0.342, -0.05), ('4764', 3.0, 1.25, 0.342, -0.02)],
    [('5383', 2.0, 1.0, 0.342, -0.05)],
    [('46049', 3.0, 0.9, 0.342, -0.02), ('26716', 9.5, 1.1, 0.342, 0.0)],
]
TEMPOS = [3.8, 3.4, 3.2, 3.4, 3.2, 3.4, 3.4, 9.2]  # estimativa; com a voz, medem-se na gravação
CORTES = (2.6, 4.8)
FOTO_FINAL = os.path.join(REPO, 'fotos', 'miguel-oficial-secretaria.jpg')  # fotografia verdadeira, plano próximo
FOTO_CORTE = 'crop=640:1138:233:0'  # rosto em plano próximo; os braços cruzados ficam fora da zona visível
GRADE = ('eq=contrast=1.04:saturation=0.98:gamma=1.0:brightness={b},'
         'colorbalance=rs=0.03:bs=-0.03:rm=0.05:bm=-0.04:rh=0.04:bh=-0.05,'
         'unsharp=5:5:0.5,vignette=angle=PI/7,noise=alls=4:allf=t')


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


def plano(idn, ini, d, esq, brilho, out, vel=1.0):
    vf = (f"setpts=PTS/{vel},fps={FPS},crop=ih*9/16:ih:iw*{esq}:0,scale={W}:{H}:flags=lanczos,{zoom(d)},"
          + GRADE.format(b=brilho) + ',format=yuv420p')
    run(['-ss', f'{ini:.3f}', '-t', f'{d * vel + 0.2:.3f}', '-i', origem(idn), '-an', '-vf', vf, '-t', f'{d:.3f}', '-r', str(FPS),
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


def letras(linhas, saida, estilo=1, topo=1140, k=1.0, extra=()):
    """Frase em duas linhas, com uma mancha escura suave por trás (sem caixa visível) e sombra.
    Estilo 1: serifa cheia, branco e itálico dourado. Estilo 2: título de cinema (maiúsculas pequenas e itálico grande).
    extra: linhas pequenas em maiúsculas espaçadas, por baixo (texto, tamanho, cor)."""
    if estilo == 2:
        spec = [(linhas[0].upper().rstrip(',:'), 'montserrat-600-normal', int(40 * k), WHITE, 9),
                (linhas[1], 'cormorant-garamond-700-italic', int(132 * k), GOLD, 0)]; entre = 34
    else:
        spec = [(linhas[0], 'playfair-display-700-normal', int(84 * k), WHITE, 0),
                (linhas[1], 'playfair-display-700-italic', int(90 * k), GOLD, 0)]; entre = 26
    spec += [(t, 'montserrat-600-normal', tam, cor, 6) for t, tam, cor in extra]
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
        if y > 1060:
            g.putpixel((0, y), int(130 * ((y - 1060) / (H - 1060)) ** 1.15))
        elif y < 140:
            g.putpixel((0, y), int(35 * (1 - y / 140)))
    im = Image.new('RGBA', (W, H), (6, 14, 30, 0)); im.putalpha(g.resize((W, H))); im.save(saida)


def cartao(saida):
    """A prenda, numa linha discreta do ecrã final (um só apelo)."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = 110, W - 110, 1262, 1430
    d.rounded_rectangle((x0, y0, x1, y1), 30, fill=NAVY + (226,), outline=GOLD + (255,), width=3)
    d.text((W / 2, y0 + 54), 'Comenta BOM ANO para receber o simulador', font=marca._f('s', 34), fill=WHITE + (255,), anchor='mm')
    f = _f('playfair-display-700-italic', 50); t = '«Ainda vou a tempo?»'
    _escreve(d, (W - _larg(d, t, f)) / 2, y0 + 84, t, f, GOLD + (255,))
    im.save(saida)


OURO_ADV, CREME = (137, 81, 8), (250, 243, 226)  # o dourado de «ADVOGADO» na capa; o creme do site


PEROLA = (247, 243, 233)  # branco-pérola
# estilos do ecrã final: (cor de «Bom ano!» e «ADVOGADO», cor de «MCG» e do nome, escurecer a fotografia por baixo das letras)
FINAIS = {'capa': (OURO_ADV, NAVY, True), 'capa-claro': (OURO_ADV, NAVY, False),
          'ouro-perola': (OURO_ADV, PEROLA, True), 'perola': (PEROLA, PEROLA, True)}


def ecra_final(saida, topo=1150, estilo='capa'):
    """Ecrã final: só «Bom ano!» e a assinatura, diretamente sobre a fotografia. Sem cartão, sem traços e sem o
    endereço do site (Dr. Miguel, 31 dez. 2026: o menos texto possível neste filme)."""
    S = 2  # desenha ao dobro e reduz, para as letras ficarem lisas
    c1, c2, escuro = FINAIS[estilo]
    im = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)

    def centro(t, f, y, cor, tr=0):
        _escreve(d, (W * S - _larg(d, t, f, tr)) / 2, y * S, t, f, cor + (255,), tr)
    centro('Bom ano!', _f('lora-700-italic', 132 * S), topo, c1)
    centro('MCG', _f('playfair-display-700-normal', 112 * S), topo + 172, c2)
    centro('Miguel Costa Gomes', _f('montserrat-500-normal', 42 * S), topo + 312, c2)
    centro('ADVOGADO', _f('montserrat-600-normal', 28 * S), topo + 378, c1, 12 * S)
    im = im.resize((W, H), Image.LANCZOS)
    fundo = Image.new('RGBA', (W, H), (6, 14, 30, 0))
    if escuro:
        def suave(x):
            x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
        g = Image.new('L', (1, H), 0)
        for y in range(H):
            g.putpixel((0, y), int(205 * suave((y - (topo - 300)) / 380)))
        fundo.putalpha(g.resize((W, H)))
        if c2 == PEROLA:  # sombra macia atrás das letras claras
            som = Image.new('RGBA', (W, H), (0, 0, 0, 0)); som.putalpha(im.getchannel('A').point(lambda v: int(v * 0.55)))
            fundo = Image.alpha_composite(fundo, som.filter(ImageFilter.GaussianBlur(9)))
    Image.alpha_composite(fundo, im).save(saida)


def nota_ia(saida):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W / 2, 52), 'Imagem final gerada com IA · avatar autorizado de Miguel Costa Gomes', font=marca._f('s', 19),
           fill=(255, 255, 255, 160), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, 90))
    im.save(saida)


SONS_DIR = os.path.join(AQUI, 'bom-ano-2027', 'sons')
# sons de ambiente (--sons): ficheiro, início do excerto, duração, frase (0 a 6), plano dentro da frase, avanço em s
# sobre o início do plano, ganho em dB e filtro extra. Ficam por baixo da voz e da música (ver sons/LEIA-ME.md).
SONS = [
    ('som-ba-passaros-17.mp3', 2.3, 3.3, 1, 0, -0.15, -1.0, ''),                  # pássaros no prado
    ('som-ba-obra-797.mp3', 3.3, 2.7, 2, 0, -0.10, -4.0, 'lowpass=f=4000,'),      # obra ao longe, sobre o operário
    ('som-ba-risos-2261.mp3', 0.3, 2.5, 3, 0, -0.10, -7.0, ''),                   # risos à mesa
    ('som-ba-mar-1204.mp3', 0.3, 4.4, 6, 1, -0.70, -3.0, ''),                     # mar calmo no pôr do sol
]


def sons_ambiente(T, ci, n0, mais=0.0):
    """Entradas e filtros dos sons de ambiente. n0 = índice da primeira entrada de som; mais = dB a somar a todos."""
    ini = {}; t = ci
    for fi, grupo in enumerate(PLANOS):
        g = [max(grupo, key=lambda p: p[2])] if (T[fi] < 3.0 and len(grupo) > 1) else grupo
        soma = sum(p[2] for p in g)
        for j, p in enumerate(g):
            ini[(fi, j)] = t; t += T[fi] * p[2] / soma
    ent = []; filt = ''; nomes = ''
    for k, (fich, e0, d, fi, pl, av, g, extra) in enumerate(SONS):
        t0 = max(ini.get((fi, pl), ini[(fi, 0)]) + av, 0.0); ms = int(t0 * 1000)
        ent += ['-ss', f'{e0:.2f}', '-t', f'{d:.2f}', '-i', os.path.join(SONS_DIR, fich)]
        filt += (f'[{n0 + k}:a]aformat=channel_layouts=mono,{extra}volume={g + mais:.1f}dB,afade=t=in:st=0:d=0.35,'
                 f'afade=t=out:st={d - 0.9:.2f}:d=0.9,adelay={ms}[s{k}];'); nomes += f'[s{k}]'
    return ent, filt, nomes, len(SONS)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('saida'); ap.add_argument('--narracao'); ap.add_argument('--avatar')
    ap.add_argument('--voz-fecho'); ap.add_argument('--musica', default=os.path.join(AQUI, 'audio', 'musica-filme-bom-ano.wav'))
    ap.add_argument('--tempos'); ap.add_argument('--cortes'); ap.add_argument('--seguir', choices=('nao', 'fecho', 'sempre'), default='nao')
    ap.add_argument('--com-cartao', action='store_true', help='põe no ecrã final o cartão «Comenta BOM ANO» (por omissão não: fica só na legenda e no 1.º comentário)')
    ap.add_argument('--ecra-final', choices=tuple(FINAIS), default='ouro-perola', help='cores das letras do ecrã final (ver FINAIS)')
    ap.add_argument('--sons', action='store_true', help='junta os sons de ambiente (pássaros, obra, risos, mar)')
    ap.add_argument('--capa-inicio', type=float, default=None, help='segundos de capa no início (0 = sem capa); por omissão 0,5 se houver capa.jpg')
    a = ap.parse_args()
    NF = len(FRASES)
    T = [float(x) for x in a.tempos.split(',')] if a.tempos else TEMPOS
    assert len(T) == NF + 1, f'são {NF + 1} tempos: {NF} frases de narração e o fecho'
    c0, c1 = [float(x) for x in a.cortes.split(',')] if a.cortes else CORTES
    ci = a.capa_inicio if a.capa_inicio is not None else (0.5 if os.path.exists(CAPA) else 0.0)
    tmp = tempfile.mkdtemp(); clips = []; durs = []
    # 1) planos das cenas
    for fi, grupo in enumerate(PLANOS):
        if T[fi] < 3.0 and len(grupo) > 1:   # frase curta: um só plano, o principal, para não haver planos de menos de 1,5 s
            grupo = [max(grupo, key=lambda p: p[2])]
        soma = sum(p[2] for p in grupo)
        for idn, ini, peso, esq, br, *resto in grupo:
            d = T[fi] * peso / soma; out = os.path.join(tmp, f'p{len(clips):02d}.mp4')
            plano(idn, ini, d + XF, esq, br, out, resto[0] if resto else 1.0); clips.append(out); durs.append(d)
    if ci > 0:  # a capa abre o filme e funde-se na primeira cena: é ela que se vê com o vídeo parado ou partilhado
        out = os.path.join(tmp, 'capa.mp4')
        run(['-loop', '1', '-t', f'{ci + XF:.3f}', '-i', CAPA, '-vf', f'scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p', '-r', str(FPS),
             '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', out])
        clips.insert(0, out); durs.insert(0, ci)
    # 2) fecho: a fotografia verdadeira, em plano próximo (ou o render do avatar)
    dfim = T[NF]; fim = os.path.join(tmp, 'fim.mp4')
    if a.avatar:
        vf = (f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},'
              'eq=contrast=1.03:saturation=0.96,vignette=angle=PI/7,noise=alls=4:allf=t,format=yuv420p')
        run(['-t', f'{dfim:.3f}', '-i', a.avatar, '-an', '-vf', vf, '-r', str(FPS), '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', fim])
    else:
        vf = (f'{FOTO_CORTE},scale={W}:{H}:flags=lanczos,fps={FPS},{zoom(dfim, 0.045)},'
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
    # 4) camadas: gradiente, frases, fecho, ecrã final, seguir, nota de IA
    cam = []  # (png, início, fim)
    g = os.path.join(tmp, 'grad.png'); gradiente(g); cam.append((g, ci if ci > 0 else None, None))
    t0 = ci
    for i, fr in enumerate(FRASES):
        p = os.path.join(tmp, f'f{i}.png'); letras(fr, p, ESTILOS[i])
        cam.append((p, t0 + ((0.30 if ci > 0 else 0.0) if i == 0 else 0.14), t0 + T[i] - 0.05)); t0 += T[i]
    tf = ci + sum(T[:NF])
    p = os.path.join(tmp, 'fecho1.png'); letras(FECHO_1, p, 1, topo=1180, k=0.92); cam.append((p, tf + 0.14, tf + c0))
    p = os.path.join(tmp, 'fecho2.png'); letras(FECHO_2, p, 2, topo=1170, k=0.92); cam.append((p, tf + c0 + 0.05, tf + c1))
    p = os.path.join(tmp, 'bomano.png')
    if a.com_cartao:
        letras(('', 'Bom ano!'), p, 2, topo=930, k=1.2, extra=(('MIGUEL COSTA GOMES  ·  ADVOGADO', 30, WHITE), ('mcgadvogado.pt', 26, GOLD)))
    else:
        ecra_final(p, estilo=a.ecra_final)  # sem cartão nem traços, a pedido do Dr. Miguel (31 dez. 2026)
    cam.append((p, tf + c1 + 0.1, None))
    if a.com_cartao:  # 31 dez. 2026: o Dr. Miguel tirou o apelo do vídeo; fica na legenda e no primeiro comentário
        c = os.path.join(tmp, 'cartao.png'); cartao(c); cam.append((c, min(tf + c1 + 0.9, total - 2.6), None))
    # neste filme não há botão «Seguir» (Dr. Miguel, 31 dez. 2026); com --seguir fecho ou sempre, volta
    if a.seguir != 'nao':
        s = os.path.join(tmp, 'seguir.png'); marca.seguir(s); cam.append((s, None if a.seguir == 'sempre' else tf + 0.2, None))
    if a.avatar:
        ia = os.path.join(tmp, 'ia.png'); nota_ia(ia); cam.append((ia, tf, None))
    ent = ['-i', base]; filt = []; prev = '0:v'
    for k, (png, ini, fim_) in enumerate(cam, 1):
        ent += ['-loop', '1', '-t', f'{total:.3f}', '-i', png]
        fx = 'format=rgba'
        if ini is not None and ini > 0.01:
            fx += f',fade=t=in:st={ini:.3f}:d=0.32:alpha=1'
        if fim_ is not None:
            fx += f',fade=t=out:st={fim_ - 0.32:.3f}:d=0.32:alpha=1'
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
        # voz = narração (entra 0,30 s depois do primeiro fotograma) + voz do fecho (gravação dele ou som do render)
        gv = -16.5 - vol(a.narracao); gm = (-16.5 - 11.0) - vol(a.musica)
        ent += ['-i', a.narracao]; mist = f'[{nm + 1}:a]volume={gv:.1f}dB,adelay={int(300 + ci * 1000)}[n];'; vozes = '[n]'; k = 2
        fecho = a.avatar or a.voz_fecho
        if fecho:
            ga = gv if a.voz_fecho else -16.5 - vol(fecho)   # a gravação dele leva o mesmo ganho na narração e no fecho
            ent += ['-i', fecho]
            mist += f'[{nm + 2}:a]volume={ga:.1f}dB,adelay={int(tf * 1000)}[av];'; vozes += '[av]'; k = 3
        if a.sons:
            es, fs, ns, q = sons_ambiente(T, ci, nm + k)
            ent += es; mist += fs; vozes += ns; k += q
        filt.append(f'[{nm}:a]volume={gm:.1f}dB,afade=t=out:st={total - 0.6:.2f}:d=0.6[m];' + mist +
                    f'[m]{vozes}amix=inputs={k}:normalize=0,alimiter=limit=0.84:level=false,atrim=0:{total:.3f}[a]')
    else:
        filt.append(f'[{nm}:a]afade=t=out:st={total - 0.6:.2f}:d=0.6,alimiter=limit=0.84:level=false,atrim=0:{total:.3f}[a]')
    run(ent + ['-filter_complex', ';'.join(filt), '-map', f'[{prev}]', '-map', '[a]', '-t', f'{total:.3f}', '-r', str(FPS),
               '-c:v', 'libx264', '-crf', '20', '-maxrate', '8M', '-bufsize', '16M', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
               '-movflags', '+faststart', a.saida])
    capa = os.path.splitext(a.saida)[0] + '-capa.jpg'
    if os.path.exists(CAPA):
        Image.open(CAPA).convert('RGB').save(capa, quality=93)
    else:
        run(['-ss', '1.2', '-i', a.saida, '-frames:v', '1', '-q:v', '2', capa])
    print(f'ok {a.saida} {dur(a.saida):.2f} s; planos {[round(x, 2) for x in durs]}')


if __name__ == '__main__':
    main()
