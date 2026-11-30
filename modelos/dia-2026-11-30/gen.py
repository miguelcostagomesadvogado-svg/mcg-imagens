import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('/home/claude/mcg-imagens/modelos/dia-2026-11-22/gen.py').read()
head=src[:src.index('P={}')].replace("2026-11-22/","2026-11-30/").replace("build/d22/","build/d30/")
exec(head)
exec(src[src.index("SF='"):src.index("VF=")])
P={}
VF='<div style="font-family:AB;font-size:50px;color:#0f1f3d;background:#e3c167;align-self:flex-start;padding:10px 24px">VERDADEIRO OU FALSO?</div>'
AT=""":root{--a1:#ffd166;--a2:#9fd8ff}
.sticker{background:#ffd166;color:#0f1f3d;border:4px solid #fff}
.ficha{margin-top:34px;align-self:center;width:700px;background:#f6f1e6;color:#0f1f3d;padding:30px 38px;transform:rotate(-1.5deg);box-shadow:0 18px 30px rgba(0,0,0,.35)}
.ficha .h{font-family:Mono;font-size:25px;letter-spacing:3px;color:#7a1f2b;margin-bottom:12px}
.ficha .l{display:flex;justify-content:space-between;font-family:Inter;font-weight:600;font-size:30px;padding:9px 0;border-bottom:1px solid rgba(15,31,61,.15)}
.ficha .l span:last-child{color:#7a1f2b}"""
def obra(h=1350,op=.18):
    st=''.join(f'<polygon points="{x},0 {x+40},0 {x+80},50 {x+40},50" fill="#ffd166"/>' for x in range(-40,1120,80))
    y=h-60
    s=f'<g opacity="{op}" transform="translate(0,{y})">{st}</g>'
    cy=190 if h==1350 else 330
    s+=f'<g opacity="{op*1.5}"><rect x="870" y="{cy-70}" width="140" height="150" rx="10" fill="none" stroke="#9fd8ff" stroke-width="6"/><rect x="870" y="{cy-70}" width="140" height="40" fill="#9fd8ff"/><text x="940" y="{cy+50}" text-anchor="middle" font-family="AB" font-size="58" fill="#fff">31</text><text x="940" y="{cy-40}" text-anchor="middle" font-family="Mono" font-size="24" fill="#0f1f3d">DEZ</text></g>'
    return f'<div class="deco"><svg width="1080" height="{h}">{s}</svg></div>'
AA='ACIDENTES DE TRABALHO'
A=[]
A.append(photo('revisao-fisio-ombro.jpg','82% 30%')+'''<div class="bottom"><div class="sticker" style="margin-bottom:44px">AMANHÃ COMEÇA DEZEMBRO</div><div class="lab">A HISTÓRIA DA SÓNIA</div>
<h1 style="font-size:66px">O ombro piorou depois da alta. <em>O caso não acabou ali.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>''')
A.append(obra()+'''<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>As dores <em>voltaram.</em></h1>
<div class="ficha"><div class="h">ACIDENTE DE TRABALHO</div><div class="l"><span>Lesão</span><span>Ombro direito</span></div><div class="l"><span>Alta</span><span>Há dois anos</span></div><div class="l"><span>Hoje</span><span>Pior do que estava</span></div></div>
<p>A Sónia ficou com uma pequena incapacidade. Este ano, já não consegue <b>levantar as caixas</b> que levantava.</p></div>''')
A.append(obra()+'''<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Já tive alta. O processo acabou e não há nada a fazer.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>E vai aguentando, com uma pensão que já não corresponde ao que <b>o corpo consegue fazer.</b></p></div>''')
A.append(obra(op=.12)+'''<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Pode pedir <em>a revisão.</em></h1>
<p>Se a lesão se agravar, ou se houver recidiva ou recaída, as prestações podem ser revistas e aumentadas. O pedido pode ser feito <b>pela própria sinistrada.</b></p><div class="law">Lei n.º 98/2009, art. 70.º, n.ºs 1 e 2</div></div>''')
A.append(obra(op=.12)+'''<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Uma vez <em>por ano.</em></h1>
<div class="warn">A revisão pode ser pedida <b>uma vez em cada ano civil.</b> Quem paga a pensão também a pode pedir, se a lesão melhorar.</div>
<p>Guarde relatórios médicos, exames e receitas que mostrem o agravamento.</p><div class="law">Lei n.º 98/2009, art. 70.º, n.º 3</div></div>''')
A.append(photo('miguel-cover.jpg','center 30%')+'''<div class="bottom"><div class="lab">O DIREITO DELA</div>
<h1 style="font-size:56px">A Sónia tinha direito a pedir a revisão. <em>A alta não fechou a porta.</em></h1>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''')
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(AT,b+hud(i,AA)+FOOT)
NEWS=""":root{--a1:#e3c167;--a2:#9fd8ff}
.ln{font-size:31px;line-height:1.45;margin-top:16px;text-align:justify;hyphens:none}.ln b{color:#e3c167}"""
P['1800-imagem']=doc(NEWS,'''<div class="photo" style="background-image:url(file://'''+F+'''dados-mulher-telemovel.jpg);background-position:center 35%;height:560px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:280px;height:300px;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d)"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">O ADVOGADO COMENTA</div>
<div style="position:absolute;top:56px;right:70px;z-index:5;font-family:Mono;font-size:26px;color:#0f1f3d;background:#9fd8ff;padding:8px 16px;transform:rotate(3deg)">CIBERATAQUE · 26 NOV</div>
<div style="position:absolute;left:80px;right:80px;top:470px;z-index:3">
<h1 style="font-size:52px">Ataque a uma plataforma municipal: <em>dados de utilizadores obtidos.</em></h1>
<div class="ln"><b>O que aconteceu:</b> a Câmara de Oeiras informou que houve “um acesso não autorizado” à plataforma O Meu Bairro. As palavras-passe foram anuladas.</div>
<div class="ln"><b>O que diz a lei:</b> se a violação puder trazer risco elevado para os seus direitos, tem de ser avisado sem demora, em linguagem clara.</div>
<div class="ln"><b>Para si:</b> mude a palavra-passe e não abra links de SMS suspeitos.</div>
<div class="law">RGPD, art. 34.º, n.ºs 1 e 2</div></div>'''+FOOT)
P['0700-story-1']=story(AT,obra(1920),'''<div class="sticker" style="align-self:flex-start">AMANHÃ É DEZEMBRO</div><h1 style="font-size:80px">Teve um acidente de trabalho e a lesão piorou depois da alta?</h1><p style="font-size:44px;text-align:left">O processo pode não estar fechado.</p>''')
P['0700-story-2']=story(AT,obra(1920),VF+'''<h1 style="font-size:76px;margin-top:50px">“Depois da alta, a incapacidade fica fixada para sempre.”</h1>''')
P['0700-story-3']=story(AT,obra(1920),'''<div style="font-family:AB;font-size:130px;color:#ff7a6b">FALSO.</div><p style="font-size:46px;text-align:left">Se a lesão se agravar, pode pedir a revisão das prestações. <b>Uma vez em cada ano civil.</b></p><div class="law" style="font-size:28px">Lei n.º 98/2009, art. 70.º</div>''')
P['2100-story']=story(AT,'','''<div class="sticker" style="align-self:flex-start">NOVA PUBLICAÇÃO</div><h1 style="font-size:72px">A lesão piorou depois da alta? <em>Pode pedir a revisão.</em></h1><p style="font-size:42px;text-align:left">Veja a história da Sónia no post de hoje. Deixe a sua dúvida nos comentários do post.</p>''','revisao-fisio-ombro-2.jpg','60% center')
CX=""":root{--a1:#e3c167;--a2:#e3c167}"""
QM='<div class="deco"><svg width="1080" height="1920">'+''.join(f'<text x="{x}" y="{y}" font-family="AB" font-size="{s}" fill="#e3c167" opacity="{o}">?</text>' for x,y,s,o in [(760,520,260,.18),(120,1500,200,.12),(850,1380,140,.2),(60,700,120,.1)])+'</svg></div>'
P['2130-story-caixinha']=story(CX,QM,'''<div style="font-family:AB;font-size:34px;color:#0f1f3d;background:#e3c167;align-self:flex-start;padding:10px 22px;letter-spacing:1px">CAIXINHA DE PERGUNTAS</div><h1 style="font-size:96px;margin-top:40px">Caixinha de <em>perguntas</em></h1><p style="font-size:46px;text-align:left">Tem uma dúvida sobre os seus direitos? Escreva-a nos comentários da publicação das 12h30 de hoje. <b>As melhores têm resposta no domingo.</b></p>''')
only=sys.argv[1:]
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page()
    for k,h in P.items():
        if only and k not in only: continue
        H=1920 if 'story' in k else 1350
        pg.set_viewport_size({'width':1080,'height':H})
        fn=B+k+'.html'; open(fn,'w').write(h); pg.goto('file://'+fn); pg.wait_for_timeout(600)
        pg.screenshot(path=B+k+'.png'); Image.open(B+k+'.png').convert('RGB').save(OUT+k+'.jpg',quality=92)
    b.close()
print('ok',len(P))
