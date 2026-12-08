import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-08/").replace("build/d22/","build/d08/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
def casa(op=1):
    # universo família: janelas acesas e telhados
    b=''
    for i in range(6):
        x=40+i*180; y=1080-(i%2)*40
        b+=f'<path d="M{x} {y} L{x+70} {y-60} L{x+140} {y} Z" fill="none" stroke="#e3c167" stroke-width="3"/>'
        b+=f'<rect x="{x+15}" y="{y}" width="110" height="120" fill="none" stroke="#9fd8ff" stroke-width="3"/>'
        b+=f'<rect x="{x+55}" y="{y+30}" width="30" height="30" fill="#e3c167" opacity=".7"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.22*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'

# CARROSSEL A — família e menores (venda de imóvel herdado por filho menor)
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> sabia que é preciso esta autorização?</div>'
AA='FAMÍLIA E MENORES'
A=[]
A.append(photo('2026-12-08-a-mae1.jpg','center 62%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">FÉRIAS DE NATAL · MUDANÇAS</div><div class="lab">A HISTÓRIA DA SÍLVIA</div>
<h1 style="font-size:60px">O filho herdou parte da casa. <em>A mãe pode vender?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(casa()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Ficou viúva. <em>A casa ficou em partes.</em></h1>
<p>Quando o marido morreu, uma parte da casa passou para o filho, o Tiago, de 9 anos. A Sílvia quer vender e mudar-se para perto da escola dele. <b>Já tem comprador.</b></p></div>""")
A.append(casa()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Sou a mãe. Assino por ele.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Os pais representam os filhos menores no dia a dia. <b>Mas não em tudo.</b></p></div>""")
A.append(casa(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Vender o que é do filho <em>pede autorização.</em></h1>
<p>Para vender um imóvel que pertence a um filho menor, os pais precisam de autorização antes da venda. Em regra, pede-se ao Ministério Público. <b>Sem ela, a venda pode ser anulada.</b></p><div class="law">Código Civil</div></div>""")
A.append(casa(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>O pedido tem de mostrar <em>o interesse dele.</em></h1>
<div class="warn">A autorização é dada quando a venda é boa para o Tiago. <b>A parte dele no preço continua a ser dele.</b></div><p>Junte a avaliação da casa, a proposta do comprador e o destino do dinheiro do filho.</p></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA SÍLVIA</div>
<h1 style="font-size:50px">A Sílvia podia vender a casa. <em>Com autorização e o filho protegido.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AA)+FOOT)

# CARROSSEL B — Património (perguntas e respostas: estragos no fim do arrendamento)
COMP='<div class="mini" style="color:#e3c167;font-size:28px;margin-top:12px">Comente: fez vistoria escrita na entrega da casa?</div>'
BP=[]
BP.append(pslide(1,"""<div class="pbottom"><div class="tag">FIM DE CONTRATO</div><div class="k" style="margin-top:6px">A PERGUNTA QUE MAIS OUVIMOS</div>
<div class="t" style="font-size:60px">O inquilino saiu e a casa ficou estragada. <i>Quem paga?</i></div></div>""",'2026-12-08-b-senhoria.jpg','58% center'))
BP.append(pslide(2,"""<div class="pw"><div class="k">PERGUNTA 1</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«Os estragos são todos por conta do inquilino?»</div><div class="rule"></div></div>"""))
BP.append(pslide(3,"""<div class="pw"><div class="k">RESPOSTA</div><div class="t">Só os que vão <i>além do uso normal.</i></div><div class="rule"></div>
<div class="b">A casa volta como foi entregue. A pintura gasta pelos anos não conta. Uma porta partida ou um buraco na parede, sim.</div>
<div class="ref">CÓDIGO CIVIL</div></div>"""))
BP.append(pslide(4,"""<div class="pw"><div class="k">PERGUNTA 2</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«Não fiz vistoria quando entreguei a casa. Perdi a prova?»</div><div class="rule"></div></div>"""))
BP.append(pslide(5,"""<div class="pw"><div class="k">RESPOSTA</div><div class="t">Não. <i>A lei presume a seu favor.</i></div><div class="rule"></div>
<div class="b">Sem um documento sobre o estado da casa na entrega, presume-se que o inquilino a recebeu em bom estado. É ele quem tem de provar o contrário.</div>
<div class="ref">CÓDIGO CIVIL</div></div>"""))
BP.append(pslide(6,"""<div class="pbottom"><div class="k">O QUE FAZER</div><div class="t" style="font-size:50px">Na próxima entrega de chaves, <i>descreva e fotografe tudo.</i></div>"""+COMP+CONTACT+"""<div class="mini">Guarde e partilhe.</div></div>""",'miguel-cover.jpg','center 20%'))
for i,b in enumerate(BP,1): P[f'2000-carrossel-{i}']=doc(PAT,b+FOOT)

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

P['1030-imagem']=unica('2026-12-08-pode-luzes.jpg','center 35%','PODE OU NÃO PODE?','A minha filha tem 16 anos. Pode trabalhar nas férias de Natal?','PODE.',
 'Aos 16 anos já pode ter contrato de trabalho, com horário limitado e sem tarefas que ponham em risco a saúde ou os estudos. <b>Os pais podem opor-se por escrito.</b>','Código do Trabalho',top=590,fs=54)
P['1800-imagem']=unica('2026-12-08-mala.jpg','center 40%','PRAZO QUE NÃO PODE PERDER','A mala chegou estragada do voo.','7&nbsp;DIAS.',
 'É o prazo para reclamar por escrito à companhia aérea, a contar da entrega da mala. <b>Se a mala chegou atrasada, são 21&nbsp;dias.</b>','Convenção de Montreal, art. 31.º',top=600,fs=58)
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
