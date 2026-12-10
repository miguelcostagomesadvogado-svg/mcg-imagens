import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-10/").replace("build/d22/","build/d10/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
def luzes(op=1):
    b=''
    import math
    for i in range(14):
        x=40+i*75; y=70+int(40*math.sin(i*0.9))
        b+=f'<circle cx="{x}" cy="{y+1180}" r="9" fill="#e3c167" opacity=".8"/><circle cx="{x}" cy="{y+1180}" r="22" fill="#e3c167" opacity=".18"/>'
    b+='<path d="M0 1240 Q270 1300 540 1240 T1080 1240" stroke="#9fd8ff" stroke-width="2" fill="none" opacity=".6"/>'
    for i in range(5):
        x=120+i*210
        b+=f'<path d="M{x} 1110 l18 36 l40 6 l-29 28 l7 40 l-36 -19 l-36 19 l7 -40 l-29 -28 l40 -6 z" fill="none" stroke="#e3c167" stroke-width="2" opacity=".5"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.35*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
def chaves(op=1):
    b=''
    for i in range(4):
        x=90+i*250; y=1120
        b+=f'<circle cx="{x}" cy="{y}" r="34" fill="none" stroke="#e3c167" stroke-width="4"/><rect x="{x+34}" y="{y-6}" width="120" height="12" fill="none" stroke="#e3c167" stroke-width="4"/><rect x="{x+120}" y="{y+6}" width="12" height="26" fill="none" stroke="#e3c167" stroke-width="3"/><rect x="{x+142}" y="{y+6}" width="12" height="18" fill="none" stroke="#e3c167" stroke-width="3"/>'
        b+=f'<rect x="{x-40}" y="{y+70}" width="180" height="110" fill="none" stroke="#9fd8ff" stroke-width="3"/><path d="M{x-50} {y+72} L{x+50} {y+10} L{x+150} {y+72}" fill="none" stroke="#9fd8ff" stroke-width="3"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.22*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'

# CARROSSEL A — heranças (conta conjunta com quem morreu)
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> tem conta conjunta com os seus pais?</div>'
AA='HERANÇAS'
A=[]
A.append(photo('2026-12-10-a-arvore2.jpg','62% center')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">CABAZ DE NATAL · 9 DEZ</div><div class="lab">A HISTÓRIA DA RUTE</div>
<h1 style="font-size:58px">A conta era dela e do pai. <em>O dinheiro é todo dela?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(luzes()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>O primeiro Natal <em>sem o pai.</em></h1>
<p>O cabaz de Natal chegou esta semana aos 58,46&nbsp;€, diz a DECO PROteste. A Rute foi ao multibanco buscar dinheiro para as compras. A conta era dela e do pai, que morreu em outubro. <b>O cartão ainda funcionava.</b></p></div>""")
A.append(luzes()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“A conta também é minha. Posso levantar tudo.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Ter o nome na conta deixa movimentá-la. <b>Não quer dizer que o dinheiro seja todo seu.</b></p></div>""")
A.append(luzes(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Conta de dois: <em>metade de cada.</em></h1>
<p>Salvo prova em contrário, o dinheiro de uma conta com dois titulares presume-se dos dois, em partes iguais. <b>A parte do pai entra na herança.</b></p><div class="law">Código Civil</div></div>""")
A.append(luzes(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Gastar a parte do pai <em>tem contas a prestar.</em></h1>
<div class="warn">Os outros herdeiros podem pedir que essa parte seja descontada na partilha. <b>O que pagou pela herança, como o funeral, conta a seu favor.</b></div><p>Guarde os extratos e os recibos.</p></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA RUTE</div>
<h1 style="font-size:48px">A Rute tinha direito à sua metade. <em>E a reaver o que pagou pelo funeral.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AA)+FOOT)

# CARROSSEL B — Património (contrato-promessa: sinal em dobro)
COMP='<div class="mini" style="color:#e3c167;font-size:28px;margin-top:12px">Comente: já assinou algum contrato-promessa?</div>'
BP=[]
BP.append(pslide(1,"""<div class="pbottom"><div class="tag">AVALIAÇÃO BANCÁRIA · INE</div><div class="k" style="margin-top:6px">A HISTÓRIA DA CAROLINA</div>
<div class="t" style="font-size:64px">Pagou o sinal. <i>O vendedor desistiu.</i></div></div>""",'2026-12-10-b-assina.jpg','center 30%'))
BP.append(pslide(2,"""<div class="pw"><div class="k">O CONFLITO</div><div class="t">Casas a 2.282&nbsp;€ o metro. <i>Um sinal de 30.000&nbsp;€.</i></div><div class="rule"></div>
<div class="b">A Carolina assinou o contrato-promessa e pagou o sinal. Um mês depois, o vendedor recebeu uma proposta mais alta e desistiu.</div></div>"""))
BP.append(pslide(3,"""<div class="pw"><div class="k">O ERRO COMUM</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«Devolvo-lhe o sinal e fica tudo resolvido.»</div><div class="rule"></div>
<div class="b">É o que o vendedor propõe. <i style="color:#e3c167">A lei dá-lhe mais do que isso.</i></div></div>"""))
BP.append(pslide(4,"""<div class="pw"><div class="k">A REGRA</div><div class="t">Quem recebeu o sinal e não cumpre <i>devolve o dobro.</i></div><div class="rule"></div>
<div class="b">Se for o comprador a desistir, perde o sinal que pagou.</div>
<div class="ref">CÓDIGO CIVIL · ART. 442.º, N.º 2</div></div>"""))
BP.append(pslide(5,"""<div class="pw"><div class="k">ATENÇÃO</div><div class="t">Leia o contrato <i>antes de assinar.</i></div><div class="rule"></div>
<div class="b">Em regra, havendo sinal, não se pede outra indemnização, salvo se o contrato disser outra coisa. Guarde o contrato e o comprovativo da transferência.</div></div>"""))
BP.append(pslide(6,"""<div class="pbottom"><div class="k">O DIREITO DA CAROLINA</div><div class="t" style="font-size:50px">Tinha direito a receber <i>60.000&nbsp;€, o sinal em dobro.</i></div>"""+COMP+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""",'miguel-cover.jpg','center 20%'))
for i,b in enumerate(BP,1): P[f'2000-carrossel-{i}']=doc(PAT,b+FOOT)

KEY=""":root{--a1:#e3c167;--a2:#9fd8ff}"""
def unica(foto,pos,selo,pergunta,resp,texto,lei,top=600,fs=56,rs=92):
    return doc(KEY,'''<div class="photo" style="background-image:url(file://'''+F+foto+''');background-position:'''+pos+''';height:740px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:380px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">'''+selo+'''</div>
<div style="position:absolute;left:80px;right:80px;top:'''+str(top)+'''px;z-index:3">
<h1 style="font-size:'''+str(fs)+'''px;padding-right:30px">'''+pergunta+'''</h1>
<div style="font-family:AB;font-size:'''+str(rs)+'''px;color:#e3c167;margin-top:10px">'''+resp+'''</div>
<p style="font-size:32px;margin-top:6px">'''+texto+'''</p>
<div class="law">'''+lei+'''</div></div>'''+FOOT)


P['1030-imagem']=unica('2026-12-10-pode-chamine.jpg','center 45%','PODE OU NÃO PODE?','O vizinho pode deixar o fumo da lareira entrar-me em casa?','DEPENDE.',
 'O fumo normal de uma chaminé tem de ser aceite. <b>Pode opor-se se lhe causar prejuízo substancial no uso da casa</b> ou se não vier do uso normal do prédio vizinho.','Código Civil · art. 1346.º',top=560,fs=54)

only=sys.argv[1:]
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page()
    for k,h in P.items():
        if only and k not in only: continue
        pg.set_viewport_size({'width':1080,'height':1350})
        fn=B+k+'.html'; open(fn,'w').write(h); pg.goto('file://'+fn); pg.wait_for_timeout(600)
        pg.screenshot(path=B+k+'.png'); Image.open(B+k+'.png').convert('RGB').save(OUT+k+'.jpg',quality=92)
    b.close()
print('ok',len(P))
