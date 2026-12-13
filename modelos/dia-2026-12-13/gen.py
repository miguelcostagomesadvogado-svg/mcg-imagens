import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-13/").replace("build/d22/","build/d13/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
def luzes(op=1):
    import math
    b='<path d="M-20 120 Q 270 230 540 130 T 1100 140" fill="none" stroke="#e3c167" stroke-width="3"/>'
    for k in range(13):
        x=-20+k*92; y=120+60*math.sin((k/12)*math.pi*2.2)+40
        col=['#e3c167','#9fd8ff','#ffffff'][k%3]
        b+=f'<circle cx="{x}" cy="{y+28}" r="11" fill="{col}"/><circle cx="{x}" cy="{y+28}" r="26" fill="{col}" opacity=".18"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.5*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
def track(op=1,n=3):
    # universo: seguimento de encomenda
    b='<line x1="140" y1="1180" x2="940" y2="1180" stroke="#9fd8ff" stroke-width="4" stroke-dasharray="14 12"/>'
    for i in range(4):
        x=140+i*266; c='#e3c167' if i<n else '#9fd8ff'
        b+=f'<circle cx="{x}" cy="1180" r="22" fill="{c if i<n else "none"}" stroke="{c}" stroke-width="4"/>'
        b+=f'<rect x="{x-38}" y="1050" width="76" height="62" fill="none" stroke="{c}" stroke-width="3"/><path d="M{x-38} 1072 H{x+38} M{x} 1050 V1112" stroke="{c}" stroke-width="3"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.30*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
U=lambda op=1:luzes(op)+track(op)
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> já teve uma encomenda de Natal atrasada?</div>'
AA='PERGUNTA DA SEMANA'
A=[]
A.append(photo('2026-12-13-encomenda-a.jpg','center 30%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">FALTAM 12 DIAS PARA O NATAL</div><div class="lab">A HISTÓRIA DA MARISA</div>
<h1 style="font-size:60px">A prenda não chega a tempo do Natal. <em>Pode desistir?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(U()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Prometida para dia 10. <em>Ainda «em trânsito».</em></h1>
<p>A Marisa comprou online a prenda da filha no início de dezembro. A loja garantia a entrega até dia 10. <b>Faltam 12 dias para o Natal e a encomenda não se mexe.</b></p></div>""")
A.append(U()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Já paguei. Agora tenho de esperar o tempo que for preciso.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Quem paga não fica preso <b>a uma espera sem fim.</b></p></div>""")
A.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Prazo falhado? <em>Dê uma última data.</em></h1>
<p>Se a loja não entrega no prazo combinado, pode exigir a entrega num prazo extra razoável. <b>Se falhar outra vez, pode desistir e receber o dinheiro de volta.</b></p><div class="law">Direitos do consumidor · Diretiva 2011/83/UE</div></div>""")
A.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Era para o Natal? <em>Avise antes de comprar.</em></h1>
<div class="warn">Se avisou a loja de que a data era essencial, pode desistir logo que ela falhe, sem dar mais prazo. <b>Guarde o e-mail da encomenda e as mensagens trocadas.</b></div></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA MARISA</div>
<h1 style="font-size:48px">A Marisa podia desistir <em>e reaver tudo o que pagou.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AA)+FOOT)
COMP='<div class="mini" style="color:#e3c167;font-size:28px;margin-top:12px">Comente: sabia que o inquilino tem preferência?</div>'
BP=[]
BP.append(pslide(1,"""<div class="pbottom"><div class="tag">PREÇOS DAS CASAS · INE</div><div class="k" style="margin-top:6px">A HISTÓRIA DA MAFALDA</div>
<div class="t" style="font-size:62px">Vendeu a casa arrendada. <i>Esqueceu o inquilino.</i></div></div>""",'2026-12-13-patrimonio-e.jpg','center 40%'))
BP.append(pslide(2,"""<div class="pw"><div class="k">O CONFLITO</div><div class="t">Casas mais caras <i>16,8% num ano.</i></div><div class="rule"></div>
<div class="b">Os números são do INE, para 2025. A Mafalda tem três apartamentos arrendados. Recebeu uma boa proposta por um deles e marcou a escritura para a semana seguinte.</div></div>"""))
BP.append(pslide(3,"""<div class="pw"><div class="k">O ERRO COMUM</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«A casa é minha. Vendo a quem eu quiser.»</div><div class="rule"></div>
<div class="b" style="text-align:left">Em regra, sim. <i style="color:#e3c167">Mas aquela casa estava arrendada há quatro anos.</i></div></div>"""))
BP.append(pslide(4,"""<div class="pw"><div class="k">A REGRA</div><div class="t">O inquilino tem <i>direito de preferência.</i></div><div class="rule"></div>
<div class="b">Se a casa está arrendada há mais de dois anos, o inquilino pode comprá-la pelo mesmo preço e nas mesmas condições.</div>
<div class="ref">CÓDIGO CIVIL · ARRENDAMENTO URBANO</div></div>"""))
BP.append(pslide(5,"""<div class="pw"><div class="k">ATENÇÃO</div><div class="t">Primeiro o inquilino, <i>depois a escritura.</i></div><div class="rule"></div>
<div class="b">Preço e condições vão por carta registada com aviso de receção. O inquilino tem 30 dias para responder. Sem esse aviso, pode pedir em tribunal para ficar com a casa.</div></div>"""))
BP.append(pslide(6,"""<div class="pbottom"><div class="k">O DIREITO DA MAFALDA</div><div class="t" style="font-size:50px">Podia vender ao melhor preço, <i>dando primeiro a vez ao inquilino.</i></div>"""+COMP+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""",'miguel-cover.jpg','center 20%'))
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


P['1030-imagem']=unica('2026-12-13-ferias-a.jpg','center 35%','PODE OU NÃO PODE?','A empresa pode fechar entre o Natal e o Ano Novo e pôr-me de férias?','PODE.',
 'Pode fechar até <b>cinco dias úteis seguidos</b> nas férias escolares do Natal, por conta das férias de quem lá trabalha. <b>Mas tem de avisar até 15 de dezembro do ano anterior.</b>','Código do Trabalho',top=540,fs=52)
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
