import os,sys,math
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-14/").replace("build/d22/","build/d14/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])
P={}
def chuva(op=1):
    b=''
    for k in range(46):
        x=(k*97)%1120-20; y=(k*173)%1300
        b+=f'<line x1="{x}" y1="{y}" x2="{x-26}" y2="{y+70}" stroke="#9fd8ff" stroke-width="3" opacity=".55"/>'
    b+='<path d="M860 60 L800 210 L850 210 L780 380" fill="none" stroke="#e3c167" stroke-width="7" stroke-linejoin="round"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.45*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
def luzes(op=1):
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
    b+='<path d="M420 1120 H660" stroke="#ffffff" stroke-width="4" stroke-dasharray="14 12"/><path d="M640 1105 L662 1120 L640 1135" fill="none" stroke="#fff" stroke-width="4"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.32*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
FIM='<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>'
# ---------- A: acidente de trabalho / força maior ----------
U=chuva; AA='ACIDENTES DE TRABALHO'
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> já o mandaram trabalhar num dia de aviso?</div>'
A=[]
A.append(photo('2026-12-14-acidente-a.jpg','center 25%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">TEMPORAIS DE INVERNO</div><div class="lab">A HISTÓRIA DA RITA</div>
<h1 style="font-size:60px">Magoou-se no temporal, a trabalhar. <em>A culpa foi do tempo?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(U()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Aviso laranja. <em>«Sai na mesma.»</em></h1>
<p>A Rita faz entregas a pé. Num dia de vento forte, a chefe mandou-a sair com a volta toda. <b>Uma placa solta caiu-lhe no ombro.</b></p></div>""")
A.append(U()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Foi o mau tempo. O seguro não tem nada a ver com isso.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>O mau tempo <b>nem sempre afasta o seguro.</b></p></div>""")
A.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Força maior <em>só em casos estreitos.</em></h1>
<p>A lei afasta a reparação quando o acidente vem só das forças da natureza. <b>Mas não se o trabalho aumentou o risco, nem se a ordem de sair foi dada com perigo evidente.</b></p><div class="law">Lei dos acidentes de trabalho · Lei n.º 98/2009</div></div>""")
A.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Guarde a prova <em>desse dia.</em></h1>
<div class="warn">A mensagem com a ordem de sair, o aviso do IPMA e fotos do local. <b>Vá logo ao médico, diga que foi a trabalhar e peça à empresa que participe o acidente.</b></div></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA RITA</div>
<h1 style="font-size:48px">A Rita tinha direito <em>à reparação do acidente de trabalho.</em></h1>"""+COM+CONTACT+FIM)
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AA)+FOOT)
# ---------- B: residência alternada sem acordo ----------
U=lambda op=1:luzes(op)+casas(op); AB='FAMÍLIA'
COMB='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> residência alternada, sim ou não?</div>'
B2=[]
B2.append(photo('2026-12-14-familia-a.jpg','center 40%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">FÉRIAS DO NATAL</div><div class="lab">A HISTÓRIA DA SOFIA</div>
<h1 style="font-size:60px">A filha quer viver nas duas casas. <em>O pai diz que não.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
B2.append(U()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Semana sim, <em>semana não?</em></h1>
<p>A Sofia separou-se em setembro. Os dois vivem a dez minutos e a filha gosta das duas casas. <b>A Sofia propôs a residência alternada. O pai recusou.</b></p></div>""")
B2.append(U()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Sem o acordo do pai, a residência alternada está fora de questão.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>A falta de acordo <b>não fecha a porta.</b></p></div>""")
B2.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>O tribunal pode decidir <em>sem acordo.</em></h1>
<p>A residência alternada pode ser fixada mesmo que um dos pais não concorde. <b>O que conta é o interesse da criança.</b></p><div class="law">Código Civil · responsabilidades parentais</div></div>""")
B2.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Pesa a vida <em>da criança.</em></h1>
<div class="warn">A distância entre as casas e a escola, os horários de cada um e a ligação da filha aos dois. <b>A criança também pode ser ouvida, conforme a idade e a maturidade.</b></div></div>""")
B2.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA SOFIA</div>
<h1 style="font-size:48px">A Sofia podia pedir ao tribunal <em>a residência alternada.</em></h1>"""+COMB+CONTACT+FIM)
for i,b in enumerate(B2,1): P[f'2000-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AB)+FOOT)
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
P['1030-imagem']=unica('2026-12-14-luzes-b.jpg','center 45%','PODE OU NÃO PODE?','O condomínio pode proibir as luzes de Natal na minha varanda?','DEPENDE.',
 'Na sua varanda, em regra, pode enfeitar. <b>Mas a fachada é parte comum do prédio:</b> o regulamento pode pôr limites e nada pode pôr em risco a segurança.','Código Civil · propriedade horizontal',top=560,fs=52)
P['1800-imagem']=unica('2026-12-14-transito-a.jpg','center 50%','O ADVOGADO COMENTA','Conduzir sem carta não é uma simples multa.','É CRIME.',
 'Só em 2025, a PSP deteve 3.886 pessoas por isso. <b>A pena vai até dois anos de prisão ou multa.</b> E se houver acidente, o seguro paga às vítimas mas pode exigir-lhe o dinheiro de volta.','Decreto-Lei n.º 2/98 · condução sem habilitação',top=560,fs=54)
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
