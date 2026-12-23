import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-23/").replace("build/d22/","build/d23/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
D='2026-12-23-'
s22=open(M+'dia-2026-11-22/gen.py').read()
exec(s22[s22.index('PAT="""'):s22.index('BP=[]')])
def cal(op=1,mark=None,x=()):
    b=''
    for r in range(5):
        for c in range(7):
            d=r*7+c+1
            if d>31: continue
            X,Y=560+c*66,70+r*66
            b+=f'<rect x="{X}" y="{Y}" width="58" height="58" rx="8" fill="none" stroke="#9fd8ff" stroke-width="2"/>'
            b+=f'<text x="{X+29}" y="{Y+38}" font-size="22" fill="#9fd8ff" text-anchor="middle" font-family="AB">{d}</text>'
            if d in x: b+=f'<path d="M{X+8} {Y+8}L{X+50} {Y+50}M{X+50} {Y+8}L{X+8} {Y+50}" stroke="#ff8a8a" stroke-width="5"/>'
            if d==mark: b+=f'<circle cx="{X+29}" cy="{Y+29}" r="36" fill="none" stroke="#e3c167" stroke-width="6"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.32*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
CSS=XM.replace('--a2:#ff8a8a','--a2:#9fd8ff')
def com(t): return '<div class="mini" style="color:#e3c167;font-size:29px;margin-top:14px"><b>Comente:</b> '+t+'</div>'
FIM='<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>'
E=lambda op=1: cal(op,x=(10,11,12,13,14))
A=[]
A.append(photo(D+'doente-1.jpg','center 30%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">GRIPE EM SUBIDA · SNS E INEM</div><div class="lab">A HISTÓRIA DA MARTA</div>
<h1 style="font-size:60px">Ficou doente nas férias? <em>Esses dias não se perdem.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(E()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Cinco dias <em>de cama.</em></h1>
<p>A gripe está a subir e a levar mais gente ao SNS e ao INEM. A Marta tirou uma semana de férias e apanhou-a logo no primeiro dia. <b>Passou cinco dias de cama.</b></p></div>""")
A.append(E()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Adoeci nas férias. Azar o meu, os dias contam na mesma.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Não é assim. <b>A doença suspende as férias.</b></p></div>""")
A.append(E(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>As férias <em>ficam suspensas.</em></h1>
<p>Se a trabalhadora adoecer durante as férias, o gozo fica suspenso, desde que avise a empresa. <b>Os dias perdidos são gozados depois</b>, em data combinada ou, sem acordo, marcada pela empresa.</p><div class="law">Código do Trabalho · art. 244.º</div></div>""")
A.append(E(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Sem aviso, <em>os dias contam.</em></h1>
<div class="warn">Avise a empresa logo, por escrito: um e-mail ou uma mensagem que fique guardada. <b>Depois entregue a declaração médica.</b></div>
<p>A empresa pode mandar um médico verificar a doença. Quem recusar essa verificação perde este direito.</p></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA MARTA</div>
<h1 style="font-size:48px">Tinha direito a gozar mais tarde <em>os dias em que esteve doente.</em></h1>"""+com('já lhe aconteceu adoecer logo nas férias?')+CONTACT+FIM)
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(CSS,b+hud(i,'TRABALHO')+FOOT)
R=lambda op=1: cal(op,mark=8)
B2=[]
B2.append(photo(D+'renda-1.jpg','40% center')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">RENDAS PODEM SUBIR ATÉ 2,56%</div><div class="lab">A HISTÓRIA DA SOFIA</div>
<h1 style="font-size:60px">Atrasou-se na renda? <em>Há oito dias que contam.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
B2.append(R()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>A renda sobe. <em>O ordenado não.</em></h1>
<p>As rendas podem voltar a subir até 2,56&nbsp;%. A Sofia já anda com as contas apertadas. <b>Este mês, pagou a renda com cinco dias de atraso.</b></p></div>""")
B2.append(R()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Atrasou-se um dia? Já lhe posso cobrar mais 20&nbsp;%.”</div>
<div class="x"><i>✖</i>É o que muito senhorio pensa.</div><p>E há inquilinos que acham que pagar tarde não tem consequências. <b>Estão os dois enganados.</b></p></div>""")
B2.append(R(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Oito dias <em>para acertar.</em></h1>
<p>Com a renda em atraso, o senhorio pode exigir mais 20&nbsp;% do que estiver em dívida. <b>Mas esse direito acaba se a inquilina pagar nos oito dias seguintes ao atraso.</b></p><div class="law">Código Civil · art. 1041.º</div></div>""")
B2.append(R(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Passado o prazo, <em>a conta cresce.</em></h1>
<div class="warn">Pague por transferência, para a data ficar provada. <b>Guarde os comprovativos.</b></div>
<p>Depois dos oito dias, o senhorio pode recusar as rendas seguintes enquanto não receber o atraso e os 20&nbsp;%.</p></div>""")
B2.append(photo(D+'renda-1.jpg','62% center')+"""<div class="bottom"><div class="lab">O DIREITO DA SOFIA</div>
<h1 style="font-size:48px">Podia pôr as contas em dia em oito dias <em>sem pagar mais nada.</em></h1>"""+com('paga a renda por transferência ou em mão?')+CONTACT+FIM)
for i,b in enumerate(B2,1): P[f'2000-carrossel-{i}']=doc(CSS,b+hud(i,'ARRENDAMENTO')+FOOT)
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





P['1030-imagem']=unica(D+'voo-1.jpg','center 40%','PORTUGUESES NO ESTRANGEIRO','O meu voo para Portugal foi cancelado. Podem devolver-me o dinheiro só em vale?','NÃO PODE.',
 'Com o voo cancelado, escolhe entre o reembolso do bilhete e outro voo. <b>O reembolso é em dinheiro. Em vale, só se aceitar por escrito.</b>','Regulamento (CE) n.º 261/2004',top=600,fs=50,rs=86)
P['1800-imagem']=unica(D+'cao-1.jpg','center 30%','MITO VS. FACTO','«No divórcio, o cão fica com quem o tem em seu nome.»','MITO.',
 'O animal de companhia é confiado a um ou aos dois. <b>Conta o bem-estar do animal e os interesses de cada um e dos filhos.</b>','Código Civil · art. 1793.º-A',top=610,fs=52,rs=86)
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
