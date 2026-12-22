# «Como trabalhamos» 22 dez. 2026, 10h00 · carrossel · ÁREAS DE PRÁTICA · Portugueses no estrangeiro. Base: modelos/como-trabalhamos-2026-12-18/gen.py (descende do de 11 dez.).
# Sem artigos de lei nem valores. Guia ESTRANGEIRO (regra de 21 dez. 2026): etiqueta na capa e apelo no fecho.
import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/mcg-imagens'; F=R+'/fotos/'; OUT=R+'/2026-12-22/'; B='/home/claude/build/ct22/t/'
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
CAPA=sys.argv[1] if len(sys.argv)>1 else 'ct-emig-arvore.jpg'
POS=sys.argv[2] if len(sys.argv)>2 else 'center 0%'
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
.pg{{position:absolute;top:58px;right:80px;font-family:Mono;font-size:26px;letter-spacing:3px;color:#e3c167;z-index:6}}
.wrap{{position:absolute;left:80px;right:80px;top:200px;bottom:150px;display:flex;flex-direction:column;justify-content:center;z-index:3}}
h1{{font-family:AB;font-size:70px;line-height:1.1;color:#fff}}
h1 em{{font-style:normal;color:#e3c167}}
h2{{font-family:AB;font-size:66px;line-height:1.12;color:#fff;margin-bottom:20px}}
h2 em{{font-style:normal;color:#e3c167}}
.step{{display:flex;gap:38px;align-items:flex-start;margin-top:64px}}
.num{{flex:0 0 124px;height:124px;border-radius:50%;background:#e3c167;color:#0f1f3d;font-family:AB;font-size:66px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 8px rgba(227,193,103,.18)}}
.txt h3{{font-family:AB;font-size:54px;line-height:1.1;color:#e3c167;margin-top:6px}}
.txt p{{font-size:39px;line-height:1.45;text-align:justify;hyphens:none;margin-top:12px}}
.txt p b{{color:#fff;font-weight:700}}
.line{{width:4px;height:44px;background:rgba(227,193,103,.5);margin:6px 0 -38px 50px}}
.photo{{position:absolute;inset:0;background-size:cover;background-position:center}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,31,61,.70) 0%,rgba(15,31,61,0) 24%,rgba(15,31,61,0) 40%,rgba(15,31,61,.82) 60%,#0f1f3d 80%)}}
.bottom{{position:absolute;left:80px;right:80px;bottom:130px;z-index:3}}
.bottom p{{font-size:36px;line-height:1.45;text-align:justify;hyphens:none;margin-top:24px}}
.bottom p b{{color:#e3c167}}
.swipe{{margin-top:28px;font-family:Mono;font-size:30px;letter-spacing:4px;color:#e3c167}}
.contact{{margin-top:26px;font-size:27px;line-height:1.6;border-top:1px solid rgba(227,193,103,.6);padding-top:20px}}
.contact b{{color:#e3c167}}
.foot{{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;font-weight:600;font-size:21px;letter-spacing:4px;color:#b9c3dc;z-index:5}}
.foot span:last-child{{color:#e3c167}}
"""
FOOT='<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(to top,#0f1f3d 55%,rgba(15,31,61,0));z-index:4"></div><div class="foot"><span>MIGUEL COSTA GOMES · ADVOGADO</span><span>@MCG.ADVOGADO</span></div>'
SEAL='<div class="seal"><div class="s1">COMO TRABALHAMOS</div><div class="s2">ÁREAS DE PRÁTICA</div></div>'
def photo(f,pos): return f'<div class="photo" style="background-image:url(file://{F}{f});background-position:{pos}"></div><div class="shade"></div>'
def step(n,t,p): return f'<div class="step"><div class="num">{n}</div><div class="txt"><h3>{t}</h3><p>{p}</p></div></div>'
def pgn(n): return '' if n==1 else '<div class="pg">%d/6</div>'%n
def page(body,n): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}{SEAL}{pgn(n)}{FOOT}{GUIA if n==1 else ""}</body></html>'
S=[]
CSS+="""
.lead{font-size:44px;line-height:1.48;text-align:justify;hyphens:none;margin-top:34px}
.lead b{color:#e3c167;font-weight:700}
.list{margin-top:40px}
.li{display:flex;gap:30px;align-items:center;margin-top:30px;font-size:40px;line-height:1.3}
.li i{flex:0 0 22px;height:22px;border-radius:50%;background:#e3c167;box-shadow:0 0 0 7px rgba(227,193,103,.18)}
.rule{width:120px;height:3px;background:#e3c167;margin-top:40px}
"""
S=[]
def hd(n,t): return f'<div class="step" style="margin-top:0;align-items:center"><div class="num">{n}</div><div class="txt"><h3 style="margin-top:0">{t}</h3></div></div>'
CSS+="""
.ref{font-family:Mono;font-size:25px;letter-spacing:2px;color:#b9c3dc;margin-top:26px}
"""
CSS+="""
.guia{position:absolute;top:158px;left:80px;z-index:6;background:#e3c167;color:#0f1f3d;font-weight:700;font-size:22px;letter-spacing:2px;padding:10px 18px;border-radius:8px}
"""
GUIA='<div class="guia">COM GUIA · comente ESTRANGEIRO</div>'
FECHO=sys.argv[3] if len(sys.argv)>3 else 'miguel-oficial-retrato.jpg'
S.append(f'''<div class="photo" style="background-image:url(file://{F}{CAPA});background-position:{POS}"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,31,61,.75) 0%,rgba(15,31,61,0) 16%,rgba(15,31,61,0) 62%,rgba(15,31,61,.9) 76%,#0f1f3d 84%)"></div>
<div class="bottom" style="bottom:118px"><h1 style="font-size:58px">Vive fora?<br><em>Os seus assuntos<br>em Portugal, tratados<br>à distância.</em></h1>
<div class="swipe" style="margin-top:18px">DESLIZE ▶▶</div></div>''')
def lst(items): return '<div class="list">'+''.join(f'<div class="li"><i></i><span>{t}</span></div>' for t in items)+'</div>'
S.append('<div class="wrap"><h2>Vive lá fora,<br><em>com assuntos cá.</em></h2><div style="height:40px"></div>'+hd(1,'O que tratamos')+lst(['Heranças e partilhas','Compra e venda de casa','Finanças','Divórcio e filhos','Acidentes nas férias','Outros'])+'</div>')
S.append('<div class="wrap"><h2>Quem a representa<br><em>em Portugal.</em></h2><div style="height:40px"></div>'+hd(2,'Representação global')+'<p class="lead">Representação global em Portugal,<br>de forma englobada. Inclui:</p>'+lst(['<span><b style="color:#e3c167">Representação forense</b><br>nos tribunais</span>','<span><b style="color:#e3c167">Representação fiscal</b><br>junto das Finanças</span>'])+'</div>')
S.append('<div class="wrap"><h2>Não precisa de vir<br><em>para começar.</em></h2><div style="height:40px"></div>'+hd(3,'À distância')+lst(['Reunião por videochamada','Documentos por e&#8288;-&#8288;mail ou WhatsApp','Procuração para o advogado<br>a representar'])+'</div>')
S.append('<div class="wrap"><h2>Em português,<br><em>e não só.</em></h2><div style="height:40px"></div>'+hd(4,'Atendimento')+'<p class="lead">Atendimento em<br><b>português e inglês,</b><br>com boa compreensão<br>de <b>francês.</b></p><div class="rule"></div><p class="lead">Por marcação, de segunda a sexta,<br>das 8h às 21h. Dá jeito a quem<br>vive noutro fuso horário.</p></div>')
S.append(photo(FECHO,'center 25%')+'''<div class="bottom"><h1 style="font-size:50px">Esteja onde estiver,<br><em>estamos ao seu lado.</em></h1>
<p style="text-align:left;font-size:36px;margin-top:20px"><b style="font-family:AB;font-size:48px;letter-spacing:1px">Comente ESTRANGEIRO</b><br>e envio-lhe o guia «Vive no estrangeiro?<br>Os seus assuntos em Portugal».</p>
<p style="margin-top:10px">Guarde e partilhe.</p>
<div class="contact"><b>Miguel Costa Gomes</b> · Advogado · C.P. 11209P<br>miguelcostagomes-11209P@adv.oa.pt · +351 960 225 890</div></div>''')
JS="""()=>{const out=[];document.querySelectorAll('p').forEach(p=>{const c=p.cloneNode(true);c.style.textAlign='left';c.style.visibility='hidden';p.parentNode.insertBefore(c,p);
const w=p.clientWidth;const r=document.createRange();r.selectNodeContents(c);const rects=[...r.getClientRects()];const lines={};
rects.forEach(q=>{const k=Math.round(q.top);lines[k]=Math.max(lines[k]||0,q.right)});const ks=Object.keys(lines).map(Number).sort((a,b)=>a-b);
const L=c.getBoundingClientRect().left;let m=0;ks.slice(0,-1).forEach(k=>{m=Math.max(m,w-(lines[k]-L))});out.push([p.innerText.slice(0,30),Math.round(m)]);c.remove()});return out}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    for i,h in enumerate(S,1):
        open(f'{B}s{i}.html','w').write(page(h,i)); pg.goto(f'file://{B}s{i}.html'); pg.wait_for_timeout(700)
        print(i,pg.evaluate(JS)); pg.screenshot(path=f'{B}s{i}.png'); Image.open(f'{B}s{i}.png').convert('RGB').save(f'{OUT}1000-como-trabalhamos-{i}.jpg',quality=92)
    b.close()
ims=[Image.open(f'{OUT}1000-como-trabalhamos-{i}.jpg') for i in range(1,7)]
sh=Image.new('RGB',(1620,1350))
for k,im in enumerate(ims): sh.paste(im.resize((540,675)),((k%3)*540,(k//3)*675))
sh.save(B+'sheet.jpg',quality=85)
for i in (2,3,4,5):
    im=ims[i-1]; print(i,[im.getpixel(xy) for xy in ((40,300),(1040,1000),(540,1200))])
