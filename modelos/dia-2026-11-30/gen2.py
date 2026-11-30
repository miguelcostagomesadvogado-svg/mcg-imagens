import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('/home/claude/mcg-imagens/modelos/dia-2026-11-22/gen.py').read()
head=src[:src.index('P={}')].replace("2026-11-22/","2026-11-30/").replace("build/d22/","build/d30/")
exec(head)
exec(src[src.index("SF='"):src.index("VF=")])
s23=open('/home/claude/mcg-imagens/modelos/dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])
P={}
VF='<div style="font-family:AB;font-size:50px;color:#0f1f3d;background:#e3c167;align-self:flex-start;padding:10px 24px">VERDADEIRO OU FALSO?</div>'
KEY=""":root{--a1:#e3c167;--a2:#9fd8ff}"""
P['1030-imagem']=doc(KEY,'''<div class="photo" style="background-image:url(file://'''+F+'''identificacao-mulher-cartao.jpg);background-position:center 35%;height:740px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:380px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">PODE OU NÃO PODE?</div>
<div style="position:absolute;top:56px;right:70px;z-index:5;font-family:Mono;font-size:26px;color:#0f1f3d;background:#9fd8ff;padding:8px 16px;transform:rotate(3deg)">NA RUA</div>
<div style="position:absolute;left:80px;right:80px;top:620px;z-index:3">
<h1 style="font-size:56px;padding-right:30px">A polícia pode pedir-me a identificação na rua sem motivo?</h1>
<div style="font-family:AB;font-size:92px;color:#e3c167;margin-top:10px">DEPENDE.</div>
<p style="font-size:32px;margin-top:6px">A polícia pode identificar quem esteja num lugar público quando há <b>suspeitas fundadas</b>, por exemplo, da prática de um crime. Se lhe pedirem, pergunte com calma o motivo.</p>
<div class="law">Código de Processo Penal</div></div>'''+FOOT)
BA='FAMÍLIA · NATAL'
BL=[]
BL.append(photo('natal-mae-filho-arvore.jpg','35% 30%')+'''<div class="bottom"><div class="sticker">LUZES DE NATAL · 29 NOV</div><div class="lab">A HISTÓRIA DA ANDREIA</div>
<h1 style="font-size:62px">O filho quer passar o Natal com o pai. <em>A opinião dele conta?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>''')
BL.append(lights(150)+snow()+'''<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Uma frase <em>ao jantar.</em></h1>
<p>A Andreia e o pai do Tiago estão separados. Na semana em que se acenderam as luzes de Natal, o Tiago, de 11 anos, disse: <b>«Este ano quero ficar com o pai.»</b></p></div>''')
BL.append(lights(150)+snow()+'''<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“É uma criança. Não tem nada que opinar.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Do outro lado, há quem pense o contrário: que basta a criança escolher. <b>Nenhuma das duas ideias está certa.</b></p></div>''')
BL.append(lights(150,op=.6)+'''<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>A criança <em>tem voz.</em></h1>
<p>Nos processos sobre responsabilidades parentais, a criança tem direito a ser ouvida. A opinião dela é tida em conta, de acordo com <b>a idade e a maturidade.</b></p><div class="law">Regime Geral do Processo Tutelar Cível</div></div>''')
BL.append(lights(150,op=.6)+'''<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Ouvir não é <em>decidir.</em></h1>
<div class="warn">Quem decide é o tribunal, sempre a pensar no interesse da criança. A vontade do Tiago pesa, mas <b>não é uma escolha só dele.</b></div>
<p>E não o ponha no meio da discussão. Escolher entre o pai e a mãe é um peso que nenhum filho devia carregar.</p></div>''')
BL.append(photo('miguel-cover.jpg','center 30%')+'''<div class="bottom"><div class="lab">O DIREITO DO TIAGO</div>
<h1 style="font-size:54px">O Tiago tinha direito a ser ouvido. <em>E a decisão continuava a ser pensada para ele.</em></h1>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''')
for i,b in enumerate(BL,1): P[f'2000-carrossel-{i}']=doc(XM,b+hud(i,BA)+FOOT)
P['1500-story-1']=story(XM,lights(260,1920,.8),'''<div class="sticker" style="align-self:flex-start">LUZES DE NATAL</div><h1 style="font-size:80px">O seu filho já disse com quem quer passar o Natal?</h1><p style="font-size:44px;text-align:left">A opinião dele conta?</p>''')
P['1500-story-2']=story(XM,lights(260,1920,.8),VF+'''<h1 style="font-size:76px;margin-top:50px">“Uma criança não tem nada que opinar. Decidem os pais.”</h1>''')
P['1500-story-3']=story(XM,lights(260,1920,.8),'''<div style="font-family:AB;font-size:130px;color:#ff8a8a">FALSO.</div><p style="font-size:46px;text-align:left">A criança tem direito a ser ouvida, de acordo com a idade e a maturidade. <b>Mas ouvir não é decidir.</b></p><div class="law" style="font-size:28px">Regime Geral do Processo Tutelar Cível</div>''')
P['2200-story']=story(XM,lights(260,1920,.8),'''<div class="sticker" style="align-self:flex-start">NOVA PUBLICAÇÃO</div><h1 style="font-size:76px">O seu filho quer dizer com quem passa o Natal? <em>A voz dele conta.</em></h1><p style="font-size:42px;text-align:left">Veja a história da Andreia no post de hoje. Deixe a sua dúvida nos comentários do post.</p>''','natal-mae-filho-prenda.jpg','40% center')
CX=""":root{--a1:#e3c167;--a2:#e3c167}"""
QM='<div class="deco"><svg width="1080" height="1920">'+''.join(f'<text x="{x}" y="{y}" font-family="AB" font-size="{s}" fill="#e3c167" opacity="{o}">?</text>' for x,y,s,o in [(760,520,260,.18),(120,1500,200,.12),(850,1380,140,.2),(60,700,120,.1)])+'</svg></div>'
P['2130-story-caixinha']=story(CX,QM,'''<div style="font-family:AB;font-size:34px;color:#0f1f3d;background:#e3c167;align-self:flex-start;padding:10px 22px;letter-spacing:1px">CAIXINHA DE PERGUNTAS</div><h1 style="font-size:96px;margin-top:40px">Caixinha de <em>perguntas</em></h1><p style="font-size:46px;text-align:left">Tem uma dúvida sobre os seus direitos? Escreva-a nos comentários da publicação das 20h00 de hoje. <b>As melhores têm resposta no domingo.</b></p>''')
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page()
    for k,h in P.items():
        H=1920 if 'story' in k else 1350
        pg.set_viewport_size({'width':1080,'height':H})
        fn=B+k+'.html'; open(fn,'w').write(h); pg.goto('file://'+fn); pg.wait_for_timeout(600)
        pg.screenshot(path=B+k+'.png'); Image.open(B+k+'.png').convert('RGB').save(OUT+k+'.jpg',quality=92)
    b.close()
print('ok',len(P))
