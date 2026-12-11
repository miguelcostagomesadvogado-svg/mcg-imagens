import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-11/").replace("build/d22/","build/d11/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])
s04=open(M+'dia-2026-12-04/gen.py').read()
exec(s04[s04.index('def road'):s04.index("AA=")])
P={}
def caixas(op=1):
    b=''
    for i in range(4):
        x=60+i*260; y=1090
        b+=f'<rect x="{x}" y="{y}" width="200" height="150" fill="none" stroke="#e3c167" stroke-width="4"/><line x1="{x+100}" y1="{y}" x2="{x+100}" y2="{y+150}" stroke="#e3c167" stroke-width="3"/><rect x="{x+20}" y="{y+95}" width="60" height="38" fill="none" stroke="#9fd8ff" stroke-width="3"/>'
        b+=''.join(f'<rect x="{x+120+k*7}" y="{y+100}" width="{2+(k%3)}" height="34" fill="#9fd8ff"/>' for k in range(10))
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.28*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> {}</div>'
AA='CONSUMO · RESUMO DA SEMANA'
A=[]
A.append(photo('2026-12-11-a-encomenda.jpg','center 30%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">AMAZON.PT · 10 DEZ</div><div class="lab">A HISTÓRIA DA DIANA</div>
<h1 style="font-size:60px">A prenda chegou avariada. <em>E o vendedor não responde.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(caixas()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Um secador <em>que não liga.</em></h1>
<p>A Amazon anunciou esta semana uma loja portuguesa para 2027. A Diana já compra online há anos. Encomendou um secador para a mãe, vendido por outra empresa dentro da plataforma. <b>Chegou e não liga.</b></p></div>""")
A.append(caixas()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“A plataforma só faz a ponte. Não é com eles.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Em muitos casos, <b>a plataforma também responde.</b></p></div>""")
A.append(caixas(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Vendedor e plataforma <em>respondem os dois.</em></h1>
<p>Se a plataforma é parceira do vendedor, por exemplo quando o contrato e o pagamento passam só por ela, responde com ele pelo defeito. <b>Pode exigir a qualquer um dos dois.</b></p><div class="law">Decreto-Lei n.º 84/2021 · art. 44.º</div></div>""")
A.append(caixas(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Veja <em>quem vende.</em></h1>
<div class="warn">Na página do produto diz se o vendedor é a própria plataforma ou outra empresa. <b>Guarde a fatura, a caixa e as mensagens.</b></div></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA DIANA</div>
<h1 style="font-size:48px">A Diana podia pedir a reparação ou a troca <em>ao vendedor ou à plataforma.</em></h1>"""+COM.format('já recebeu uma encomenda com defeito?')+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AA)+FOOT)
BA='ACIDENTES DE VIAÇÃO'
Bv=[]
Bv.append(photo('viacao-carro-fumo.jpg','62% center')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">A7 · 9 DEZ</div><div class="lab">A HISTÓRIA DA LÚCIA</div>
<h1 style="font-size:62px">Ia ao lado do marido. <em>O seguro paga-lhe?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
Bv.append(road(.45)+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>O marido conduzia. <em>A culpa foi dele.</em></h1>
<p>Na terça, um acidente na A7 fez um morto e dois feridos. Por esta altura, a estrada enche-se de famílias. A Lúcia ia no lugar do pendura quando o marido se distraiu e bateu. <b>Ela partiu o braço.</b></p></div>""")
Bv.append(road(.45)+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Foi o meu marido. O seguro do nosso carro não me paga nada.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Por isso, <b>muita gente nem chega a pedir.</b></p></div>""")
Bv.append(road(.35)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Os passageiros <em>estão cobertos.</em></h1>
<p>O seguro obrigatório só deixa de fora as lesões do condutor culpado. <b>Os ferimentos dos passageiros, mesmo da família dele, são pagos pelo seguro.</b></p><div class="law">Decreto-Lei n.º 291/2007 · art. 14.º</div></div>""")
Bv.append(road(.35)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>As coisas <em>ficam de fora.</em></h1>
<div class="warn">Os danos materiais da família do condutor, como o telemóvel ou a mala, não são pagos. <b>O corpo e a saúde são.</b></div><p>Guarde os relatórios médicos e as despesas.</p></div>""")
Bv.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA LÚCIA</div>
<h1 style="font-size:50px">A Lúcia tinha direito a ser indemnizada <em>pelo seguro do próprio carro.</em></h1>"""+COM.format('vai fazer muitos quilómetros neste Natal?')+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(Bv,1): P[f'2000-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,BA)+FOOT)
s10=open(M+'dia-2026-12-10/gen.py').read()
exec(s10[s10.index('KEY="""'):s10.index("P['1030-imagem']")])
P['1030-imagem']=unica('2026-12-11-pode-viagem.jpg','center 40%','PODE OU NÃO PODE?','Posso levar o meu filho ao estrangeiro no Natal sem autorização do pai?','DEPENDE.',
 'Com os pais separados, as decisões importantes sobre o filho são dos dois. <b>Uma viagem para fora do país costuma ser uma delas.</b> Sem acordo, decide o tribunal.','Código Civil',top=540,fs=52)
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
