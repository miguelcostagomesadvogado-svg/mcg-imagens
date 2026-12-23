# «Como trabalhamos» · AVENÇAS 6/8 · Personal Lawyer Super Premium (23 dez. 2026, 10h00), 6 diapositivos 1080x1350.
# Valores e condições: os do PLANO.md, revistos pelo site a 20 dez. 2026 (a 23 dez. o site não esteve acessível a partir da tarefa). Base: modelos/como-trabalhamos-2026-12-23/gen.py. Guia: CONSULTA.
import os
from playwright.sync_api import sync_playwright
from PIL import Image
R = '/home/claude/mcg-imagens'; F = R + '/fotos/'; OUT = R + '/2026-12-23/'; B = '/home/claude/build/ct23/p/'
os.makedirs(OUT, exist_ok=True); os.makedirs(B, exist_ok=True)
G = '/usr/share/fonts/truetype/google-fonts/ofl/'; PF = '/home/claude/fonts/package/files/'
N = 6; PRE = '1000-como-trabalhamos-'
CAPA = 'ct-sp-escritorio.jpg'
CSS = f"""
@font-face{{font-family:AB;src:url(file://{G}archivoblack/ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:Mono;src:url(file://{G}anonymouspro/AnonymousPro-Bold.ttf)}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-400-italic.woff2);font-style:italic}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf);font-weight:400}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf);font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:linear-gradient(170deg,#0f1f3d 0%,#172d5e 100%);font-family:Inter;color:#eef0f7;position:relative;overflow:hidden}}
.seal{{position:absolute;top:52px;left:80px;z-index:6}}
.seal .s1{{font-family:AB;font-size:30px;letter-spacing:4px;color:#e3c167;text-shadow:0 2px 10px rgba(15,31,61,.7)}}
.seal .s2{{margin-top:10px;font-family:Mono;font-size:24px;letter-spacing:4px;color:#eef0f7;border-top:2px solid #e3c167;padding-top:10px;display:inline-block;text-shadow:0 2px 10px rgba(15,31,61,.7)}}
.pg{{position:absolute;top:58px;right:80px;font-family:Mono;font-size:26px;letter-spacing:3px;color:#e3c167;z-index:6;text-shadow:0 2px 10px rgba(15,31,61,.7)}}
.bottom{{position:absolute;left:90px;right:90px;bottom:128px;z-index:3}}
.wrap{{position:absolute;left:90px;right:90px;top:210px;bottom:150px;display:flex;flex-direction:column;justify-content:center;z-index:3}}
.frame{{position:absolute;left:44px;right:44px;top:176px;bottom:104px;border:1px solid rgba(227,193,103,.35)}}
.rule{{height:1px;background:#e3c167;opacity:.85}}
.rule.s{{width:120px;margin-bottom:30px}}
.kick{{font-family:Mono;font-size:27px;letter-spacing:5px;color:#e3c167;margin-bottom:22px}}
h1{{font-family:PF;font-weight:700;font-size:74px;line-height:1.14;color:#fff}}
h1 em{{font-style:italic;font-weight:400;color:#e3c167}}
.big{{font-family:PF;font-weight:700;font-size:230px;line-height:1;color:#e3c167}}
.big small{{font-family:PF;font-style:italic;font-weight:400;font-size:58px;color:#fff;margin-left:22px}}
ul{{list-style:none;margin-top:44px;border-top:1px solid rgba(227,193,103,.55)}}
li{{position:relative;padding:26px 0 26px 44px;font-size:41px;line-height:1.36;border-bottom:1px solid rgba(227,193,103,.28)}}
li:before{{content:'';position:absolute;left:4px;top:46px;width:12px;height:12px;background:#e3c167;transform:rotate(45deg)}}
li b{{color:#fff;font-weight:600}}
p.body{{font-size:42px;line-height:1.48;margin-top:36px;color:#e6e9f2}}
p.body b{{color:#e3c167;font-weight:600}}
.swipe{{margin-top:26px;font-family:Mono;font-size:28px;letter-spacing:4px;color:#e3c167}}
.contact{{margin-top:22px;font-size:26px;line-height:1.6;border-top:1px solid rgba(227,193,103,.6);padding-top:18px}}
.contact b{{color:#e3c167;font-weight:600}}
.site{{margin-top:20px;font-family:PF;font-style:italic;font-size:30px;color:#e3c167}}
.cta{{margin-top:22px;font-size:33px;line-height:1.42}}
.cta b{{color:#e3c167;font-weight:600}}
.guia{{display:inline-block;background:#e3c167;color:#0f1f3d;font-weight:600;font-size:22px;letter-spacing:2px;padding:9px 18px;border-radius:8px;margin-bottom:20px}}
.foot{{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;font-weight:600;font-size:21px;letter-spacing:4px;color:#b9c3dc;z-index:5}}
.foot span:last-child{{color:#e3c167}}
"""
FOOT = '<div class="foot"><span>MIGUEL COSTA GOMES · ADVOGADO</span><span>@MCG.ADVOGADO</span></div>'
SEAL = '<div class="seal"><div class="s1">COMO TRABALHAMOS</div><div class="s2">AVENÇAS · 6/8</div></div>'
def ul(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
S = []
# 1. Capa: fotografia inteira à vista, texto por baixo
S.append(f"""<div style="position:absolute;inset:0;background-image:url(file://{F}{CAPA});background-size:cover;background-position:center 30%;filter:blur(28px) brightness(.5);transform:scale(1.15)"></div>
<img src="file://{F}{CAPA}" style="position:absolute;left:190px;top:-14px;width:700px;height:1050px;object-fit:cover;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%)">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,31,61,.82) 0%,rgba(15,31,61,0) 15%,rgba(15,31,61,0) 60%,rgba(15,31,61,.9) 68%,#0f1f3d 74%)"></div>
<div class="bottom" style="bottom:112px"><div class="guia">COM GUIA · comente CONSULTA</div>
<h1 style="font-size:66px;line-height:1.08;color:#e3c167">Personal Lawyer<br>Super Premium</h1>
<h1 style="font-size:42px;margin-top:12px">Acompanhamento jurídico próximo,<br><em>com ações em tribunal incluídas.</em></h1>
<div class="swipe" style="margin-top:18px">DESLIZE ▶▶</div></div>""")
S.append('<div class="frame"></div><div class="wrap"><div class="kick">TEMPO E CONTACTO</div><h1>Até 4&nbsp;horas<br><em>por mês.</em></h1>' + ul([
 'Utilização razoável, até<br><b>4&nbsp;horas por mês.</b>',
 'Contacto direto em todos os dias<br>úteis, <b>das 17h às 19h.</b>',
 'As questões começam por escrito.']) + '</div>')
S.append('<div class="frame"></div><div class="wrap"><div class="kick">URGÊNCIAS E CONTRATOS</div><h1>O que não pode<br><em>ficar à espera.</em></h1>' + ul([
 '<b>Urgências reais</b> atendidas de segunda<br>a sexta, dentro do horário do escritório.',
 '<b>8&nbsp;revisões de contratos</b> por ano,<br>duas por trimestre.']) + '</div>')
S.append("""<div class="frame"></div><div class="wrap"><div class="kick">AÇÕES EM TRIBUNAL</div>
<div class="big" style="font-size:200px">4<small>ações por ano</small></div>""" + ul([
 'Uma por trimestre. Não acumulam.',
 '<b>Família, cível, trabalho e penal,</b><br>sem limite de valor. Divórcio incluído.',
 'A primeira, a partir do 4.º&nbsp;mês.']) + '</div>')
S.append('<div class="frame"></div><div class="wrap"><div class="kick">QUEM ABRANGE E O QUE FICA DE FORA</div><h1 style="font-size:66px">O titular<br><em>e o agregado familiar.</em></h1>' + ul([
 'Contacto com o titular. As ações são<br>para <b>todo o agregado familiar.</b>',
 'Ficam de fora a cobrança de dívidas<br>e a parte dos honorários que dependa<br>do resultado.',
 'Redução de <b>40&nbsp;%</b> nos honorários fixos<br>das ações não incluídas.']) + '</div>')
S.append(f"""<div style="position:absolute;left:0;right:0;top:0;height:720px;background-image:url(file://{F}miguel-oficial-secretaria.jpg);background-size:cover;background-position:center 18%;-webkit-mask-image:linear-gradient(to bottom,#000 0,#000 52%,transparent 92%)"></div>
<div style="position:absolute;left:0;right:0;top:0;height:230px;background:linear-gradient(180deg,rgba(15,31,61,.86),rgba(15,31,61,0));z-index:2"></div>
<div class="bottom"><div class="kick" style="margin-bottom:6px">VALOR</div>
<div class="big" style="font-size:120px">5.000&nbsp;€<small style="font-size:48px">por ano</small></div>
<div class="rule" style="margin-top:22px"></div>
<div class="cta"><b style="font-family:AB;font-weight:400;font-size:40px;letter-spacing:1px">Comente CONSULTA</b><br>e envio-lhe o guia «A sua consulta jurídica,<br>passo a passo».</div>
<div class="cta" style="margin-top:8px">Guarde e partilhe.</div>
<div class="site">Condições completas em mcgadvogado.pt/avencas.html</div>
<div class="contact"><b>Miguel Costa Gomes</b> · Advogado · C.P. 11209P<br>miguelcostagomes-11209P@adv.oa.pt · +351 960 225 890</div></div>""")
JS = """()=>{const e=document.querySelector('.wrap')||document.querySelector('.bottom');const r=e.getBoundingClientRect();let ov=0;
document.querySelectorAll('.wrap *,.bottom *').forEach(x=>{const q=x.getBoundingClientRect();if(q.right>1080-80||q.bottom>1350-100)ov++});
return {top:Math.round(r.top),bottom:Math.round(r.bottom),fora:ov,sh:document.body.scrollHeight}}"""
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox', '--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, body in enumerate(S, 1):
        html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}{SEAL}<div class="pg">{i}/{N}</div>{FOOT}</body></html>'
        open(f'{B}s{i}.html', 'w').write(html); pg.goto(f'file://{B}s{i}.html'); pg.wait_for_timeout(600)
        m = pg.evaluate(JS)
        pg.screenshot(path=f'{B}s{i}.png'); im = Image.open(f'{B}s{i}.png').convert('RGB'); im.save(f'{OUT}{PRE}{i}.jpg', quality=92)
        print(i, m, [im.getpixel(xy) for xy in [(6, 1344), (1074, 1344), (540, 1300)]])
    b.close()
ims = [Image.open(f'{OUT}{PRE}{i}.jpg') for i in range(1, N + 1)]
sh = Image.new('RGB', (1620, 1350), (255, 255, 255))
for k, im in enumerate(ims): sh.paste(im.resize((540, 675)), ((k % 3) * 540, (k // 3) * 675))
sh.save(f'{B}folha-super-premium.jpg', quality=88)
