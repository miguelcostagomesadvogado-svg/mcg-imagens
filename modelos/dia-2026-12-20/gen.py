import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-20/").replace("build/d22/","build/d20/"))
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
VA=os.environ.get('VA','2026-12-20-alcool-1.jpg'); VB=os.environ.get('VB','2026-12-20-venda-1.jpg')

def recibo(op=1):
    b='<rect x="700" y="980" width="260" height="250" rx="6" fill="none" stroke="#fff" stroke-width="4"/>'
    for k,y in enumerate((1020,1060,1100,1140,1180)):
        b+=f'<path d="M730 {y} H{880 if k%2 else 920}" stroke="{"#e3c167" if k==4 else "#fff"}" stroke-width="4"/>'
    b+='<path d="M120 1180 h60 v-60 h60 v-60 h60" fill="none" stroke="#9fd8ff" stroke-width="5"/><circle cx="300" cy="1060" r="10" fill="#e3c167"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.32*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
U=lambda op=1:luzes(op)+recibo(op)
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> o subsídio de alimentação vem no seu recibo?</div>'
A=[]
A.append(photo('2026-12-20-baixa-1.jpg','center 40%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">PERGUNTA DA SEMANA · 20 DEZ</div><div class="lab">A HISTÓRIA DA ROSA</div>
<h1 style="font-size:58px">De baixa por acidente de trabalho. <em>O subsídio de alimentação conta?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(U()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Salário mínimo <em>e pouco mais.</em></h1>
<p>A Rosa trabalha numa fábrica de calçado. Ganha o salário mínimo e recebe subsídio de alimentação todos os meses. Magoou-se na linha e está de baixa. <b>Quer saber quanto vai receber.</b></p></div>""")
A.append(U()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“De baixa, só conta o salário base.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Na conta entra <b>mais do que o salário base.</b></p></div>""")
A.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Conta o que recebe <em>todos os meses.</em></h1>
<p>A indemnização calcula-se sobre a retribuição. Em regra, entra o que recebe com regularidade, como o subsídio de alimentação, <b>e também os subsídios de férias e de Natal.</b></p><div class="law">Lei n.º 98/2009 · acidentes de trabalho</div></div>""")
A.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Faça a conta <em>com o recibo.</em></h1>
<div class="warn">Na baixa total recebe 70% nos primeiros 12 meses. <b>Mas 70% de tudo o que conta, não só do salário base.</b></div>
<p>Se a seguradora pagar menos, peça-lhe o cálculo por escrito. Guarde os recibos dos últimos meses.</p></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA ROSA</div>
<h1 style="font-size:48px">Tinha direito a ver contado <em>tudo o que recebia todos os meses.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,'ACIDENTES DE TRABALHO')+FOOT)
COMP='<div class="mini" style="color:#e3c167;font-size:28px;margin-top:12px">Comente: sabia que os irmãos têm de consentir?</div>'
BP=[]
BP.append(pslide(1,"""<div class="pbottom"><div class="tag">NATAL EM FAMÍLIA · 24 DEZ</div><div class="k" style="margin-top:6px">A HISTÓRIA DA AMÉLIA</div>
<div class="t" style="font-size:60px">Vender a casa a um dos filhos? <i>Os outros têm de consentir.</i></div></div>""",VB,'center 35%'))
BP.append(pslide(2,"""<div class="pw"><div class="k">O CONFLITO</div><div class="t">Uma casa, <i>três filhos.</i></div><div class="rule"></div>
<div class="b">A Amélia quer vender o apartamento da praia à filha mais nova, que vive perto e cuida dela. Os outros dois estão fora. Marca a escritura sem lhes dizer nada.</div></div>"""))
BP.append(pslide(3,"""<div class="pw"><div class="k">O ERRO COMUM</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«A casa é minha. Vendo-a a quem eu quiser.»</div><div class="rule"></div>
<div class="b" style="text-align:left">Em regra, sim. <i style="color:#e3c167">Mas não a um filho, sem mais.</i></div></div>"""))
BP.append(pslide(4,"""<div class="pw"><div class="k">A REGRA</div><div class="t">Os outros filhos <i>têm de consentir.</i></div><div class="rule"></div>
<div class="b">Pais e avós não podem vender a filhos ou netos sem o consentimento dos outros filhos ou netos. Se algum recusar, o tribunal pode supri-lo.</div>
<div class="ref">CÓDIGO CIVIL · ART. 877.º</div></div>"""))
BP.append(pslide(5,"""<div class="pw"><div class="k">ATENÇÃO</div><div class="t">Sem consentimento, <i>a venda pode cair.</i></div><div class="rule"></div>
<div class="b">Quem não consentiu pode pedir a anulação até um ano depois de saber do contrato. O consentimento por escrito evita isso. Pague o preço por transferência.</div></div>"""))
BP.append(pslide(6,"""<div class="pbottom"><div class="k">O DIREITO DA AMÉLIA</div><div class="t" style="font-size:50px">Podia vender à filha, <i>com o consentimento dos irmãos.</i></div>"""+COMP+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""",'miguel-cover.jpg','center 20%'))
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



P['1030-imagem']=unica(VA,'center 30%','PODE OU NÃO PODE?','O bar pode vender álcool ao meu filho de 17 anos na passagem de ano?','NÃO PODE.',
 'A lei proíbe vender, dar ou pôr à disposição bebidas alcoólicas a menores, no bar, na discoteca, na festa ou na loja. <b>Quem vende pode pedir o cartão de cidadão.</b>','Decreto-Lei n.º 50/2013 · art. 3.º',top=540,fs=52)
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
