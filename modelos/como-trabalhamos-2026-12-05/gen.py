import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/mcg-imagens'; F=R+'/fotos/'; OUT=R+'/2026-12-05/'; B='/home/claude/build/ct05/'
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
FOTO=sys.argv[1] if len(sys.argv)>1 else 'ct-distancia-blazer-videochamada.jpg'
POS=sys.argv[2] if len(sys.argv)>2 else '60% center'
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
.photo{{position:absolute;left:0;right:0;top:0;height:860px;background:url(file://{F}{FOTO});background-size:cover;background-position:{POS}}}
.shade{{position:absolute;left:0;right:0;top:0;height:862px;background:linear-gradient(180deg,rgba(15,31,61,.92) 0%,rgba(15,31,61,.55) 12%,rgba(15,31,61,0) 28%,rgba(15,31,61,0) 64%,rgba(15,31,61,.85) 88%,#122550 100%)}}
.bottom{{position:absolute;left:80px;right:80px;top:770px;z-index:3}}
h1{{font-family:AB;font-size:68px;line-height:1.1;color:#fff}}
h1 em{{font-style:normal;color:#e3c167}}
.bottom p{{font-size:38px;line-height:1.45;text-align:justify;hyphens:none;margin-top:26px}}
.bottom p b{{color:#e3c167;font-weight:700}}
.pills{{display:flex;flex-wrap:wrap;gap:16px;margin-top:34px}}
.pills span{{font-family:Mono;font-size:25px;letter-spacing:3px;color:#e3c167;border:2px solid rgba(227,193,103,.75);border-radius:40px;padding:10px 24px}}
.foot{{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;font-weight:600;font-size:21px;letter-spacing:4px;color:#b9c3dc;z-index:5}}
.foot span:last-child{{color:#e3c167}}
"""
BODY=f'''<div class="photo"></div><div class="shade"></div>
<div class="seal"><div class="s1">COMO TRABALHAMOS</div><div class="s2">O ESCRITÓRIO</div></div>
<div class="bottom"><h1>Esteja onde estiver, <em>estamos ao seu lado.</em></h1>
<p>Os documentos chegam por e&#8209;mail ou WhatsApp, em Portugal ou no estrangeiro, e o processo pode avançar <b>sem deslocações.</b></p>
<div class="pills"><span>VIDEOCHAMADA</span><span>WHATSAPP</span><span>E&#8209;MAIL</span><span>PRESENCIAL</span></div></div>
<div class="foot"><span>MIGUEL COSTA GOMES · ADVOGADO</span><span>@MCG.ADVOGADO</span></div>'''
JS="""()=>{const out=[];document.querySelectorAll('p').forEach(p=>{const c=p.cloneNode(true);c.style.textAlign='left';c.style.visibility='hidden';p.parentNode.insertBefore(c,p);
const w=p.clientWidth;const r=document.createRange();r.selectNodeContents(c);const rects=[...r.getClientRects()];const lines={};
rects.forEach(q=>{const k=Math.round(q.top);lines[k]=Math.max(lines[k]||0,q.right)});const ks=Object.keys(lines).map(Number).sort((a,b)=>a-b);
const L=c.getBoundingClientRect().left;let m=0;ks.slice(0,-1).forEach(k=>{m=Math.max(m,w-(lines[k]-L))});out.push([p.innerText.slice(0,30),Math.round(m)]);c.remove()});
const b=document.querySelector('.bottom').getBoundingClientRect();out.push(['bottom_end',Math.round(b.bottom)]);return out}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    open(B+'s1.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{BODY}</body></html>')
    pg.goto('file://'+B+'s1.html'); pg.wait_for_timeout(800)
    print(pg.evaluate(JS)); pg.screenshot(path=B+'s1.png')
    Image.open(B+'s1.png').convert('RGB').save(OUT+'0900-como-trabalhamos-1.jpg',quality=92)
    b.close()
im=Image.open(OUT+'0900-como-trabalhamos-1.jpg')
print([im.getpixel(xy) for xy in ((20,1300),(1060,1000),(540,1330))])
sh=Image.new('RGB',(1620,1350),(255,255,255)); sh.paste(im,(0,0)); sm=im.resize((540,675)); sh.paste(sm,(1080,0)); sh.save(B+'sheet.jpg',quality=88)
