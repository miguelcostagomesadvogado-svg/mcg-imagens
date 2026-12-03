import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-03/").replace("build/d22/","build/d03/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])
P={}
# ===== A — heranças: sucessão sem testamento =====
AA='HERANÇAS · NATAL'
casa='<div style="margin-top:34px;align-self:center"><svg width="420" height="300"><g fill="none" stroke="#e3c167" stroke-width="8"><polyline points="40,140 210,20 380,140"/><rect x="80" y="130" width="260" height="160"/></g><text x="210" y="250" text-anchor="middle" font-family="AB" font-size="130" fill="#8ec5ff">?</text></svg></div>'
A=[]
A.append(photo('heranca-natal-mulher-arvore.jpg','center 40%')+'''<div class="bottom"><div class="sticker" style="margin-bottom:44px">CONSOADA · 24 DEZ</div><div class="lab">A HISTÓRIA DA SOFIA</div>
<h1 style="font-size:64px">O pai morreu sem testamento. <em>Quem fica com a casa?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>''')
A.append(lights(150)+snow()+'''<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>O primeiro Natal <em>sem ele.</em></h1>'''+casa+'''
<p>O pai da Sofia morreu em março e não deixou testamento. Ao jantar, a mãe disse: <b>«A casa agora é minha.»</b></p></div>''')
A.append(lights(150)+snow()+'''<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Sem testamento, fica tudo para a viúva.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Quando há filhos, <b>a lei divide de outra forma.</b></p></div>''')
A.append(lights(150,op=.6)+'''<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Viúva e filhos <em>herdam juntos.</em></h1>
<p>Sem testamento, a herança vai para o cônjuge e para os filhos, em partes iguais. <b>A viúva nunca fica com menos de um quarto.</b></p><div class="law">Código Civil</div></div>''')
A.append(lights(150,op=.6)+'''<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Primeiro, <em>a metade dela.</em></h1>
<div class="warn">Se eram casados em comunhão, a mãe fica primeiro com a sua metade dos bens comuns. <b>Só a outra metade é herança a dividir.</b></div></div>''')
A.append(photo('miguel-cover.jpg','center 30%')+'''<div class="bottom"><div class="lab">O DIREITO DA SOFIA</div>
<h1 style="font-size:54px">A Sofia também era herdeira. <em>Mesmo sem testamento.</em></h1>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''')
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#8ec5ff'),b+hud(i,AA)+FOOT)
# ===== B — Património: pacto de não concorrência =====
BP=[]
BP.append(pslide(1,'''<div class="pbottom"><div class="tag">PROPOSTAS PARA JANEIRO</div><div class="k" style="margin-top:6px">A HISTÓRIA DA LEONOR</div>
<div class="t" style="font-size:60px">Assinou um pacto de não concorrência. <i>Pode mudar de empresa?</i></div></div>''','patrimonio-mulher-pensativa-vermelho.jpg','center 30%'))
BP.append(pslide(2,'''<div class="pw"><div class="k">O CONFLITO</div><div class="t">Uma proposta <i>para janeiro.</i></div><div class="rule"></div>
<div class="b">A Leonor dirige a área comercial de uma empresa há oito anos. Um concorrente quer contratá-la. No contrato dela há uma cláusula de não concorrência.</div></div>'''))
BP.append(pslide(3,'''<div class="pw"><div class="k">O ERRO COMUM</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«Assinei. Não posso voltar a trabalhar na área.»</div><div class="rule"></div>
<div class="b">É o que pensa quem nunca leu as condições <i style="color:#e3c167">que a lei exige.</i></div></div>'''))
BP.append(pslide(4,'''<div class="pw"><div class="k">A REGRA</div><div class="t">Só vale <i>com condições.</i></div><div class="rule"></div>
<div class="b">Tem de estar escrito. A nova atividade tem de poder causar prejuízo real à empresa. Tem de haver uma compensação. E dura um tempo limitado.</div>
<div class="ref">CÓDIGO DO TRABALHO</div></div>'''))
BP.append(pslide(5,'''<div class="pw"><div class="k">ATENÇÃO</div><div class="t">Leia antes <i>de aceitar.</i></div><div class="rule"></div>
<div class="b">Veja a duração, a área abrangida e o valor da compensação. Se o pacto for válido e não o cumprir, pode ter de indemnizar a antiga empresa.</div></div>'''))
BP.append(pslide(6,'''<div class="pbottom"><div class="k">O DIREITO DELA</div><div class="t" style="font-size:52px">A Leonor tinha o direito de saber até onde ia a cláusula. <i>E de escolher com essa certeza.</i></div>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''','miguel-oficial-secretaria.jpg','center 0%'))
for i,b in enumerate(BP,1): P[f'2000-carrossel-{i}']=doc(PAT,b+FOOT)
# ===== 10h30 — Pode ou não pode =====
KEY=""":root{--a1:#e3c167;--a2:#9fd8ff}"""
def unica(foto,pos,selo,pergunta,resp,texto,lei,top=600,fs=56):
    return doc(KEY,'''<div class="photo" style="background-image:url(file://'''+F+foto+''');background-position:'''+pos+''';height:740px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:380px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">'''+selo+'''</div>
<div style="position:absolute;left:80px;right:80px;top:'''+str(top)+'''px;z-index:3">
<h1 style="font-size:'''+str(fs)+'''px;padding-right:30px">'''+pergunta+'''</h1>
<div style="font-family:AB;font-size:92px;color:#e3c167;margin-top:10px">'''+resp+'''</div>
<p style="font-size:32px;margin-top:6px">'''+texto+'''</p>
<div class="law">'''+lei+'''</div></div>'''+FOOT)
P['1030-imagem']=unica('prenda-mulher-caixa-vermelha.jpg','center 40%','PODE OU NÃO PODE?','A loja pode recusar trocar uma prenda que não serviu?','PODE.',
 'Numa loja física, trocar um artigo sem defeito é uma cortesia. Se a loja anunciou trocas ou deu talão de troca, tem de cumprir. <b>Com defeito, há garantia.</b>','Decreto-Lei n.º 84/2021')
P['1800-imagem']=unica('dividas-mulher-mesa-rosto.jpg','center 35%','MITO VS. FACTO','«Quem fica a dever, fica a dever para sempre.»','MITO.',
 'Quem já não consegue pagar pode pedir a insolvência e o perdão das dívidas que sobrarem, ao fim de um período fixado na lei. <b>Pensões de alimentos e multas não entram.</b>','Código da Insolvência e da Recuperação de Empresas')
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
