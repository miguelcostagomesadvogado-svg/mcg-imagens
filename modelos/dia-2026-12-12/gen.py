import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-12/").replace("build/d22/","build/d12/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])
P={}
def chat(op=1):
    # universo: grupo de mensagens no telemóvel
    b=''
    for i,(x,y,w,me) in enumerate([(60,1010,420,0),(560,1070,460,1),(60,1150,520,0),(600,1230,420,1)]):
        c='#9fd8ff' if me else '#e3c167'
        b+=f'<rect x="{x}" y="{y}" rx="22" width="{w}" height="62" fill="none" stroke="{c}" stroke-width="3"/>'
        b+=''.join(f'<rect x="{x+26+k*34}" y="{y+27}" width="22" height="8" rx="4" fill="{c}"/>' for k in range((w-50)//34))
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.30*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
def luzes(op=1):
    # universo: fio de luzes de Natal
    import math
    b='<path d="M-20 120 Q 270 230 540 130 T 1100 140" fill="none" stroke="#e3c167" stroke-width="3"/>'
    for k in range(13):
        x=-20+k*92; y=120+60*math.sin((k/12)*math.pi*2.2)+40
        col=['#e3c167','#9fd8ff','#ffffff'][k%3]
        b+=f'<circle cx="{x}" cy="{y+28}" r="11" fill="{col}"/><circle cx="{x}" cy="{y+28}" r="26" fill="{col}" opacity=".18"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.55*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> {}</div>'
CSS=XM.replace('--a2:#ff8a8a','--a2:#9fd8ff')
# ---------- 12h30 CARROSSEL A · penal (injúria e difamação nas redes)
AA='PENAL · REDES SOCIAIS'
A=[]
A.append(photo('2026-12-12-redes-a.jpg','center 30%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">GRUPO DO PRÉDIO · DEZ</div><div class="lab">A HISTÓRIA DA SARA</div>
<h1 style="font-size:60px">Chamaram-lhe ladra no grupo do prédio. <em>Basta a queixa?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(chat()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Quarenta vizinhos <em>leram tudo.</em></h1>
<p>Uma discussão por causa de um lugar de garagem. Na manhã seguinte, um vizinho escreveu no grupo de mensagens do prédio que a Sara era <b>«ladra» e «aldrabona».</b></p></div>""")
A.append(chat()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Faço queixa na polícia e o resto anda sozinho.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Nos insultos e na difamação, <b>não é bem assim.</b></p></div>""")
A.append(chat(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Aqui, a queixa <em>não chega.</em></h1>
<p>Depois da queixa, a vítima tem de se constituir assistente no processo e apresentar ela própria a acusação. <b>Se não o fizer, o processo não avança.</b></p><div class="law">Código Penal · Código de Processo Penal</div></div>""")
A.append(chat(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Guarde a prova <em>no próprio dia.</em></h1>
<div class="warn">Faça capturas de ecrã com a data, o nome de quem escreveu e o nome do grupo. <b>Uma mensagem apagada é muito mais difícil de provar.</b></div></div>""")
A.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA SARA</div>
<h1 style="font-size:48px">A Sara podia levar o vizinho a tribunal, <em>se desse os passos certos.</em></h1>"""+COM.format('já viu uma discussão destas num grupo?')+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(CSS,b+hud(i,AA)+FOOT)
# ---------- 20h00 CARROSSEL B · heranças (repúdio)
BA='HERANÇAS E PARTILHAS'
Bv=[]
Bv.append(photo('2026-12-12-heranca-a.jpg','center 35%')+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">FALTAM 13 DIAS PARA O NATAL</div><div class="lab">A HISTÓRIA DA INÊS</div>
<h1 style="font-size:58px">Recusou a herança para a casa ficar à irmã. <em>Ficou?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
Bv.append(luzes()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>A casa da mãe <em>e duas irmãs.</em></h1>
<p>A mãe morreu sem testamento. Foi a irmã que cuidou dela nos últimos anos. Ao jantar, a Inês decidiu: <b>«Eu recuso a minha parte. A casa fica para ti.»</b></p></div>""")
Bv.append(luzes()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Se eu recusar, a minha parte passa para a minha irmã.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Se tiver filhos, <b>não é para a irmã que vai.</b></p></div>""")
Bv.append(luzes(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>A parte recusada <em>vai para os filhos.</em></h1>
<p>Quando um filho recusa a herança dos pais e tem filhos, <b>são estes que ficam no lugar dele.</b> Os netos herdam a parte que a Inês não quis.</p><div class="law">Código Civil</div></div>""")
Bv.append(luzes(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Recusar <em>não tem volta.</em></h1>
<div class="warn">Quem quer beneficiar um irmão pode aceitar e depois acertar a partilha ou fazer uma doação. <b>Decida antes de assinar.</b> Com casas, a recusa tem forma própria.</div></div>""")
Bv.append(photo('miguel-cover.jpg','center 30%')+"""<div class="bottom"><div class="lab">O DIREITO DA INÊS</div>
<h1 style="font-size:48px">A Inês podia deixar a casa à irmã <em>sem a tirar aos filhos por engano.</em></h1>"""+COM.format('sabia que a parte recusada ia para os filhos?')+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""")
for i,b in enumerate(Bv,1): P[f'2000-carrossel-{i}']=doc(CSS,b+hud(i,BA)+FOOT)
# ---------- 10h30 PODE OU NÃO PODE?
s10=open(M+'dia-2026-12-10/gen.py').read()
exec(s10[s10.index('KEY="""'):s10.index("P['1030-imagem']")])
P['1030-imagem']=unica('2026-12-12-moedas-b.jpg','center 55%','PODE OU NÃO PODE?','A loja pode recusar se eu pagar a compra com um saco de moedas?','PODE.',
 'Ninguém é obrigado a aceitar <b>mais de 50 moedas num só pagamento.</b> Até aí, as moedas de euro são dinheiro como as notas.','Regulamento (UE) n.º 1210/2010',top=560,fs=54)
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
