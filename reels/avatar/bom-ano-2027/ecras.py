#!/usr/bin/env python3
"""Capta os dois ecrãs da ferramenta «Ainda vou a tempo?» que entram no filme de Bom Ano (formulário e resultado).

Uso: python3 ecras.py [PASTA_DO_SITE=/home/claude/mcg-advogado-site]
Grava ecra-a.png (escolha da situação e da data) e ecra-b.png (resultado) nesta pasta.
"""
import os, sys
from PIL import Image
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/mcg-advogado-site'
ESC = 3

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=ESC)
    pg.route('**/*', lambda r: r.abort() if r.request.url.startswith('http') else r.continue_())
    pg.goto('file://' + os.path.join(SITE, 'ferramentas', 'ainda-vou-a-tempo.html')); pg.wait_for_timeout(300)
    pg.add_style_tag(content='header,nav,[class*="sticky"],[class*="fix"]{position:static !important}')
    pg.click('button[data-area="trabalho"]'); pg.select_option('#pz-sit', 'despedimento'); pg.fill('#pz-data', '2026-12-01')
    pg.click('#pz-ver'); pg.wait_for_timeout(500)
    pg.evaluate("()=>{const i=document.querySelector('#pz-data'); i.type='text'; i.value='01/12/2026'}")
    caixa = lambda s: pg.evaluate("(s)=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]}", s)
    calc, sit, ver, res = caixa('#calculadora'), caixa('#pz-sit'), caixa('#pz-ver'), caixa('.pz-res')
    tmp = os.path.join(AQUI, '_pagina.png'); pg.screenshot(path=tmp, full_page=True); b.close()

im = Image.open(tmp).convert('RGB'); x0, x1 = calc[0], calc[0] + calc[2]
def corte(y0, y1, nome):
    im.crop((int(x0 * ESC), int(y0 * ESC), int(x1 * ESC), int(y1 * ESC))).save(os.path.join(AQUI, nome)); print(nome, round(y1 - y0))
# no filme cabem cerca de 390 px de altura (em medida do site) entre o título e o botão «Seguir»
corte(sit[1] - 44, ver[1] + ver[3] + 12, 'ecra-a.png')
corte(res[1] - 8, res[1] - 8 + 366, 'ecra-b.png')
os.remove(tmp)
