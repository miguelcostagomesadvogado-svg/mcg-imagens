import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-24/").replace("build/d22/","build/d24/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])
P={}
W='CONSULTA'; GT='«A sua consulta jurídica, passo a passo»'
def guia(top,right=70,left=None,center=False):
    pos=('left:0;right:0;text-align:center' if center else (f'left:{left}px' if left is not None else f'right:{right}px'))
    return f'<div style="position:absolute;top:{top}px;{pos};z-index:7"><span style="display:inline-block;font-family:Inter;font-weight:700;font-size:22px;letter-spacing:2px;color:#0f1f3d;background:#fff;border:2px solid #e3c167;border-radius:30px;padding:8px 18px">COM GUIA · comente {W}</span></div>'
def com(): return f'<div class="mini" style="color:#e3c167;font-size:28px;margin-top:14px;line-height:1.35"><b>Comente {W}</b> e envio-lhe o guia {GT}.</div>'
FIM='<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>'
# universo: árvore de família / casa dividida em quinhões
def casa(op=1):
    b='<path d="M640 330 L820 190 L1000 330 V560 H640 Z" fill="none" stroke="#9fd8ff" stroke-width="4"/>'
    b+='<path d="M760 190 V560 M880 190 V560" stroke="#9fd8ff" stroke-width="3" stroke-dasharray="14 12"/>'
    b+='<text x="700" y="470" font-size="34" fill="#9fd8ff" text-anchor="middle" font-family="AB">1/3</text><text x="820" y="470" font-size="34" fill="#e3c167" text-anchor="middle" font-family="AB">1/3</text><text x="940" y="470" font-size="34" fill="#9fd8ff" text-anchor="middle" font-family="AB">1/3</text>'
    b+='<rect x="770" y="200" width="100" height="360" fill="#e3c167" opacity=".18"/>'
    return '<svg style="position:absolute;left:0;top:0;opacity:'+str(.34*op)+';z-index:0" width="1080" height="1350"><g transform="translate(330,-30) scale(.68)">'+b+'</g></svg>'
CSS=XM.replace('--a2:#ff8a8a','--a2:#9fd8ff')
A=[]
A.append(photo('ct-herancas-mulher-mesa.jpg','center 20%')+guia(100)+"""<div class="bottom"><div class="sticker" style="margin-bottom:44px">NOVAS REGRAS DAS HERANÇAS</div><div class="lab">A HISTÓRIA DA TERESA</div>
<h1 style="font-size:58px">O irmão quer vender a parte dele da herança <em>a um estranho. Pode?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>""")
A.append(casa()+"""<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Uma casa, <em>três irmãos.</em></h1>
<p>Fala-se muito das novas regras das heranças. Na família da Teresa, a casa dos pais continua por partilhar. <b>Um dos irmãos recebeu de um estranho uma proposta pela parte dele.</b></p></div>""")
A.append(casa()+"""<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“A parte é dele. Vende a quem quiser.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Vender, pode. <b>Mas os irmãos passam à frente do estranho.</b></p></div>""")
A.append(casa(.6)+"""<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Os irmãos <em>têm preferência.</em></h1>
<p>Se um herdeiro vender o seu quinhão a quem não é herdeiro, os outros podem ficar com ele pelo mesmo preço. <b>Têm dois meses para o dizer, depois de receberem a comunicação da venda.</b></p><div class="law">Código Civil · art. 2130.º</div></div>""")
A.append(casa(.6)+"""<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Guarde a carta, <em>com a data.</em></h1>
<div class="warn">A comunicação deve dizer a quem se vende, por quanto e em que condições. <b>Os dois meses contam a partir dela.</b></div>
<p>Vender o quinhão não é vender a casa. Antes da partilha, nenhum herdeiro vende a casa sozinho.</p></div>""")
A.append(photo('ct-herancas-mulher-mesa.jpg','center 20%')+"""<div class="bottom"><div class="lab">O DIREITO DA TERESA</div>
<h1 style="font-size:48px">Tinha direito a ficar com a parte do irmão, <em>pelo mesmo preço.</em></h1>"""+com()+CONTACT+FIM)
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(CSS,b+hud(i,'HERANÇAS')+FOOT)
# ---- Património
PH='ct-carta-camisa-azul.jpg'
COMP=f'<div class="b" style="font-size:27px;color:#e3c167;margin-top:22px;text-align:left"><b>Comente {W}</b> e envio-lhe o guia {GT}.</div>'
BP=[]
BP.append(pslide(1,guia(150,center=True)+"""<div class="pbottom"><div class="tag">641 MIL PENHORAS DO FISCO NUM ANO</div><div class="k" style="margin-top:6px">A HISTÓRIA DA BEATRIZ</div>
<div class="t" style="font-size:60px">As Finanças podem vender <i>a casa onde vive?</i></div></div>""",PH,'center 15%'))
BP.append(pslide(2,"""<div class="pw"><div class="k">O CONFLITO</div><div class="t">Uma dívida de impostos. <i>Uma citação.</i></div><div class="rule"></div>
<div class="b">O Fisco fez mais de 641&nbsp;mil pedidos de penhora num só ano. A Beatriz, empresária, recebeu uma citação das Finanças e pensou logo na casa.</div></div>"""))
BP.append(pslide(3,"""<div class="pw"><div class="k">O ERRO COMUM</div><div class="rule" style="margin-top:30px"></div>
<div class="q">“Devo às Finanças. Vão pôr-me a casa em leilão.”</div><div class="rule"></div>
<div class="b">Há quem pense o contrário: que a casa de família é intocável. Nenhuma das duas ideias está certa.</div></div>"""))
BP.append(pslide(4,"""<div class="pw"><div class="k">A REGRA</div><div class="t">A casa onde vive <i>não é vendida.</i></div><div class="rule"></div>
<div class="b">Na execução fiscal, não há venda da casa que é habitação própria e permanente do devedor ou da família. A proteção não abrange as casas de valor mais elevado.</div>
<div class="ref">CPPT · ARTIGO 244.º, N.º 2</div></div>"""))
BP.append(pslide(5,"""<div class="pw"><div class="k">ATENÇÃO</div><div class="t">Pode ser penhorada. <i>A dívida continua.</i></div><div class="rule"></div>
<div class="b">A penhora fica no registo e os juros correm. As Finanças podem penhorar outros bens: ordenado, contas, carro. Num processo movido por um banco, as regras são outras.</div></div>"""))
BP.append(pslide(6,"""<div class="pbottom"><div class="k">O DIREITO DA BEATRIZ</div><div class="t" style="font-size:48px">Tinha direito a continuar na casa <i>enquanto fosse a sua habitação.</i></div>"""+COMP+CONTACT+"""<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>""",PH,'center 15%'))
for i,b in enumerate(BP,1): P[f'2000-carrossel-{i}']=doc(PAT,b+FOOT)
# ---- 10h30 sem foto (Unsplash em baixo): caixa automática desenhada
ATM='''<svg style="position:absolute;left:0;top:120px;z-index:1" width="1080" height="520" viewBox="0 0 1080 520">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22407f"/><stop offset="1" stop-color="#172d5e"/></linearGradient></defs>
<rect x="250" y="20" width="580" height="480" rx="26" fill="url(#g)" stroke="#9fd8ff" stroke-width="4"/>
<rect x="300" y="64" width="300" height="200" rx="10" fill="#0f1f3d" stroke="#9fd8ff" stroke-width="3"/>
<text x="450" y="140" font-family="Mono" font-size="26" fill="#9fd8ff" text-anchor="middle">LEVANTAMENTO</text>
<text x="450" y="200" font-family="AB" font-size="32" fill="#e3c167" text-anchor="middle">COMISSÃO: 0 €</text>
<g fill="none" stroke="#9fd8ff" stroke-width="3">'''+''.join(f'<rect x="{650+c*54}" y="{70+r*50}" width="42" height="36" rx="6"/>' for r in range(4) for c in range(3))+'''</g>
<rect x="650" y="290" width="150" height="16" rx="8" fill="#0f1f3d" stroke="#e3c167" stroke-width="3"/>
<rect x="300" y="330" width="300" height="22" rx="8" fill="#0f1f3d" stroke="#9fd8ff" stroke-width="3"/>
<g transform="translate(330,342)"><rect width="240" height="120" rx="6" fill="#e3c167"/><rect x="12" y="12" width="216" height="96" rx="4" fill="none" stroke="#0f1f3d" stroke-width="3"/><circle cx="120" cy="60" r="28" fill="none" stroke="#0f1f3d" stroke-width="3"/><text x="120" y="74" font-family="AB" font-size="38" fill="#0f1f3d" text-anchor="middle">€</text></g>
</svg>'''
P['1030-imagem']=doc(""":root{--a1:#e3c167;--a2:#9fd8ff}""",ATM+guia(56)+'''
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">PODE OU NÃO PODE?</div>
<div style="position:absolute;left:80px;right:80px;top:680px;z-index:3">
<h1 style="font-size:54px;padding-right:20px">O banco pode cobrar-me por levantar dinheiro no multibanco?</h1>
<div style="font-family:AB;font-size:88px;color:#e3c167;margin-top:10px">NÃO PODE.</div>
<p style="font-size:32px;margin-top:6px">Os bancos estão proibidos de cobrar encargos diretos pelas operações nas caixas automáticas: <b>levantamentos, depósitos e pagamentos de serviços.</b></p>
<div class="law">Decreto-Lei n.º 3/2010 · arts. 1.º e 2.º</div></div>'''+FOOT)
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
# folha de miniaturas
ks=list(P); T=Image.new('RGB',(7*270,2*338+338),'#ffffff')
order=['1030-imagem']+[f'1230-carrossel-{i}' for i in range(1,7)]+[f'2000-carrossel-{i}' for i in range(1,7)]
for i,k in enumerate(order):
    im=Image.open(OUT+k+'.jpg').resize((270,338)); T.paste(im,((i%7)*270,(i//7)*338))
T=T.crop((0,0,7*270,2*338)); T.save('/tmp/claude-0/-home-claude-mcg-imagens/da89d9a2-1a90-5837-87a3-ecdb5706a205/scratchpad/MCG-2026-12-24-resumo.jpg',quality=88)
for k in order:
    im=Image.open(OUT+k+'.jpg'); print(k,im.size,im.getpixel((20,675)),im.getpixel((540,1330)))
