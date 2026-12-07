"""Elementos OBRIGATÓRIOS de todos os Reels da MCG (regra do Dr. Miguel, 1 e 2 dez. 2026):
1. botão «Seguir» com o perfil (fotografia + @mcg.advogado) dentro do vídeo, do princípio ao fim;
2. apelo final aos comentários (uma pergunta fácil de responder + «Responda nos comentários»).

Uso como módulo (reel-auto/gen.py, reels-pesquisa/gen.py):
  seguir(saida.png)                       -> camada 1080x1920 com o botão no canto inferior esquerdo (y 1450)
  botao_seguir(im, x, y, estilo)          -> desenha o botão numa imagem RGBA (estilos: 'pilula', 'so_botao', 'so_botao_ig')
  comentarios(pergunta, saida.png)        -> camada 1080x1920 com o cartão final (no lugar da caixa do gancho)
Uso na linha de comandos (render.sh dos Reels de bom dia):
  python3 marca.py seguir /tmp/seguir.png
  python3 marca.py comentarios "Pergunta curta?" /tmp/fecho.png
Estatuto da OA: o apelo é a comentar ou a seguir, nunca a contactar o escritório.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
NAVY = (14, 32, 64); GOLD = (201, 162, 77); WHITE = (255, 255, 255)
INTER = '/usr/share/fonts/opentype/inter/'
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PERFIL = '@mcg.advogado'


def _f(peso, tam):
    return ImageFont.truetype(INTER + {'b': 'Inter-Bold.otf', 'x': 'Inter-ExtraBold.otf', 's': 'Inter-SemiBold.otf'}[peso], tam)


def avatar(tam):
    """Fotografia de perfil (a mesma das redes: fotos/miguel-cover.jpg), em círculo com aro dourado. Manter igual ao perfil (Dr. Miguel, 3 dez. 2026)."""
    im = Image.open(os.path.join(REPO, 'fotos', 'miguel-cover.jpg')).convert('RGB').crop((530, 20, 1080, 570))
    g = 4 * tam
    im = im.resize((g, g), Image.LANCZOS).convert('RGBA')
    mk = Image.new('L', (g, g), 0); ImageDraw.Draw(mk).ellipse((0, 0, g - 1, g - 1), fill=255); im.putalpha(mk)
    aro = Image.new('RGBA', (g, g), (0, 0, 0, 0))
    ImageDraw.Draw(aro).ellipse((6, 6, g - 7, g - 7), outline=GOLD + (255,), width=14)
    im.alpha_composite(aro)
    return im.resize((tam, tam), Image.LANCZOS)


def botao_seguir(im, x, y, estilo='pilula'):
    """Desenha o botão em (x, y) e devolve a largura. Altura fixa: 72 px."""
    d = ImageDraw.Draw(im)
    fb = _f('b', 30)
    lb = d.textlength('Seguir', font=fb) + 56
    if estilo in ('so_botao', 'so_botao_ig'):
        cor, txt = ((0, 149, 246), WHITE) if estilo == 'so_botao_ig' else (GOLD, NAVY)
        d.rounded_rectangle((x, y + 6, x + lb, y + 66), radius=16, fill=cor + (255,))
        d.text((x + lb / 2, y + 36), 'Seguir', font=fb, fill=txt, anchor='mm')
        return lb
    fn = _f('b', 31)
    ln = d.textlength(PERFIL, font=fn)
    larg = 6 + 60 + 14 + ln + 18 + lb + 8
    d.rounded_rectangle((x, y, x + larg, y + 72), radius=36, fill=NAVY + (235,), outline=GOLD + (255,), width=3)
    im.alpha_composite(avatar(60), (round(x + 6), round(y + 6)))
    d = ImageDraw.Draw(im)
    d.text((x + 80, y + 36), PERFIL, font=fn, fill=WHITE, anchor='lm')
    bx = x + 80 + ln + 18
    d.rounded_rectangle((bx, y + 9, bx + lb, y + 63), radius=27, fill=GOLD + (255,))
    d.text((bx + lb / 2, y + 36), 'Seguir', font=fb, fill=NAVY, anchor='mm')
    return larg


def seguir(saida, x=40, y=1450):  # em baixo à esquerda, por baixo do gancho e acima da zona da legenda do Instagram (Dr. Miguel, 7 dez. 2026; antes y=213, em cima)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    larg = botao_seguir(im, x, y)
    if x + larg > 570:  # tem de caber à esquerda do ícone «Ligue o som» (começa em x 581 nos Reels de bom dia)
        sys.exit(f'ERRO: o botão Seguir ficou largo demais ({x + larg} px)')
    im.save(saida)
    return saida


def _balao(d, x, y, cor):
    """Ícone de comentário (balão) com 44 px de altura."""
    d.rounded_rectangle((x, y, x + 50, y + 36), radius=12, fill=cor)
    d.polygon([(x + 10, y + 34), (x + 10, y + 48), (x + 26, y + 34)], fill=cor)
    for i in range(3):
        d.ellipse((x + 11 + i * 11, y + 14, x + 18 + i * 11, y + 21), fill=NAVY)


def _partir(d, texto, fonte, larg):
    linhas, cur = [], ''
    for w in texto.split():
        t = (cur + ' ' + w).strip()
        if cur and d.textlength(t, font=fonte) > larg:
            linhas.append(cur); cur = w
        else:
            cur = t
    linhas.append(cur)
    return linhas


def cartao_comentarios(pergunta, x0=70, x1=920, topo=960, fundo_max=1308, pilula='Responda nos comentários'):
    """Cartão final: etiqueta «COMENTE», a pergunta e a pílula dourada «Responda nos comentários»."""
    pergunta = ' '.join(pergunta.split())
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pad = 40; tw = x1 - x0 - 2 * pad
    for tam, entre in ((54, 66), (50, 62), (46, 57), (42, 52)):
        f = _f('x', tam); linhas = _partir(d, pergunta, f, tw)
        fundo = topo + pad + 62 + entre * len(linhas) + pad - 12
        if len(linhas) <= 3 and fundo <= fundo_max and not (len(linhas) > 1 and len(linhas[-1].split()) == 1):
            break
    else:
        sys.exit(f'ERRO: a pergunta final não cabe no cartão ({linhas}). Encurte-a (até ~60 caracteres, sem palavra sozinha na última linha).')
    d.rounded_rectangle((x0, topo, x1, fundo), radius=22, fill=NAVY + (225,), outline=GOLD + (255,), width=3)
    _balao(d, x0 + pad, topo + pad - 8, GOLD + (255,))
    d.text((x0 + pad + 66, topo + pad - 6), 'COMENTE', font=_f('b', 32), fill=GOLD)
    y = topo + pad + 62
    for ln in linhas:
        d.text((x0 + pad, y), ln, font=f, fill=WHITE); y += entre
    # pílula dourada, logo abaixo do cartão
    fp = _f('b', 36); txt = pilula
    lp = d.textlength(txt, font=fp); py = fundo + 18
    d.rounded_rectangle((x0, py, x0 + lp + 126, py + 76), radius=38, fill=GOLD + (255,))
    d.text((x0 + 36, py + 38), txt, font=fp, fill=NAVY, anchor='lm')
    ax = x0 + lp + 80
    d.line((ax, py + 20, ax, py + 50), fill=NAVY, width=7)
    d.polygon([(ax - 15, py + 42), (ax + 15, py + 42), (ax, py + 60)], fill=NAVY)
    return im, linhas, py + 76


def guia_ativo(palavra):
    """Devolve o guia de guias/guias.json com esta palavra-chave, se estiver ATIVO (aprovado pelo Dr. Miguel e publicado)."""
    import json
    for g in json.load(open(os.path.join(REPO, 'guias', 'guias.json'), encoding='utf-8')):
        if g['palavra'].upper() == palavra.upper() and g.get('ativo'):
            return g
    sys.exit(f'ERRO: o guia «{palavra}» não existe ou ainda não está ativo em guias/guias.json. Use antes o campo "pergunta".')


def comentarios_guia(palavra, saida, **k):
    """Fecho com palavra-chave: quem a comentar recebe o guia sozinho (publicar/publicar.py, enviar_guia)."""
    g = guia_ativo(palavra)
    return comentarios(f'Escreva «{g["palavra"]}» e receba o guia', saida, pilula='Escreva nos comentários', **k)


def comentarios(pergunta, saida, **k):
    im, linhas, fim = cartao_comentarios(pergunta, **k)
    im.save(saida)
    print('pergunta final', linhas, 'fundo', fim)
    return saida


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'seguir':
        seguir(sys.argv[2])
    elif len(sys.argv) >= 4 and sys.argv[1] == 'comentarios':
        comentarios(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
