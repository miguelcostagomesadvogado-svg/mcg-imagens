"""Reel «MITO OU LEI?» (formato novo, 5 dez. 2026). Sem música: o Dr. Miguel junta a música no editor do Instagram.

Uso: python3 modelos/reel-lei/gen.py peca.json   (a partir da raiz do repositório)

Estrutura (16 a 18 s, 1080x1920, 30 fps), sempre vídeo real com gradação de cor e movimento lento de câmara:
  1. GANCHO   — pergunta em serifa grande (Playfair), linhas a subir uma a uma, últimas palavras a dourado
  2. MITO     — «O que muita gente pensa»: a frase aparece e é riscada a dourado, com o selo MITO
  3. LEI      — «O que diz a lei»: a regra em linguagem simples (palavras-chave a dourado) e a fonte legal
  4. ATENÇÃO  — o cuidado a ter, com a fonte legal
  5. FECHO    — cartão «COMENTE» (reels/kit/marca.py) nos últimos 3 s
Sempre: botão «Seguir @mcg.advogado» em baixo à esquerda, etiqueta da série com a área e barra de progresso em 4 segmentos.

peca.json:
{
  "area": "PENAL",
  "planos": [ {"ficheiro": "videos/x.mp4", "inicio": 0.5, "x": 0.5, "luz": 1.0, "zoom": "in"}, ... ],   # 5 planos, um por bloco
  "tempos": [3.3, 3.5, 4.4, 2.7, 3.1],
  "gancho": ["Linha 1", "Linha 2", "*Linha 3 dourada*"],
  "mito": "Frase do erro comum.",
  "lei": "Regra com *palavras a dourado*.", "lei_fonte": "Código …, artigo …",
  "atencao": "O cuidado a ter.", "atencao_fonte": "Código …, artigo …",
  "pergunta": "Pergunta curta do apelo final?",
  "saida": "reels/lei/AAAA-MM-DD-slug.mp4"
}
x (0 a 1): ponto de corte horizontal nos planos deitados. espelho: true inverte o plano (para reaproveitar um trecho). luz: multiplicador de brilho (planos escuros: 1.15 a 1.35).
Fontes legais: só artigos confirmados no texto oficial no próprio dia (regra do Dr. Miguel).
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'reels', 'kit'))
import marca

W, H, FPS = 1080, 1920, 30
NAVY = (15, 31, 61); GOLD = (227, 193, 103); IVORY = (246, 241, 230); MIST = (185, 195, 220); BORDO = (122, 31, 43)
PF = os.path.join(AQUI, 'fonts', 'PlayfairDisplay[wght].ttf')
PFI = os.path.join(AQUI, 'fonts', 'PlayfairDisplay-Italic[wght].ttf')
INTER = '/usr/share/fonts/opentype/inter/'
X0, X1 = 72, 900            # coluna de texto (à direita ficam os ícones do Instagram)
FUNDO_MAX = 1400            # fim do texto; por baixo fica o botão «Seguir» (y 1428 a 1500) e depois a legenda do Instagram
SEGUIR_Y = 1428             # botão «Seguir» em baixo, à esquerda (pedido do Dr. Miguel, 5 dez. 2026)


def playfair(tam, peso='Bold', italico=False):
    f = ImageFont.truetype(PFI if italico else PF, tam)
    f.set_variation_by_axes([{'Regular': 400, 'Medium': 500, 'SemiBold': 600, 'Bold': 700, 'ExtraBold': 800, 'Black': 900}[peso]])
    return f


def inter(peso, tam):
    return ImageFont.truetype(INTER + {'b': 'Inter-Bold.otf', 's': 'Inter-SemiBold.otf', 'm': 'Inter-Medium.otf', 'x': 'Inter-ExtraBold.otf'}[peso], tam)


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


# ---------- texto ----------
def tokens(texto):
    """'abc *def ghi* jk' -> [('abc', False), ('def', True), ('ghi', True), ('jk', False)]"""
    out, ouro = [], False
    for w in texto.split():
        ini = w.startswith('*'); fim = '*' in (w[1:] if ini else w)
        if ini: ouro = True
        out.append((w.replace('*', ''), ouro))
        if fim: ouro = False
    return out


def partir(toks, fonte, larg):
    d = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    linhas, cur = [], []
    for t in toks:
        prova = ' '.join(w for w, _ in cur + [t])
        if cur and d.textlength(prova, font=fonte) > larg:
            linhas.append(cur); cur = [t]
        else:
            cur.append(t)
    linhas.append(cur)
    return linhas


def linha_img(linha, fonte, cor=IVORY, sombra=True):
    """Uma linha de texto (lista de tokens) numa imagem RGBA recortada, com sombra suave."""
    d = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    txt = ' '.join(w for w, _ in linha)
    asc, desc = fonte.getmetrics()
    lw = int(d.textlength(txt, font=fonte)) + 40; lh = asc + desc + 40
    im = Image.new('RGBA', (lw, lh), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    x = 20
    for w, ouro in linha:
        dd.text((x, 20), w, font=fonte, fill=(GOLD if ouro else cor) + (255,))
        x += dd.textlength(w + ' ', font=fonte)
    if sombra:
        a = im.split()[3].filter(ImageFilter.GaussianBlur(9))
        sh = Image.new('RGBA', im.size, (5, 12, 28, 0)); sh.putalpha(a.point(lambda v: int(v * 0.75)))
        sh.alpha_composite(im); im = sh
    return im


def bloco(texto, fonte, entre, larg=X1 - X0, cor=IVORY):
    linhas = partir(tokens(texto), fonte, larg)
    if len(linhas) > 1 and len(linhas[-1]) == 1:
        sys.exit(f'ERRO: palavra sozinha na última linha: {texto!r}. Reescreva ou encurte.')
    return [linha_img(l, fonte, cor) for l in linhas], entre


def etiqueta(txt, cor=GOLD, tam=30):
    f = inter('b', tam)
    d = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    sp = 5  # espaçamento entre letras
    lw = int(sum(d.textlength(c, font=f) + sp for c in txt)) + 4
    im = Image.new('RGBA', (lw + 20, tam + 26), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    x = 10
    for c in txt:
        dd.text((x, 10), c, font=f, fill=cor + (255,)); x += dd.textlength(c, font=f) + sp
    return im


def selo_mito():
    f = inter('x', 34); txt = 'MITO'
    d = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    lw = int(d.textlength(txt, font=f)) + 4 * 6
    im = Image.new('RGBA', (lw + 56, 70), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((0, 0, lw + 55, 69), radius=8, fill=BORDO + (255,), outline=GOLD + (255,), width=3)
    x = 28
    for c in txt:
        dd.text((x, 35), c, font=f, fill=GOLD + (255,), anchor='lm'); x += dd.textlength(c, font=f) + 6
    return im


# ---------- vídeo ----------
def ler_plano(p, dur):
    """Devolve n fotogramas (numpy uint8) já em 9:16 e com 12% de margem para o movimento de câmara."""
    BW, BH = 1210, 2151
    n = int(round(dur * FPS))
    info = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height',
                           '-of', 'csv=p=0', p['ficheiro']], capture_output=True, text=True).stdout.split(',')
    iw, ih = int(info[0]), int(info[1])
    if iw * 16 > ih * 9:   # deitado: corta uma janela vertical
        cw = ih * 9 / 16
        cx = max(0, min(iw - cw, p.get('x', 0.5) * iw - cw / 2))
        crop = f'crop={int(cw)}:{ih}:{int(cx)}:0,'
    else:
        ch = iw * 16 / 9
        crop = f'crop={iw}:{int(ch)}:0:{int((ih - ch) / 2)},' if ih > ch + 2 else ''
    vf = f'fps={FPS},{crop}scale={BW}:{BH}:flags=lanczos' + (',hflip' if p.get('espelho') else '')
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(p.get('inicio', 0)), '-i', p['ficheiro'], '-t', str(dur + 0.5),
           '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    raw = subprocess.run(cmd, capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8)
    k = len(fr) // (BW * BH * 3)
    if k < n * 0.9:
        sys.exit(f'ERRO: o plano {p["ficheiro"]} só tem {k / FPS:.1f} s a partir de {p.get("inicio", 0)} s (precisa de {dur} s)')
    fr = fr[:k * BW * BH * 3].reshape(k, BH, BW, 3)
    return [fr[min(i, k - 1)] for i in range(n)]


_yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
_xx = np.linspace(-1, 1, W, dtype=np.float32)[None, :]
GRAD = np.clip((_yy - 0.38) / 0.40, 0, 1) ** 1.3 * 0.88          # navy por baixo do texto
GRAD = np.maximum(GRAD, np.clip((0.19 - _yy) / 0.19, 0, 1) * 0.55)   # e um pouco no topo (botão e etiqueta)
VIG = 1 - 0.28 * (np.abs(_xx) ** 2.2) * np.ones_like(_yy)
NAVYF = np.array(NAVY, np.float32) / 255


def gradacao(a, luz):
    f = a.astype(np.float32) / 255 * luz
    lum = f @ np.array([0.299, 0.587, 0.114], np.float32)
    f = f * 0.86 + lum[..., None] * 0.14                                  # dessatura um pouco
    f = f + (NAVYF - f) * (0.22 * (1 - lum[..., None]) ** 2)            # sombras para o navy
    f = (f - 0.5) * 1.06 + 0.5                                           # contraste
    f = f * VIG[..., None]
    f = f * (1 - GRAD[..., None]) + NAVYF * GRAD[..., None]
    return np.clip(f * 255, 0, 255).astype(np.uint8)


def camara(a, prog, modo):
    """Movimento lento: 'in' aproxima, 'out' afasta. prog 0..1 ao longo do plano."""
    BH, BW = a.shape[:2]
    e = prog * prog * (3 - 2 * prog) * 0.6 + prog * 0.4
    z = e if modo == 'in' else 1 - e
    cw = BW - (BW - W) * z; ch = cw * H / W
    x0 = (BW - cw) / 2; y0 = (BH - ch) / 2
    im = Image.fromarray(a)
    return np.asarray(im.transform((W, H), Image.Transform.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.Resampling.BICUBIC))


# ---------- composição ----------
def main(caminho):
    p = json.load(open(caminho, encoding='utf-8'))
    tempos = p['tempos']; total = sum(tempos)
    if not 15 <= total <= 18:
        sys.exit(f'ERRO: duração {total:.1f} s (tem de ficar entre 15 e 18 s)')
    if len(p['planos']) != 5 or len(tempos) != 5:
        sys.exit('ERRO: são precisos 5 planos e 5 tempos (gancho, 3 blocos, fecho)')
    PASSOS = bool(p.get('passos'))
    if PASSOS and len(p['passos']) != 6:
        sys.exit('ERRO: no modo «Como trabalhamos» são precisos 6 passos [título, subtítulo]')
    lim = [0]
    for t in tempos: lim.append(lim[-1] + t)

    # camadas fixas
    fixa = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    marca.botao_seguir(fixa, 40, SEGUIR_Y)
    serie = etiqueta(p.get('serie', 'COMO TRABALHAMOS' if PASSOS else 'MITO OU LEI?')); area = etiqueta('· ' + p['area'].upper(), IVORY)
    fixa.alpha_composite(serie, (32, 222)); fixa.alpha_composite(area, (32 + serie.width - 16, 222))
    fecho = Image.open(marca.comentarios(p['pergunta'], '/tmp/_fecho_' + os.path.basename(p['saida']) + '.png', topo=880, fundo_max=1240)).convert('RGBA')

    # blocos de texto
    fg = playfair(88, 'Bold')
    gancho = [linha_img(tokens(l), fg) for l in p['gancho']]
    if any(g.width - 40 > X1 - X0 + 40 for g in gancho):
        sys.exit('ERRO: uma linha do gancho é larga demais; encurte-a')
    if PASSOS:
        fpt = playfair(58, 'SemiBold'); fps_ = inter('m', 33)
        passos = []
        for k, (tit, sub) in enumerate(p['passos']):
            num = Image.new('RGBA', (84, 84), (0, 0, 0, 0)); dn = ImageDraw.Draw(num)
            dn.ellipse((2, 2, 81, 81), fill=NAVY + (210,), outline=GOLD + (255,), width=4)
            dn.text((42, 42), str(k + 1), font=inter('b', 38), fill=GOLD + (255,), anchor='mm')
            ti = linha_img(tokens(tit), fpt); su = linha_img([(sub, False)], fps_, MIST)
            if ti.width - 40 > X1 - X0 - 100 or su.width - 40 > X1 - X0 - 100:
                sys.exit(f'ERRO: o passo {k + 1} é largo demais: {tit!r} / {sub!r}')
            passos.append((num, ti, su))
        lab_p = etiqueta(p.get('titulo_passos', 'COMO FUNCIONA'))
        p.setdefault('mito', 'x'); p.setdefault('lei', 'x y'); p.setdefault('atencao', 'x y')
        p.setdefault('lei_fonte', ''); p.setdefault('atencao_fonte', '')
    fm = playfair(66, 'SemiBold', italico=True)
    mito, e_m = bloco('«' + p['mito'] + '»', fm, 84)
    fl = playfair(62, 'SemiBold')
    lei, e_l = bloco(p['lei'], fl, 80)
    fa = playfair(62, 'SemiBold')
    aten, e_a = bloco(p['atencao'], fa, 80)
    ff = inter('m', 28)
    fonte_lei = linha_img([(p['lei_fonte'], False)], ff, MIST, sombra=True)
    fonte_aten = linha_img([(p['atencao_fonte'], False)], ff, MIST, sombra=True)
    lab = {1: etiqueta('O QUE MUITA GENTE PENSA'), 2: etiqueta('O QUE DIZ A LEI'), 3: etiqueta('ATENÇÃO')}
    smito = selo_mito()

    def coluna(linhas, entre, topo_extra=0, rodape=None):
        """Posições y para que o bloco acabe acima de FUNDO_MAX."""
        alt = entre * len(linhas) + (rodape if isinstance(rodape, int) else 70 if rodape is not None else 0)
        y0 = FUNDO_MAX - alt - 20 + topo_extra
        return y0

    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=48000',
                            '-map', '0:v', '-map', '1:a', '-shortest', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', p['saida']],
                           stdin=subprocess.PIPE)
    for b, (pl, dur) in enumerate(zip(p['planos'], tempos)):
        quadros = ler_plano(pl, dur)
        n = len(quadros)
        for i, q in enumerate(quadros):
            t = i / FPS                      # tempo dentro do bloco
            T = lim[b] + t                   # tempo total
            img = gradacao(camara(q, i / max(1, n - 1), pl.get('zoom', 'in' if b % 2 == 0 else 'out')), pl.get('luz', 1.0))
            fr = Image.fromarray(img).convert('RGBA')
            fr.alpha_composite(fixa)
            d = ImageDraw.Draw(fr)
            # barra de progresso (4 segmentos: gancho, mito, lei, atenção)
            seg_w = (X1 - X0 - 3 * 12) / 4
            for s in range(4):
                sx = X0 - 40 + s * (seg_w + 12); sy = 296
                d.rounded_rectangle((sx, sy, sx + seg_w, sy + 6), radius=3, fill=(255, 255, 255, 70))
                prog = 1.0 if (s < b or b == 4) else (t / dur if s == b else 0.0)
                if prog > 0:
                    d.rounded_rectangle((sx, sy, sx + max(6, seg_w * prog), sy + 6), radius=3, fill=GOLD + (255,))
            sai = ease((t - (dur - 0.22)) / 0.22) if b < 4 else 0.0   # saída rápida antes do corte
            if b == 0:
                y = coluna(gancho, 112)
                fio = ease(t / 0.5)
                d.rectangle((X0, y - 34, X0 + 150 * fio, y - 28), fill=GOLD + (int(255 * (1 - sai)),))
                for k, g in enumerate(gancho):
                    e = ease((t - 0.10 - 0.16 * k) / 0.45)
                    if e <= 0: continue
                    al = e * (1 - sai)
                    gi = g.copy(); gi.putalpha(gi.split()[3].point(lambda v, al=al: int(v * al)))
                    fr.alpha_composite(gi, (X0 - 20, int(y - 20 + k * 112 + (1 - e) * 46)))
            elif b in (1, 2, 3) and PASSOS:
                y = FUNDO_MAX - 2 * 170 - 10
                el = ease(t / 0.35)
                li = lab_p.copy(); li.putalpha(li.split()[3].point(lambda v, a=el * (1 - sai): int(v * a)))
                fr.alpha_composite(li, (X0 - 10, int(y - 74 + (1 - el) * 20)))
                for j in range(2):
                    num, ti, su = passos[(b - 1) * 2 + j]
                    e = ease((t - 0.15 - 0.45 * j) / 0.45)
                    if e <= 0: continue
                    al = e * (1 - sai); yy = int(y + j * 170 + (1 - e) * 40)
                    for im_, xy in ((num, (X0 - 6, yy + 4)), (ti, (X0 + 92, yy - 20)), (su, (X0 + 94, yy + 62))):
                        c = im_.copy(); c.putalpha(c.split()[3].point(lambda v, al=al: int(v * al)))
                        fr.alpha_composite(c, xy)
            elif b in (1, 2, 3):
                linhas, entre, rod = {1: (mito, e_m, None), 2: (lei, e_l, fonte_lei), 3: (aten, e_a, fonte_aten)}[b]
                y = coluna(linhas, entre, rodape=(smito.height + 26) if b == 1 else rod)
                el = ease(t / 0.35)
                li = lab[b].copy(); li.putalpha(li.split()[3].point(lambda v, a=el * (1 - sai): int(v * a)))
                fr.alpha_composite(li, (X0 - 10, int(y - 74 + (1 - el) * 20)))
                for k, g in enumerate(linhas):
                    e = ease((t - 0.18 - 0.12 * k) / 0.42)
                    if e <= 0: continue
                    al = e * (1 - sai)
                    if b == 1 and t > 1.3:  # a frase do mito escurece quando é riscada
                        al *= 1 - 0.38 * ease((t - 1.3) / 0.5)
                    gi = g.copy(); gi.putalpha(gi.split()[3].point(lambda v, al=al: int(v * al)))
                    fr.alpha_composite(gi, (X0 - 20, int(y - 20 + k * entre + (1 - e) * 36)))
                d = ImageDraw.Draw(fr)
                if b == 1:  # risco dourado, linha a linha, e selo MITO
                    for k, g in enumerate(linhas):
                        r = ease((t - 1.15 - 0.18 * k) / 0.32)
                        if r <= 0: continue
                        ym = y + k * entre + int(entre * 0.48)
                        d.rectangle((X0 - 6, ym, X0 - 6 + (g.width - 30) * r, ym + 7), fill=GOLD + (int(255 * (1 - sai)),))
                    s = ease((t - 1.75) / 0.25)
                    if s > 0:
                        sm = smito.resize((max(1, int(smito.width * (1.25 - 0.25 * s))), max(1, int(smito.height * (1.25 - 0.25 * s)))))
                        sm.putalpha(sm.split()[3].point(lambda v, a=s * (1 - sai): int(v * a)))
                        fr.alpha_composite(sm, (X0, int(y + len(linhas) * entre + 18)))
                if rod is not None:
                    er = ease((t - 0.9) / 0.4)
                    if er > 0:
                        ri = rod.copy(); ri.putalpha(ri.split()[3].point(lambda v, a=er * (1 - sai): int(v * a)))
                        fr.alpha_composite(ri, (X0 - 20, int(y + len(linhas) * entre + 4)))
            else:  # fecho
                ef = ease(t / 0.35)
                fi = fecho.copy(); fi.putalpha(fi.split()[3].point(lambda v, a=ef: int(v * a)))
                fr.alpha_composite(fi, (0, int((1 - ef) * 30)))
            enc.stdin.write(np.asarray(fr.convert('RGB')).tobytes())
        print(f'bloco {b + 1}: {n} fotogramas')
    enc.stdin.close(); enc.wait()
    if enc.returncode:
        sys.exit('ERRO no ffmpeg ao gravar')
    verificar(p['saida'], total, lim)


def verificar(saida, total, lim):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', saida],
                               capture_output=True, text=True).stdout)
    err = subprocess.run(['ffmpeg', '-v', 'error', '-i', saida, '-f', 'null', '-'], capture_output=True, text=True).stderr.strip()
    momentos = [0.25, lim[0] + 2.6, lim[1] + 2.6, lim[2] + 3.6, lim[3] + 2.2, total - 0.3]
    fotos = []
    for k, m in enumerate(momentos):
        f = f'/tmp/_lei_{os.path.basename(saida)}_{k}.png'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{m:.2f}', '-i', saida, '-frames:v', '1', '-vf', 'scale=360:640', f])
        fotos.append(Image.open(f))
    folha = Image.new('RGB', (360 * len(fotos), 640))
    for k, f in enumerate(fotos): folha.paste(f, (360 * k, 0))
    folha.save(saida + '.jpg', quality=88)
    ok = abs(dur - total) < 0.25 and not err
    print(f'duração {dur:.2f} s | erros: {err or "nenhum"} | folha {saida}.jpg | verificação: {"OK" if ok else "FALHOU"}')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
