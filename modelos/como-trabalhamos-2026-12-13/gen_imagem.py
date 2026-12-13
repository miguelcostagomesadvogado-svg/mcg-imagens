# «Como trabalhamos» 13 dez. 2026, 16h00 · imagem única · CONSULTA JURÍDICA · «Os 100 € da consulta não se perdem.» (peça de 7 dez. recuperada).
# Valor da consulta: 100 € (PLANO.md, confirmado pelo Dr. Miguel a 2 dez. 2026). Base: modelos/como-trabalhamos-2026-12-13/gen_imagem.py.
import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/mcg-imagens'; F=R+'/fotos/'; OUT=R+'/2026-12-13/'; B='/home/claude/build/ct13/img/'
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
FOTO=sys.argv[1] if len(sys.argv)>1 else 'ct-consulta100-caneta-cadeira.jpg'
POS=sys.argv[2] if len(sys.argv)>2 else 'center 8%'
G='/usr/share/fonts/truetype/google-fonts/ofl/'
CSS=f"""
@font-face{{font-family:AB;src:url(file://{G}archivoblack/ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:Mono;src:url(file://{G}anonymouspro/AnonymousPro-Bold.ttf)}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf);font-weight:400}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf);font-weight:600}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Bold.otf);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:radial-gradient(circle at 100% 0%,rgba(227,193,103,.10),transparent 45%),linear-gradient(170deg,#0f1f3d 0%,#172d5e 100%);font-family:Inter;color:#f3eefc;position:relative;overflow:hidden}}
.seal{{position:absolute;top:52px;left:80px;z-index:6}}
.seal .s1{{font-family:AB;font-size:30px;letter-spacing:4px;color:#e3c167}}
.seal .s2{{margin-top:10px;font-family:Mono;font-size:24px;letter-spacing:4px;color:#dfe6f5;border-top:2px solid #e3c167;padding-top:10px;display:inline-block}}
.photo{{position:absolute;left:0;right:0;top:0;height:830px;background:url(file://{F}{FOTO});background-size:cover;background-position:{POS}}}
.shade{{position:absolute;left:0;right:0;top:0;height:832px;background:linear-gradient(180deg,rgba(15,31,61,.92) 0%,rgba(15,31,61,.55) 12%,rgba(15,31,61,0) 28%,rgba(15,31,61,0) 62%,rgba(15,31,61,.85) 88%,#122550 100%)}}
.bottom{{position:absolute;left:80px;right:80px;top:712px;z-index:3}}
h1{{font-family:AB;font-size:66px;line-height:1.1;color:#fff}}
h1 em{{font-style:normal;color:#e3c167}}
.bottom p{{font-size:36px;line-height:1.45;text-align:justify;hyphens:none;margin-top:24px}}
.bottom p b{{color:#e3c167;font-weight:700}}
.cta{{margin-top:28px;border-top:1px solid rgba(227,193,103,.6);padding-top:22px;font-size:34px;line-height:1.4}}
.cta b{{color:#e3c167}}
.cta div+div{{margin-top:8px;font-family:Mono;font-size:27px;letter-spacing:3px;color:#e3c167}}
.foot{{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;font-weight:600;font-size:21px;letter-spacing:4px;color:#b9c3dc;z-index:5}}
.foot span:last-child{{color:#e3c167}}
"""
BODY=f'''<div class="photo"></div><div style="position:absolute;left:95px;top:548px;width:190px;height:34px;transform:rotate(-13.5deg);backdrop-filter:blur(4px);-webkit-backdrop-filter:blur(4px);z-index:1"></div><div class="shade"></div>
<div class="seal"><div class="s1">COMO TRABALHAMOS</div><div class="s2">CONSULTA JURÍDICA</div></div>
<div class="bottom"><h1>Os 100&nbsp;€ da consulta<br><em>não se perdem.</em></h1>
<p style="text-align:left">A consulta jurídica custa <b>100&nbsp;€</b> e inclui a análise<br>prévia, o parecer escrito e o esclarecimento de<br>dúvidas. Se decidir avançar, o valor <b>é descontado<br>nos honorários.</b></p>
<div class="cta"><div><b>Comente:</b> pergunta sempre o preço antes?</div><div>GUARDE E PARTILHE</div></div></div>
<div class="foot"><span>MIGUEL COSTA GOMES · ADVOGADO</span><span>@MCG.ADVOGADO</span></div>'''
JS="""()=>{const out=[];document.querySelectorAll('p').forEach(p=>{const c=p.cloneNode(true);c.style.textAlign='left';c.style.visibility='hidden';p.parentNode.insertBefore(c,p);
const w=p.clientWidth;const r=document.createRange();r.selectNodeContents(c);const rects=[...r.getClientRects()];const lines={};
rects.forEach(q=>{const k=Math.round(q.top);lines[k]=Math.max(lines[k]||0,q.right)});const ks=Object.keys(lines).map(Number).sort((a,b)=>a-b);
const L=c.getBoundingClientRect().left;let m=0;ks.slice(0,-1).forEach(k=>{m=Math.max(m,w-(lines[k]-L))});out.push([p.innerText.slice(0,30),Math.round(m)]);c.remove()});
const b=document.querySelector('.bottom').getBoundingClientRect();out.push(['bottom_end',Math.round(b.bottom)]);return out}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    open(B+'s1.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{BODY}</body></html>')
    pg.goto('file://'+B+'s1.html'); pg.wait_for_timeout(800)
    print(pg.evaluate(JS)); pg.screenshot(path=B+'s1.png')
    Image.open(B+'s1.png').convert('RGB').save(OUT+'1600-como-trabalhamos-1.jpg',quality=92)
    b.close()
im=Image.open(OUT+'1600-como-trabalhamos-1.jpg')
print(im.size,[im.getpixel(xy) for xy in ((20,1300),(1060,1000),(540,1330))])
sh=Image.new('RGB',(1080,1350),(255,255,255)); sh.paste(im,(0,0)); sh.save(B+'folha-consulta100.jpg',quality=88)
