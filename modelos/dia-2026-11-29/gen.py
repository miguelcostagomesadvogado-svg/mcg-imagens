import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('/home/claude/mcg-imagens/modelos/dia-2026-11-22/gen.py').read()
head=src[:src.index('P={}')].replace("2026-11-22/","2026-11-29/").replace("build/d22/","build/d29/")
exec(head)
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
P={}
VF='<div style="font-family:AB;font-size:50px;color:#0f1f3d;background:#e3c167;align-self:flex-start;padding:10px 24px">VERDADEIRO OU FALSO?</div>'
# ===== CARROSSEL A — Pergunta da semana / Raquel / multa e condutor =====
RD=""":root{--a1:#ffd166;--a2:#9fd8ff}
.sticker{background:#ffd166;color:#0f1f3d;border:4px solid #fff}
.auto{margin-top:34px;align-self:center;width:680px;background:#f6f1e6;color:#0f1f3d;padding:30px 38px;transform:rotate(-1.5deg);box-shadow:0 18px 30px rgba(0,0,0,.35)}
.auto .h{font-family:Mono;font-size:25px;letter-spacing:3px;color:#7a1f2b;margin-bottom:12px}
.auto .l{display:flex;justify-content:space-between;font-family:Inter;font-weight:600;font-size:30px;padding:9px 0;border-bottom:1px solid rgba(15,31,61,.15)}
.auto .l span:last-child{color:#7a1f2b}"""
def estrada(h=1350,op=.2):
    y0=h-330
    lanes=''.join(f'<rect x="{530}" y="{y}" width="20" height="60" fill="#ffd166" opacity="{op}"/>' for y in range(y0,h,110))
    s=f'<path d="M300 {h} L470 {y0-80} M780 {h} L610 {y0-80}" stroke="#9fd8ff" stroke-width="4" opacity="{op}"/>'+lanes
    s+=f'<g opacity="{op*1.6}"><circle cx="960" cy="{190 if h==1350 else 300}" r="62" fill="none" stroke="#ff7a6b" stroke-width="14"/><text x="960" y="{208 if h==1350 else 318}" text-anchor="middle" font-family="AB" font-size="54" fill="#fff">50</text></g>'
    return f'<div class="deco"><svg width="1080" height="{h}">{s}</svg></div>'
AA='PERGUNTA DA SEMANA · TRÂNSITO'
A=[]
A.append(photo('multa-mulher-conduz-2.jpg','55% 30%')+'''<div class="bottom"><div class="sticker" style="margin-bottom:44px">PERGUNTA DA SEMANA · 29 NOV</div><div class="lab">A HISTÓRIA DA RAQUEL</div>
<h1 style="font-size:64px">A multa veio em nome dela. <em>Quem conduzia era o irmão.</em></h1><div class="swipe">DESLIZE ▶▶</div></div>''')
A.append(estrada()+'''<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Uma carta <em>com o nome dela.</em></h1>
<div class="auto"><div class="h">AUTO DE CONTRAORDENAÇÃO</div><div class="l"><span>Titular</span><span>Raquel</span></div><div class="l"><span>Velocidade</span><span>78 km/h em zona de 50</span></div><div class="l"><span>Condutor</span><span>Não identificado</span></div></div>
<p>O carro é dela. Nesse dia, estava emprestado ao irmão. <b>O radar não viu quem ia ao volante.</b></p></div>''')
A.append(estrada()+'''<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“O carro é meu. A multa é minha e não há nada a fazer.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Há quem pague sem ler a carta até ao fim. E há quem a deixe <b>esquecida na gaveta.</b></p></div>''')
A.append(estrada(op=.12)+'''<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>Pode dizer <em>quem conduzia.</em></h1>
<p>Sem condutor identificado, o auto vai para o titular do documento do carro. Mas, no prazo da defesa, ela pode identificar quem conduzia. <b>O processo contra ela fica suspenso.</b></p><div class="law">Código da Estrada, art. 171.º, n.ºs 2 e 3</div></div>''')
A.append(estrada(op=.12)+'''<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Conte <em>os dias.</em></h1>
<div class="warn">O prazo é de <b>15 dias úteis</b> a contar da notificação. A identificação faz-se por escrito, com os dados de quem conduzia.</div>
<p>Leia a carta até ao fim: o prazo para identificar o condutor vem lá indicado.</p><div class="law">Código da Estrada, art. 175.º, n.ºs 1 e 2</div></div>''')
A.append(photo('miguel-cover.jpg','center 30%')+'''<div class="bottom"><div class="lab">O DIREITO DELA</div>
<h1 style="font-size:56px">A Raquel tinha direito a dizer quem conduzia. <em>A multa não tinha de ficar com ela.</em></h1>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''')
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(RD,b+hud(i,AA)+FOOT)
# ===== CARROSSEL B — Património / Margarida / oposição à renovação =====
BP=[]
BP.append(pslide(1,'''<div class="pbottom"><div class="tag">SENHORIOS · 24 NOV</div><div class="k" style="margin-top:6px">A HISTÓRIA DA MARGARIDA</div>
<div class="t" style="font-size:62px">Tem três casas arrendadas. <i>Quer uma de volta.</i></div></div>''','senhoria-mulher-cozinha.jpg','55% 30%'))
BP.append(pslide(2,'''<div class="pw"><div class="k">O CONFLITO</div><div class="t">Um inquérito <i>que diz muito.</i></div><div class="rule"></div>
<div class="b">Esta semana, 35,5% dos senhorios ouvidos pela ALP admitiram retirar casas do arrendamento. A Margarida é uma delas. Quer deixar de arrendar o T2.</div></div>'''))
BP.append(pslide(3,'''<div class="pw"><div class="k">O ERRO COMUM</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«A casa é minha. Aviso com um mês e fica resolvido.»</div><div class="rule"></div>
<div class="b">Um contrato com prazo <i style="color:#e3c167">não acaba quando o senhorio quer.</i></div></div>'''))
BP.append(pslide(4,'''<div class="pw"><div class="k">A REGRA</div><div class="t">Há prazos <i>para avisar.</i></div><div class="rule"></div>
<div class="b">Num contrato de um a seis anos, o senhorio opõe-se à renovação com 120 dias de antecedência. Se for de seis ou mais anos, com 240 dias.</div>
<div class="ref">CÓDIGO CIVIL, ART. 1097.º, N.º 1</div></div>'''))
BP.append(pslide(5,'''<div class="pw"><div class="k">ATENÇÃO</div><div class="t">A primeira renovação <i>tem regra própria.</i></div><div class="rule"></div>
<div class="b">A oposição do senhorio à primeira renovação só produz efeitos três anos depois da celebração do contrato. Até lá, o contrato mantém-se.</div>
<div class="ref">CÓDIGO CIVIL, ART. 1097.º, N.º 3</div></div>'''))
BP.append(pslide(6,'''<div class="pbottom"><div class="k">O DIREITO DELA</div><div class="t" style="font-size:52px">A Margarida podia recuperar a casa. <i>Com o aviso certo, na data certa.</i></div>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''','senhoria-mulher-cozinha-2.jpg','60% 25%'))
for i,b in enumerate(BP,1): P[f'2000-carrossel-{i}']=doc(PAT,b+FOOT)
# ===== IMAGEM 10h30 — Pode ou não pode (couvert) =====
KEY=""":root{--a1:#e3c167;--a2:#ffd9a0}"""
P['1030-imagem']=doc(KEY,'''<div class="photo" style="background-image:url(file://'''+F+'''couvert-pao-cesto.jpg);background-position:center 60%;height:740px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:380px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">PODE OU NÃO PODE?</div>
<div style="position:absolute;top:56px;right:70px;z-index:5;font-family:Mono;font-size:26px;color:#0f1f3d;background:#ffd9a0;padding:8px 16px;transform:rotate(3deg)">RESTAURANTES</div>
<div style="position:absolute;left:80px;right:80px;top:600px;z-index:3">
<h1 style="font-size:54px;padding-right:30px">O restaurante pode cobrar o pão e as azeitonas que eu não pedi nem toquei?</h1>
<div style="font-family:AB;font-size:92px;color:#e3c167;margin-top:10px">NÃO PODE.</div>
<p style="font-size:32px;margin-top:6px">Nenhum prato, bebida ou couvert pode ser cobrado se não for pedido pelo cliente ou por ele <b>inutilizado</b>. Se não quer, peça para levarem.</p>
<div class="law">DL n.º 10/2015, anexo, art. 135.º, n.º 3</div></div>'''+FOOT)
# ===== STORIES =====
P['0700-story-1']=story(RD,estrada(1920),'''<div class="sticker" style="align-self:flex-start">PERGUNTA DA SEMANA</div><h1 style="font-size:80px">A multa chegou em seu nome. Mas não era você a conduzir.</h1><p style="font-size:44px;text-align:left">Tem mesmo de pagar?</p>''')
P['0700-story-2']=story(RD,estrada(1920),VF+'''<h1 style="font-size:76px;margin-top:50px">“Se o carro é meu, a multa é minha. Não há nada a fazer.”</h1>''')
P['0700-story-3']=story(RD,estrada(1920),'''<div style="font-family:AB;font-size:130px;color:#ff7a6b">FALSO.</div><p style="font-size:46px;text-align:left">No prazo da defesa, pode identificar por escrito quem conduzia. <b>São 15 dias úteis.</b></p><div class="law" style="font-size:28px">Código da Estrada, arts. 171.º, n.º 3, e 175.º, n.º 2</div>''')
PS='<div class="frame"></div><div class="selo" style="top:150px">PATRIMÓNIO</div>'
P['1500-story-1']=story(PAT,PS,'''<div class="tag" style="align-self:flex-start">SENHORIOS</div><div class="t" style="font-size:80px">Quer deixar de arrendar uma casa? <i>Quando é que o contrato acaba?</i></div>''')
P['1500-story-2']=story(PAT,PS,VF+'''<div class="q" style="font-size:66px;margin-top:60px">«Aviso o inquilino um mês antes da renovação e o contrato acaba.»</div>''')
P['1500-story-3']=story(PAT,PS,'''<div class="t" style="font-size:120px;color:#e3c167">Falso.</div><div class="b" style="font-size:46px;margin-top:30px">Num contrato de um a seis anos, o aviso é de 120 dias. E a primeira renovação tem regra própria.</div><div class="ref">CÓDIGO CIVIL, ART. 1097.º, N.ºS 1 E 3</div>''')
P['2100-story']=story(RD,'','''<div class="sticker" style="align-self:flex-start">NOVA PUBLICAÇÃO</div><h1 style="font-size:72px">Multa em seu nome, mas era outra pessoa a conduzir? <em>Pode dizer quem era.</em></h1><p style="font-size:42px;text-align:left">Veja a história da Raquel no post de hoje. Deixe a sua dúvida nos comentários do post.</p>''','multa-mulher-conduz.jpg','40% center')
P['2200-story']=story(PAT,'<div style="position:absolute;left:0;right:0;top:0;height:480px;background:linear-gradient(rgba(15,31,61,.92),rgba(15,31,61,0));z-index:2"></div><div class="selo" style="top:150px">PATRIMÓNIO</div>','''<div class="tag" style="align-self:flex-start">NOVA PUBLICAÇÃO</div><div class="t" style="font-size:74px">Quer uma casa arrendada de volta? <i>O prazo do aviso conta.</i></div><div class="b" style="font-size:42px;margin-top:24px;text-align:left">A história da Margarida está no post de hoje. Deixe a sua dúvida nos comentários do post.</div>''','senhoria-mulher-porta.jpg','center 35%')
only=sys.argv[1:]
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page()
    for k,h in P.items():
        if only and k not in only: continue
        H=1920 if 'story' in k else 1350
        pg.set_viewport_size({'width':1080,'height':H})
        fn=B+k+'.html'; open(fn,'w').write(h); pg.goto('file://'+fn); pg.wait_for_timeout(600)
        pg.screenshot(path=B+k+'.png'); Image.open(B+k+'.png').convert('RGB').save(OUT+k+'.jpg',quality=92)
    b.close()
print('ok',len(P))
