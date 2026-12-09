# O Advogado comenta (extra, 9 dez. 2026): motos de água em convívio de empresa = acidente de trabalho (JN)
import os
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-09/").replace("build/d22/","build/c09/"))
NEWS=""":root{--a1:#e3c167;--a2:#9fd8ff}
.ln{font-size:33px;line-height:1.42;margin-top:18px;text-align:justify;hyphens:none}.ln b{color:#e3c167}"""
P={}
P['0850-imagem']=doc(NEWS,'''<div class="photo" style="background-image:url(file://'''+F+'''2026-12-09-mota-agua-colegas.jpg);background-position:38% 45%;height:560px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:0;height:580px;background:rgba(15,31,61,.18);z-index:1"></div>
<div style="position:absolute;left:0;right:0;top:300px;height:280px;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d);z-index:2"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">O ADVOGADO COMENTA</div>
<div style="position:absolute;top:56px;right:70px;z-index:5;font-family:Mono;font-size:26px;color:#0f1f3d;background:#9fd8ff;padding:8px 16px;transform:rotate(3deg)">JN · 9 DEZ</div>
<div style="position:absolute;left:80px;right:80px;top:455px;z-index:3">
<h1 style="font-size:52px">Convívio da empresa: <em>o choque de motos de água foi acidente de trabalho.</em></h1>
<div class="ln"><b>O que aconteceu:</b> num convívio organizado pela empresa, um carpinteiro foi atingido por uma mota de água conduzida por um colega. Esteve mais de um ano de baixa.</div>
<div class="ln"><b>O que decidiu o tribunal:</b> o convívio foi uma extensão da atividade profissional. A seguradora foi condenada a pagar a indemnização e as outras prestações.</div>
<div class="ln"><b>Para si:</b> magoou-se numa atividade organizada pela empresa? Participe o acidente em 48 horas. A ação em tribunal tem de entrar até 1 ano depois da alta.</div>
<div class="law">Lei n.º 98/2009, arts. 8.º, 9.º, 86.º e 179.º</div></div>'''+FOOT)
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page()
    for k,h in P.items():
        pg.set_viewport_size({'width':1080,'height':1350})
        fn=B+k+'.html'; open(fn,'w').write(h); pg.goto('file://'+fn); pg.wait_for_timeout(700)
        pg.screenshot(path=B+k+'.png'); Image.open(B+k+'.png').convert('RGB').save(OUT+k+'.jpg',quality=92)
    b.close()
print('ok')
