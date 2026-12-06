import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-06/").replace("build/d22/","build/d06/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
def notes(op=1):
    b=''
    import random
    random.seed(6)
    for i in range(14):
        x=random.randint(40,900);y=random.randint(160,1180);r=random.randint(-12,12)
        b+=f'<rect x="{x}" y="{y}" width="150" height="120" rx="6" fill="{"#e3c167" if i%3==0 else "#9fd8ff"}" transform="rotate({r} {x+75} {y+60})"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.13*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> já tinha ouvido falar disto?</div>'
AA='FAMÍLIA E IDOSOS'
A=[]
A.append(photo('2026-12-06-a-cuidadora.jpg','center 30%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">DEMÊNCIA · 4 DEZ</div><div class="lab">PERGUNTA DA SEMANA</div>
<h1 style="font-size:60px">A mãe tem demência. <em>A filha pode tratar das contas dela?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(notes()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>210 dias à espera. <em>As contas não esperam.</em></h1>
<p>É o tempo médio até à primeira consulta de demência no SNS, noticiou o Sol a 4 de dezembro. Entretanto, a mãe da Cristina já se esquece de pagar a luz e <b>trocou o PIN do cartão.</b></p></div>""")
A.append(notes()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Sou filha. O banco tem de me deixar mexer na conta.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Sem procuração nem decisão do tribunal, <b>o banco pode recusar.</b></p></div>""")
A.append(notes(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Há uma medida <em>pensada para isto.</em></h1>
<p>Chama-se maior acompanhado. O tribunal nomeia um acompanhante e diz o que ele pode fazer. O pedido é feito pela própria pessoa, ou pela filha com a autorização dela. <b>Se a mãe já não puder autorizar, o tribunal supre essa falta.</b></p><div class="law">Código Civil, arts. 138.º e 141.º</div></div>""")
A.append(notes(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Enquanto há lucidez, <em>pode deixar tudo preparado.</em></h1>
<div class="warn">A própria pessoa pode fazer um mandato a pensar num futuro acompanhamento: quem trata dos seus assuntos e de quê. <b>O tribunal pode aproveitá-lo.</b></div><p>Guarde relatórios médicos e extratos.</p><div class="law">Código Civil, art. 156.º</div></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA MÃE DA CRISTINA</div>
<h1 style="font-size:50px">A mãe da Cristina tinha direito a ser protegida. <em>E a filha, a um caminho legal.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AA)+FOOT)
COMP='<div class="mini" style="color:#e3c167;font-size:28px;margin-top:12px">Comente: já tinha ouvido falar do usufruto?</div>'
BP=[]
BP.append(pslide(1,"""<div class="pbottom"><div class="tag">CASAS EM MÁXIMOS · INE</div><div class="k" style="margin-top:6px">A HISTÓRIA DA HELENA</div>
<div class="t" style="font-size:60px">Quer passar a casa aos filhos. <i>Sem perder onde viver.</i></div></div>""",'2026-12-06-b-patrimonio.jpg','center 25%'))
BP.append(pslide(2,"""<div class="pw"><div class="k">O CONFLITO</div><div class="t">Uma casa <i>que valorizou.</i></div><div class="rule"></div>
<div class="b">O metro quadrado já vale, em média, 2.445&nbsp;€, segundo o INE. A Helena quer deixar em vida a casa onde mora aos dois filhos. Mas não quer sair dela nem depender deles.</div></div>"""))
BP.append(pslide(3,"""<div class="pw"><div class="k">O ERRO COMUM</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«Se doar a casa, deixa de ser minha e posso ter de sair.»</div><div class="rule"></div>
<div class="b">É o receio de quem não conhece <i style="color:#e3c167">uma figura antiga da lei.</i></div></div>"""))
BP.append(pslide(4,"""<div class="pw"><div class="k">A REGRA</div><div class="t">Doa a casa. <i>Fica com o usufruto.</i></div><div class="rule"></div>
<div class="b">Quem doa pode reservar para si o usufruto. Os filhos passam a ser donos. A Helena continua a viver na casa até ao fim da vida.</div>
<div class="ref">CÓDIGO CIVIL, ART. 958.º</div></div>"""))
BP.append(pslide(5,"""<div class="pw"><div class="k">ATENÇÃO</div><div class="t">Antes de assinar, <i>faça contas.</i></div><div class="rule"></div>
<div class="b">Veja os custos fiscais da doação e o peso que ela terá na futura partilha. Se houver outros herdeiros, a doação não pode tocar na parte que a lei lhes reserva.</div></div>"""))
BP.append(pslide(6,"""<div class="pbottom"><div class="k">O DIREITO DELA</div><div class="t" style="font-size:52px">A Helena podia proteger os filhos <i>sem deixar de estar protegida.</i></div>"""+COMP+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""",'miguel-cover.jpg','center 20%'))
for i,b in enumerate(BP,1): P[f'2000-carrossel-{i}']=doc(PAT,b+FOOT)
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



P['1030-imagem']=unica('2026-12-06-pode-chefe.jpg','center 30%','PODE OU NÃO PODE?','O meu chefe pode ligar-me nas férias de Natal?','NÃO PODE.',
 'No período de descanso, a empresa tem de se abster de o contactar. Só há exceção em caso de força maior. <b>E quem não atende não pode ser prejudicado por isso.</b>','Código do Trabalho, art. 199.º-A',top=600,fs=56)
P['1800-imagem']=unica('2026-12-06-mito-filho.jpg','center 35%','MITO VS. FACTO','«O que a minha filha estragar em casa dos outros não é comigo.»','MITO.',
 'Quem tem o dever de vigiar um menor responde pelos danos que ele cause a outras pessoas. Só se livra se provar que vigiou como devia, ou que o dano acontecia na mesma. <b>Com as férias de Natal à porta, convém saber.</b>','Código Civil, art. 491.º',top=560,fs=50)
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
