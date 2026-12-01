import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
M='/home/claude/mcg-imagens/modelos/'
src=open(M+'dia-2026-11-22/gen.py').read()
exec(src[:src.index('P={}')].replace("2026-11-22/","2026-12-01/").replace("build/d22/","build/d01/"))
exec(src[src.index('PAT="""'):src.index('BP=[]')])
exec(src[src.index("SF='"):src.index("VF=")])
s23=open(M+'dia-2026-11-23/gen.py').read()
exec(s23[s23.index('XM="""'):s23.index("BA='")])
P={}
VF='<div style="font-family:AB;font-size:50px;color:#0f1f3d;background:#e3c167;align-self:flex-start;padding:10px 24px">VERDADEIRO OU FALSO?</div>'
# ===== A — família e menores: dinheiro dos avós =====
AA='FAMÍLIA · NATAL'
env='<div style="margin-top:34px;align-self:center;width:640px;height:300px;background:#f6f1e6;position:relative;transform:rotate(-2deg);box-shadow:0 18px 30px rgba(0,0,0,.35)"><svg width="640" height="300" style="position:absolute;inset:0"><polyline points="0,0 320,170 640,0" fill="none" stroke="#c9bfa8" stroke-width="3"/></svg><div style="position:absolute;left:0;right:0;bottom:40px;text-align:center;font-family:PF;font-style:italic;font-size:44px;color:#7a1f2b">Para a Matilde, da avó</div><div style="position:absolute;top:120px;left:270px;width:100px;height:100px;border-radius:50%;background:#c8414b;color:#fff;font-family:AB;font-size:30px;display:flex;align-items:center;justify-content:center">500&nbsp;€</div></div>'
A=[]
A.append(photo('natal-mae-filha-troca.jpg','30% 30%')+'''<div class="bottom"><div class="sticker" style="margin-bottom:44px">1 DEZ · CONTAGEM PARA O NATAL</div><div class="lab">A HISTÓRIA DA FILIPA</div>
<h1 style="font-size:64px">A avó deu 500&nbsp;€ à neta. <em>De quem é o dinheiro?</em></h1><div class="swipe">DESLIZE ▶▶</div></div>''')
A.append(lights(150)+snow()+'''<div class="wrap"><div class="lab">PASSO 1 · O CONFLITO</div><h1>Um envelope <em>no sapatinho.</em></h1>'''+env+'''
<p>A Filipa e o pai da Matilde separaram-se este ano. O dinheiro ficou na conta dele, que já fala em usá-lo <b>nas obras da casa.</b></p></div>''')
A.append(lights(150)+snow()+'''<div class="wrap"><div class="lab">PASSO 2 · O ERRO</div><div class="bubble">“Ela é menor. O dinheiro é dos pais.”</div>
<div class="x"><i>✖</i>É o que muita gente pensa.</div><p>Até aos 18 anos, a criança não gere o dinheiro sozinha. <b>Mas isso não o torna dos pais.</b></p></div>''')
A.append(lights(150,op=.6)+'''<div class="wrap"><div class="lab">PASSO 3 · A REGRA</div><h1>O dinheiro <em>é da criança.</em></h1>
<p>Os pais administram os bens dos filhos menores, com o mesmo cuidado que têm com os seus. Os rendimentos podem ir para o sustento, a saúde e a educação da criança. <b>O dinheiro continua a ser dela.</b></p><div class="law">Código Civil</div></div>''')
A.append(lights(150,op=.6)+'''<div class="wrap"><div class="lab">PASSO 4 · ATENÇÃO</div><h1>Guarde <em>o rasto.</em></h1>
<div class="warn">Abra uma conta em nome da criança e deposite lá o dinheiro. Guarde o comprovativo e <b>a mensagem da avó</b> a dizer que era para a neta.</div>
<p>Se um dos pais gastar o dinheiro do filho em proveito próprio, pode ter de o repor.</p></div>''')
A.append(photo('natal-menina-arvore.jpg','40% 30%')+'''<div class="bottom"><div class="lab">O DIREITO DA MATILDE</div>
<h1 style="font-size:54px">O dinheiro da avó era da Matilde. <em>Os pais guardam-no por ela.</em></h1>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''')
for i,b in enumerate(A,1): P[f'1230-carrossel-{i}']=doc(XM,b+hud(i,AA)+FOOT)
P['0700-story-1']=story(XM,lights(260,1920,.8)+snow(1920),'''<div class="sticker" style="align-self:flex-start">HOJE É 1 DE DEZEMBRO</div><h1 style="font-size:80px">Os avós vão dar dinheiro ao seu filho no Natal?</h1><p style="font-size:44px;text-align:left">Sabe de quem é esse dinheiro?</p>''')
P['0700-story-2']=story(XM,lights(260,1920,.8)+snow(1920),VF+'''<h1 style="font-size:76px;margin-top:50px">“Enquanto o filho é menor, o dinheiro dele é dos pais.”</h1>''')
P['0700-story-3']=story(XM,lights(260,1920,.8)+snow(1920),'''<div style="font-family:AB;font-size:130px;color:#ff8a8a">FALSO.</div><p style="font-size:46px;text-align:left">Os pais administram os bens dos filhos menores. <b>Mas o dinheiro é da criança.</b></p><div class="law" style="font-size:28px">Código Civil</div>''')
P['2100-story']=story(XM,'','''<div class="sticker" style="align-self:flex-start">NOVA PUBLICAÇÃO</div><h1 style="font-size:72px">O dinheiro que os avós deram é do neto. <em>Os pais administram.</em></h1><p style="font-size:42px;text-align:left">Veja a história da Filipa no post de hoje. Deixe a sua dúvida nos comentários do post.</p>''','mealheiro-porco.jpg','center center')
# ===== B — Património: divórcio e quotas =====
BP=[]
BP.append(pslide(1,'''<div class="pbottom"><div class="tag">FECHO DE CONTAS · DEZEMBRO</div><div class="k" style="margin-top:6px">A HISTÓRIA DA TERESA</div>
<div class="t" style="font-size:62px">A empresa está só em nome dele. <i>Entra nas partilhas?</i></div></div>''','empresaria-negro.jpg','center 20%'))
BP.append(pslide(2,'''<div class="pw"><div class="k">O CONFLITO</div><div class="t">Vinte anos <i>a construir.</i></div><div class="rule"></div>
<div class="b">A Teresa casou sem convenção antenupcial. O marido criou a empresa no quinto ano de casamento. Agora vão divorciar-se.</div></div>'''))
BP.append(pslide(3,'''<div class="pw"><div class="k">O ERRO COMUM</div><div class="rule" style="margin-top:30px"></div>
<div class="q">«As quotas estão no meu nome. A empresa é minha.»</div><div class="rule"></div>
<div class="b">É a frase que muitas mulheres ouvem <i style="color:#e3c167">quando se começa a falar de partilhas.</i></div></div>'''))
BP.append(pslide(4,'''<div class="pw"><div class="k">A REGRA</div><div class="t">O valor <i>é dos dois.</i></div><div class="rule"></div>
<div class="b">Na comunhão de adquiridos, as quotas compradas durante o casamento são, em regra, bens comuns. Mesmo que só um dos dois seja sócio.</div>
<div class="ref">CÓDIGO CIVIL · CÓDIGO DAS SOCIEDADES COMERCIAIS</div></div>'''))
BP.append(pslide(5,'''<div class="pw"><div class="k">ATENÇÃO</div><div class="t">Conta o valor <i>real.</i></div><div class="rule"></div>
<div class="b">Na partilha entra o valor das quotas. Guarde o que mostra a vida da empresa durante o casamento: contas, empréstimos do casal, garantias que assinou.</div></div>'''))
BP.append(pslide(6,'''<div class="pbottom"><div class="k">O DIREITO DELA</div><div class="t" style="font-size:52px">A Teresa tinha direito à sua parte. <i>O nome no registo não a apagava.</i></div>'''+CONTACT+'''<div class="mini">Guarde e partilhe. Caso ilustrativo, com nome fictício.</div></div>''','miguel-cover.jpg','center 30%'))
for i,b in enumerate(BP,1): P[f'2000-carrossel-{i}']=doc(PAT,b+FOOT)
PS='<div class="frame"></div><div class="selo" style="top:150px">PATRIMÓNIO</div>'
P['1500-story-1']=story(PAT,PS,'''<div class="tag" style="align-self:flex-start">DIVÓRCIO E EMPRESA</div><div class="t" style="font-size:80px">A empresa está só em nome do marido? <i>No divórcio, conta?</i></div>''')
P['1500-story-2']=story(PAT,PS,VF+'''<div class="q" style="font-size:66px;margin-top:60px">«As quotas estão no nome dele. Não entram nas partilhas.»</div>''')
P['1500-story-3']=story(PAT,PS,'''<div class="t" style="font-size:120px;color:#e3c167">Falso.</div><div class="b" style="font-size:46px;margin-top:30px;text-align:left">Na comunhão de adquiridos, as quotas compradas durante o casamento são, em regra, bens comuns.</div><div class="ref">CÓDIGO CIVIL</div>''')
P['2200-story']=story(PAT,'<div style="position:absolute;left:0;right:0;top:0;height:480px;background:linear-gradient(rgba(15,31,61,.92),rgba(15,31,61,0));z-index:2"></div><div class="selo" style="top:150px">PATRIMÓNIO</div>','''<div class="tag" style="align-self:flex-start">NOVA PUBLICAÇÃO</div><div class="t" style="font-size:74px">Divórcio com empresa? <i>As quotas também contam.</i></div><div class="b" style="font-size:42px;margin-top:24px;text-align:left">A história da Teresa está no post de hoje. Deixe a sua dúvida nos comentários do post.</div>''','empresaria-cardigan.jpg','center 20%')
# ===== 10h30 — Pode ou não pode =====
KEY=""":root{--a1:#e3c167;--a2:#9fd8ff}"""
P['1030-imagem']=doc(KEY,'''<div class="photo" style="background-image:url(file://'''+F+'''gravar-maos-telemovel.jpg);background-position:center 40%;height:740px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:380px;height:380px;z-index:2;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d 85%)"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">PODE OU NÃO PODE?</div>
<div style="position:absolute;top:56px;right:70px;z-index:5;font-family:Mono;font-size:26px;color:#0f1f3d;background:#9fd8ff;padding:8px 16px;transform:rotate(3deg)">● REC</div>
<div style="position:absolute;left:80px;right:80px;top:600px;z-index:3">
<h1 style="font-size:56px;padding-right:30px">Posso gravar às escondidas a conversa com o meu chefe?</h1>
<div style="font-family:AB;font-size:92px;color:#e3c167;margin-top:10px">NÃO PODE.</div>
<p style="font-size:32px;margin-top:6px">Em regra, gravar as palavras de outra pessoa sem ela saber pode ser crime. <b>Mesmo que a conversa seja consigo.</b> E a gravação pode nem servir de prova.</p>
<div class="law">Código Penal</div></div>'''+FOOT)
# ===== 18h — O Advogado comenta =====
NEWS=""":root{--a1:#e3c167;--a2:#9fd8ff}
.ln{font-size:31px;line-height:1.45;margin-top:16px;text-align:justify;hyphens:none}.ln b{color:#e3c167}"""
P['1800-imagem']=doc(NEWS,'''<div class="photo" style="background-image:url(file://'''+F+'''mae-bebe-colo.jpg);background-position:center 35%;height:560px;bottom:auto"></div>
<div style="position:absolute;left:0;right:0;top:0;height:580px;background:rgba(15,31,61,.25);z-index:1"></div>
<div style="position:absolute;left:0;right:0;top:280px;height:300px;background:linear-gradient(to bottom,rgba(15,31,61,0),#0f1f3d);z-index:2"></div>
<div style="position:absolute;top:50px;left:70px;z-index:5;font-family:AB;font-size:34px;background:#e3c167;color:#0f1f3d;padding:10px 22px;letter-spacing:1px">O ADVOGADO COMENTA</div>
<div style="position:absolute;top:56px;right:70px;z-index:5;font-family:Mono;font-size:26px;color:#0f1f3d;background:#9fd8ff;padding:8px 16px;transform:rotate(3deg)">DR · 16 NOV</div>
<div style="position:absolute;left:80px;right:80px;top:450px;z-index:3">
<h1 style="font-size:52px">Abono de família: <em>o complemento para as crianças vai acompanhar o IRS.</em></h1>
<div class="ln"><b>O que aconteceu:</b> foi publicada uma lei sobre o complemento garantia para a infância, pago pelas Finanças a crianças e jovens que recebem abono.</div>
<div class="ln"><b>O que diz a lei:</b> o valor passa a acompanhar os aumentos da dedução por dependente no IRS. Entra em vigor com o Orçamento do Estado seguinte.</div>
<div class="ln"><b>Para si:</b> se recebe abono, confirme no próximo ano se o valor foi atualizado.</div>
<div class="law">Lei n.º 68/2026, de 16 de novembro</div></div>'''+FOOT)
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
