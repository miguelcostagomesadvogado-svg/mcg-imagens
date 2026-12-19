import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-19/").replace("build/d22/","build/d19/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
def cartas(op=1):
    b=''
    for i,(x,y,r,c) in enumerate(((120,1010,-8,'#e3c167'),(330,1060,6,'#9fd8ff'),(780,1000,-4,'#e3c167'))):
        b+=f'<g transform="rotate({r} {x+110} {y+70})"><rect x="{x}" y="{y}" width="220" height="140" rx="8" fill="none" stroke="{c}" stroke-width="4"/><path d="M{x} {y} L{x+110} {y+80} L{x+220} {y}" fill="none" stroke="{c}" stroke-width="4"/></g>'
    b+='<path d="M600 1180 V1100 L680 1040 L760 1100 V1180 Z" fill="none" stroke="#fff" stroke-width="4"/><path d="M560 1110 H600" stroke="#fff" stroke-width="4" stroke-dasharray="10 8"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.3*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
def arvore(op=1):
    b='<path d="M540 1190 V1080 M540 1080 L380 1010 M540 1080 L700 1010 M380 1010 L300 950 M380 1010 L440 940 M700 1010 L640 940 M700 1010 L780 950" stroke="#e3c167" stroke-width="4" fill="none"/>'
    for x,y in ((300,950),(440,940),(640,940),(780,950),(380,1010),(700,1010)):
        b+=f'<circle cx="{x}" cy="{y}" r="16" fill="none" stroke="#9fd8ff" stroke-width="4"/>'
    b+='<rect x="120" y="1040" width="150" height="190" rx="6" fill="none" stroke="#fff" stroke-width="4"/><path d="M145 1080 H245 M145 1110 H245 M145 1140 H215" stroke="#fff" stroke-width="3"/><path d="M820 1180 L930 1070" stroke="#e3c167" stroke-width="6"/><path d="M930 1070 l16 -16" stroke="#e3c167" stroke-width="10"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.3*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> sabia que o TIR obriga a avisar quando muda de casa?</div>'
A=[]
A.append(photo('2026-12-19-tir-4b.jpg','40% 25%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">CARRIS ARGUIDA · 18 DEZ</div><div class="lab">A HISTÓRIA DA SOFIA</div>
<h1 style="font-size:58px">Arguida, assinou um papel com a morada. <em>Não é só um papel.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(cartas()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Assinou <em>e esqueceu.</em></h1>
<p>A Sofia foi constituída arguida depois de uma discussão no prédio. Na esquadra, assinou o termo de identidade e residência. Meses depois mudou de casa e <b>não avisou ninguém.</b></p></div>""")
A.append(cartas()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Assinei um papel com a minha morada. É uma formalidade.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Ser arguida não é ser culpada. <b>Mas o termo tem regras.</b></p></div>""")
A.append(cartas(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>A morada <em>tem de estar certa.</em></h1>
<p>Quem é constituído arguido tem de comparecer quando for chamado. E não pode mudar de casa, nem ausentar-se mais de cinco dias, <b>sem dizer onde pode ser encontrado.</b></p><div class="law">Código de Processo Penal · art. 196.º</div></div>""")
A.append(cartas(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>As cartas vão <em>para a casa antiga.</em></h1>
<div class="warn">As notificações seguem por carta simples para a morada que deu. <b>E o julgamento pode fazer-se sem a arguida,</b> com um defensor.</div>
<p>A nova morada comunica-se ao processo por requerimento ou carta registada. Guarde a cópia do termo.</p></div>""")
A.append(photo('2026-12-19-tir-4b.jpg','60% 10%')+"""<div class="bottom"><div class="lab">O DIREITO DA SOFIA</div>
<h1 style="font-size:48px">Tinha direito a estar no seu julgamento. <em>Bastava atualizar a morada.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,'PENAL')+FOOT)
COMB='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> acha justo a lei proteger a parte dos filhos?</div>'
BB=[]
BB.append(photo('2026-12-19-deserdar-1.jpg','center 20%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">CONSOADA · 24 DEZ</div><div class="lab">A HISTÓRIA DA HELENA</div>
<h1 style="font-size:58px">Zangada com o filho, quer deserdá-lo. <em>A lei deixa?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
BB.append(arvore()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Três anos <em>sem uma palavra.</em></h1>
<p>O filho da Helena deixou de lhe falar depois de uma discussão por dinheiro. Não aparece no Natal nem atende o telefone. Ela decide: <b>no testamento, não lhe deixa nada.</b></p></div>""")
BB.append(arvore()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Os bens são meus. Deixo a quem eu quiser.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Em parte, sim. <b>Mas não em tudo.</b></p></div>""")
BB.append(arvore(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Deserdar, <em>só em casos graves.</em></h1>
<p>A lei guarda aos filhos uma parte da herança, a legítima. Só a perdem por testamento, com a causa escrita, nos casos que a lei indica, como <b>certos crimes contra os pais.</b></p><div class="law">Código Civil</div></div>""")
BB.append(arvore(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Uma zanga <em>não chega.</em></h1>
<div class="warn">Afastamento, frieza ou falta de visitas <b>não são causa para deserdar.</b></div>
<p>O filho pode contestar a causa em tribunal. O que a Helena pode é deixar a quota disponível a quem quiser.</p></div>""")
BB.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA HELENA</div>
<h1 style="font-size:48px">Podia deixar a quota disponível <em>a quem quisesse.</em></h1>"""+COMB+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(BB,1): P[f'2000-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,'HERANÇAS E TESTAMENTOS')+FOOT)
KEY=""":root{--a1:#e3c167;--a2:#9fd8ff}"""
def unica(foto,pos,selo,pergunta,resp,texto,lei,top=600,fs=56,rs=92):
    return doc(KEY,'<div class="photo" style="background-image:url(file://'+F+foto+');background-position:'+pos+';height:740px;bottom:auto"></div>'
     +'<div style="position:absolute;left:0;right:0;top:380px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>'
     +'<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">'+selo+'</div>'
     +'<div style="position:absolute;left:80px;right:80px;top:'+str(top)+'px;z-index:3">'
     +'<h1 style="font-size:'+str(fs)+'px;padding-right:30px">'+pergunta+'</h1>'
     +'<div style="font-family:AB;font-size:'+str(rs)+'px;color:#e3c167;margin-top:10px">'+resp+'</div>'
     +'<p style="font-size:32px;margin-top:6px">'+texto+'</p>'
     +'<div class="law">'+lei+'</div></div>'+FOOT)
P['1030-imagem']=unica('2026-12-19-mala-1.jpg','50% 30%','PODE OU NÃO PODE?','O segurança da loja pode obrigar-me a abrir a mala à saída?','NÃO PODE.',
 'Os seguranças só fazem revistas nos sítios que a lei indica, como estádios, espetáculos e aeroportos. Numa loja podem pedir. <b>Você pode recusar.</b> Se houver suspeita de furto, chama-se a polícia.','Lei n.º 34/2013 · art. 19.º',top=540,fs=52)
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
