import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('/home/claude/mcg-imagens/modelos/dia-2026-11-22/gen.py').read()
head=src[:src.index('P={}')].replace("2026-11-22/","2026-12-16/").replace("build/d22/","build/d1216/")
exec(head)
P={}
def top(f,pos,h=880):
    return f'<div class="photo" style="background-image:url(file://{F}{f});background-position:{pos};height:{h}px;bottom:auto"></div><div style="position:absolute;left:0;right:0;top:{h-420}px;height:440px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 90%)"></div>'
SEL='<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:32px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">{}</div>'
TAG='<div style="position:absolute;top:118px;left:70px;z-index:5;font-family:Mono;font-size:26px;color:#0f1f3d;background:#9fd8ff;padding:8px 16px;transform:rotate(-2deg)">{}</div>'
# ---------- 10h30 Portugueses no estrangeiro ----------
K=""":root{--a1:#e3c167;--a2:#9fd8ff}"""
P['1030-imagem']=doc(K,'''<div class="photo" style="background-image:url(file://'''+F+'''2026-12-16-estrangeiro-chamada.jpg);background-position:center 22%;height:720px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:360px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>'''+SEL.format('PORTUGUESES NO ESTRANGEIRO')+TAG.format('HERANÇA À DISTÂNCIA')+'''
<div style="position:absolute;left:80px;right:80px;top:600px;z-index:3">
<h1 style="font-size:47px">Vivo lá fora. O meu irmão pode vender a casa dos nossos pais sem a minha assinatura?</h1>
<div style="font-family:AB;font-size:92px;color:#e3c167;margin-top:8px">NÃO PODE.</div>
<p style="font-size:32px;margin-top:4px">Enquanto não há partilha, a casa é de todos os herdeiros. Para haver escritura, assinam todos, ou alguém com <b>procuração de quem está fora.</b></p>
<div class="law">Código Civil, art. 2091.º, n.º 1</div></div>'''+FOOT)
# ---------- 12h30 Carrossel A: período experimental ----------
SHOP=""":root{--a1:#ffd166;--a2:#9fd8ff}
.sticker{background:#ffd166;color:#0f1f3d;border:4px solid #fff}
.ficha{margin-top:34px;align-self:center;width:720px;background:#f6f1e6;color:#0f1f3d;padding:30px 38px;transform:rotate(-1.5deg);box-shadow:0 18px 30px rgba(0,0,0,.35)}
.ficha .h{font-family:Mono;font-size:25px;letter-spacing:3px;color:#7a1f2b;margin-bottom:12px}
.ficha .l{display:flex;justify-content:space-between;font-family:Inter;font-weight:600;font-size:30px;padding:9px 0;border-bottom:1px solid rgba(15,31,61,.15)}
.ficha .l span:last-child{color:#7a1f2b}"""
def cal(op=.16):
    s=''
    for r in range(3):
        for c in range(7):
            x=650+c*56; y=128+r*56; d=r*7+c+1
            s+=f'<rect x="{x}" y="{y}" width="48" height="48" rx="6" fill="none" stroke="#9fd8ff" stroke-width="3"/>'
            if d<=15: s+=f'<path d="M{x+10} {y+10} L{x+38} {y+38} M{x+38} {y+10} L{x+10} {y+38}" stroke="#ffd166" stroke-width="4"/>'
    tags=''.join(f'<g transform="translate({x},{y}) rotate({a})"><path d="M0 0 h90 l30 30 l-30 30 h-90 z" fill="none" stroke="#ffd166" stroke-width="4"/><circle cx="96" cy="30" r="7" fill="#ffd166"/></g>' for x,y,a in [(60,1080,-12),(860,1120,10)])
    return f'<div class="deco" style="opacity:{op/0.16:.2f}"><svg width="1080" height="1350"><g opacity=".5">{s}</g><g opacity=".35">{tags}</g></svg></div>'
AA='TRABALHO'
A=[]
A.append(top('2026-12-16-experimental-loja.jpg','60% 62%')+'''<div class="bottom"><div class="sticker">REFORÇO DE NATAL · DEZ</div><div class="lab">A HISTÓRIA DA MARIANA</div>
<h1 style="font-size:66px">Dispensada por mensagem? <em>Conte os dias.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>''')
A.append(cal()+'''<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Uma mensagem <em>ao fim do turno.</em></h1>
<div class="ficha"><div class="h">CONTRATO DE REFORÇO</div><div class="l"><span>Contrato</span><span>A prazo, 3 meses</span></div><div class="l"><span>Entrada</span><span>2 de novembro</span></div><div class="l"><span>Mensagem</span><span>12 de dezembro</span></div></div>
<p>«Não ficou no período experimental. Não precisa de vir amanhã.» A Mariana trabalhava na loja <b>há 40 dias.</b></p></div>''')
A.append(cal()+'''<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Estou à experiência. Podem mandar-me embora quando quiserem.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>E a pessoa arruma as coisas e vai para casa sem fazer contas. <b>Os dias contam.</b></p></div>''')
A.append(cal(.1)+'''<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>À experiência, <em>mas com regras.</em></h1>
<p>No período experimental, qualquer das partes pode acabar o contrato sem justificar. Se já durou mais de 60&nbsp;dias, a empresa tem de avisar com <b>7&nbsp;dias</b>. Mais de 120&nbsp;dias, com <b>30</b>. Sem aviso, paga os dias em falta.</p><div class="law">Código do Trabalho, art. 114.º</div></div>''')
A.append(cal(.1)+'''<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Contrato curto, <em>experiência curta.</em></h1>
<div class="warn">Num contrato a prazo de menos de seis meses, o período experimental dura só <b>15&nbsp;dias.</b> Passado esse tempo, já não está à experiência.</div>
<p>Guarde o contrato e a mensagem da dispensa, com a data.</p><div class="law">Código do Trabalho, art. 112.º, n.º 2</div></div>''')
A.append(photo('miguel-cover.jpg','center 30%')+'''<div class="bottom"><div class="lab">O DIREITO DELA</div>
<h1 style="font-size:54px">A Mariana já não estava à experiência. <em>Uma mensagem não chegava para a dispensar.</em></h1>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''')
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(SHOP,b+hud(i,AA)+FOOT)
# ---------- 20h00 Carrossel B: morte do inquilino ----------
HOME=""":root{--a1:#e3c167;--a2:#9fd8ff}
.sticker{background:#e3c167;color:#0f1f3d;border:4px solid #fff}"""
def casa(op=.16):
    s=f'<g opacity="{op}" stroke="#9fd8ff" stroke-width="5" fill="none"><path d="M760 330 L880 220 L1000 330 V470 H760 Z"/><rect x="850" y="380" width="60" height="90"/></g>'
    s+=f'<g opacity="{op*1.3}" stroke="#e3c167" stroke-width="5" fill="none"><circle cx="140" cy="1120" r="34"/><path d="M174 1120 H300 M260 1120 V1150 M290 1120 V1145"/></g>'
    s+=f'<g opacity="{op}" stroke="#e3c167" stroke-width="4" fill="none" transform="translate(820,1060) rotate(8)"><rect width="190" height="120"/><path d="M0 0 L95 70 L190 0"/></g>'
    return f'<div class="deco"><svg width="1080" height="1350">{s}</svg></div>'
BA='ARRENDAMENTO'
BL=[]
BL.append(top('2026-12-16-inquilina-porta.jpg','40% 80%')+'''<div class="bottom"><div class="sticker">RENDAS 2027 · +2,56%</div><div class="lab">A HISTÓRIA DA CRISTINA</div>
<h1 style="font-size:60px">A carta da renda veio em nome da mãe. <em>A mãe já morreu.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>''')
BL.append(casa()+'''<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>A casa onde <em>sempre viveu.</em></h1>
<p>O contrato estava só em nome da mãe. A Cristina vivia com ela há anos e tratava dela. A mãe morreu em novembro e, esta semana, chegou a carta do senhorio <b>com a renda para 2027.</b></p></div>''')
BL.append(casa()+'''<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“O contrato era da mãe. Tenho de entregar a chave.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>E há quem saia de casa a meio do luto, <b>sem saber que podia ficar.</b></p></div>''')
BL.append(casa(.1)+'''<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>O contrato <em>continua.</em></h1>
<p>Quando morre o inquilino, o arrendamento passa para quem vivia com ele há mais de um ano, como uma filha em economia comum. Não passa se essa pessoa tiver <b>outra casa no mesmo concelho.</b></p><div class="law">Código Civil, art. 1106.º</div></div>''')
BL.append(casa(.1)+'''<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Três meses <em>para avisar.</em></h1>
<div class="warn">A morte tem de ser comunicada ao senhorio em <b>3&nbsp;meses</b>, com a certidão de óbito e a prova de que vivia lá.</div>
<p>Use carta registada com aviso de receção. Quem falha o prazo responde pelos prejuízos do atraso.</p><div class="law">Código Civil, art. 1107.º</div></div>''')
BL.append(photo('miguel-cover.jpg','center 30%')+'''<div class="bottom"><div class="lab">O DIREITO DELA</div>
<h1 style="font-size:56px">A Cristina tinha direito a ficar. <em>Na mesma casa, com o mesmo contrato.</em></h1>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''')
for i,b in enumerate(BL,1): P[f'2000-carrossel-{i}']=doc(HOME,b+hud(i,BA)+FOOT)
only=sys.argv[1:]
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(); pg.set_viewport_size({'width':1080,'height':1350})
    for k,h in P.items():
        if only and k not in only: continue
        fn=B+k+'.html'; open(fn,'w').write(h); pg.goto('file://'+fn); pg.wait_for_timeout(500)
        pg.screenshot(path=B+k+'.png'); Image.open(B+k+'.png').convert('RGB').save(OUT+k+'.jpg',quality=92)
    b.close()
print('ok',len(P))
