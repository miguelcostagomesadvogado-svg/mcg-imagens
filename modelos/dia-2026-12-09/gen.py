import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-09/").replace("build/d22/","build/d09/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
def luzes(op=1):
    b=''
    import math
    for i in range(14):
        x=40+i*75; y=70+int(40*math.sin(i*0.9))
        b+=f'<circle cx="{x}" cy="{y+1180}" r="9" fill="#e3c167" opacity=".8"/><circle cx="{x}" cy="{y+1180}" r="22" fill="#e3c167" opacity=".18"/>'
    b+='<path d="M0 1240 Q270 1300 540 1240 T1080 1240" stroke="#9fd8ff" stroke-width="2" fill="none" opacity=".6"/>'
    for i in range(5):
        x=120+i*210
        b+=f'<path d="M{x} 1110 l18 36 l40 6 l-29 28 l7 40 l-36 -19 l-36 19 l7 -40 l-29 -28 l40 -6 z" fill="none" stroke="#e3c167" stroke-width="2" opacity=".5"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.35*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
def chaves(op=1):
    b=''
    for i in range(4):
        x=90+i*250; y=1120
        b+=f'<circle cx="{x}" cy="{y}" r="34" fill="none" stroke="#e3c167" stroke-width="4"/><rect x="{x+34}" y="{y-6}" width="120" height="12" fill="none" stroke="#e3c167" stroke-width="4"/><rect x="{x+120}" y="{y+6}" width="12" height="26" fill="none" stroke="#e3c167" stroke-width="3"/><rect x="{x+142}" y="{y+6}" width="12" height="18" fill="none" stroke="#e3c167" stroke-width="3"/>'
        b+=f'<rect x="{x-40}" y="{y+70}" width="180" height="110" fill="none" stroke="#9fd8ff" stroke-width="3"/><path d="M{x-50} {y+72} L{x+50} {y+10} L{x+150} {y+72}" fill="none" stroke="#9fd8ff" stroke-width="3"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.22*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'

# CARROSSEL A — trabalho (24 de dezembro no privado)
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> na sua empresa, o dia 24 é de folga?</div>'
AA='TRABALHO'
A=[]
A.append(photo('2026-12-09-a-arvore.jpg','center 30%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">TOLERÂNCIA DE PONTO · 3 DEZ</div><div class="lab">A HISTÓRIA DA JOANA</div>
<h1 style="font-size:58px">O Estado dá o dia 24. <em>E quem trabalha numa loja?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(luzes()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>A notícia correu <em>no grupo da loja.</em></h1>
<p>Os Açores já deram tolerância de ponto aos funcionários públicos a 24 e 31 de dezembro. A Joana trabalha numa loja de roupa e já fazia planos para a consoada. <b>A chefe pôs-lhe turno no dia 24.</b></p></div>""")
A.append(luzes()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Se eles têm o dia, eu também tenho.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>A tolerância de ponto é dada pelo Governo a quem trabalha no Estado. <b>Não chega às empresas privadas.</b></p></div>""")
A.append(luzes(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>O dia 24 <em>não é feriado.</em></h1>
<p>Em dezembro, os feriados obrigatórios são os dias 1, 8 e 25. O 24 e o 31 são dias normais de trabalho, <b>salvo se o contrato ou a empresa derem a folga.</b></p><div class="law">Código do Trabalho</div></div>""")
A.append(luzes(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Leia o contrato <em>antes de desistir.</em></h1>
<div class="warn">Há contratos coletivos e contratos de trabalho que dão a tarde ou o dia 24. <b>Se o seu der, é um direito e não um favor.</b></div><p>Guarde uma cópia da cláusula e do horário afixado.</p></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA JOANA</div>
<h1 style="font-size:48px">A Joana leu o contrato coletivo. <em>Tinha direito à tarde de&nbsp;24.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AA)+FOOT)

# CARROSSEL B — arrendamento (antes e depois: rendas adiantadas e caução)
COMB='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> já lhe pediram mais de duas rendas de caução?</div>'
BA='ARRENDAMENTO'
Bq=[]
Bq.append(photo('2026-12-09-b-chaves.jpg','center 50%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">HABITAÇÃO · 8 DEZ</div><div class="lab">ANTES DE ASSINAR</div>
<h1 style="font-size:58px">Pedem-lhe meio ano de rendas <em>para lhe dar a chave?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
Bq.append(chaves()+"""<div class="wrap"><div class="lab">O QUE MUITA GENTE PENSA</div><div class="bubble">“O senhorio pede as rendas adiantadas que quiser.”</div>
<p>Com tão poucas casas no mercado, há quem pague tudo o que lhe pedem <b>só para ficar com a chave.</b></p></div>""")
Bq.append(chaves(.6)+"""<div class="wrap"><div class="lab">O QUE DIZ A LEI</div><h1>Rendas adiantadas: <em>no máximo duas.</em></h1>
<p>Pagar rendas antes do tempo só é possível <b>com acordo escrito</b> e nunca por mais de dois meses.</p><div class="law">Código Civil</div></div>""")
Bq.append(chaves()+"""<div class="wrap"><div class="lab">O QUE MUITA GENTE PENSA</div><div class="bubble">“A caução é o valor que o senhorio decidir.”</div>
<p>Há anúncios a pedir três e quatro meses de caução. <b>Muita gente paga sem perguntar.</b></p></div>""")
Bq.append(chaves(.6)+"""<div class="wrap"><div class="lab">O QUE DIZ A LEI</div><h1>Caução: <em>até duas rendas.</em></h1>
<p>Serve para garantir o contrato. No fim, o que não for preciso para pagar dívidas ou danos <b>volta para o inquilino.</b></p><div class="law">Código Civil</div></div>""")
Bq.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">ATENÇÃO</div>
<h1 style="font-size:46px">Há uma proposta para mudar estes limites. <em>Até haver lei nova, valem os de hoje.</em></h1>"""+COMB+CONTACT+"""<div class="mini">Guarde e partilhe.</div></div>""")
for i,b in enumerate(Bq,1): P[f'2000-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,BA)+FOOT)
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


P['1030-imagem']=unica('2026-12-09-pode-noiva.jpg','center 40%','PORTUGUESES NO ESTRANGEIRO','Casei lá fora e não registei cá. Posso usar o casamento em Portugal?','NÃO PODE.',
 'Enquanto não for transcrito no registo civil português, o casamento não pode ser invocado cá, numa herança ou na venda de uma casa. <b>Pede-se no consulado ou numa conservatória.</b>','Código Civil',top=580,fs=52)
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
