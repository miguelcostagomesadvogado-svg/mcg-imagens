#!/usr/bin/env python3
"""Filme de Bom Ano 2027 da MCG: cenas reais, narração gravada pelo Dr. Miguel e frase final com o avatar.

Uso:
  python3 reels/avatar/reel_bom_ano_2027.py SAIDA.mp4 [--narracao narracao.wav] [--avatar RENDER.mp4] [--musica M.wav]
          [--tempos 3.8,3.0,4.4,3.6,4.4,3.3,2.3] [--sem-cartao]

Sem --narracao nem --avatar sai a pré-montagem: tempos estimados, fotografia no lugar do avatar e só música.
Regras (Dr. Miguel, 30 dez. 2026): filme com as pessoas como protagonistas; o Dr. Miguel só aparece no fim;
o apelo «comenta BOM ANO» não é dito, fica no cartão final; acaba com a voz; sem ecrã preto; botão «Seguir»
em baixo à esquerda; música original da MCG 11 dB abaixo da voz.
"""
import argparse, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'reels', 'kit'))
import marca  # noqa: E402

W, H, FPS = 1080, 1920, 25
NAVY, GOLD, WHITE = marca.NAVY, marca.GOLD, marca.WHITE
FT = os.path.join(REPO, 'reels', 'kit', 'fontes', 'LibreCaslonText-%s.ttf')
XF = 0.24  # fusão entre planos, em segundos

# Frases (duas linhas no ecrã). As cinco primeiras são narração sobre as cenas; as duas últimas são do avatar.
FRASES = [
    ('Em 2027, desejo-te', 'que não precises de mim.'),
    ('Que voltes sempre a casa', 'em segurança.'),
    ('Que o teu trabalho seja valorizado', 'e os teus direitos respeitados.'),
    ('Que tenhas saúde', 'e tempo para quem amas.'),
    ('Que tenhas mais motivos para celebrar', 'do que problemas para resolver.'),
    ('Mas, se um dia precisares de mim,', 'que vás a tempo.'),
    ('Bom ano', 'para ti e para os teus.'),
]
# Planos de cada frase: (id do Mixkit, início no original em s, peso, margem esquerda do corte 0..0.68, brilho)
PLANOS = [
    [('25145', 1.0, 1.0, 0.22, 0.0)],
    [('8729', 5.8, 1.0, 0.40, 0.0)],
    [('1436', 2.0, 1.0, 0.20, 0.0), ('47755', 3.0, 1.0, 0.55, 0.02), ('5559', 6.0, 1.0, 0.27, -0.07)],
    [('33784', 9.6, 1.0, 0.30, -0.03), ('35982', 6.2, 1.05, 0.40, -0.02)],
    [('46415', 3.9, 0.75, 0.36, 0.0), ('6472', 5.6, 1.25, 0.52, 0.04)],
]
TEMPOS = [3.8, 3.0, 4.4, 3.6, 4.4, 3.3, 2.3]  # estimativa; com a voz, medem-se na gravação
FOTO_FINAL = os.path.join(REPO, 'fotos', 'miguel-oficial-retrato.jpg')  # só na pré-montagem
GRADE = ('eq=contrast=1.06:saturation=0.86:gamma=0.97:brightness={b},'
         'colorbalance=rs=-0.02:bs=0.04:rm=0.03:bm=-0.02:rh=0.04:bh=-0.05,'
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


def texto(linhas, saida, tam=62, centro=1262, dourada=1, extra=None):
    """Frase em duas linhas, serifada, com sombra suave; a linha `dourada` vai em itálico dourado."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); som = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); ds = ImageDraw.Draw(som)
    esp = int(tam * 1.34); y = centro - esp * (len(linhas) - 1) // 2
    for i, t in enumerate(linhas):
        f = ImageFont.truetype(FT % ('400-italic' if i == dourada else '400-normal'), tam)
        while f.getlength(t) > W - 110:
            tam2 = f.size - 2; f = ImageFont.truetype(f.path, tam2)
        ds.text((W / 2, y + 3), t, font=f, fill=(0, 0, 0, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0, 255))
        d.text((W / 2, y), t, font=f, fill=(GOLD if i == dourada else WHITE) + (255,), anchor='mm')
        y += esp
    if extra:
        extra(d)
    larga = som.filter(ImageFilter.GaussianBlur(24)); justa = som.filter(ImageFilter.GaussianBlur(6))
    out = Image.alpha_composite(larga, larga); out = Image.alpha_composite(out, larga); out = Image.alpha_composite(out, justa)
    out = Image.alpha_composite(out, justa); out = Image.alpha_composite(out, im); out.save(saida)


def gradiente(saida):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = g.load()
    for y in range(H):
        a = 0
        if y > 1020:
            a = int(150 * ((y - 1020) / (H - 1020)) ** 1.15)
        elif y < 160:
            a = int(45 * (1 - y / 160))
        if a:
            for x in range(W):
                px[x, y] = (6, 14, 30, a)
    g.save(saida)


def cartao(saida):
    """Cartão final: a prenda e a palavra. Aparece durante as últimas palavras."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = 96, W - 96, 1196, 1396
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=NAVY + (238,), outline=GOLD + (255,), width=3)
    d.text((W / 2, y0 + 66), '«Ainda vou a tempo?»', font=ImageFont.truetype(FT % '400-italic', 56), fill=GOLD + (255,), anchor='mm')
    d.text((W / 2, y0 + 142), 'Comenta BOM ANO e recebe o acesso', font=marca._f('s', 36), fill=WHITE + (255,), anchor='mm')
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
    ap.add_argument('--tempos'); ap.add_argument('--sem-cartao', action='store_true')
    a = ap.parse_args()
    T = [float(x) for x in a.tempos.split(',')] if a.tempos else TEMPOS
    assert len(T) == 7, 'são 7 tempos: 5 frases de narração e 2 do avatar'
    tmp = tempfile.mkdtemp(); clips = []; durs = []
    # 1) planos das cenas
    for fi, grupo in enumerate(PLANOS):
        soma = sum(p[2] for p in grupo)
        for idn, ini, peso, esq, br in grupo:
            d = T[fi] * peso / soma; out = os.path.join(tmp, f'p{len(clips):02d}.mp4')
            plano(idn, ini, d + XF, esq, br, out); clips.append(out); durs.append(d)
    # 2) fecho: avatar (ou fotografia, na pré-montagem)
    dfim = T[5] + T[6]; fim = os.path.join(tmp, 'fim.mp4')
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
    # 4) camadas: gradiente, frases, nome, cartão, seguir, nota de IA
    cam = []  # (png, início, fim)
    g = os.path.join(tmp, 'grad.png'); gradiente(g); cam.append((g, None, None))
    t0 = 0.0
    for i, fr in enumerate(FRASES):
        p = os.path.join(tmp, f'f{i}.png')
        if i == 0:
            texto(fr, p, tam=70)
        elif i == 6:
            texto(fr, p, tam=64, centro=1040 if not a.sem_cartao else 1262)
        else:
            texto(fr, p)
        cam.append((p, t0 + (0.0 if i == 0 else 0.12), t0 + T[i] - 0.05)); t0 += T[i]
    tf = sum(T[:5])
    n = os.path.join(tmp, 'nome.png'); nome(n); cam.append((n, tf + 0.3, tf + T[5] - 0.05))
    if not a.sem_cartao:
        c = os.path.join(tmp, 'cartao.png'); cartao(c); cam.append((c, tf + T[5] + 0.1, None))
    s = os.path.join(tmp, 'seguir.png'); marca.seguir(s); cam.append((s, None, None))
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
