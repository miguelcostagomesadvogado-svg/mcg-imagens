import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-17/").replace("build/d22/","build/d17/"))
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

COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> na sua família, quem paga o IMI da casa por partilhar?</div>'
AA='HERANÇAS E PARTILHAS'
A=[]
A.append(photo('2026-12-17-imi-a.jpg','72% center')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">NATAL NA CASA DOS PAIS</div><div class="lab">A HISTÓRIA DA LUÍSA</div>
<h1 style="font-size:60px">A casa dos pais está por partilhar. <em>Quem paga o IMI?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(U()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Três irmãos, <em>uma casa fechada.</em></h1>
<p>Os pais da Luísa morreram há dois anos. A casa ficou para os três irmãos e ninguém fez partilhas. No jantar de Natal, alguém falou da nota do IMI. <b>A herança não tem dinheiro no banco.</b></p></div>""")
A.append(U()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“A casa ainda não está em meu nome. O IMI não é comigo.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>E a nota fica por pagar, ano após ano. <b>A dívida não desaparece.</b></p></div>""")
A.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Quem deve <em>é a herança.</em></h1>
<p>Enquanto não há partilha, o IMI é devido pela herança, representada pelo cabeça de casal. Se a herança não tiver dinheiro, pagam os herdeiros, <b>cada um na proporção da sua parte.</b></p><div class="law">Código do IMI · art. 8.º, n.º 5</div></div>""")
A.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Quem adianta <em>não perde.</em></h1>
<div class="warn">A Luísa pagou tudo sozinha. <b>As contas acertam-se depois, na partilha ou no inventário.</b></div>
<p>Guarde os comprovativos, com o nome de quem pagou. O cabeça de casal presta contas todos os anos.</p><div class="law">Código Civil · art. 2093.º, n.º 1</div></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA LUÍSA</div>
<h1 style="font-size:48px">Tinha direito a reaver o que adiantou. <em>Cada irmão paga a sua parte.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AA)+FOOT)
COMP='<div class="mini" style="color:#e3c167;font-size:28px;margin-top:12px">Comente: já assinou um aval pela sua empresa?</div>'
BP=[]
BP.append(pslide(1,"""<div class="pbottom"><div class="tag">FECHO DO ANO · 31 DEZ</div><div class="k" style="margin-top:6px">A HISTÓRIA DA ISABEL</div>
<div class="t" style="font-size:62px">A empresa é uma Lda. <i>A sua casa está mesmo a salvo?</i></div></div>""",'2026-12-17-lda-b.jpg','40% center'))
BP.append(pslide(2,"""<div class="pw"><div class="k">O CONFLITO</div><div class="t">Um ano difícil. <i>Impostos em atraso.</i></div><div class="rule"></div>
<div class="b">A Isabel é gerente da sua empresa há doze anos. Este ano as vendas caíram e ficou IVA por pagar. Em casa, ninguém se preocupa.</div></div>"""))
BP.append(pslide(3,"""<div class="pw"><div class="k">O ERRO COMUM</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«As dívidas são da empresa. Nunca chegam à minha casa.»</div><div class="rule"></div>
<div class="b" style="text-align:left">Em regra, é assim. <i style="color:#e3c167">Mas há exceções.</i></div></div>"""))
BP.append(pslide(4,"""<div class="pw"><div class="k">A REGRA</div><div class="t">Responde a sociedade. <i>Em regra.</i></div><div class="rule"></div>
<div class="b">Numa sociedade por quotas, perante os credores responde só o património da sociedade. Os bens pessoais dos sócios ficam de fora.</div>
<div class="ref">CÓDIGO DAS SOCIEDADES COMERCIAIS · ART. 197.º, N.º 3</div></div>"""))
BP.append(pslide(5,"""<div class="pw"><div class="k">ATENÇÃO</div><div class="t">Duas portas <i>para a sua casa.</i></div><div class="rule"></div>
<div class="b">O aval ou a fiança que assinou. E os impostos que venceram na sua gerência, se a empresa não tiver bens e a gerente não provar que a falta não foi culpa sua.</div>
<div class="ref">LEI GERAL TRIBUTÁRIA · ART. 24.º, N.º 1, AL. B)</div></div>"""))
BP.append(pslide(6,"""<div class="pbottom"><div class="k">O DIREITO DA ISABEL</div><div class="t" style="font-size:50px">Tinha direito a ser ouvida <i>e a provar que não teve culpa.</i></div>"""+COMP+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""",'miguel-cover.jpg','center 20%'))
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
P['1030-imagem']=unica('2026-12-17-garagem-a.jpg','30% 60%','PODE OU NÃO PODE?','O vizinho pode estacionar em frente à minha garagem?','NÃO PODE.',
 'É proibido estacionar nos acessos a casas e parques, <b>mesmo sem aviso no portão.</b> Coima de 60 a 300&nbsp;euros. Ficou com o carro preso? Fotografe e chame a polícia.','Código da Estrada · art. 50.º, n.º 1, al. c), e n.º 2',top=540,fs=54)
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
