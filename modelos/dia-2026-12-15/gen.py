import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-15/").replace("build/d22/","build/d15/"))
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
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> concorda com uma semana em casa de cada um?</div>'
AA='FAMÍLIA E MENORES'
A=[]
A.append(photo('2026-12-15-alternada-a.jpg','center 35%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">FÉRIAS DE NATAL · PAIS SEPARADOS</div><div class="lab">A HISTÓRIA DA CLÁUDIA</div>
<h1 style="font-size:58px">Uma semana com a mãe, uma semana com o pai. <em>E se um deles não quiser?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(U()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Separou-se em março. <em>O Natal está à porta.</em></h1>
<p>A Cláudia quer que a filha viva uma semana em casa de cada um. O pai da menina recusa. <b>Diz que, sem o «sim» dele, nada feito.</b></p></div>""")
A.append(U()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Residência alternada só se os dois quiserem. E assim ninguém paga pensão.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>A lei <b>não diz nem uma coisa nem outra.</b></p></div>""")
A.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>O tribunal pode decidir <em>sem acordo.</em></h1>
<p>Quando for o melhor para a criança, o tribunal pode fixar a residência alternada, mesmo que um dos pais não concorde. <b>E pode fixar também uma pensão de alimentos.</b></p><div class="law">Código Civil · art. 1906.º, n.º 6</div></div>""")
A.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Conta o dia a dia, <em>não a teimosia.</em></h1>
<div class="warn">Quem leva à escola, quem vai às consultas, a distância entre as duas casas, os horários de trabalho. <b>A criança também é ouvida. Tenha isso organizado, com calma.</b></div></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA CLÁUDIA</div>
<h1 style="font-size:46px">A filha tinha direito aos dois pais. <em>E a Cláudia podia pedi-lo ao tribunal.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AA)+FOOT)
COMP='<div class="mini" style="color:#e3c167;font-size:28px;margin-top:12px">Comente: já emprestou dinheiro a alguém da família?</div>'
BP=[]
BP.append(pslide(1,"""<div class="pbottom"><div class="tag">NATAL EM FAMÍLIA</div><div class="k" style="margin-top:6px">A HISTÓRIA DA FERNANDA</div>
<div class="t" style="font-size:62px">Emprestou 20 mil euros ao irmão. <i>Só de boca.</i></div></div>""",'2026-12-15-emprestimo-a.jpg','center 30%'))
BP.append(pslide(2,"""<div class="pw"><div class="k">O CONFLITO</div><div class="t">Dinheiro para as obras. <i>Dois anos depois, nada.</i></div><div class="rule"></div>
<div class="b">A Fernanda transferiu 20.000&nbsp;€ ao irmão para as obras da casa. Combinaram tudo à mesa, num jantar de família. Nunca assinaram nada.</div></div>"""))
BP.append(pslide(3,"""<div class="pw"><div class="k">O ERRO COMUM</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«Entre família não é preciso papel. A palavra chega.»</div><div class="rule"></div>
<div class="b" style="text-align:left">Para a lei, <i style="color:#e3c167">a palavra não chega.</i></div></div>"""))
BP.append(pslide(4,"""<div class="pw"><div class="k">A REGRA</div><div class="t">Acima de 2.500&nbsp;€, <i>tem de haver papel.</i></div><div class="rule"></div>
<div class="b">O empréstimo acima de 2.500&nbsp;€ exige documento assinado por quem recebe. Acima de 25.000&nbsp;€, escritura ou documento autenticado.</div>
<div class="ref">CÓDIGO CIVIL · ART. 1143.º</div></div>"""))
BP.append(pslide(5,"""<div class="pw"><div class="k">ATENÇÃO</div><div class="t">Sem papel, <i>o dinheiro não se perde.</i></div><div class="rule"></div>
<div class="b">O contrato é nulo e quem recebeu tem de devolver. O difícil é provar. Transferência com «empréstimo» no descritivo e uma mensagem do irmão a confirmar o valor.</div>
<div class="ref">CÓDIGO CIVIL · ART. 289.º</div></div>"""))
BP.append(pslide(6,"""<div class="pbottom"><div class="k">O DIREITO DA FERNANDA</div><div class="t" style="font-size:50px">Podia reaver os 20 mil euros, <i>desde que provasse a entrega.</i></div>"""+COMP+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""",'miguel-cover.jpg','center 20%'))
for i,b in enumerate(BP,1): P[f'2000-carrossel-{i}']=doc(PAT,b+FOOT)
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
P['1030-imagem']=unica('2026-12-15-jantar-a.jpg','center 25%','PODE OU NÃO PODE?','O patrão pode obrigar-me a ir ao jantar de Natal da empresa?','NÃO PODE.',
 'Se o jantar for fora do horário, é convívio, não é trabalho. <b>Quem não vai não dá falta nem pode ser castigado.</b> Dentro do horário, a presença já pode ser exigida.','Código do Trabalho · arts. 197.º e 199.º',top=540,fs=52)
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
