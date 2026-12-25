import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-25/").replace("build/d22/","build/d25/"))
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])
P={}
# Unsplash em baixo a 25 dez.: fotos já descarregadas e nunca publicadas (feriado-loja, viacao-mulher-carro-telemovel, senhora-2)
def guia(W,top,right=70,left=None,center=False):
    pos=('left:0;right:0;text-align:center' if center else (f'left:{left}px' if left is not None else f'right:{right}px'))
    return f'<div style="position:absolute;top:{top}px;{pos};z-index:7"><span style="display:inline-block;font-family:Inter;font-weight:700;font-size:22px;letter-spacing:2px;color:#0f1f3d;background:#fff;border:2px solid #e3c167;border-radius:30px;padding:8px 18px">COM GUIA · comente {W}</span></div>'
def com(W,GT): return f'<div class="mini" style="color:#e3c167;font-size:28px;margin-top:14px;line-height:1.35"><b>Comente {W}</b> e envio-lhe o guia {GT}.</div>'
FIM='<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>'
CSS=XM.replace('--a2:#ff8a8a','--a2:#9fd8ff')
# universo A: recibo de vencimento
def recibo(op=1):
    b='<path d="M0 0 H360 V520 l-30 -22 l-30 22 l-30 -22 l-30 22 l-30 -22 l-30 22 l-30 -22 l-30 22 l-30 -22 l-30 22 l-30 -22 l-30 22 Z" fill="none" stroke="#9fd8ff" stroke-width="4"/>'
    b+='<text x="30" y="56" font-family="Mono" font-size="24" fill="#9fd8ff">RECIBO DE VENCIMENTO</text>'
    for i,(t,c) in enumerate([('ORDENADO BASE','#9fd8ff'),('SUB. NATAL 1/12','#ff8a8a'),('SUB. FÉRIAS 1/12','#ff8a8a'),('COMISSÕES','#9fd8ff')]):
        y=120+i*70; b+=f'<text x="30" y="{y}" font-family="Mono" font-size="22" fill="{c}">{t}</text><line x1="30" y1="{y+18}" x2="330" y2="{y+18}" stroke="{c}" stroke-width="2" stroke-dasharray="6 8"/>'
    b+='<rect x="30" y="400" width="300" height="64" fill="none" stroke="#e3c167" stroke-width="4"/><text x="180" y="445" font-family="AB" font-size="36" fill="#e3c167" text-anchor="middle">970 €</text>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.32*op)+';z-index:0" width="1080" height="1350"><g transform="translate(690,60) rotate(6)">'+b+'</g></svg>'
WA='CONSULTA'; GA='«A sua consulta jurídica, passo a passo»'
FA='feriado-loja.jpg'
A=[]
A.append(photo(FA,'center 25%')+guia(WA,100)+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">SALÁRIO MÍNIMO: 970 € APROVADOS</div><div class="lab">A HISTÓRIA DA BRUNA</div>
<h1 style="font-size:58px">O patrão soma o subsídio de Natal <em>para chegar ao mínimo. Pode?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(recibo()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>970 euros. <em>No papel.</em></h1>
<p>O Governo aprovou o novo salário mínimo: 970&nbsp;€. A Bruna trabalha numa loja a tempo inteiro. No recibo, o ordenado base fica abaixo disso. <b>O resto são os duodécimos do subsídio de Natal.</b></p></div>""")
A.append(recibo()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Somando tudo, já passa do mínimo. Está certo.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Não está. <b>Há parcelas do recibo que não entram nesta conta.</b></p></div>""")
A.append(recibo(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Os subsídios <em>ficam de fora.</em></h1>
<p>Para saber se recebe o salário mínimo, não contam os subsídios nem os prémios pagos de vez em quando ou relativos a mais de um mês. <b>É o caso dos subsídios de férias e de Natal, mesmo pagos mês a mês.</b></p><div class="law">Código do Trabalho · art. 274.º, n.º 4</div></div>""")
A.append(recibo(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Faça a conta <em>sem os subsídios.</em></h1>
<div class="warn">Pegue no recibo. Some o ordenado base, as comissões e os prémios de produção. <b>Deixe de fora os subsídios de férias e de Natal.</b></div>
<p>Se a soma der menos do que o salário mínimo, a empresa está a pagar abaixo do que a lei manda. Guarde os recibos.</p></div>""")
A.append(photo(FA,'center 25%')+"""<div class="bottom"><div class="lab">O DIREITO DA BRUNA</div>
<h1 style="font-size:48px">Tinha direito ao salário mínimo por inteiro, <em>e aos subsídios por cima.</em></h1>"""+com(WA,GA)+CONTACT+FIM)
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(CSS,b+hud(i,'TRABALHO')+FOOT)
# universo B: estrada e balança de percentagens
def estrada(op=1):
    b='<path d="M700 0 L1080 0 L1080 1350 L560 1350 Z" fill="#172d5e"/><path d="M700 0 L560 1350" stroke="#9fd8ff" stroke-width="5"/>'
    b+=''.join(f'<path d="M{890-i*26} {i*150+20} L{872-i*26} {i*150+110}" stroke="#e3c167" stroke-width="10"/>' for i in range(9))
    b+='<g transform="translate(830,170)"><circle r="110" fill="#0f1f3d" stroke="#ff8a8a" stroke-width="12"/><text y="18" font-family="AB" font-size="58" fill="#fff" text-anchor="middle">120%</text></g>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.34*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
WB='VIAÇÃO'; GB='«Acidente de viação: o que fazer, passo a passo»'
FB='viacao-mulher-carro-telemovel.jpg'
def photoB(): return f'<div class="photo" style="background-image:url(file://{F}{FB});background-position:20% center;height:860px;bottom:auto"></div><div class="shade"></div>'
Bq=[]
Bq.append(photoB()+guia(WB,100)+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">ACIDENTE DE VIAÇÃO · PERDA TOTAL</div><div class="lab">A HISTÓRIA DA VANESSA</div>
<h1 style="font-size:58px">A seguradora diz que o carro é perda total. <em>Tem de aceitar o valor?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
Bq.append(estrada()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Uma carta, <em>um número.</em></h1>
<p>Bateram no carro da Vanessa num cruzamento. Semanas depois, a seguradora escreveu-lhe: perda total. <b>E propôs um valor que não chega para comprar um carro igual.</b></p></div>""")
Bq.append(estrada()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“O arranjo custa mais do que o carro vale. Dão o que entenderem.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>A lei diz quando há perda total. <b>E obriga a seguradora a mostrar as contas.</b></p></div>""")
Bq.append(estrada(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Conta o valor <em>antes do acidente.</em></h1>
<p>Há perda total quando a reparação, somada ao valor do salvado, passa 100&nbsp;% do valor do carro (120&nbsp;% se tiver mais de dois anos). <b>O valor que conta é o de substituição, no momento antes do acidente.</b></p><div class="law">Decreto-Lei n.º 291/2007 · art. 41.º</div></div>""")
Bq.append(estrada(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Peça as contas <em>por escrito.</em></h1>
<div class="warn">A seguradora tem de dizer quem calculou a reparação, quanto valia o carro e quanto vale o salvado. <b>E quem o compra por esse preço.</b></div>
<p>Guarde anúncios de carros iguais e as faturas dos extras. Não assine a quitação sem perceber o valor.</p></div>""")
Bq.append(photoB()+"""<div class="bottom"><div class="lab">O DIREITO DA VANESSA</div>
<h1 style="font-size:48px">Tinha direito ao que o carro valia antes do acidente, <em>e a ver as contas.</em></h1>"""+com(WB,GB)+CONTACT+FIM)
for i,b in enumerate(Bq,1): P[f'2000-carrossel-{i}']=doc(CSS,b+hud(i,'ACIDENTES DE VIAÇÃO')+FOOT)
# 10h30
P['1030-imagem']=doc(""":root{--a1:#e3c167;--a2:#9fd8ff}""",'''<div class="photo" style="background-image:url(file://'''+F+'''senhora-2.jpg);background-position:center 18%;height:760px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:0;height:760px;background:#10203f;mix-blend-mode:lighten;z-index:1"></div>
<div style="position:absolute;left:0;right:0;top:400px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>'''+guia('ARGUIDO',56)+'''
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">PODE OU NÃO PODE?</div>
<div style="position:absolute;left:80px;right:80px;top:640px;z-index:3">
<h1 style="font-size:54px;padding-right:20px">Posso recusar-me a testemunhar contra o meu irmão?</h1>
<div style="font-family:AB;font-size:88px;color:#e3c167;margin-top:10px">PODE.</div>
<p style="font-size:32px;margin-top:6px">Num processo-crime, os pais, os filhos, os irmãos, os cunhados e o marido ou a mulher do arguido podem recusar-se a depor. <b>Quem os ouve tem de os avisar deste direito.</b></p>
<div class="law">Código de Processo Penal · art. 134.º</div></div>'''+FOOT)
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
order=['1030-imagem']+[f'1230-carrossel-{i}' for i in range(1,7)]+[f'2000-carrossel-{i}' for i in range(1,7)]
T=Image.new('RGB',(7*360,2*450),'#ffffff')
for i,k in enumerate(order):
    im=Image.open(OUT+k+'.jpg').resize((360,450)); T.paste(im,((i%7)*360,(i//7)*450))
T.save('/tmp/claude-0/-home-claude-mcg-imagens/028eaf8a-6dc8-5015-baf9-3e0090b09685/scratchpad/MCG-2026-12-25-resumo.jpg',quality=88)
for k in order:
    im=Image.open(OUT+k+'.jpg'); print(k,im.size,im.getpixel((20,675)),im.getpixel((540,1330)))
