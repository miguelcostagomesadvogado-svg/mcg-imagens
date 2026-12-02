import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-02/").replace("build/d22/","build/d02/"))
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])
P={}
# ===== A — trabalho: teletrabalho com filho pequeno (férias de Natal) =====
AA='TRABALHO · FÉRIAS DE NATAL'
lap='<div style="margin-top:34px;align-self:center;position:relative;width:560px;height:300px"><div style="position:absolute;left:60px;top:0;width:440px;height:260px;border:8px solid #e3c167;border-radius:14px;background:rgba(142,197,255,.12)"></div><div style="position:absolute;left:0;top:262px;width:560px;height:24px;background:#e3c167;border-radius:0 0 18px 18px"></div><div style="position:absolute;left:120px;top:60px;font-family:Mono;font-size:30px;color:#ff8a8a;letter-spacing:2px">16 DEZ → 31 DEZ</div><div style="position:absolute;left:120px;top:120px;font-family:AB;font-size:50px;color:#fff">CRECHE FECHADA</div></div>'
A=[]
A.append(photo('teletrabalho-mae-bebe-secretaria.jpg','center 70%')+'''<div class="bottom"><div class="sticker" style="margin-bottom:44px">FÉRIAS DE NATAL · 16 DEZ</div><div class="lab">A HISTÓRIA DA MARTA</div>
<h1 style="font-size:64px">O filho tem 2 anos. <em>Pode trabalhar a partir de casa?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>''')
A.append(lights(150)+snow()+'''<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>As contas <em>do Natal.</em></h1>'''+lap+'''
<p>A Marta voltou da licença parental há poucos meses. Pediu teletrabalho e o chefe respondeu: <b>«Aqui não se faz isso.»</b></p></div>''')
A.append(lights(150)+snow()+'''<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“O teletrabalho é um favor do patrão.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Para quem tem filhos pequenos, <b>a lei diz outra coisa.</b></p></div>''')
A.append(lights(150,op=.6)+'''<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Filho com menos de 3 anos? <em>É um direito.</em></h1>
<p>Pode trabalhar a partir de casa se as suas funções o permitirem e a empresa tiver os meios. <b>Nesse caso, a empresa não se pode opor.</b></p><div class="law">Código do Trabalho</div></div>''')
A.append(lights(150,op=.6)+'''<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Pode ir <em>até aos 8 anos.</em></h1>
<div class="warn">Se os dois pais o pedirem à vez, em períodos iguais, ou se a família for monoparental. <b>Faça o pedido por escrito e guarde a resposta.</b></div></div>''')
A.append(photo('miguel-cover.jpg','center 30%')+'''<div class="bottom"><div class="lab">O DIREITO DA MARTA</div>
<h1 style="font-size:54px">A Marta tinha direito ao teletrabalho. <em>Não era um favor.</em></h1>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''')
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM.replace('--a2:#ff8a8a','--a2:#8ec5ff'),b+hud(i,AA)+FOOT)
# ===== B — arrendamento: a casa foi vendida =====
HM=""":root{--a1:#e3c167;--a2:#9fd8ff}
.sticker{background:#e3c167;color:#0f1f3d}"""
def plan(op=.5):
    g=''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="1350" stroke="#9fd8ff" stroke-width="1" opacity=".10"/>' for x in range(0,1080,54))
    g+=''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#9fd8ff" stroke-width="1" opacity=".10"/>' for y in range(0,1350,54))
    g+=f'<g opacity="{op}" fill="none" stroke="#9fd8ff" stroke-width="3"><polyline points="760,1180 760,1000 880,900 1000,1000 1000,1180"/><rect x="845" y="1090" width="70" height="90"/><rect x="790" y="1030" width="45" height="45"/><rect x="925" y="1030" width="45" height="45"/></g>'
    return f'<div class="deco"><svg width="1080" height="1350">{g}</svg></div>'
sold='<div style="margin-top:34px;align-self:center;transform:rotate(-5deg);border:6px solid #e3c167;background:#c8414b;color:#fff;font-family:AB;font-size:84px;padding:14px 50px;letter-spacing:4px">VENDIDO</div>'
BB=[]
BB.append(photo('inquilina-janela-planta.jpg','center 40%')+'''<div class="bottom"><div class="sticker" style="margin-bottom:44px">EIRINHAS, PORTO · 1 DEZ</div><div class="lab">A HISTÓRIA DA INÊS</div>
<h1 style="font-size:64px">A casa onde vive foi vendida. <em>Tem de sair?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>''')
BB.append(plan()+'''<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Uma carta <em>do novo dono.</em></h1>'''+sold+'''
<p>A Inês vive há sete anos no mesmo T2 arrendado. O prédio foi vendido e o comprador escreveu-lhe: <b>«Tem 30 dias para sair.»</b></p></div>''')
BB.append(plan()+'''<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Casa vendida, contrato acabado.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>A venda muda o dono da casa. <b>Não apaga o contrato de quem lá vive.</b></p></div>''')
BB.append(plan(.35)+'''<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>O contrato <em>passa para o novo dono.</em></h1>
<p>Quem compra uma casa arrendada fica no lugar do antigo senhorio, com os mesmos direitos e deveres. <b>A renda e o prazo mantêm-se.</b></p><div class="law">Código Civil</div></div>''')
BB.append(plan(.35)+'''<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Antes da venda, <em>a preferência.</em></h1>
<div class="warn">Em muitos casos, o inquilino tem direito de preferência: pode comprar a casa nas mesmas condições. <b>Guarde o contrato, os recibos e todas as cartas.</b></div></div>''')
BB.append(photo('miguel-cover.jpg','center 30%')+'''<div class="bottom"><div class="lab">O DIREITO DA INÊS</div>
<h1 style="font-size:54px">A Inês ficou em casa. <em>O contrato seguiu com o novo dono.</em></h1>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''')
for i,b in enumerate(BB,1): P[f'2000-carrossel-{i}']=doc(HM,b+hud(i,'ARRENDAMENTO')+FOOT)
# ===== 10h30 — Portugueses no estrangeiro =====
KEY=""":root{--a1:#e3c167;--a2:#9fd8ff}"""
P['1030-imagem']=doc(KEY,'''<div class="photo" style="background-image:url(file://'''+F+'''divorcio-mulher-anel-branco.jpg);background-position:center 45%;height:700px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:360px;height:360px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">PORTUGUESES NO ESTRANGEIRO</div>
<div style="position:absolute;left:80px;right:80px;top:590px;z-index:3">
<h1 style="font-size:56px;padding-right:20px">Vivemos os dois lá fora. Podemos divorciar-nos em Portugal?</h1>
<div style="font-family:AB;font-size:92px;color:#e3c167;margin-top:10px">PODE.</div>
<p style="font-size:33px;margin-top:6px">Se os dois têm nacionalidade portuguesa, os tribunais portugueses podem decidir o divórcio, mesmo que vivam noutro país. <b>Em muitos casos, trata-se à distância.</b></p>
<div class="law">Regulamento (UE) 2019/1111</div></div>'''+FOOT)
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
