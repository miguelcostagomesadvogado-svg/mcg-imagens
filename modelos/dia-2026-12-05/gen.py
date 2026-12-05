import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-05/").replace("build/d22/","build/d05/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
def phone(op=1):
    b=''.join(f'<rect x="{620 if i%2 else 90}" y="{170+i*150}" width="{370}" height="90" rx="40" fill="{"#ff8a8a" if i%2 else "#8ec5ff"}"/>' for i in range(8))
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.16*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
def ledger(op=1):
    b=''.join(f'<line x1="70" y1="{170+i*52}" x2="1010" y2="{170+i*52}" stroke="#e3c167" stroke-width="2"/>' for i in range(22))
    b+='<line x1="760" y1="150" x2="760" y2="1310" stroke="#e3c167" stroke-width="3"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.2*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
AA='PENAL'
A=[]
A.append(photo('2026-12-05-burla.jpg','center 35%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">BURLAS ONLINE · 24 NOV</div><div class="lab">A HISTÓRIA DA LUÍSA</div>
<h1 style="font-size:62px">Parecia o banco. <em>Deu o código. Há crime na mesma?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(phone()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Uma chamada <em>às sete da tarde.</em></h1>
<p>Do outro lado, alguém dizia ser do banco. Havia um movimento estranho na conta. Para o cancelar, a Luísa só tinha de ler o código que acabara de receber. <b>Leu. Saíram 1.200&nbsp;€.</b></p></div>""")
A.append(phone()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Fui eu que dei o código. A culpa é minha.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>E a vergonha faz muita gente <b>ficar calada.</b></p></div>""")
A.append(phone(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Quem engana <em>é que comete o crime.</em></h1>
<p>Usar dados obtidos por engano para mexer na conta de outra pessoa pode ser burla informática. <b>Ter sido enganada não faz da Luísa culpada.</b></p><div class="law">Código Penal</div></div>""")
A.append(phone(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Os primeiros minutos <em>contam.</em></h1>
<div class="warn">Peça logo o bloqueio pelo número oficial do banco. Apresente queixa. <b>Guarde as mensagens, o número que lhe ligou e o extrato.</b></div><p>O banco nunca pede códigos por telefone.</p></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA LUÍSA</div>
<h1 style="font-size:54px">A Luísa foi vítima de um crime. <em>E tinha direito a apresentar queixa.</em></h1>"""+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#8ec5ff'),b+hud(i,AA)+FOOT)
BA='HERANÇAS E PARTILHAS'
Bv=[]
Bv.append(photo('2026-12-05-heranca.jpg','center 35%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">HERANÇAS PARADAS · LEI 49/2026</div><div class="lab">A HISTÓRIA DA GRAÇA</div>
<h1 style="font-size:62px">O irmão recebe as rendas da casa dos pais. <em>E as contas?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
Bv.append(ledger()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Seis anos <em>sem partilhas.</em></h1>
<p>Os pais da Graça deixaram uma casa arrendada. Quem trata de tudo é o irmão mais velho: recebe as rendas e paga o IMI. <b>Nunca mostrou um papel.</b></p></div>""")
Bv.append(ledger()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Enquanto não houver partilhas, não posso pedir nada.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>E os anos passam <b>sem se saber quanto entrou.</b></p></div>""")
Bv.append(ledger(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Quem administra <em>presta contas.</em></h1>
<p>O cabeça de casal administra a herança até à partilha, mas tem de prestar contas todos os anos. <b>O saldo é repartido pelos herdeiros, segundo a parte de cada um.</b></p><div class="law">Código Civil</div></div>""")
Bv.append(ledger(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Peça por escrito <em>e guarde tudo.</em></h1>
<div class="warn">Peça as contas por escrito, com os recibos das rendas e das despesas. Se não forem apresentadas, <b>podem ser exigidas em tribunal.</b></div><p>Guarde também o contrato de arrendamento e todas as mensagens que trocou com o seu irmão sobre a casa.</p></div>""")
Bv.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA GRAÇA</div>
<h1 style="font-size:54px">A Graça tinha direito a ver as contas. <em>E à sua parte das rendas.</em></h1>"""+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(Bv,1): P[f'2000-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#e3c167'),b+hud(i,BA)+FOOT)
KEY=""":root{--a1:#e3c167;--a2:#9fd8ff}"""
def unica(foto,pos,selo,pergunta,resp,texto,lei,top=600,fs=56):
    return doc(KEY,'''<div class="photo" style="background-image:url(file://'''+F+foto+''');background-position:'''+pos+''';height:740px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:380px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">'''+selo+'''</div>
<div style="position:absolute;left:80px;right:80px;top:'''+str(top)+'''px;z-index:3">
<h1 style="font-size:'''+str(fs)+'''px;padding-right:30px">'''+pergunta+'''</h1>
<div style="font-family:AB;font-size:92px;color:#e3c167;margin-top:10px">'''+resp+'''</div>
<p style="font-size:32px;margin-top:6px">'''+texto+'''</p>
<div class="law">'''+lei+'''</div></div>'''+FOOT)


P['1030-imagem']=unica('2026-12-05-horas.jpg','center 40%','PODE OU NÃO PODE?','A empresa pode obrigar-me a fazer horas extra nesta altura do Natal?','DEPENDE.',
 'Em regra, quando a empresa precisa, há que prestar trabalho suplementar. Mas pode pedir dispensa se tiver um motivo atendível, como não ter com quem deixar os filhos. <b>E as horas a mais são pagas à parte.</b>','Código do Trabalho',top=560,fs=52)
P['1800-imagem']=doc(KEY,"""<div class="photo" style="background-image:url(file://"""+F+"""2026-12-05-reforma.jpg);background-position:center 55%;height:760px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:400px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">PORTUGUESES NO ESTRANGEIRO</div>
<div style="position:absolute;left:80px;right:80px;top:620px;z-index:3">
<h1 style="font-size:56px">Os anos que trabalhou lá fora <em>também contam para a sua reforma.</em></h1>
<p style="font-size:32px;margin-top:14px">Na União Europeia, os descontos feitos em cada país somam-se para ganhar direito à pensão. Cada país paga a parte do tempo que lá trabalhou. <b>Em regra, o pedido faz-se no país onde vive.</b></p>
<div class="law">Regulamento (CE) n.º 883/2004</div></div>"""+FOOT)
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
