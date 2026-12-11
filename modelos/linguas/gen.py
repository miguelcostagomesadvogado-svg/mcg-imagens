"""Carrosséis em inglês (EN) e francês (FR) da MCG — ver agenda/LINGUAS.md.

Uso: python3 modelos/linguas/gen.py <peca.py> [diapositivo ...]
<peca.py> define: DIA ('AAAA-MM-DD'), HORA ('1600'), LINGUA ('en' ou 'fr'), AREA (texto da barra de cima)
e SLIDES (lista de 6 strings HTML; use photo(), deco_casa(), deco_mapa(), COM[LINGUA], CONTACT_L[LINGUA]).
Reaproveita o estilo dos carrosséis diários (modelos/dia-2026-11-22 e dia-2026-11-23): navy, dourado, Archivo Black.
Escreve AAAA-MM-DD/HHMM-carrossel-N.jpg na raiz do repositório.
"""
import os, sys
from playwright.sync_api import sync_playwright
from PIL import Image

M = '/home/claude/mcg-imagens/modelos/'
_s = open(M + 'dia-2026-11-22/gen.py').read()
exec(_s[:_s.index('P={}')])
_s23 = open(M + 'dia-2026-11-23/gen.py').read()
exec(_s23[_s23.index('XM="""'):_s23.index("BA='")])

CONTACT_L = {
    'en': '<div class="contact"><b>Miguel Costa Gomes</b> · Lawyer in Portugal (Advogado) · C.P. 11209P<br>miguelcostagomes-11209P@adv.oa.pt · +351 960 225 890</div>',
    'fr': '<div class="contact"><b>Miguel Costa Gomes</b> · Avocat au Portugal (Advogado) · C.P. 11209P<br>miguelcostagomes-11209P@adv.oa.pt · +351 960 225 890</div>',
}
COM = {
    'en': '<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comment:</b> {}</div>',
    'fr': '<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Commentez :</b> {}</div>',
}
SELO = {'en': 'IN ENGLISH', 'fr': 'EN FRANÇAIS'}


def deco_casa(op=1):
    """Contorno de casa de granito com telhado (fundo dos diapositivos de texto, temas de casa/herança)."""
    b = ('<polyline points="120,1180 120,980 330,840 540,980 540,1180" fill="none" stroke="#e3c167" stroke-width="4"/>'
         '<rect x="290" y="1060" width="80" height="120" fill="none" stroke="#e3c167" stroke-width="3"/>'
         '<rect x="170" y="1010" width="70" height="60" fill="none" stroke="#9fd8ff" stroke-width="3"/>'
         '<rect x="420" y="1010" width="70" height="60" fill="none" stroke="#9fd8ff" stroke-width="3"/>'
         '<line x1="60" y1="1180" x2="1020" y2="1180" stroke="#b9c3dc" stroke-width="2"/>'
         '<polyline points="640,1180 640,1040 790,940 940,1040 940,1180" fill="none" stroke="#9fd8ff" stroke-width="3"/>')
    return f'<svg style="position:absolute;left:0;top:0;opacity:{.22*op};z-index:0" width="1080" height="1350">{b}</svg>'


def deco_mapa(op=1):
    """Meridianos e paralelos (temas internacionais)."""
    b = ''.join(f'<ellipse cx="540" cy="1120" rx="{r}" ry="260" fill="none" stroke="#9fd8ff" stroke-width="2"/>' for r in (60, 150, 240, 330, 420))
    b += ''.join(f'<line x1="120" y1="{y}" x2="960" y2="{y}" stroke="#e3c167" stroke-width="2"/>' for y in (940, 1030, 1120, 1210, 1300))
    return f'<svg style="position:absolute;left:0;top:0;opacity:{.2*op};z-index:0" width="1080" height="1350">{b}</svg>'


def zoom(f, pct, pos):
    """Fotografia ampliada (pct% da largura) e posicionada (ex.: '23% 74%'), para pôr a pessoa acima do texto da capa."""
    return (f'<div class="photo" style="background-image:url(file://{F}{f});background-size:{pct}% auto;background-position:{pos}"></div>'
            '<div class="shade"></div>')


def selo(lingua):
    return (f'<div style="position:absolute;top:96px;right:70px;z-index:6;font-family:Mono;font-size:22px;letter-spacing:4px;'
            f'color:#0f1f3d;background:#e3c167;padding:6px 14px">{SELO[lingua]}</div>')


def main():
    spec = sys.argv[1]
    g = dict(globals())
    exec(open(spec, encoding='utf-8').read(), g)
    dia, hora, lingua, area, slides = g['DIA'], g['HORA'], g['LINGUA'], g['AREA'], g['SLIDES']
    assert lingua in ('en', 'fr') and len(slides) == 6
    out = f'/home/claude/mcg-imagens/{dia}/'
    build = f'/tmp/build-linguas/{dia}/'
    os.makedirs(out, exist_ok=True); os.makedirs(build, exist_ok=True)
    so = sys.argv[2:]
    css = XM.replace('--a2:#ff8a8a', '--a2:#9fd8ff')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = b.new_page(); pg.set_viewport_size({'width': 1080, 'height': 1350})
        for i, body in enumerate(slides, 1):
            k = f'{hora}-carrossel-{i}'
            if so and str(i) not in so:
                continue
            html = doc(css, body + hud(i, area) + selo(lingua) + FOOT)
            fn = build + k + '.html'; open(fn, 'w', encoding='utf-8').write(html)
            pg.goto('file://' + fn); pg.wait_for_timeout(600)
            pg.screenshot(path=build + k + '.png')
            Image.open(build + k + '.png').convert('RGB').save(out + k + '.jpg', quality=92)
            print('ok', out + k + '.jpg')
        b.close()


if __name__ == '__main__':
    main()
