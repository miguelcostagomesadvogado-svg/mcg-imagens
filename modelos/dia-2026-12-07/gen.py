import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-07/").replace("build/d22/","build/d07/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
def chuva(op=1):
    import random
    random.seed(7); b=''
    for i in range(70):
        x=random.randint(0,1080);y=random.randint(0,1350);l=random.randint(40,110)
        b+=f'<line x1="{x}" y1="{y}" x2="{x-18}" y2="{y+l}" stroke="#9fd8ff" stroke-width="3"/>'
    b+='<path d="M0 1180 L1080 1100" stroke="#e3c167" stroke-width="10" stroke-dasharray="60 40"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.16*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
def luzes(op=1):
    import random
    random.seed(12); b='<path d="M-20 140 Q270 260 540 150 T1100 160" stroke="#e3c167" stroke-width="3" fill="none"/>'
    for i in range(16):
        x=i*70+10; y=150+int(60*__import__('math').sin(i/2.4)); c=['#e3c167','#ff8a8a','#9fd8ff'][i%3]
        b+=f'<circle cx="{x}" cy="{y+18}" r="13" fill="{c}"/>'
    for i in range(40):
        x=random.randint(0,1080);y=random.randint(260,1300)
        b+=f'<circle cx="{x}" cy="{y}" r="{random.randint(2,5)}" fill="#ffffff"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.35*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'

# CARROSSEL A — acidentes de trabalho (empregador sem seguro)
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> sabia que este seguro é obrigatório?</div>'
AA='ACIDENTES DE TRABALHO'
A=[]
A.append(photo('2026-12-07-a-obra.jpg','center 40%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">MAU TEMPO · 5 DEZ</div><div class="lab">A HISTÓRIA DO RUI</div>
<h1 style="font-size:60px">Magoou-se na obra. <em>A empresa não tinha seguro.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(chuva()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Depois do temporal, <em>obras à pressa.</em></h1>
<p>Só em São Miguel, a Lusa contou mais de 100 ocorrências e 13 feridos a 5 de dezembro. O Rui foi reparar um telhado, escorregou e <b>partiu o pulso.</b></p></div>""")
A.append(chuva()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Sem seguro, não há nada a fazer.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>O seguro de acidentes de trabalho é obrigatório. <b>Se a empresa não o fez, a responsabilidade dela continua lá.</b></p></div>""")
A.append(chuva(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Sem seguro, <em>paga a empresa.</em></h1>
<p>A empresa tinha de passar este risco para uma seguradora. Como não o fez, responde ela pelo mesmo que a seguradora pagaria: tratamentos, salários perdidos e indemnização. <b>O processo corre no Tribunal do Trabalho.</b></p><div class="law">Lei dos acidentes de trabalho (Lei n.º 98/2009)</div></div>""")
A.append(chuva(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>E se a empresa <em>não tiver meios?</em></h1>
<div class="warn">Existe o Fundo de Acidentes de Trabalho, que em certos casos garante o que a empresa não consegue pagar. <b>Avise logo a entidade patronal do acidente.</b></div><p>Guarde relatórios médicos, fotografias e o nome de quem viu.</p></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DO RUI</div>
<h1 style="font-size:50px">O Rui tinha direito a ser reparado. <em>Com ou sem seguro.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AA)+FOOT)

# CARROSSEL B — pensões de alimentos (avós)
COMB='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> sabia que os avós podem ser chamados?</div>'
BB='PENSÃO DE ALIMENTOS'
B2=[]
B2.append(photo('2026-12-07-b-avo.jpg','center 30%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">NATAL EM FAMÍLIA</div><div class="lab">A HISTÓRIA DA PAULA</div>
<h1 style="font-size:60px">O pai não pode pagar a pensão. <em>E os avós?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
B2.append(luzes()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>O Natal à porta. <em>A pensão não chega.</em></h1>
<p>O pai dos filhos da Paula ficou sem trabalho e sem rendimentos. Há meses que não paga a pensão. <b>Os avós paternos vivem bem e veem os netos ao domingo.</b></p></div>""")
B2.append(luzes()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Os avós não têm nada a ver com isto.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>A obrigação de alimentos <b>não acaba nos pais.</b></p></div>""")
B2.append(luzes(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Se os pais não podem, <em>os avós podem ser chamados.</em></h1>
<p>A lei define uma ordem de quem deve alimentos. Quando os pais não têm meios, a obrigação pode passar aos avós, na medida do que eles podem dar. <b>O pedido faz-se no tribunal.</b></p><div class="law">Código Civil</div></div>""")
B2.append(luzes(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Os avós vêm <em>depois dos pais.</em></h1>
<div class="warn">Se o pai pode pagar e não paga, o caminho é cobrar-lhe a ele. <b>Os avós só entram quando os pais não conseguem.</b></div><p>Guarde o registo de tudo o que ficou por pagar.</p></div>""")
B2.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DOS FILHOS DA PAULA</div>
<h1 style="font-size:48px">Os filhos da Paula tinham direito a alimentos. <em>Mesmo com o pai sem dinheiro.</em></h1>"""+COMB+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(B2,1): P[f'2000-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#ff8a8a'),b+hud(i,BB)+FOOT)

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

P['1030-imagem']=unica('2026-12-07-pode-volante.jpg','center 35%','PODE OU NÃO PODE?','Posso falar ao telemóvel enquanto conduzo?','DEPENDE.',
 'Com auricular ou com o sistema de alta voz do carro, pode, se não estiver sempre a mexer no aparelho. <b>Com o telemóvel na mão, não pode: dá multa.</b>','Código da Estrada',top=600,fs=56)
P['1800-imagem']=unica('2026-12-07-termo.jpg','center 30%','MITO VS. FACTO','«O contrato a prazo acabou. Não tenho direito a nada.»','MITO.',
 'Quando é a empresa que decide não continuar no fim do prazo, o trabalhador tem direito a uma compensação, calculada pelo tempo de trabalho. <b>A decisão tem de ser comunicada por escrito antes de o prazo acabar.</b>','Código do Trabalho',top=560,fs=50)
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
