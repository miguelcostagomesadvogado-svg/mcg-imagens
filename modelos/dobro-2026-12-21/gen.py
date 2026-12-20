# Carrossel «Mito ou lei?» · devolução em dobro nas compras online (pedido do Dr. Miguel, 20 dez. 2026)
# Uso: python3 gen.py   (fontes em $FONTS, por omissão /tmp/fonts; Chrome em /usr/bin/google-chrome)
import os
from playwright.sync_api import sync_playwright
from PIL import Image
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); F=R+'/fotos/'
OUT=R+'/2026-12-21/'; B='/tmp/build/dobro/'
FT=os.environ.get('FONTS','/tmp/fonts')
AB=FT+'/fontsource-archivo-black-5.3.1/package/files/archivo-black-latin-400-normal.woff2'
MO=FT+'/fontsource-anonymous-pro-5.3.1/package/files/anonymous-pro-latin-700-normal.woff2'
PFD=FT+'/fontsource-playfair-display-5.3.1/package/files/'
src=open(R+'/modelos/dia-2026-11-22/gen.py').read()
css=src[src.index('BASE=f"""'):src.index('FOOT=')]
css=(css.replace("{G}archivoblack/ArchivoBlack-Regular.ttf",AB).replace("{G}anonymouspro/AnonymousPro-Bold.ttf",MO).replace("{PF}",PFD))
G=PF=''
exec(css)
exec(src[src.index('FOOT='):src.index('P={}')].replace("'/home/claude","'"+R).replace("/home/claude/mcg-imagens",R))
F=R+'/fotos/'
EXTRA=""":root{--a1:#e3c167;--a2:#9fd8ff}
.seal{position:absolute;top:100px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px}
.big{font-family:AB;font-size:150px;line-height:1;color:#e3c167;margin-top:10px}
.x2{position:absolute;right:60px;top:150px;font-family:AB;font-size:300px;color:#e3c167;opacity:.13;z-index:1}
.cal{display:flex;gap:16px;margin-top:34px}
.cal div{flex:1;border:3px solid #e3c167;border-radius:10px;padding:18px 10px;text-align:center}
.cal b{display:block;font-family:AB;font-size:64px;color:#e3c167}
.cal span{font-family:Mono;font-size:22px;letter-spacing:2px;color:#b9c3dc}
.q{font-family:PF;font-style:italic;font-size:60px;line-height:1.2;color:#fff;margin-top:24px}
"""
def caixa(op=1):
    # universo: encomenda com moedas
    b='<rect x="760" y="990" width="200" height="160" fill="none" stroke="#9fd8ff" stroke-width="4"/><path d="M760 1035 H960 M860 990 V1150" stroke="#9fd8ff" stroke-width="4"/>'
    for k,(x,y) in enumerate(((150,1120),(205,1090),(260,1120))):
        b+=f'<circle cx="{x}" cy="{y}" r="32" fill="none" stroke="#e3c167" stroke-width="4"/><text x="{x}" y="{y+12}" text-anchor="middle" font-family="AB" font-size="34" fill="#e3c167">€</text>'
    return '<svg class="deco" style="opacity:'+str(.35*op)+'" width="1080" height="1350">'+b+'</svg>'
def hud6(n): return hud(n,'COMPRAS ONLINE')
COM='<div class="mini" style="color:#e3c167;font-size:30px;margin-top:14px"><b>Comente:</b> já esperou mais de 14 dias por um reembolso?</div>'
S=[]
S.append(photo('2026-12-20-dobro-1.jpg','center 30%')+"""<div class="seal">MITO OU LEI?</div><div class="bottom"><div class="lab">DIREITOS DO CONSUMIDOR</div>
<div class="q">«A loja online devolve o dinheiro quando quiser.»</div><h1 style="font-size:60px">Mito <em>ou lei?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
S.append(caixa()+"""<div class="wrap"><div class="lab">A RESPOSTA</div><div class="big">MITO.</div>
<p>Nas compras online a uma loja, há prazos para lhe devolver o que pagou. <b>Se a loja os falhar, tem de devolver o dobro.</b></p></div>""")
S.append(caixa(.6)+"""<div class="wrap"><div class="lab">CASO 1 · DESISTIU DA COMPRA</div><h1>A loja tem <em>14 dias.</em></h1>
<p>Desistiu dentro do prazo? A loja tem 14 dias, a contar do dia em que soube da sua decisão, para devolver tudo o que pagou, <b>incluindo os portes normais de envio.</b></p></div>""")
S.append(caixa(.6)+"""<div class="wrap"><div class="lab">CASO 2 · O ARTIGO ESGOTOU</div><h1>A loja tem <em>30 dias.</em></h1>
<p>Pagou e o artigo esgotou? A loja tem de a informar e devolver o que pagou <b>em 30 dias, a contar do dia em que soube que o artigo estava esgotado.</b></p></div>""")
S.append('<div class="x2">×2</div>'+"""<div class="wrap"><div class="lab">FALHOU O PRAZO?</div><h1>Devolve <em>em dobro.</em></h1>
<div class="cal"><div><b>14</b><span>DIAS · DESISTÊNCIA</span></div><div><b>30</b><span>DIAS · ESGOTADO</span></div><div><b>×2</b><span>EM 15 DIAS ÚTEIS</span></div></div>
<p>A loja fica obrigada a devolver o dobro do que pagou, em 15 dias úteis. <b>Pode ainda ter direito a indemnização.</b></p>
<div class="law">DECRETO-LEI N.º 24/2014 · ARTS. 12.º E 19.º</div></div>""")
S.append(photo('miguel-oficial-secretaria.jpg','center 0%')+"""<div class="bottom"><div class="lab">MITO OU LEI? · A RESPOSTA</div>
<h1 style="font-size:50px">Prazo falhado, <em>devolução em dobro.</em></h1>"""+COM+CONTACT+"""<div class="mini">Guarde e partilhe.</div></div>""")
P={f'1900-carrossel-{i}':doc(EXTRA,b+hud6(i)+FOOT) for i,b in enumerate(S,1)}
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=br.new_page(); pg.set_viewport_size({'width':1080,'height':1350})
    for k,h in P.items():
        fn=B+k+'.html'; open(fn,'w').write(h); pg.goto('file://'+fn); pg.wait_for_timeout(700)
        pg.screenshot(path=B+k+'.png'); Image.open(B+k+'.png').convert('RGB').save(OUT+k+'.jpg',quality=92)
    br.close()
print('ok',len(P))
