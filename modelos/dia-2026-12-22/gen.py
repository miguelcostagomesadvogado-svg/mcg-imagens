import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-22/").replace("build/d22/","build/d22b/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])

P={}
D='2026-12-22-'
s22=open(M+'dia-2026-11-22/gen.py').read()
exec(s22[s22.index('PAT="""'):s22.index('BP=[]')])
def escola(op=1):
    b=''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#9fd8ff" stroke-width="2"/>' for y in range(960,1240,46))
    b+='<line x1="120" y1="930" x2="120" y2="1250" stroke="#ff7a6b" stroke-width="3"/>'
    b+='<rect x="760" y="70" width="210" height="370" rx="34" fill="none" stroke="#e3c167" stroke-width="6"/>'
    for i,w in enumerate([130,100,150]):
        b+=f'<rect x="790" y="{130+i*90}" width="{w}" height="54" rx="22" fill="{"#9fd8ff" if i%2 else "#e3c167"}"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.26*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
CSS=XM.replace('--a2:#ff8a8a','--a2:#9fd8ff')
def com(t): return '<div class="mini" style="color:#e3c167;font-size:29px;margin-top:14px"><b>Comente:</b> '+t+'</div>'
FIM='<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>'
E=escola
A=[]
A.append(photo(D+'bullying-1.jpg','center 0%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">BULLYING NAS ESCOLAS · ESTUDO HBSC/OMS</div><div class="lab">A HISTÓRIA DA SÓNIA</div>
<h1 style="font-size:58px">Humilham a filha na escola. <em>E o agressor tem 13 anos.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(E()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Um em cada quatro <em>alunos.</em></h1>
<p>É a proporção dos que dizem ter sido vítimas de bullying, num estudo nacional recente. A filha da Sónia é uma delas. <b>Um colega insulta-a e publica fotos dela nas redes.</b></p></div>""")
A.append(E()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Ele só tem 13 anos. Não lhe acontece nada.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>É verdade que não vai a julgamento como um adulto. <b>Mas isso não quer dizer que nada aconteça.</b></p></div>""")
A.append(E(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Abaixo dos 16, <em>outra lei.</em></h1>
<p>Antes dos 16 anos ninguém responde num processo-crime. Mas se um jovem entre os 12 e os 16 anos fizer algo que a lei considera crime, <b>o tribunal pode aplicar-lhe medidas educativas.</b></p><div class="law">Código Penal · Lei Tutelar Educativa</div></div>""")
A.append(E(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Guarde a prova <em>antes que desapareça.</em></h1>
<div class="warn">Fotografe as mensagens e as publicações, com a data e o nome da conta. <b>Não apague nada.</b></div>
<p>Informe a escola por escrito. A queixa pode ser feita na PSP, na GNR ou no Ministério Público.</p></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA SÓNIA</div>
<h1 style="font-size:48px">A filha tinha direito a ser protegida, <em>mesmo sendo o agressor menor.</em></h1>"""+com('a escola devia agir mais cedo?')+CONTACT+FIM)
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(CSS,b+hud(i,'FAMÍLIA E MENORES')+FOOT)
COMP='<div class="mini" style="color:#e3c167;font-size:28px;margin-top:12px">Comente: já teve de reclamar de uma obra?</div>'
BP=[]
BP.append(pslide(1,"""<div class="pbottom"><div class="tag">CUSTO DA CONSTRUÇÃO · +7,5% · INE</div><div class="k" style="margin-top:6px">A HISTÓRIA DA CAROLINA</div>
<div class="t" style="font-size:60px">A cozinha nova custou caro. <i>Os defeitos vieram depois.</i></div></div>""",D+'obra-2.jpg','60% center'))
BP.append(pslide(2,"""<div class="pw"><div class="k">O CONFLITO</div><div class="t">Obra entregue. <i>Humidade meses depois.</i></div><div class="rule"></div>
<div class="b">A Carolina remodelou a cozinha e a casa de banho. Pagou tudo e recebeu a obra. Meses depois, apareceu uma mancha de humidade atrás dos armários.</div></div>"""))
BP.append(pslide(3,"""<div class="pw"><div class="k">O ERRO COMUM</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«Paguei e aceitei a obra. Agora já não há nada a fazer.»</div><div class="rule"></div>
<div class="b" style="text-align:left">Há. <i style="color:#e3c167">Mas há prazos a cumprir.</i></div></div>"""))
BP.append(pslide(4,"""<div class="pw"><div class="k">A REGRA</div><div class="t">Um ano <i>para denunciar.</i></div><div class="rule"></div>
<div class="b">Em obras em edifícios, o empreiteiro responde pelos defeitos que surjam nos cinco anos seguintes à entrega. Descoberto o defeito, há um ano para o denunciar. Noutras obras, são só 30&nbsp;dias.</div>
<div class="ref">CÓDIGO CIVIL · ARTS. 1220.º E 1225.º</div></div>"""))
BP.append(pslide(5,"""<div class="pw"><div class="k">ATENÇÃO</div><div class="t">Reclame por escrito, <i>logo.</i></div><div class="rule"></div>
<div class="b">Carta registada, fotografias com data, orçamento e faturas. Primeiro pede-se a reparação. No dia em que recebe a obra, escreva o que não está bem.</div></div>"""))
BP.append(pslide(6,"""<div class="pbottom"><div class="k">O DIREITO DA CAROLINA</div><div class="t" style="font-size:50px">Podia exigir a reparação, <i>desde que reclamasse a tempo.</i></div>"""+COMP+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""",D+'obra-1.jpg','86% center'))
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




P['1030-imagem']=unica(D+'horario-1.jpg','40% center','PODE OU NÃO PODE?','Combinei o horário com a empresa. O patrão pode mudá&#8209;lo sem o meu acordo?','NÃO PODE.',
 'O horário acordado consigo, por exemplo no contrato, não pode ser mudado só por vontade da empresa. <b>Nos outros casos, a mudança tem de ser afixada com 7&nbsp;dias de antecedência.</b>','Código do Trabalho · art. 217.º',top=620,fs=52,rs=86)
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
