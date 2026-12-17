# «Como trabalhamos» 17 dez. 2026 · duas imagens únicas:
#   pagamento (10h00, O ESCRITÓRIO, formas de pagamento) e carta (19h00, CONSULTA JURÍDICA, carta com prazo; peça de 14 dez. recuperada).
# Base: modelos/como-trabalhamos-2026-12-16/gen_parecer.py. Uso: python3 gen.py pagamento|carta
import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/mcg-imagens'; F=R+'/fotos/'; OUT=R+'/2026-12-17/'; B='/home/claude/build/ct17/'
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
PECAS={
 'pagamento':dict(foto='ct-pagamento-banco.jpg',left=140,top=-70,width=800,selo='O ESCRITÓRIO',saida='1000-como-trabalhamos-1.jpg',btop=730,
  h1='Como se pagam<br><em>os honorários.</em>',
  p='<b>Numerário, MB WAY, transferência bancária,</b><br>cartão bancário, Stripe ou Revolut. Também em<br>prestações, com cartão Visa ou Mastercard, ou por<br>pagamento faseado bancário. Depois do pagamento,<br>é emitida a fatura-recibo.',
  cta='ainda anda com dinheiro na carteira?'),
 'carta':dict(foto='ct-carta-blazer-branco.jpg',left=140,top=-95,width=800,selo='CONSULTA JURÍDICA',saida='1900-como-trabalhamos-1.jpg',btop=770,
  h1='Recebeu uma carta<br><em>com prazo? Diga-o logo.</em>',
  p='No primeiro contacto, indique se recebeu alguma<br>carta, notificação ou citação e em que data.<br><b>Há prazos que não esperam.</b> Guarde o envelope:<br>a data conta.',
  cta='abre o correio no próprio dia?'),
}
K=sys.argv[1]; P=PECAS[K]; FOTO=P['foto']; POS='center 0%'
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
.bottom{{position:absolute;left:80px;right:80px;top:770px;z-index:3}}
h1{{font-family:AB;font-size:58px;line-height:1.1;color:#fff}}
h1 em{{font-style:normal;color:#e3c167}}
.bottom p{{font-size:35px;line-height:1.4;text-align:justify;hyphens:none;margin-top:18px}}
.bottom p b{{color:#e3c167;font-weight:700}}
.cta{{margin-top:22px;border-top:1px solid rgba(227,193,103,.6);padding-top:18px;font-size:33px;line-height:1.4}}
.cta b{{color:#e3c167}}
.cta div+div{{margin-top:8px;font-family:Mono;font-size:27px;letter-spacing:3px;color:#e3c167}}
.foot{{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;font-weight:600;font-size:21px;letter-spacing:4px;color:#b9c3dc;z-index:5}}
.foot span:last-child{{color:#e3c167}}
"""
BODY=f'''<div class="photo" style="background-size:cover;filter:blur(26px) brightness(.55);transform:scale(1.12)"></div>
<div style="position:absolute;left:0;right:0;top:0;height:880px;overflow:hidden"><img src="file://{F}{FOTO}" style="position:absolute;left:{P['left']}px;top:{P['top']}px;width:{P['width']}px;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%)"></div>
<div class="shade" style="height:900px;background:linear-gradient(180deg,rgba(15,31,61,.92) 0%,rgba(15,31,61,.5) 11%,rgba(15,31,61,0) 24%,rgba(15,31,61,0) {P.get('fade',72)}%,rgba(18,37,80,.92) {P.get('fade',72)+11}%,#122550 {P.get('fade',72)+17}%)"></div>
<div class="seal"><div class="s1">COMO TRABALHAMOS</div><div class="s2">{P['selo']}</div></div>
<div class="bottom" style="top:{P['btop']}px"><h1>{P['h1']}</h1>
<p style="text-align:left">{P['p']}</p>
<div class="cta"><div><b>Comente:</b> {P['cta']}</div><div>GUARDE E PARTILHE</div></div></div>
<div class="foot"><span>MIGUEL COSTA GOMES · ADVOGADO</span><span>@MCG.ADVOGADO</span></div>'''
JS="""()=>{const out=[];document.querySelectorAll('p').forEach(p=>{const c=p.cloneNode(true);c.style.textAlign='left';c.style.visibility='hidden';p.parentNode.insertBefore(c,p);
const w=p.clientWidth;const r=document.createRange();r.selectNodeContents(c);const rects=[...r.getClientRects()];const lines={};
rects.forEach(q=>{const k=Math.round(q.top);lines[k]=Math.max(lines[k]||0,q.right)});const ks=Object.keys(lines).map(Number).sort((a,b)=>a-b);
const L=c.getBoundingClientRect().left;let m=0;ks.slice(0,-1).forEach(k=>{m=Math.max(m,w-(lines[k]-L))});out.push([p.innerText.slice(0,30),Math.round(m)]);c.remove()});
const b=document.querySelector('.bottom').getBoundingClientRect();out.push(['bottom_end',Math.round(b.bottom)]);return out}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    open(B+K+'.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{BODY}</body></html>')
    pg.goto('file://'+B+K+'.html'); pg.wait_for_timeout(800)
    print(pg.evaluate(JS)); pg.screenshot(path=B+K+'.png')
    Image.open(B+K+'.png').convert('RGB').save(OUT+P['saida'],quality=92)
    b.close()
im=Image.open(OUT+P['saida'])
print(im.size,[im.getpixel(xy) for xy in ((20,1300),(1060,1000),(540,1330))])
sh=Image.new('RGB',(1080,1350),(255,255,255)); sh.paste(im,(0,0)); sh.save(B+'folha-'+K+'.jpg',quality=88)
