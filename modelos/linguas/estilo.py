# Carrosséis EN/FR no estilo MCG (modelos/estilo-mcg/LEIA-ME.md). Substitui o gen.py antigo desta pasta desde 28 dez. 2026.
# Preparar: npm i @fontsource/libre-caslon-text @fontsource/public-sans  e  MCG_FONTES=<pasta>/node_modules/@fontsource
# Uso: MCG_FONTES=... python3 modelos/linguas/estilo.py modelos/linguas/pecas/<ficheiro>.py [n.º dos diapositivos]
import os, re, sys
from PIL import Image
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = 'file://' + os.environ['MCG_FONTES'].rstrip('/') + '/'
FOTO = 'file://' + RAIZ + '/fotos/'
SELO = {'en': 'In English', 'fr': 'En français'}
RECEBER = {'en': ('To receive the guide, comment', 'Just the word, without sharing your case. The guide is in Portuguese.',
                  "General information. It does not replace a lawyer's analysis of your case."),
           'fr': ('Pour recevoir le guide, commentez', 'Le mot suffit, sans raconter votre cas. Le guide est en portugais.',
                  "Contenu informatif. Il ne remplace pas l'analyse d'un avocat.")}
css = ''.join(f"@font-face{{font-family:C;font-weight:{w};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-normal.woff2)}}" for w in (400, 700)) \
    + ''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in (400, 600, 800)) + '''
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:42px;line-height:1.34;hyphens:none}
.n{background:#14223B;color:#fff}.c{background:#F7F3E9;color:#14223B}.o{background:#E2C482;color:#14223B}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.06}.g{color:#E2C482}.c .g{color:#8C6518}
.t,.f{position:absolute;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center;font-size:27px;font-weight:600}
.t{top:60px}.f{bottom:58px}.selo{background:#E2C482;color:#14223B;border-radius:6px;padding:4px 16px;font-weight:800}.o .selo{background:#14223B;color:#fff}
.lei{font-size:27px;font-weight:600;border:2px solid currentColor;border-radius:40px;padding:9px 24px;display:inline-block}
.tag{position:absolute;left:80px;bottom:128px;background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px}'''


def capa(foto, estilo, titulo, sub, tag, grad='linear-gradient(#14223B 0,#14223B 34%,#14223Bcc 44%,#14223B00 60%,#14223B00 78%,#14223Bf2)', tam=112):
    return ('n', f'<img class="a" src="{FOTO}{foto}" style="{estilo}"><div class="a" style="inset:0;background:{grad}"></div>'
            f'<div class="a" style="left:80px;top:140px;right:60px"><h1 style="font-size:{tam}px">{titulo}</h1>'
            f'<p style="margin-top:24px;font-size:42px;font-weight:600">{sub}</p></div><div class="tag">{tag}</div>')


def num(k):
    return (f'<b style="display:inline-flex;width:58px;height:58px;border-radius:50%;background:#B3372F;color:#fff;'
            f'align-items:center;justify-content:center;font-size:32px;flex:none">{k}</b>')


def fecho(lingua, foto, estilo, titulo, palavra, fundo='#08080a', tam=78, larg=600,
          grad='linear-gradient(transparent 62%,#0b0f18 93%)', topo=170):
    a, b, c = RECEBER[lingua]
    return (f'n" style="background:{fundo}', f'<img class="a" src="{FOTO}{foto}" style="{estilo}">'
            f'<div class="a" style="inset:0;background:{grad}"></div>'
            f'<div class="a" style="left:80px;top:{topo}px;width:{larg}px"><h1 style="font-size:{tam}px">{titulo}</h1></div>'
            '<div class="a" style="left:80px;bottom:178px;background:#E2C482;color:#14223B;border-radius:14px;padding:28px 40px;width:680px">'
            f'<p style="font-size:34px;font-weight:600">{a}</p><p style="font:700 80px/1.15 C;letter-spacing:-1px">{palavra}</p>'
            f'<p style="font-size:28px;font-weight:600;line-height:1.3;margin-top:8px">{b}</p></div>'
            f'<div class="a" style="left:80px;right:80px;bottom:112px;font-size:27px">{c}</div>')


def main():
    g = dict(globals())
    exec(open(sys.argv[1], encoding='utf-8').read(), g)
    dia, hora, lingua, area, S = g['DIA'], g['HORA'], g['LINGUA'], g['AREA'], g['SLIDES']
    so = sys.argv[2:]
    out = f'{RAIZ}/{dia}/'
    os.makedirs(out, exist_ok=True); os.makedirs('/tmp/build-linguas', exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, (c, h) in enumerate(S, 1):
            if so and str(i) not in so:
                continue
            fr = (f'<div class="t"><span>{area}</span><span style="display:flex;gap:22px;align-items:center"><span class="selo">{SELO[lingua]}</span>{i}/{len(S)}</span></div>'
                  '<div class="f"><span>Miguel Costa Gomes, Advogado</span><span>@mcg.advogado</span></div>')
            h = re.sub(r"(?<=[A-Za-zéè])'(?=[A-Za-zéêà])", '’', h)
            fn = f'/tmp/build-linguas/{dia}-{i}.html'
            open(fn, 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf8><style>{css}</style><body class="{c}">{h}{fr}')
            pg.goto('file://' + fn); pg.evaluate('document.fonts.ready.then(()=>1)')
            pg.screenshot(path=f'{out}{hora}-carrossel-{i}.jpg', type='jpeg', quality=93)
        b.close()


if __name__ == '__main__':
    main()
