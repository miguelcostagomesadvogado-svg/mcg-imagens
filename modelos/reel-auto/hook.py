"""Caixa do gancho dos Reels automáticos (mesmo padrão dos Reels de bom dia, com selo configurável).
Uso como módulo: desenhar(texto, n_dourado, tamanho, entrelinha, selo, saida[, traducao, rotulo]) -> (linhas, espaços, fundo)
traducao (opcional): legenda do gancho em inglês ou francês, por cima da caixa, com o rótulo EN ou FR.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
NAVY = (14, 32, 64); GOLD = (201, 162, 77); WHITE = (255, 255, 255)
XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
SB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
X0, X1, PAD = 70, 920, 40
TW = X1 - X0 - 2 * PAD
TOPO = 960


def traduzir(d, texto, rotulo):
    """Legenda traduzida (EN/FR) por cima da caixa do gancho (agenda/LINGUAS.md, 11 dez. 2026).
    Até 2 linhas, Inter SemiBold 40, numa caixa navy mais clara; termina 18 px acima da caixa do gancho."""
    f = ImageFont.truetype(SB, 40); fr = ImageFont.truetype(XB, 26)
    larg = X1 - X0 - 2 * PAD - 80
    linhas, cur = [], ''
    for w in texto.split():
        t = (cur + ' ' + w).strip()
        if cur and d.textlength(t, font=f) > larg:
            linhas.append(cur); cur = w
        else:
            cur = t
    linhas.append(cur)
    if len(linhas) > 2:
        raise ValueError(f'tradução demasiado longa ({len(linhas)} linhas, máximo 2): encurte-a')
    alt = 26 + 52 * len(linhas) + 18
    fundo = TOPO - 18; topo = fundo - alt
    d.rounded_rectangle((X0, topo, X1, fundo), radius=18, fill=(23, 45, 94, 225))
    d.rounded_rectangle((X0 + PAD - 10, topo + 24, X0 + PAD + 52, topo + 62), radius=8, fill=GOLD)
    d.text((X0 + PAD + 21, topo + 43), rotulo, font=fr, fill=NAVY, anchor='mm')
    y = topo + 20
    for ln in linhas:
        d.text((X0 + PAD + 80, y), ln, font=f, fill=WHITE); y += 52
    return topo


def desenhar(texto, ndour, tam, entre, selo, saida, traducao=None, rotulo='EN'):
    ws = texto.split()
    hook = [(w, WHITE) for w in ws[:-ndour]] + [(w, GOLD) for w in ws[-ndour:]] if ndour else [(w, WHITE) for w in ws]
    f = ImageFont.truetype(XB, tam); fb = ImageFont.truetype(SB, 30)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    linhas, cur = [], []
    for w in hook:
        t = ' '.join(x[0] for x in cur + [w])
        if cur and d.textlength(t, font=f) > TW:
            linhas.append(cur); cur = [w]
        else:
            cur.append(w)
    linhas.append(cur)
    yend = TOPO + PAD + 48 + entre * len(linhas)
    fundo = yend + PAD - 8
    d.rounded_rectangle((X0, TOPO, X1, fundo), radius=22, fill=NAVY + (215,))
    d.rectangle((X0 + PAD, TOPO + PAD + 34, X0 + PAD + 90, TOPO + PAD + 38), fill=GOLD)
    d.text((X0 + PAD, TOPO + PAD - 6), selo, font=fb, fill=GOLD)
    y, gaps = TOPO + PAD + 48, []
    for i, ln in enumerate(linhas):
        x = X0 + PAD
        if i < len(linhas) - 1 and len(ln) > 1:
            tot = sum(d.textlength(t, font=f) for t, _ in ln)
            gap = (TW - tot) / (len(ln) - 1); gaps.append(round(gap))
        else:
            gap = d.textlength(' ', font=f)
        for t, c in ln:
            d.text((x, y), t, font=f, fill=c); x += d.textlength(t, font=f) + gap
        y += entre
    if traducao:
        traduzir(d, traducao, rotulo)
    im.save(saida)
    return [' '.join(t for t, _ in l) for l in linhas], gaps, fundo
