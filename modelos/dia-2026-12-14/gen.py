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

def cta(p,g): return '<div style="margin-top:18px;background:#e3c167;color:#0f1f3d;font-family:AB;font-size:30px;padding:14px 22px;border-radius:10px;display:inline-block">Comente «'+p+'» e envio-lhe o guia '+g+'</div>'
SEG='<div class="mini">Guarde, partilhe e siga @mcg.advogado.</div></div>'
# ---------- A: o que o seguro de acidentes de trabalho paga (lista) ----------
U=chuva; AA='ACIDENTES DE TRABALHO'
def num(n,t,em,txt,law=''):
    return f"""<div class="wrap"><div style="font-family:AB;font-size:190px;line-height:1;color:#e3c167">{n}</div><h1>{t} <em>{em}</em></h1><p>{txt}</p>{law}</div>"""
def traco(op=1):
    b='<path d="M60 1120 H330 L380 1040 L440 1200 L500 1000 L560 1120 H1020" fill="none" stroke="#9fd8ff" stroke-width="5"/><path d="M900 150 h60 v-60 h50 v60 h60 v50 h-60 v60 h-50 v-60 h-60 z" fill="none" stroke="#e3c167" stroke-width="5"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.35*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
U=traco
A=[]
A.append(photo('2026-12-14-at-a.jpg','center 30%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">ACIDENTE DE TRABALHO</div>
<h1 style="font-size:62px">4 coisas que o seguro paga <em>e muita gente não pede.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(U()+num(1,'Todos os','tratamentos.','Consultas, cirurgias, medicamentos, fisioterapia e próteses. <b>Tudo o que for preciso para recuperar, sem pagar do seu bolso.</b>'))
A.append(U()+num(2,'As','deslocações.','Transporte e estadia para ir aos tratamentos, às consultas e ao tribunal. <b>Guarde os bilhetes e os recibos.</b>'))
A.append(U()+num(3,'O tempo','de baixa.','Enquanto não pode trabalhar, recebe uma indemnização calculada sobre o seu salário. <b>Confirme se o salário declarado ao seguro é o verdadeiro.</b>'))
A.append(U()+num(4,'A','incapacidade.','Se ficar com sequelas, tem direito a uma pensão ou a um capital. <b>O valor é fixado no Tribunal do Trabalho, depois de um exame médico. Não é a seguradora que decide sozinha.</b>','<div class="law">Lei dos acidentes de trabalho · Lei n.º 98/2009</div>'))
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">QUER SABER MAIS?</div>
<h1 style="font-size:46px">O guia completo <em>do acidente de trabalho.</em></h1>"""+cta('ACIDENTE','')+CONTACT+SEG)
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AA)+FOOT)
# ---------- B: emigrantes / participar o óbito às Finanças (passo a passo) ----------
def mapa(op=1):
    b='<circle cx="220" cy="1120" r="16" fill="#e3c167"/><circle cx="860" cy="1040" r="16" fill="#9fd8ff"/><path d="M220 1120 Q 540 860 860 1040" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="14 12"/><rect x="820" y="110" width="170" height="150" rx="12" fill="none" stroke="#e3c167" stroke-width="5"/><path d="M820 160 H990 M860 90 V130 M950 90 V130" stroke="#e3c167" stroke-width="5"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.35*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
U=mapa; AB2='PORTUGUESES NO ESTRANGEIRO'
B2=[]
B2.append(photo('2026-12-14-emig-b.jpg','center 30%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">VEM CÁ NO NATAL?</div>
<h1 style="font-size:58px">Herança em Portugal: há um prazo nas Finanças <em>que corre mesmo lá fora.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
B2.append(U()+"""<div class="wrap"><div class="lab">PASSO 1 · O QUE É</div><h1>As Finanças têm de <em>saber da morte.</em></h1>
<p>Quando morre um familiar com bens em Portugal, o óbito e a lista dos bens têm de ser comunicados às Finanças. <b>Mesmo que ninguém pague imposto.</b></p></div>""")
B2.append(U()+"""<div class="wrap"><div class="lab">PASSO 2 · O PRAZO</div><h1>Até ao fim do <em>3.º mês.</em></h1>
<p>A participação faz-se até ao fim do terceiro mês a seguir ao da morte. <b>Viver noutro país não suspende o prazo. Passado o prazo, pode haver coima.</b></p><div class="law">Código do Imposto do Selo</div></div>""")
B2.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · QUEM TRATA</div><h1>O cabeça <em>de casal.</em></h1>
<p>Em regra é o viúvo ou a viúva. Se não houver, costuma ser o filho mais velho. <b>É quem entrega a relação dos bens: casas, terrenos, contas e carros.</b></p></div>""")
B2.append(U(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · À DISTÂNCIA</div><h1>Não precisa de <em>vir a Portugal.</em></h1>
<div class="warn">A participação pode ser entregue por um representante com procuração. <b>Se vem cá no Natal, aproveite para juntar a certidão de óbito e os documentos dos bens.</b></div></div>""")
B2.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">QUER SABER MAIS?</div>
<h1 style="font-size:46px">O guia da herança <em>para quem vive lá fora.</em></h1>"""+cta('EMIGRANTE','')+CONTACT+SEG)
for i,b in enumerate(B2,1): P[f'2000-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AB2)+FOOT)
KEY=""":root{--a1:#e3c167;--a2:#9fd8ff}"""
def unica(foto,pos,selo,pergunta,resp,texto,lei,pal,top=600,fs=56,rs=92):
    return doc(KEY,'''<div class="photo" style="background-image:url(file://'''+F+foto+''');background-position:'''+pos+''';height:740px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:380px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">'''+selo+'''</div>
<div style="position:absolute;left:80px;right:80px;top:'''+str(top)+'''px;z-index:3">
<h1 style="font-size:'''+str(fs)+'''px;padding-right:30px">'''+pergunta+'''</h1>
<div style="font-family:AB;font-size:'''+str(rs)+'''px;color:#e3c167;margin-top:10px">'''+resp+'''</div>
<p style="font-size:32px;margin-top:6px">'''+texto+'''</p>
<div class="law">'''+lei+'''</div><br>'''+cta(pal,'')+'''</div>'''+FOOT)
P['1030-imagem']=unica('2026-12-14-online-b.jpg','center 20%','COMO TRABALHAMOS','«Tenho de ir ao escritório?»','NÃO TEM.',
 'A consulta faz-se por videochamada. Os documentos chegam por fotografia ou e-mail. <b>E o processo no tribunal corre por via eletrónica, esteja em Portugal ou lá fora.</b>','Presencial ou por videoconferência (WhatsApp)','CONSULTA',top=540,fs=56)
P['1800-imagem']=unica('2026-12-14-viacao-b.jpg','center 55%','ACIDENTE DE VIAÇÃO','A seguradora fez uma proposta. É pegar ou largar?','NÃO É.',
 'Pode recusar e discutir o valor, se for preciso em tribunal. <b>Cuidado com o recibo de quitação: ao assinar, em regra dá o assunto por encerrado.</b>','Seguro automóvel obrigatório','VIAÇÃO',top=540,fs=52)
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
