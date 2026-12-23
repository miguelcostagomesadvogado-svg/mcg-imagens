# Marcos de seguidores: 2.000 no Instagram e 7.000 no Facebook (pedido do Dr. Miguel, 23 dez. 2026).
# Uso: python3 modelos/marcos-seguidores/gen.py  -> marcos/<numero>-<rede>-<n>.jpg
import os
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/mcg-imagens'; F=R+'/fotos/'; OUT=R+'/marcos/'; B='/home/claude/build/marcos/'
G='/usr/share/fonts/truetype/google-fonts/ofl/'
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)

BASE=f"""
@font-face{{font-family:AB;src:url(file://{G}archivoblack/ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:Mono;src:url(file://{G}anonymouspro/AnonymousPro-Bold.ttf)}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf);font-weight:400}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf);font-weight:600}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Bold.otf);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:linear-gradient(170deg,#0f1f3d 0%,#14295a 100%);font-family:Inter;color:#f3eefc;position:relative;overflow:hidden}}
.photo{{position:absolute;left:0;right:0;top:0;background-repeat:no-repeat}}
.chip{{position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:30px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px}}
.lab{{font-family:Mono;font-size:32px;letter-spacing:6px;color:#e3c167}}
.num{{font-family:AB;color:#e3c167;line-height:.92;letter-spacing:-4px;text-shadow:0 6px 30px rgba(8,16,34,.55)}}
h1{{font-family:AB;line-height:1.1;color:#fff}} h1 em{{font-style:normal;color:#e3c167}}
p{{font-size:31px;line-height:1.46;text-align:justify;hyphens:none;margin-top:22px}} p b{{color:#f1d9a8;font-weight:700}}
.tag{{display:inline-block;margin-top:26px;font-family:Mono;font-size:25px;color:#0f1f3d;background:#f1d9a8;padding:8px 16px;letter-spacing:1px}}
.swipe{{margin-top:24px;font-family:Mono;font-size:30px;letter-spacing:4px;color:#f1d9a8}}
.com{{margin-top:20px;font-size:29px;line-height:1.4;color:#e3c167}}
.contact{{margin-top:20px;font-size:27px;line-height:1.6}} .contact b{{color:#e3c167}}
.mini{{margin-top:12px;font-size:23px;color:#b9c3dc}}
.foot{{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;font-weight:600;font-size:21px;letter-spacing:4px;color:#b9c3dc;z-index:5}}
.foot span:last-child{{color:#e3c167}}
"""
FOOT='<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(to top,#0f1f3d 55%,rgba(15,31,61,0));z-index:4"></div><div class="foot"><span>MIGUEL COSTA GOMES · ADVOGADO</span><span>@MCG.ADVOGADO</span></div>'
CONTACT='<div class="contact"><b>Miguel Costa Gomes</b> · Advogado · C.P. 11209P<br>miguelcostagomes-11209P@adv.oa.pt · +351 960 225 890</div>'
TAG='<div class="tag">COMENTA FERRAMENTAS · RECEBE O LINK</div>'
def doc(body): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE}</style></head><body>{body}{FOOT}</body></html>'

def capa_baixo(foto,size,pos,ph,chip,num,rede):
    # fotografia em cima, número e agradecimento em baixo
    return doc(f'''<div class="photo" style="background-image:url(file://{foto});background-size:{size};background-position:{pos};height:{ph}px"></div>
<div style="position:absolute;left:0;right:0;top:{ph-330}px;height:332px;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 94%);z-index:2"></div>
<div style="position:absolute;left:0;right:0;top:{ph}px;bottom:0;background:#0f1f3d;z-index:1"></div>
<div style="position:absolute;left:0;right:0;top:0;height:190px;background:linear-gradient(to bottom,rgba(15,31,61,.55),rgba(15,31,61,0));z-index:2"></div>
<div class="chip">{chip}</div>
<div style="position:absolute;left:80px;right:80px;bottom:128px;z-index:3">
<div class="lab">JÁ SOMOS</div>
<div class="num" style="font-size:236px;margin-left:-8px">{num}</div>
<h1 style="font-size:58px;margin-top:6px">{rede} <em>Obrigado.</em></h1>
{TAG}<div class="swipe">DESLIZE ▶▶</div></div>''')

def capa_cima(foto,size,pos,chip,num,rede):
    # número e agradecimento em cima (sobre a parede), a senhora em baixo
    return doc(f'''<div class="photo" style="background-image:url(file://{foto});background-size:{size};background-position:{pos};height:1350px"></div>
<div style="position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(to bottom,rgba(15,31,61,.97) 0%,rgba(15,31,61,.9) 50%,rgba(15,31,61,0) 100%);z-index:2"></div>
<div class="chip">{chip}</div>
<div style="position:absolute;left:80px;right:80px;top:122px;z-index:3">
<div class="lab">JÁ SOMOS</div>
<div class="num" style="font-size:178px;margin-left:-6px">{num}</div>
<h1 style="font-size:46px;margin-top:2px">{rede} <em>Obrigado.</em></h1></div>
<div style="position:absolute;left:80px;bottom:128px;z-index:5">{TAG}<div class="swipe" style="color:#fff;text-shadow:0 2px 12px rgba(8,16,34,.9)">DESLIZE ▶▶</div></div>''')

def fecho(num):
    return doc(f'''<div class="photo" style="background-image:url(file://{F}miguel-oficial-secretaria.jpg);background-size:cover;background-position:center 0%;height:1350px"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,31,61,.3) 0%,rgba(15,31,61,0) 24%,rgba(15,31,61,.8) 52%,#0f1f3d 74%);z-index:2"></div>
<div style="position:absolute;left:80px;right:80px;bottom:124px;z-index:3">
<div class="lab">OBRIGADO</div>
<h1 style="font-size:50px;margin-top:16px">{num} pessoas a conhecer melhor <em>os seus direitos.</em></h1>
<p>Cada gosto, comentário e partilha fez esta informação chegar a quem precisava dela. <b>Esse mérito é teu.</b></p>
<div class="com"><b>Comenta FERRAMENTAS</b> e envio-te o link das ferramentas jurídicas gratuitas.</div>
{CONTACT}<div class="mini">Guarda e partilha.</div></div>''')

P={
 '2000-instagram-1': capa_baixo(F+'marco-ig-mulher-rosa-telemovel.jpg','1080px auto','0 -150px',900,'INSTAGRAM · @MCG.ADVOGADO','2.000','no Instagram.'),
 '2000-instagram-2': fecho('2.000'),
 '7000-facebook-1': capa_cima(F+'marco-ig-mulher-cafe-telemovel.jpg','1440px auto','0 -455px','FACEBOOK · MCG ADVOGADO PORTUGAL','7.000','no Facebook.'),
 '7000-facebook-2': fecho('7.000'),
}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(); pg.set_viewport_size({'width':1080,'height':1350})
    for k,h in P.items():
        fn=B+k+'.html'; open(fn,'w').write(h); pg.goto('file://'+fn); pg.wait_for_timeout(600)
        pg.screenshot(path=B+k+'.png'); Image.open(B+k+'.png').convert('RGB').save(OUT+k+'.jpg',quality=92)
    b.close()
# grelha de revisão
g=Image.new('RGB',(1080*2+30,1350*2+30),'#ffffff')
for i,k in enumerate(P): g.paste(Image.open(OUT+k+'.jpg'),((i%2)*1110,(i//2)*1380))
g.resize((g.width//2,g.height//2)).save(B+'revisao.jpg',quality=88)
print('ok',len(P))
