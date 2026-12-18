import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-18/").replace("build/d22/","build/d18/"))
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
def casas(op=1):
    b=''
    for x0,c in ((150,'#e3c167'),(690,'#9fd8ff')):
        b+=f'<path d="M{x0} 1180 V1080 L{x0+120} 990 L{x0+240} 1080 V1180 Z" fill="none" stroke="{c}" stroke-width="4"/><rect x="{x0+95}" y="1110" width="50" height="70" fill="none" stroke="{c}" stroke-width="4"/>'
    b+='<path d="M420 1120 H660" stroke="#ffffff" stroke-width="4" stroke-dasharray="14 12"/><path d="M640 1105 L662 1120 L640 1135" fill="none" stroke="#fff" stroke-width="4"/><path d="M440 1150 H660" stroke="#ffffff" stroke-width="4" stroke-dasharray="14 12"/><path d="M460 1135 L438 1150 L460 1165" fill="none" stroke="#fff" stroke-width="4"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.32*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
U=lambda op=1:luzes(op)+casas(op)


def portatil(op=1):
    b='<rect x="700" y="1000" width="260" height="160" rx="10" fill="none" stroke="#9fd8ff" stroke-width="4"/><path d="M660 1180 H1000" stroke="#9fd8ff" stroke-width="5"/>'
    b+='<path d="M120 1180 V1070 L230 990 L340 1070 V1180 Z" fill="none" stroke="#e3c167" stroke-width="4"/><rect x="205" y="1110" width="50" height="70" fill="none" stroke="#e3c167" stroke-width="4"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.3*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
def calend(op=1):
    b=''
    for i,(t,c) in enumerate((('22 DEZ','#e3c167'),('3 JAN','#9fd8ff'))):
        x=150+i*560
        b+=f'<rect x="{x}" y="1010" width="220" height="170" rx="14" fill="none" stroke="{c}" stroke-width="4"/><path d="M{x} 1060 H{x+220}" stroke="{c}" stroke-width="4"/><text x="{x+110}" y="1145" fill="{c}" font-family="AB" font-size="46" text-anchor="middle">{t}</text>'
    b+='<path d="M400 1095 H690" stroke="#fff" stroke-width="4" stroke-dasharray="14 12"/><path d="M670 1080 L692 1095 L670 1110" fill="none" stroke="#fff" stroke-width="4"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.32*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
UA=lambda op=1:luzes(op)+calend(op)
UB=lambda op=1:portatil(op)
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> já recebeu uma carta do tribunal em dezembro?</div>'
A=[]
A.append(photo('2026-12-18-natal-a.jpg','60% center')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">FÉRIAS JUDICIAIS · 22 DEZ</div><div class="lab">A HISTÓRIA DA SANDRA</div>
<h1 style="font-size:60px">Uma carta do tribunal antes do Natal. <em>O prazo também para?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(UA()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Dia 18, <em>uma carta registada.</em></h1>
<p>A Sandra foi citada num processo: um antigo senhorio pede-lhe dinheiro em tribunal. A carta dá um prazo para responder. A família chega a casa no dia 23 e ela <b>guarda a carta numa gaveta.</b></p></div>""")
A.append(UA()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“É Natal, os tribunais estão fechados. Trato disto em janeiro.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Às vezes corre bem. <b>Mas nem sempre.</b></p></div>""")
A.append(UA(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Em regra, <em>o prazo suspende.</em></h1>
<p>As férias judiciais de Natal vão de 22 de dezembro a 3 de janeiro. Nesses dias, os prazos dos processos comuns param. <b>Voltam a contar a 4 de janeiro.</b></p><div class="law">Código de Processo Civil</div></div>""")
A.append(UA(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Os urgentes <em>não param.</em></h1>
<div class="warn">Processos urgentes, como os de crianças em perigo ou de arguidos presos, <b>continuam a correr no Natal.</b></div>
<p>Leia a carta logo e veja que processo é. Guarde o envelope e o aviso dos correios, com a data.</p></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA SANDRA</div>
<h1 style="font-size:48px">Tinha direito ao prazo inteiro. <em>Sem contar os dias de férias.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,'RESUMO JURÍDICO DA SEMANA')+FOOT)
COMB='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> trabalha a partir de casa?</div>'
BB=[]
BB.append(photo('2026-12-18-tornozelo-a.jpg','center 12%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">TELETRABALHO NA QUADRA · DEZ</div><div class="lab">A HISTÓRIA DA RITA</div>
<h1 style="font-size:58px">Caiu em casa durante o teletrabalho? <em>Pode ser acidente de trabalho.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
BB.append(UB()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Uma manhã normal, <em>um cabo no chão.</em></h1>
<p>A Rita trabalha de casa três dias por semana. A meio da manhã, levantou-se da secretária para ir buscar um documento e tropeçou no cabo do portátil. <b>Entorse, três semanas parada.</b></p></div>""")
BB.append(UB()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Caí em casa. É um acidente doméstico, não tem nada a ver com a empresa.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>E deixa de pedir os tratamentos que <b>o seguro da empresa tinha de pagar.</b></p></div>""")
BB.append(UB(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Em teletrabalho, <em>a casa conta.</em></h1>
<p>É acidente de trabalho o que acontece no local e no tempo de trabalho. Em teletrabalho, <b>o local de trabalho é o que consta do acordo.</b></p><div class="law">Lei n.º 98/2009 · art. 8.º, n.º 2, al. c)</div></div>""")
BB.append(UB(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Conta a morada <em>do acordo.</em></h1>
<div class="warn">Vai trabalhar uns dias para casa dos pais nesta quadra? <b>Peça antes à empresa que atualize o acordo, por escrito.</b></div>
<p>Se cair, avise logo a empresa por escrito, com a hora e o que estava a fazer. Vá ao médico no próprio dia.</p></div>""")
BB.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA RITA</div>
<h1 style="font-size:48px">Tinha direito aos tratamentos e à indemnização. <em>Pagos pelo seguro da empresa.</em></h1>"""+COMB+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(BB,1): P[f'2000-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,'ACIDENTES DE TRABALHO')+FOOT)
KEY=""":root{--a1:#e3c167;--a2:#9fd8ff}"""
def unica(foto,pos,selo,pergunta,resp,texto,lei,top=600,fs=56,rs=92):
    return doc(KEY,'<div class="photo" style="background-image:url(file://'+F+foto+');background-position:'+pos+';height:740px;bottom:auto"></div>'
     +'<div style="position:absolute;left:0;right:0;top:380px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>'
     +'<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">'+selo+'</div>'
     +'<div style="position:absolute;left:80px;right:80px;top:'+str(top)+'px;z-index:3">'
     +'<h1 style="font-size:'+str(fs)+'px;padding-right:30px">'+pergunta+'</h1>'
     +'<div style="font-family:AB;font-size:'+str(rs)+'px;color:#e3c167;margin-top:10px">'+resp+'</div>'
     +'<p style="font-size:32px;margin-top:6px">'+texto+'</p>'
     +'<div class="law">'+lei+'</div></div>'+FOOT)
P['1030-imagem']=unica('2026-12-18-entrevista-a.jpg','50% 40%','PODE OU NÃO PODE?','A empresa pode perguntar numa entrevista se estou grávida?','NÃO PODE.',
 'Não pode exigir a uma candidata informações sobre gravidez ou vida privada, salvo se a atividade o justificar, <b>com a razão por escrito.</b> Teste de gravidez, nunca.','Código do Trabalho · arts. 17.º, n.º 1, e 19.º, n.º 2',top=540,fs=52)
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
