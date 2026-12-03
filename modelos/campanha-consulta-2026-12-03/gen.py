# Anúncio da campanha «Consulta jurídica MCG» (Facebook e Instagram), 1080x1350
import os
from playwright.sync_api import sync_playwright
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F=R+'/fotos/'; OUT=R+'/campanhas/consulta-mcg/'; B='/home/claude/build/cc/'
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
G='/usr/share/fonts/truetype/google-fonts/ofl/'; PF='/home/claude/fonts/package/files/'
CSS=f"""
@font-face{{font-family:AB;src:url(file://{G}archivoblack/ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:Mono;src:url(file://{G}anonymouspro/AnonymousPro-Bold.ttf)}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-400-italic.woff2);font-style:italic}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf);font-weight:400}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf);font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#0f1f3d;font-family:Inter;color:#f6f1e6;position:relative;overflow:hidden}}
.photo{{position:absolute;left:0;right:0;top:0;height:860px;background-image:url(file://{F}consulta-mulher-frente-portatil.jpg);background-size:cover;background-position:center 34%}}
.navy{{position:absolute;left:0;right:0;top:820px;bottom:0;background:linear-gradient(180deg,#0f1f3d 0%,#172d5e 100%)}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,31,61,.78) 0%,rgba(15,31,61,0) 17%,rgba(15,31,61,0) 44%,rgba(15,31,61,.9) 58%,#0f1f3d 63%,rgba(20,39,80,.55) 100%)}}
.seal{{position:absolute;top:52px;left:80px;z-index:6}}
.seal .s1{{font-family:AB;font-size:30px;letter-spacing:4px;color:#e3c167;text-shadow:0 2px 10px rgba(15,31,61,.6)}}
.seal .s2{{margin-top:10px;font-family:Mono;font-size:24px;letter-spacing:4px;color:#dfe6f5;border-top:2px solid #e3c167;padding-top:10px;display:inline-block;text-shadow:0 2px 10px rgba(15,31,61,.6)}}
.bottom{{position:absolute;left:90px;right:90px;bottom:130px;z-index:3}}
.rule{{height:1px;width:120px;background:#e3c167;margin-bottom:30px}}
h1{{font-family:PF;font-weight:700;font-size:66px;line-height:1.12;color:#fff}}
h1 em{{font-style:italic;font-weight:400;color:#e3c167}}
.bottom p{{font-size:33px;line-height:1.5;text-align:justify;hyphens:none;margin-top:26px;color:#e6e9f2}}
.meta{{margin-top:30px;padding-top:20px;border-top:1px solid rgba(227,193,103,.7);display:flex;justify-content:space-between;font-family:PF;font-style:italic;font-size:29px;color:#e3c167}}
.foot{{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;font-weight:600;font-size:21px;letter-spacing:4px;color:#b9c3dc;z-index:5}}
.foot span:last-child{{color:#e3c167}}
"""
BODY='''<div class="photo"></div><div class="navy"></div><div class="shade"></div>
<div class="seal"><div class="s1">MCG ADVOGADO</div><div class="s2">CONSULTA JURÍDICA</div></div>
<div class="bottom"><div class="rule"></div>
<h1>Consulta jurídica, <em>presencial ou por videoconferência.</em></h1>
<p>O seu caso e os seus documentos analisados por um advogado com mais de 20&nbsp;anos de tribunal, em português ou em inglês.</p>
<div class="meta"><span>Valor: 100&nbsp;€</span><span>Todo o país e estrangeiro</span></div></div>
<div class="foot"><span>MIGUEL COSTA GOMES · ADVOGADO</span><span>@MCG.ADVOGADO</span></div>'''
html=f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{BODY}</body></html>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    open(B+'a.html','w').write(html); pg.goto('file://'+B+'a.html'); pg.wait_for_timeout(800)
    pg.screenshot(path=B+'a.png'); Image.open(B+'a.png').convert('RGB').save(OUT+'anuncio-consulta-juridica.jpg',quality=92)
    b.close()
print(Image.open(OUT+'anuncio-consulta-juridica.jpg').size)
