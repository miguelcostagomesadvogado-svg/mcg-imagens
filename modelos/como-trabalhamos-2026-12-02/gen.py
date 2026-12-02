import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/mcg-imagens'; F=R+'/fotos/'; OUT=R+'/2026-12-02/'; B='/home/claude/build/ct02/'
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
CAPA=sys.argv[1] if len(sys.argv)>1 else 'consulta-mulher-telefone-janela.jpg'
POS=sys.argv[2] if len(sys.argv)>2 else 'center 30%'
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
SEAL='<div class="seal"><div class="s1">COMO TRABALHAMOS</div><div class="s2">CONSULTA JURÍDICA</div></div>'
def photo(f,pos): return f'<div class="photo" style="background-image:url(file://{F}{f});background-position:{pos}"></div><div class="shade"></div>'
def step(n,t,p): return f'<div class="step"><div class="num">{n}</div><div class="txt"><h3>{t}</h3><p>{p}</p></div></div>'
def page(body,n): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}{SEAL}<div class="pg">{n}/6</div>{FOOT}</body></html>'
S=[]
PHONE='''<svg style="position:absolute;left:330px;top:210px;z-index:2" width="420" height="560" viewBox="0 0 420 560" fill="none" stroke="#e3c167">
<rect x="110" y="20" width="220" height="420" rx="34" stroke-width="7"/><line x1="185" y1="50" x2="255" y2="50" stroke-width="7" stroke-linecap="round"/>
<rect x="135" y="110" width="140" height="56" rx="18" stroke-width="5" fill="rgba(227,193,103,.15)"/><rect x="165" y="190" width="140" height="56" rx="18" stroke-width="5"/>
<rect x="135" y="270" width="110" height="56" rx="18" stroke-width="5" fill="rgba(227,193,103,.15)"/><circle cx="220" cy="405" r="14" stroke-width="5"/>
<circle cx="210" cy="230" r="200" stroke-width="2" opacity=".25"/><circle cx="210" cy="230" r="260" stroke-width="2" opacity=".12"/></svg>'''
COVER=PHONE if CAPA=='none' else photo(CAPA,POS)
S.append(COVER+'''<div class="bottom"><h1>Precisa de um advogado. <em>O que acontece depois do primeiro contacto?</em></h1>
<div class="swipe">DESLIZE ▶▶</div></div>''')
S.append('<div class="wrap"><h2>O percurso, <em>em 7&nbsp;passos.</em></h2>'+step(1,'Contacto','WhatsApp, telefone, e&#8209;mail ou formulário do site. Diga em poucas palavras o que se passa e se recebeu alguma carta com prazo.')+'</div>')
S.append('<div class="wrap">'+step(2,'Atendimento','Confirmamos se o assunto é da nossa área e dizemos que documentos deve enviar.')+step(3,'Pagamento da consulta','<span style="display:block;font-family:AB;font-size:52px;color:#fff;margin-bottom:6px">100&nbsp;€</span>Paga com cartão, MB&nbsp;WAY, transferência bancária ou em numerário. Depois do pagamento, emitimos a fatura&#8209;recibo.')+'</div>')
S.append('<div class="wrap">'+step(4,'Situação e documentos','Envia a descrição do que se passa e os documentos que tiver, por e&#8209;mail ou por WhatsApp.')+step(5,'Análise prévia','Lemos tudo com atenção e, se faltar alguma coisa, pedimos.')+'</div>')
S.append('<div class="wrap">'+step(6,'Parecer escrito','A nossa posição sobre o assunto, as opções que tem e o passo seguinte.')+step(7,'Esclarecimento de dúvidas','Se ainda tiver dúvidas, falamos consigo por videochamada, por WhatsApp ou presencialmente. Cerca de 30&nbsp;minutos.')+'</div>')
S.append(photo('miguel-cover.jpg','center 30%')+'''<div class="bottom"><h1 style="font-size:58px">E se decidir <em>avançar?</em></h1>
<p>Os honorários são acordados antes de começar. <b>Os 100&nbsp;€ da consulta são descontados.</b></p>
<div class="contact"><b>Miguel Costa Gomes</b> · Advogado · C.P. 11209P<br>miguelcostagomes-11209P@adv.oa.pt · +351 960 225 890</div></div>''')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    for i,h in enumerate(S,1):
        open(f'{B}s{i}.html','w').write(page(h,i)); pg.goto(f'file://{B}s{i}.html'); pg.wait_for_timeout(600)
        pg.screenshot(path=f'{B}s{i}.png'); Image.open(f'{B}s{i}.png').convert('RGB').save(f'{OUT}0900-como-trabalhamos-{i}.jpg',quality=92)
    b.close()
ims=[Image.open(f'{OUT}0900-como-trabalhamos-{i}.jpg') for i in range(1,7)]
sh=Image.new('RGB',(1620,1350))
for k,im in enumerate(ims): sh.paste(im.resize((540,675)),((k%3)*540,(k//3)*675))
sh.save(B+'sheet.jpg',quality=85)
