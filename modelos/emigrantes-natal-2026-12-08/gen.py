# Carrossel extra 8 dez. 2026 (19h IG / 11h FB): «Vem a Portugal no Natal? 5 assuntos»
# Aprovado pelo Dr. Miguel a 7 dez. 2026 («Boa força nisso»). Informativo, sem convite ao contacto (EOA, art. 94.º).
import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-08/").replace("build/d22/","build/e08/"))
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])
FOTO=sys.argv[1] if len(sys.argv)>1 else '2026-12-08-emig-janela-aviao.jpg'
POS=sys.argv[2] if len(sys.argv)>2 else '30% 75%;background-size:125% auto'
def luzes(op=1):
    import random,math
    random.seed(21); b='<path d="M-20 140 Q270 260 540 150 T1100 160" stroke="#e3c167" stroke-width="3" fill="none"/>'
    for i in range(16):
        x=i*70+10; y=150+int(60*math.sin(i/2.4)); c=['#e3c167','#f6f1e6','#9fd8ff'][i%3]
        b+=f'<circle cx="{x}" cy="{y+18}" r="13" fill="{c}"/>'
    for i in range(40):
        x=random.randint(0,1080);y=random.randint(260,1300)
        b+=f'<circle cx="{x}" cy="{y}" r="{random.randint(2,5)}" fill="#ffffff"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.3*op)+';z-index:0" width="1080" height="1350">'+b+'</svg>'
AREA='EMIGRANTES'
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> há quantos anos vive fora?</div>'
S=[]
S.append(photo(FOTO,POS)+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">NATAL EM PORTUGAL</div><div class="lab">PARA QUEM VIVE LÁ FORA</div>
<h1 style="font-size:62px">Vem a Portugal no Natal? <em>5 assuntos para tratar enquanto cá está.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
S.append(luzes()+"""<div class="wrap"><div class="lab">1 · PROCURAÇÃO</div><h1>Deixe alguém <em>a tratar por si.</em></h1>
<p>Vender uma casa, tratar das Finanças ou de uma partilha sem ter de voltar cá. <b>A procuração tem de ter a forma que a lei exige para o negócio:</b> para vender um imóvel, não serve um papel qualquer.</p><div class="law">Código Civil, art. 262.º, n.º 2</div></div>""")
S.append(luzes()+"""<div class="wrap"><div class="lab">2 · HERANÇA</div><h1>Tempo com a família. <em>Aproveite para matar saudades.</em></h1>
<p>E, com calma, para esclarecer o que está pendente: <b>uma herança por partilhar, quem são os herdeiros, que bens existem.</b></p>
<div class="warn">Havendo acordo entre todos, <b>a partilha pode fazer-se sem tribunal.</b></div></div>""")
S.append(luzes(.7)+"""<div class="wrap"><div class="lab">3 E 4 · A CASA</div><h1>A casa está mesmo <em>em seu nome?</em></h1>
<p>Confirme o registo predial e a caderneta nas Finanças. Se a casa está arrendada, <b>o contrato deve estar escrito e comunicado às Finanças.</b></p>
<div class="warn">Se o registo ainda está em nome de quem já faleceu, <b>há passos a dar antes de poder vender.</b></div></div>""")
S.append(luzes(.7)+"""<div class="wrap"><div class="lab">5 · FINANÇAS</div><h1>Morada fiscal certa <em>e senha à mão.</em></h1>
<p>Confirme a morada fiscal e a senha do Portal das Finanças. <b>É por aí que chegam avisos, prazos e notificações.</b></p>
<div class="warn">Um aviso que ninguém lê <b>pode acabar em coima.</b></div></div>""")
S.append(photo('miguel-oficial-emigrantes.jpg','center 20%')+"""<div class="bottom"><div class="lab">ANTES DE VOLTAR</div>
<h1 style="font-size:50px">Boas festas. <em>E bom regresso a casa.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe.</div></div>""")
P={}
for i,b in enumerate(S,1): P[f'1900-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#9fd8ff'),b+hud(i,AREA)+FOOT)
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=br.new_page(); pg.set_viewport_size({'width':1080,'height':1350})
    for k,h in P.items():
        fn=B+k+'.html'; open(fn,'w').write(h); pg.goto('file://'+fn); pg.wait_for_timeout(600)
        pg.screenshot(path=B+k+'.png'); Image.open(B+k+'.png').convert('RGB').save(OUT+k+'.jpg',quality=92)
    br.close()
print('ok',len(P),OUT)
