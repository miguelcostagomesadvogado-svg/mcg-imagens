import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-04/").replace("build/d22/","build/d04/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
def news(op=1):
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.22*op)+';z-index:0" width="1080" height="1350">'+''.join(f'<rect x="70" y="{150+i*46}" width="{940 if i%4 else 600}" height="14" fill="#8ec5ff"/>' for i in range(24))+'</svg>'
def road(op=1):
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.35*op)+';z-index:0" width="1080" height="1350"><polygon points="380,0 700,0 1080,1350 0,1350" fill="#172d5e"/>'+''.join(f'<rect x="530" y="{60+i*170}" width="20" height="90" fill="#e3c167"/>' for i in range(8))+'<line x1="380" y1="0" x2="0" y2="1350" stroke="#9fd8ff" stroke-width="8"/><line x1="700" y1="0" x2="1080" y2="1350" stroke="#9fd8ff" stroke-width="8"/></svg>'
AA='TRABALHO · RESUMO DA SEMANA'
A=[]
A.append(photo('despedimento-mulher-portatil.jpg','center 40%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">DESPEDIMENTOS · 30 NOV</div><div class="lab">A HISTÓRIA DA VERA</div>
<h1 style="font-size:64px">Despedimento coletivo. <em>E até ao último dia?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(news()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>A carta chegou <em>numa terça.</em></h1>
<p>A empresa onde a Vera trabalha há onze anos vai reduzir pessoal. O nome dela está na lista. <b>Ainda tem de cumprir o aviso prévio.</b></p></div>""")
A.append(news()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Até ao fim do aviso, não posso faltar para ir a entrevistas.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>A lei pensou <b>nesta fase.</b></p></div>""")
A.append(news(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Tempo para procurar <em>outro emprego.</em></h1>
<p>Durante o aviso prévio de um despedimento coletivo, a trabalhadora tem direito a dispensas para procurar trabalho, <b>sem perder o salário.</b></p><div class="law">Código do Trabalho</div></div>""")
A.append(news(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Avise <em>antes.</em></h1>
<div class="warn">Diga à empresa, com antecedência, que dias vai usar. Guarde a carta com a data em que a recebeu. <b>É a partir dela que tudo se conta.</b></div></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA VERA</div>
<h1 style="font-size:54px">A Vera podia procurar trabalho <em>sem perder um dia de salário.</em></h1>"""+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#8ec5ff'),b+hud(i,AA)+FOOT)
BA='ACIDENTES DE VIAÇÃO'
Bv=[]
Bv.append(photo('viacao-mulher-carro-cabeca.jpg','center 35%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">MULTAS · 30 NOV</div><div class="lab">A HISTÓRIA DA CÁTIA</div>
<h1 style="font-size:64px">O outro condutor não tinha seguro. <em>Quem paga?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
Bv.append(road()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Um choque <em>à saída da rotunda.</em></h1>
<p>A Cátia ia para o trabalho quando um carro lhe bateu. O condutor admitiu a culpa. Depois disse: <b>«Estou sem seguro.»</b></p></div>""")
Bv.append(road()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Se ele não tem seguro, não recebo nada.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Há uma porta <b>que fica aberta.</b></p></div>""")
Bv.append(road(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>O Fundo <em>responde.</em></h1>
<p>Quando o responsável não tem seguro, a indemnização pode ser pedida ao Fundo de Garantia Automóvel. <b>Depois, o Fundo vai cobrar ao condutor.</b></p><div class="law">Regime do seguro automóvel obrigatório</div></div>""")
Bv.append(road(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>A prova faz-se <em>no local.</em></h1>
<div class="warn">Chame a polícia, fotografe a matrícula e os danos, peça o contacto das testemunhas. <b>Se o condutor fugir sem ser identificado, o Fundo responde sobretudo pelos danos pessoais.</b></div></div>""")
Bv.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA CÁTIA</div>
<h1 style="font-size:54px">A Cátia tinha direito a ser indemnizada. <em>Mesmo sem seguro do outro lado.</em></h1>"""+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(Bv,1): P[f'2000-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,BA)+FOOT)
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

P['1030-imagem']=unica('senhorio-agua-mulher-torneira.jpg','center 40%','PODE OU NÃO PODE?','O senhorio pode cortar a água por haver rendas em atraso?','NÃO PODE.',
 'Enquanto o contrato durar, o senhorio tem de deixar usar a casa. As rendas em atraso cobram-se pelos meios legais, <b>nunca a cortar a água ou a luz.</b>','Código Civil')
P['1800-imagem']=unica('condominio-mulher-elevador.jpg','center 35%','MITO VS. FACTO','«No condomínio, todos pagam o elevador.»','MITO.',
 'Em regra, nas despesas do elevador só participam os condóminos cujas frações podem ser servidas por ele. <b>Leia as regras do seu prédio antes de mudar o que paga.</b>','Código Civil')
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
