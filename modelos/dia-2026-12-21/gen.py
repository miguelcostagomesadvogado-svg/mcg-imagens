import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-21/").replace("build/d22/","build/d21/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
def luzes(op=1):
    import math
    b='<path d="M-20 120 Q 270 230 540 130 T 1100 140" fill="none" stroke="#e3c167" stroke-width="3"/>'
    for k in range(13):
        x=-20+k*92; y=120+60*math.sin((k/12)*math.pi*2.2)+40
        col=['#e3c167','#9fd8ff','#ffffff'][k%3]
        b+=f'<circle cx="{x}" cy="{y+28}" r="11" fill="{col}"/><circle cx="{x}" cy="{y+28}" r="26" fill="{col}" opacity=".18"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.5*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
def track(op=1,n=3):
    # universo: seguimento de encomenda
    b='<line x1="140" y1="1180" x2="940" y2="1180" stroke="#9fd8ff" stroke-width="4" stroke-dasharray="14 12"/>'
    for i in range(4):
        x=140+i*266; c='#e3c167' if i<n else '#9fd8ff'
        b+=f'<circle cx="{x}" cy="1180" r="22" fill="{c if i<n else "none"}" stroke="{c}" stroke-width="4"/>'
        b+=f'<rect x="{x-38}" y="1050" width="76" height="62" fill="none" stroke="{c}" stroke-width="3"/><path d="M{x-38} 1072 H{x+38} M{x} 1050 V1112" stroke="{c}" stroke-width="3"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.30*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
D='2026-12-21-'
def oficina(op=1):
    import math
    def roda(cx,cy,r,n,c):
        s=''.join(f'<rect x="{cx-11}" y="{cy-r-22}" width="22" height="30" fill="{c}" transform="rotate({360/n*k} {cx} {cy})"/>' for k in range(n))
        return s+f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="16"/><circle cx="{cx}" cy="{cy}" r="{r*.35}" fill="none" stroke="{c}" stroke-width="8"/>'
    b=roda(890,1040,110,12,'#9fd8ff')+roda(700,1150,66,9,'#e3c167')
    b+=''.join(f'<path d="M{x} 132 l34 0 l-22 22 l-34 0 z" fill="#e3c167"/>' for x in range(-20,1100,68))
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.28*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
def aliancas(op=1):
    b='<circle cx="800" cy="1070" r="105" fill="none" stroke="#e3c167" stroke-width="14"/><circle cx="960" cy="1100" r="105" fill="none" stroke="#9fd8ff" stroke-width="14"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.34*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
CSS=XM.replace('--a2:#ff8a8a','--a2:#9fd8ff')
def com(t): return '<div class="mini" style="color:#e3c167;font-size:29px;margin-top:14px"><b>Comente:</b> '+t+'</div>'
FIM='<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>'
O=oficina
A=[]
A.append(photo(D+'culpa-1.jpg','0% 30%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">ACIDENTE EM VALENÇA · 18 DEZ</div><div class="lab">A HISTÓRIA DO PAULO</div>
<h1 style="font-size:60px">Magoou-se no trabalho <em>e dizem que a culpa foi sua?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(O()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Um segundo <em>de distração.</em></h1>
<p>O Paulo trabalha com a mesma máquina há doze anos. Num fim de turno tirou a mão tarde demais e partiu o pulso. A seguradora respondeu-lhe que <b>o acidente foi culpa dele.</b></p></div>""")
A.append(O()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Fui eu que me distraí. Não tenho direito a nada.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>E há quem desista logo ali. <b>Um descuido não chega para perder o direito.</b></p></div>""")
A.append(O(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Descuido não é <em>negligência grosseira.</em></h1>
<p>Para tirar o direito por negligência, a lei exige um comportamento temerário, em alto grau, <b>e que o acidente se deva só a isso.</b> Provocar o acidente ou violar regras de segurança sem justificação também o pode tirar.</p><div class="law">Lei n.º 98/2009 · art. 14.º</div></div>""")
A.append(O(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Guarde a prova <em>desde o início.</em></h1>
<div class="warn">A máquina tinha proteção? Houve formação? <b>Fotografe o local e aponte os nomes de quem viu.</b></div>
<p>Não assine a quente um papel a assumir a culpa. Se a seguradora recusar, quem decide é o Tribunal do Trabalho.</p></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+'<div style="position:absolute;inset:0;background:#0f1f3d;mix-blend-mode:lighten"></div>'+"""<div class="bottom"><div class="lab">O DIREITO DO PAULO</div>
<h1 style="font-size:48px">Tinha direito aos tratamentos e às prestações, <em>apesar do descuido.</em></h1>"""+com('ACIDENTE, e envio-lhe o guia.')+CONTACT+FIM)
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(CSS,b+hud(i,'ACIDENTES DE TRABALHO')+FOOT)
L=aliancas
C=[]
C.append('''<div class="photo" style="background-image:url(file://'''+F+D+'''divorcio-1.jpg);background-position:46% center;height:760px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:0;height:200px;background:linear-gradient(to bottom,rgba(15,31,61,.8),rgba(15,31,61,0))"></div>
<div style="position:absolute;left:0;right:0;top:480px;height:290px;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 92%)"></div>
<div class="bottom"><div class="sticker" style="margin-bottom:40px;font-size:34px">CASAMENTOS · INE · 14 DEZ</div><div class="lab">A HISTÓRIA DA INÊS</div>
<h1 style="font-size:62px">Ele não quer o divórcio. <em>Ela tem de continuar casada?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>''')
C.append(L()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Dois estranhos <em>no mesmo sofá.</em></h1>
<p>A Inês e o marido quase não falam há muito tempo. Ela já lhe disse que quer o divórcio. Ele responde sempre o mesmo: <b>«Não assino nada.»</b></p></div>""")
C.append(L()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Sem a assinatura dele não há divórcio.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Também se ouve que é preciso provar que a culpa foi do outro. <b>Não é.</b></p></div>""")
C.append(L(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Um só pode <em>pedir o divórcio.</em></h1>
<p>Quando o outro não quer, pede-se ao tribunal. Um ano seguido de separação de facto é fundamento. Também o são outros factos que mostrem, <b>sem discutir culpas, que o casamento acabou de vez.</b></p><div class="law">Código Civil · art. 1781.º</div></div>""")
C.append(L(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Contam as datas <em>e os papéis.</em></h1>
<div class="warn"><b>Guarde o que mostra a separação:</b> a mudança de morada, um contrato de arrendamento, as contas separadas, as mensagens.</div>
<p>Havendo filhos menores, fica também regulado com quem vivem, a pensão e as visitas.</p></div>""")
C.append(photo('miguel-oficial-retrato.jpg','center 20%')+'<div style="position:absolute;left:0;right:0;top:0;height:210px;background:linear-gradient(to bottom,rgba(15,31,61,.92) 35%,rgba(15,31,61,0))"></div>'+"""<div class="bottom"><div class="lab">O DIREITO DA INÊS</div>
<h1 style="font-size:48px">Podia pedir o divórcio <em>sem depender do «sim» do marido.</em></h1>"""+com('um ano de separação é muito ou pouco tempo?')+CONTACT+FIM)
for i,b in enumerate(C,1): P[f'2000-carrossel-{i}']=doc(CSS,b+hud(i,'FAMÍLIA')+FOOT)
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



P['1030-imagem']=unica(D+'carro-2.jpg','35% center','PODE OU NÃO PODE?','Posso levar o meu filho ao colo no carro, se a viagem for curta?','NÃO PODE.',
 'Até aos 12 anos, a criança com menos de 1,35&nbsp;m viaja presa numa cadeirinha ou num banco elevatório homologado. A distância não conta. <b>A coima vai de 120 a 600&nbsp;euros por cada criança.</b>','Código da Estrada · art. 55.º',top=640,fs=54,rs=86)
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
