import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/mcg-imagens'; F=R+'/fotos/'; OUT=R+'/2026-12-03/'; B='/home/claude/build/ct03/'
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
CAPA=sys.argv[1] if len(sys.argv)>1 else 'none'
POS=sys.argv[2] if len(sys.argv)>2 else 'center 30%'
G='/usr/share/fonts/truetype/google-fonts/ofl/'; PF='/home/claude/fonts/package/files/'
CSS=f"""
@font-face{{font-family:AB;src:url(file://{G}archivoblack/ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:Mono;src:url(file://{G}anonymouspro/AnonymousPro-Bold.ttf)}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-400-italic.woff2);font-style:italic}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf);font-weight:400}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf);font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:linear-gradient(170deg,#0f1f3d 0%,#172d5e 100%);font-family:Inter;color:#f3eefc;position:relative;overflow:hidden}}
.seal{{position:absolute;top:52px;left:80px;z-index:6}}
.seal .s1{{font-family:AB;font-size:30px;letter-spacing:4px;color:#e3c167;text-shadow:0 2px 10px rgba(15,31,61,.6)}}
.seal .s2{{margin-top:10px;font-family:Mono;font-size:24px;letter-spacing:4px;color:#dfe6f5;border-top:2px solid #e3c167;padding-top:10px;display:inline-block;text-shadow:0 2px 10px rgba(15,31,61,.6)}}
.photo{{position:absolute;left:0;right:0;top:0;height:830px;background-size:cover}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,31,61,.72) 0%,rgba(15,31,61,0) 18%,rgba(15,31,61,0) 40%,rgba(15,31,61,.88) 54%,#0f1f3d 60%,#14275090 100%)}}
.navy{{position:absolute;left:0;right:0;top:800px;bottom:0;background:linear-gradient(180deg,#0f1f3d 0%,#172d5e 100%)}}
.bottom{{position:absolute;left:90px;right:90px;bottom:140px;z-index:3}}
.rule{{height:1px;background:#e3c167;opacity:.85}}
.rule.s{{width:120px;margin-bottom:30px}}
h1{{font-family:PF;font-weight:700;font-size:57px;line-height:1.15;color:#fff}}
h1 em{{font-style:italic;font-weight:400;color:#e3c167}}
.bottom p{{font-size:33px;line-height:1.5;text-align:justify;hyphens:none;margin-top:26px;color:#e6e9f2}}
.meta{{margin-top:30px;padding-top:20px;border-top:1px solid rgba(227,193,103,.7);display:flex;justify-content:space-between;font-family:PF;font-style:italic;font-size:27px;color:#e3c167}}
.lab{{position:absolute;top:600px;z-index:4;font-family:PF;font-style:italic;font-size:31px;color:#fff;padding:5px 18px;border:1px solid #e3c167;background:rgba(15,31,61,.55)}}
.foot{{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;font-weight:600;font-size:21px;letter-spacing:4px;color:#b9c3dc;z-index:5}}
.foot span:last-child{{color:#e3c167}}
"""
FOOT='<div class="foot"><span>MIGUEL COSTA GOMES · ADVOGADO</span><span>@MCG.ADVOGADO</span></div>'
SEAL='<div class="seal"><div class="s1">COMO TRABALHAMOS</div><div class="s2">AVENÇAS</div></div>'
if CAPA=='none':
    TOP='''<svg style="position:absolute;left:240px;top:200px" width="600" height="560" viewBox="0 0 600 560" fill="none" stroke="#e3c167">
<rect x="170" y="60" width="260" height="340" rx="6" stroke-width="3"/><line x1="210" y1="130" x2="390" y2="130" stroke-width="3"/>
<line x1="210" y1="180" x2="390" y2="180" stroke-width="2" opacity=".6"/><line x1="210" y1="220" x2="390" y2="220" stroke-width="2" opacity=".6"/>
<line x1="210" y1="260" x2="340" y2="260" stroke-width="2" opacity=".6"/><circle cx="300" cy="230" r="250" stroke-width="1" opacity=".25"/></svg>'''
elif CAPA=='montagem':
    TOP=f'''<div class="photo" style="top:140px;height:660px;background-image:url(file://{F}avenca-pt-paris-montagem.jpg);background-size:1204px 1204px;background-position:-124px -324px"></div>
<div class="navy" style="top:790px"></div>
<div style="position:absolute;left:0;right:0;top:130px;height:690px;background:linear-gradient(180deg,#0f1f3d 0%,rgba(15,31,61,0) 6%,rgba(15,31,61,0) 62%,rgba(15,31,61,.9) 86%,#0f1f3d 96%)"></div>
<div style="position:absolute;left:0;right:0;top:140px;height:1px;background:#e3c167;opacity:.8"></div>'''
elif '|' in CAPA:
    a,b2=CAPA.split('|'); pa,pb=POS.split('|')
    TOP=f'''<div class="photo" style="right:auto;width:538px;background-image:url(file://{F}{a});background-position:{pa}"></div>
<div class="photo" style="left:auto;width:538px;background-image:url(file://{F}{b2});background-position:{pb}"></div>
<div style="position:absolute;left:539px;top:0;width:2px;height:760px;background:linear-gradient(180deg,rgba(227,193,103,.0),#e3c167 12%,#e3c167 70%,rgba(227,193,103,0))"></div>
<div class="navy"></div><div class="shade"></div><div style="position:absolute;left:0;top:0;width:540px;height:260px;background:linear-gradient(180deg,rgba(15,31,61,.75),rgba(15,31,61,0));z-index:2"></div>
<div class="lab" style="left:56px">Em Portugal</div><div class="lab" style="left:600px">Em Paris</div>'''
else:
    TOP=f'<div class="photo" style="background-image:url(file://{F}{CAPA});background-position:{POS}"></div><div class="navy"></div><div class="shade"></div>'
BODY=TOP+'''<div class="bottom"><div class="rule s"></div>
<h1>Uma avença é ter um advogado que <em>já conhece o seu caso.</em></h1>
<p>Paga um valor por ano e conta com acompanhamento jurídico continuado. Conforme o pacote, inclui questões por escrito, análise de documentos, revisão de contratos e redução nos honorários das ações. Há 8&nbsp;pacotes, para quem vive em Portugal e para quem vive fora.</p>
<div class="meta"><span>8 pacotes · valor anual</span><span>mcgadvogado.pt/avencas.html</span></div></div>'''
html=f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{BODY}{SEAL}{FOOT}</body></html>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    open(B+'s1.html','w').write(html); pg.goto('file://'+B+'s1.html'); pg.wait_for_timeout(800)
    pg.screenshot(path=B+'s1.png'); Image.open(B+'s1.png').convert('RGB').save(OUT+'0900-como-trabalhamos-1.jpg',quality=92)
    b.close()
im=Image.open(OUT+'0900-como-trabalhamos-1.jpg'); print(im.size, [im.getpixel(xy) for xy in [(10,1300),(1070,1000),(540,1340)]])
