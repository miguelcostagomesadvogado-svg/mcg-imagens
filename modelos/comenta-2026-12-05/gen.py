# Carrossel "O Advogado comenta" de 5 dez. 2026 (07h00): as 4 notícias comentadas a 4 dez. nas páginas dos media.
import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-05/").replace("build/d22/","build/c05/"))
CSS=""":root{--a1:#e3c167;--a2:#8ec5ff}
.sticker{background:#c8414b;color:#fff;border:4px solid #e3c167}
.top{position:absolute;left:0;right:0;top:0;height:580px;background-size:cover;z-index:0}
.fade{position:absolute;left:0;right:0;top:250px;height:332px;z-index:1;background:linear-gradient(to bottom,rgba(15,31,61,0),#10203f 92%)}
.dark{position:absolute;left:0;right:0;top:0;height:150px;z-index:1;background:linear-gradient(to bottom,rgba(15,31,61,.85),rgba(15,31,61,0))}
.nw{position:absolute;left:80px;right:80px;top:512px;z-index:3;display:flex;flex-direction:column}
.tag{align-self:flex-start;font-family:AB;font-size:30px;background:#e3c167;color:#0f1f3d;padding:9px 20px;letter-spacing:1px}
.nw h1{font-size:58px;margin-top:20px}
.nt{font-size:30px;line-height:1.4;color:#c9d2e6;margin-top:14px}
.sep{margin-top:26px;padding-top:22px;border-top:2px solid rgba(227,193,103,.55);font-family:Mono;font-size:27px;letter-spacing:4px;color:#e3c167}
.nw p{font-size:35px;line-height:1.45;margin-top:14px}
.nw .law{margin-top:22px}"""
def noticia(foto,pos,tag,titulo,facto,texto,lei):
    return f'''<div class="top" style="background-image:url(file://{F}{foto});background-position:{pos}"></div><div class="dark"></div><div class="fade"></div>
<div class="nw"><div class="tag">{tag}</div><h1>{titulo}</h1><div class="nt">{facto}</div>
<div class="sep">O ADVOGADO COMENTA</div><p>{texto}</p><div class="law">{lei}</div></div>'''
AREA='O ADVOGADO COMENTA'
S=[]
S.append('<div class="photo" style="background-image:url(file://'+F+'comenta5-capa-mulher-telemovel-b.jpg);background-position:center 100%;height:1000px;bottom:auto"></div><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,31,61,.45) 0%,rgba(15,31,61,0) 14%,rgba(15,31,61,0) 40%,rgba(15,31,61,.8) 58%,#0f1f3d 72%)"></div>'+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">4 NOTÍCIAS · 5 DEZ</div><div class="lab">O ADVOGADO COMENTA</div>
<h1 style="font-size:66px">Quatro notícias da semana. <em>O que diz a lei em cada uma?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
S.append(noticia('comenta5-textil-mulher-costura.jpg','center 28%','1 · INSOLVÊNCIA','Souberam da insolvência <em>por SMS.</em>',
 'Famalicão, 1&nbsp;dez.: os 43&nbsp;trabalhadores de uma têxtil foram avisados por mensagem, à noite.',
 'A insolvência não acaba, por si só, com os contratos de trabalho. Os salários, subsídios e compensações em dívida reclamam&#8209;se no processo, <b>dentro do prazo fixado na sentença.</b>',
 'Código do Trabalho, art. 347.º · CIRE, art. 128.º'))
S.append(noticia('comenta5-chaves-mulher-recebe.jpg','center 60%','2 · BURLAS','1.461 denúncias de <em>falso arrendamento.</em>',
 'PSP, 2&nbsp;dez.: de janeiro a outubro, as denúncias subiram cerca de 16%.',
 'Não pague sinal nem caução antes de visitar a casa e de confirmar, no registo predial, quem é o dono. Se for enganada, <b>apresente queixa depressa e avise logo o banco.</b>',
 'Código Penal · Burla'))
S.append(noticia('comenta5-emigrar-mulher-aeroporto.jpg','center 40%','3 · EMIGRAÇÃO','Espanha volta a ser <em>o principal destino.</em>',
 'Observatório da Emigração, 2&nbsp;dez.: 11.514&nbsp;portugueses foram viver para Espanha em 2025.',
 'Quem vai viver para fora deve comunicar às Finanças a nova morada. Enquanto não o fizer, a mudança não conta perante o Fisco <b>e pode perder prazos sem dar por isso.</b>',
 'Lei Geral Tributária, art. 19.º'))
S.append(noticia('comenta5-conduzir-mulher-volante.jpg','center 60%','4 · ESTRADA','Três condutores detidos <em>em três dias.</em>',
 'PSP, distrito de Braga, 2&nbsp;dez.: dois por álcool ao volante e um por recusar o teste.',
 'A partir de 1,2&nbsp;g/l, conduzir com álcool é crime. Além da pena, o tribunal proíbe de conduzir entre 3&nbsp;meses e 3&nbsp;anos. <b>Recusar o teste também é crime.</b>',
 'Código Penal, arts. 292.º e 69.º'))
S.append(photo('miguel-oficial-secretaria.jpg','center 30%')+"""<div class="bottom"><div class="lab">O ADVOGADO COMENTA</div>
<h1 style="font-size:54px">Por trás de cada notícia <em>há direitos e prazos.</em></h1>"""+CONTACT+"""<div class="mini">Guarde e partilhe com quem precisa de saber.</div></div>""")
P={f'0700-carrossel-{i}':doc(CSS,b+hud(i,AREA)+FOOT) for i,b in enumerate(S,1)}
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page()
    for k,h in P.items():
        pg.set_viewport_size({'width':1080,'height':1350})
        fn=B+k+'.html'; open(fn,'w').write(h); pg.goto('file://'+fn); pg.wait_for_timeout(600)
        over=pg.evaluate("(()=>{const e=document.querySelector('.nw');if(!e)return 0;return Math.round(e.getBoundingClientRect().bottom)})()")
        pg.screenshot(path=B+k+'.png'); Image.open(B+k+'.png').convert('RGB').save(OUT+k+'.jpg',quality=92)
        print(k,'fim do texto em',over)
    b.close()
