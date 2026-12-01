"""Caixa do gancho dos Reels automáticos (mesmo padrão dos Reels de bom dia, com selo configurável).
Uso como módulo: desenhar(texto, n_dourado, tamanho, entrelinha, selo, saida) -> (linhas, espaços, fundo)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
NAVY = (14, 32, 64); GOLD = (201, 162, 77); WHITE = (255, 255, 255)
XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
SB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
X0, X1, PAD = 70, 920, 40
TW = X1 - X0 - 2 * PAD
TOPO = 960


def desenhar(texto, ndour, tam, entre, selo, saida):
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
    im.save(saida)
    return [' '.join(t for t, _ in l) for l in linhas], gaps, fundo
