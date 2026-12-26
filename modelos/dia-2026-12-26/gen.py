import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-26/").replace("build/d22/","build/d26/"))
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])
P={}
# Unsplash em baixo a 26 dez.: fotos já descarregadas e nunca publicadas (prenda-mulher-caixa-escura, queixa-mulher-passeio-noite, heranca-idosa-foto)
def guia(W,top,right=70,left=None,center=False):
    pos=('left:0;right:0;text-align:center' if center else (f'left:{left}px' if left is not None else f'right:{right}px'))
    return f'<div style="position:absolute;top:{top}px;{pos};z-index:7"><span style="display:inline-block;font-family:Inter;font-weight:700;font-size:22px;letter-spacing:2px;color:#0f1f3d;background:#fff;border:2px solid #e3c167;border-radius:30px;padding:8px 18px">COM GUIA · comente {W}</span></div>'
def com(W,GT): return f'<div class="mini" style="color:#e3c167;font-size:28px;margin-top:14px;line-height:1.35"><b>Comente {W}</b> e envio-lhe o guia {GT}.</div>'
FIM='<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>'
CSS=XM.replace('--a2:#ff8a8a','--a2:#9fd8ff')
# universo A: telemóvel com mensagens de burla
def tele(op=1):
    b='<rect x="0" y="0" width="330" height="600" rx="44" fill="none" stroke="#9fd8ff" stroke-width="5"/><rect x="120" y="22" width="90" height="12" rx="6" fill="#9fd8ff"/>'
    b+='<rect x="30" y="90" width="220" height="70" rx="20" fill="none" stroke="#9fd8ff" stroke-width="3"/><text x="48" y="134" font-family="Mono" font-size="22" fill="#9fd8ff">PAGUE HOJE</text>'
    b+='<rect x="80" y="190" width="220" height="70" rx="20" fill="none" stroke="#e3c167" stroke-width="3"/><text x="98" y="234" font-family="Mono" font-size="22" fill="#e3c167">JÁ TRANSFERI</text>'
    b+='<rect x="30" y="290" width="220" height="70" rx="20" fill="none" stroke="#9fd8ff" stroke-width="3"/><text x="48" y="334" font-family="Mono" font-size="22" fill="#9fd8ff">. . .</text>'
    b+='<path d="M165 410 L245 540 L85 540 Z" fill="none" stroke="#ff8a8a" stroke-width="6"/><text x="165" y="522" font-family="AB" font-size="64" fill="#ff8a8a" text-anchor="middle">!</text>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.32*op)+';z-index:0" width="1080" height="1350"><g transform="translate(740,50) rotate(7) scale(.78)">'+b+'</g></svg>'
WA='FRAUDE'; GA='«Fraude bancária: o que fazer, passo a passo»'
FA='queixa-mulher-passeio-noite.jpg'
A=[]
A.append(photo(FA,'center 30%')+guia(WA,100)+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">BURLAS · NOVO ALERTA DA PSP</div><div class="lab">A HISTÓRIA DA JOANA</div>
<h1 style="font-size:58px">Foi burlada e apresentou queixa. <em>E o dinheiro, quem lho devolve?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(tele()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Pagou. <em>Nada chegou.</em></h1>
<p>A Joana viu um anúncio de um telemóvel e pagou por transferência. A encomenda nunca apareceu e o vendedor deixou de responder. <b>Foi à polícia e apresentou queixa.</b></p></div>""")
A.append(tele()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Já fiz queixa. Se ele for condenado, o tribunal manda devolver.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Em regra, não basta a queixa. <b>A indemnização tem de ser pedida, e há prazo para isso.</b></p></div>""")
A.append(tele(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Pede-se no <em>próprio processo.</em></h1>
<p>A indemnização pelos danos de um crime pede-se, em regra, no processo-crime. Quem avisou que a queria pedir é notificado da acusação <b>e tem 20&nbsp;dias para apresentar o pedido.</b></p><div class="law">Código de Processo Penal · arts. 71.º e 77.º</div></div>""")
A.append(tele(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Diga-o logo <em>na queixa.</em></h1>
<div class="warn">Quando apresentar a queixa, diga logo que quer pedir indemnização. <b>Confirme que isso fica escrito.</b></div>
<p>Guarde o anúncio, as mensagens e o comprovativo do pagamento. E mantenha a morada atualizada no processo.</p></div>""")
A.append(photo(FA,'center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA JOANA</div>
<h1 style="font-size:48px">Tinha direito a pedir a indemnização no processo-crime, <em>sem começar outro processo.</em></h1>"""+com(WA,GA)+CONTACT+FIM)
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(CSS,b+hud(i,'PENAL')+FOOT)
# universo B: árvore da família (avó, filhos, netos)
def arvore(op=1):
    def cx(x,y,t,c,d=''): return f'<circle cx="{x}" cy="{y}" r="46" fill="#0f1f3d" stroke="{c}" stroke-width="5" {d}/><text x="{x}" y="{y+9}" font-family="Mono" font-size="20" fill="{c}" text-anchor="middle">{t}</text>'
    b='<path d="M200 96 V150 M60 150 H340 M60 150 V200 M200 150 V200 M340 150 V200 M340 292 V350 M280 350 H400 M280 350 V400 M400 350 V400" stroke="#9fd8ff" stroke-width="4" fill="none"/>'
    b+=cx(200,50,'AVÓ','#e3c167')+cx(60,246,'TIO','#9fd8ff')+cx(200,246,'TIO','#9fd8ff')+cx(340,246,'PAI','#ff8a8a','stroke-dasharray="8 8"')+cx(280,446,'NETA','#e3c167')+cx(400,446,'NETO','#e3c167')
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.36*op)+';z-index:0" width="1080" height="1350"><g transform="translate(700,50) scale(.7)">'+b+'</g></svg>'
WB='EMIGRANTE'; GB='«Herdou em Portugal e vive no estrangeiro? O que fazer, passo a passo»'
FB='heranca-idosa-foto.jpg'
TINT='<div style="position:absolute;inset:0;background:#1a3a7a;mix-blend-mode:color;z-index:1"></div><div style="position:absolute;inset:0;background:rgba(15,31,61,.35);z-index:1"></div>'
Bq=[]
Bq.append(photo(FB,'center 20%')+TINT+guia(WB,100)+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">HERANÇA DOS AVÓS · QUEM HERDA?</div><div class="lab">A HISTÓRIA DA CATARINA</div>
<h1 style="font-size:58px">O pai morreu antes da avó. <em>Os netos herdam da avó?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
Bq.append(arvore()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Uma casa, <em>dois tios.</em></h1>
<p>A avó da Catarina morreu e deixou uma casa. O pai da Catarina, filho dela, tinha morrido anos antes. Ficaram dois tios. <b>A Catarina vive no estrangeiro e soube da partilha por uma prima.</b></p></div>""")
Bq.append(arvore()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“O teu pai já morreu. A herança da avó é só para os filhos vivos.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>A lei diz outra coisa. <b>O lugar do pai na herança não desaparece.</b></p></div>""")
Bq.append(arvore(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Os netos ocupam <em>o lugar do pai.</em></h1>
<p>Quando um filho morre antes dos pais, a lei chama os filhos dele à herança dos avós. <b>Os netos recebem, entre todos, a parte que caberia ao pai.</b></p><div class="law">Código Civil · arts. 2039.º e 2044.º</div></div>""")
Bq.append(arvore(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Confira a <em>habilitação.</em></h1>
<div class="warn">Peça uma cópia da habilitação de herdeiros e veja se os netos lá estão. <b>Às vezes ficam de fora por esquecimento.</b></div>
<p>A prova faz-se com certidões: a de óbito do pai e as de nascimento dos netos.</p></div>""")
Bq.append(photo(FB,'center 20%')+TINT+"""<div class="bottom"><div class="lab">O DIREITO DA CATARINA</div>
<h1 style="font-size:46px">Tinha direito à parte da herança da avó que seria do pai, <em>a dividir com os irmãos.</em></h1>"""+com(WB,GB)+CONTACT+FIM)
for i,b in enumerate(Bq,1): P[f'2000-carrossel-{i}']=doc(CSS,b+hud(i,'HERANÇAS E PARTILHAS')+FOOT)
# 10h30
P['1030-imagem']=doc(""":root{--a1:#e3c167;--a2:#9fd8ff}""",'''<div class="photo" style="background-image:url(file://'''+F+'''prenda-mulher-caixa-escura.jpg);background-position:center 40%;height:700px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:380px;height:340px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>'''+guia('PENSÃO',56)+'''
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">PODE OU NÃO PODE?</div>
<div style="position:absolute;left:80px;right:80px;top:610px;z-index:3">
<h1 style="font-size:52px;padding-right:20px">O pai pode descontar na pensão de alimentos as prendas que deu ao filho?</h1>
<div style="font-family:AB;font-size:88px;color:#e3c167;margin-top:10px">NÃO PODE.</div>
<p style="font-size:32px;margin-top:6px">A pensão de alimentos não se paga por compensação. O que o pai ou a mãe gasta por sua conta em prendas, roupa ou férias <b>não abate à prestação do mês.</b></p>
<div class="law">Código Civil · art. 2008.º, n.º 2</div></div>'''+FOOT)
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
T.save('/tmp/claude-0/-home-claude-mcg-imagens/9cebd4af-a6a5-57ae-ab4b-e18fffaca49b/scratchpad/MCG-2026-12-26-resumo.jpg',quality=88)
for k in order:
    im=Image.open(OUT+k+'.jpg'); print(k,im.size,im.getpixel((20,675)),im.getpixel((540,1330)))
