# O Advogado comenta com a primeira página do JN em destaque (modelo aprovado pelo Dr. Miguel a 9 dez. 2026)
import os
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("build/d22/","build/c09/"))
NEWS=""":root{--a1:#e3c167;--a2:#9fd8ff}
.ln{font-size:38px;line-height:1.4;margin-top:22px;text-align:justify;hyphens:none}.ln b{color:#e3c167}
.clip{position:absolute;left:40px;top:150px;width:1000px;z-index:5;background:#fff;padding:14px 16px 10px;transform:rotate(-2deg);box-shadow:0 14px 34px rgba(0,0,0,.5)}
.clip img{width:100%;display:block}.clip div{font-family:Mono;font-size:20px;letter-spacing:2px;color:#0f1f3d;margin-top:8px}"""
h=doc(NEWS,'''<div class="photo" style="background-image:url(file://'''+F+'''2026-12-09-mota-agua-colegas.jpg);background-position:38% 100%;height:700px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:0;height:720px;background:rgba(15,31,61,.18);z-index:1"></div>
<div style="position:absolute;left:0;right:0;top:420px;height:300px;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d);z-index:2"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">O ADVOGADO COMENTA</div>
<div class="clip"><img src="file://'''+F+'''2026-12-09-capa-jn.jpg"><div>PRIMEIRA PÁGINA · 9 DEZ 2026</div></div>
<div style="position:absolute;left:80px;right:80px;top:640px;z-index:3">
<h1 style="font-size:60px">Acidente no convívio da empresa? <em>Pode ser acidente de trabalho.</em></h1>
<div class="ln"><b>O tribunal:</b> o convívio foi uma extensão da atividade profissional.</div>
<div class="ln"><b>Para si:</b> participe o acidente em 48 horas. Tem 1 ano depois da alta para ir a tribunal.</div>
<div class="law">Lei n.º 98/2009</div></div>'''+FOOT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(); pg.set_viewport_size({'width':1080,'height':1350})
    open(B+'prev.html','w').write(h); pg.goto('file://'+B+'prev.html'); pg.wait_for_timeout(700)
    pg.screenshot(path=B+'prev.png'); Image.open(B+'prev.png').convert('RGB').save('/home/claude/mcg-imagens/2026-12-09/0905-imagem.jpg',quality=92); b.close()
