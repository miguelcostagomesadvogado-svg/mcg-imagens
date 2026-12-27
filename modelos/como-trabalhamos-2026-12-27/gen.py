# Estilo MCG. Preparar: npm i @fontsource/libre-caslon-text @fontsource/public-sans (na pasta de trabalho); correr na pasta de trabalho com as fotografias:
# fotos/ct-penal-1.jpg -> capa.jpg, fotos/ct-penal-2.jpg -> sala.jpg, fotos/miguel-oficial-retrato.jpg -> eu.jpg
import os
from playwright.sync_api import sync_playwright
from PIL import Image
F='node_modules/@fontsource/'
ff=''.join(f"@font-face{{font-family:C;font-weight:{w};font-style:{s};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-{s}.woff2)}}" for w,s in((400,'normal'),(700,'normal'),(400,'italic')))+''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in(400,600,800))
css=ff+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:42px;line-height:1.36}
.n{background:#14223B;color:#fff}.c{background:#F7F3E9;color:#14223B}.o{background:#E2C482;color:#14223B}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.05}.g{color:#E2C482}.c .g{color:#8C6518}.o .g{color:#14223B;border-bottom:7px dashed #14223B}
.t{position:absolute;left:80px;right:80px;top:66px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.f{position:absolute;left:80px;right:80px;bottom:58px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.lei{font-size:27px;font-weight:600;border:2px solid currentColor;border-radius:40px;padding:9px 24px;display:inline-block}'''
N=7
fr=lambda i:f'<div class="t"><span>Como trabalhamos · Defesa criminal</span><span>{i}/{N}</span></div><div class="f"><span>Miguel Costa Gomes, Advogado</span><span>@mcg.advogado</span></div>'
nm=lambda k:f'<b style="display:inline-flex;width:58px;height:58px;border-radius:50%;background:#B3372F;color:#fff;align-items:center;justify-content:center;font-size:32px;flex:none">{k}</b>'
ov=lambda w:f'<svg style="position:absolute;left:-62px;top:-24px" width="{w}" height="106" viewBox="0 0 440 110" preserveAspectRatio="none"><path d="M20 60C40 8 400 0 420 50S210 112 90 96 8 60 60 30" fill="none" stroke="#B3372F" stroke-width="7" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
S=[]
# 1 capa
S.append(('n" style="background:#0b0d12','''<img class="a" src="capa.jpg" style="height:960px;left:-350px;bottom:0">
<div class="a" style="inset:0;background:linear-gradient(#14223B 0,#14223Bee 28%,#14223B00 47%,#14223B00 78%,#0b0f18ee)"></div>
<div class="a" style="left:80px;top:140px;right:60px"><h1 style="font-size:124px">Vai ser ouvida <span class="g">como arguida?</span></h1><p style="margin-top:24px;font-size:44px;font-weight:600">O que fazemos antes, durante e depois.</p></div>
<div class="a" style="left:80px;bottom:128px;background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px">Com guia: comente ARGUIDO</div>'''))
# 2 notificação
S.append(('c',f'''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:104px">O que lemos <span class="g">primeiro.</span></h1></div>
<div class="a" style="left:110px;width:860px;top:400px;height:480px;background:#fff;transform:rotate(-2.5deg);box-shadow:0 24px 70px #14223b44;padding:40px 56px;font-size:38px">
<div style="border-bottom:4px solid #14223B;padding-bottom:14px;display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:42px">Notificação</b><span style="font-size:27px;color:#5b6473">Exemplo ilustrativo</span></div>
<div style="display:grid;grid-template-columns:290px 1fr;row-gap:50px;margin-top:38px;column-gap:26px;color:#5b6473;align-items:center"><span>Processo</span><i style="height:18px;background:#dfe3e8;width:330px"></i><span>É chamada</span><div style="display:flex;gap:66px;align-items:center"><b style="color:#14223B;position:relative">como arguida{ov(352)}</b>{nm(1)}</div><span>Comparência</span><div style="display:flex;gap:66px;align-items:center"><b style="color:#14223B;position:relative">dia, hora e local{ov(408)}</b>{nm(2)}</div></div></div>
<div class="a" style="left:80px;right:80px;top:950px;display:grid;grid-template-columns:58px 1fr;gap:30px 26px;font-size:39px;line-height:1.3">{nm(1)}<p><b>Em que qualidade.</b> Arguida e testemunha não têm os mesmos direitos.</p>{nm(2)}<p><b>Quando e onde.</b> Diz-nos quanto tempo há para preparar a diligência consigo.</p></div>'''))
# 3 dizer / calar
S.append(('o','''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:104px">O que tem de dizer e o que <span class="g">pode calar.</span></h1></div>
<div class="a" style="left:80px;top:530px;width:440px;height:470px;background:#14223B;color:#fff;border-radius:34px;padding:46px 42px"><p style="font:700 62px/1.1 C" class="n" >Responde</p><p style="font-size:29px;font-weight:600;color:#E2C482;margin:14px 0 24px">e com verdade</p><p style="font-size:42px;line-height:1.35">Às perguntas sobre a sua identidade.</p></div>
<svg class="a" style="left:140px;top:998px" width="90" height="62"><path d="M0 0H80L10 60z" fill="#14223B"/></svg>
<div class="a" style="left:560px;top:530px;width:440px;height:470px;border:6px dashed #14223B;border-radius:34px;padding:40px 36px"><p style="font:700 62px/1.1 C">Pode calar</p><p style="font-size:29px;font-weight:600;margin:14px 0 24px">é um direito seu</p><p style="font-size:42px;line-height:1.35">Sobre os factos que lhe são imputados.</p></div>
<svg class="a" style="left:850px;top:994px" width="96" height="70"><path d="M5 3L80 62L85 3" fill="#E2C482" stroke="#14223B" stroke-width="6" stroke-dasharray="17 11"/><path d="M9 3H82" stroke="#E2C482" stroke-width="9"/></svg>
<div class="a" style="left:80px;right:80px;top:1092px;font-size:38px;line-height:1.35">Antes da diligência, vemos consigo o que faz sentido no seu caso.<br><b style="font-size:27px">Código de Processo Penal, art. 61.º, n.º 1, al. d), e n.º 6, al. b)</b></div>'''))
# 4 sala
S.append(('n" style="background:#08090b','''<img class="a" src="sala.jpg" style="width:1290px;left:0;top:470px"><div class="a" style="inset:0;background:linear-gradient(#14223B 0,#14223B 30%,#14223B00 52%,#14223B00 72%,#0b0f18f5 92%)"></div>
<div class="a" style="left:80px;right:60px;top:150px"><h1 style="font-size:124px">Não tem de <span class="g">estar sozinha.</span></h1><p style="margin-top:34px;font-size:44px;line-height:1.34">Tem direito a um defensor em todos os atos do processo em que participe.</p></div>
<div class="a" style="left:80px;bottom:136px"><span class="lei" style="background:#14223Bcc">Código de Processo Penal, art. 61.º, n.º 1, al. f)</span></div>'''))
# 5 linha do tempo
st=[('Antes','Lemos a notificação e os documentos. Explicamos os seus direitos e decidimos consigo o que fazer.'),('Durante','Estamos ao seu lado na diligência. Antes de assinar, lê-se o que ficou escrito.'),('Depois','Explicamos em que fase está o processo e o que pode vir a seguir.')]
row=''.join(f'<div class="a" style="left:80px;top:{440+k*285}px;width:62px;height:62px;border-radius:50%;background:{"#E2C482" if k!=1 else "#B3372F"};border:8px solid #14223B;box-shadow:0 0 0 4px {"#E2C482" if k!=1 else "#B3372F"}"></div><div class="a" style="left:196px;right:80px;top:{424+k*285}px"><p style="font:700 62px/1.15 C;color:#E2C482">{a}</p><p style="font-size:43px;line-height:1.32;margin-top:8px">{b}</p></div>' for k,(a,b) in enumerate(st))
S.append(('n','''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:104px">Consigo, do <span class="g">princípio ao fim.</span></h1></div><div class="a" style="left:108px;top:460px;height:570px;border-left:6px dotted #E2C482"></div>'''+row))
# 6 pasta
pp=['Notificação e envelope','Termo de identidade e residência','Cópia do que já assinou','Mensagens e documentos','Nomes de quem assistiu']
fo=''.join(f'<div class="a" style="left:{150+k%2*26}px;width:{754}px;top:{404+k*112}px;height:230px;background:#fff;border-radius:6px;box-shadow:0 -6px 22px #14223b26;padding:24px 40px;font-size:38px;font-weight:600;white-space:nowrap;transform:rotate({[-.8,.7,-.5,.8,-.6][k]}deg);display:flex;gap:26px;align-items:flex-start"><svg width="44" height="44" viewBox="0 0 44 44" style="margin-top:6px;flex:none"><rect x="3" y="3" width="38" height="38" rx="6" fill="none" stroke="#8C6518" stroke-width="4"/><path d="M11 23l8 8 15-18" fill="none" stroke="#B3372F" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>{x}</div>' for k,x in enumerate(pp))
S.append(('c',f'''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:104px">O que convém <span class="g">guardar.</span></h1></div>
<div class="a" style="left:100px;top:480px;width:330px;height:120px;background:#C9A85F;border-radius:22px 22px 0 0"></div><div class="a" style="left:100px;width:880px;top:530px;height:640px;background:#C9A85F;border-radius:14px"></div>{fo}
<div class="a" style="left:80px;width:920px;top:966px;height:250px;background:#E2C482;border-radius:14px;box-shadow:0 -10px 30px #14223b33;padding:48px 48px;font-size:43px;line-height:1.45"><b>Fotografias legíveis servem.</b><br>É com estes papéis que se prepara a defesa.</div>'''))
# 7 fecho
S.append(('n','''<img class="a" src="eu.jpg" style="width:1080px;left:120px;top:250px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 30%)"><div class="a" style="inset:0;background:linear-gradient(#14223B 0,#14223B 19%,#14223B00 37%,#14223B00 66%,#14223Bf5 93%)"></div>
<div class="a" style="left:80px;top:140px;right:60px"><h1 style="font-size:92px">Cada palavra conta.<br><span class="g">Prepare-a antes.</span></h1></div>
<div class="a" style="left:80px;bottom:178px;background:#E2C482;color:#14223B;border-radius:14px;padding:28px 40px;width:640px"><p style="font-size:34px;font-weight:600">Para receber o guia, comente</p><p style="font:700 84px/1.15 C;letter-spacing:-1px">ARGUIDO</p><p style="font-size:29px;font-weight:600;line-height:1.3;margin-top:8px">Basta a palavra, sem contar o seu caso.</p></div><div class="a" style="left:80px;right:80px;bottom:112px;font-size:27px">Informação geral. Não dispensa a análise do caso por um advogado.</div>'''))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for i,(c,h) in enumerate(S,1):
        open('t.html','w').write(f'<meta charset=utf8><style>{css}</style><body class="{c}">{h}{fr(i)}');g.goto('file://'+os.getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.screenshot(path=f'1600-como-trabalhamos-{i}.jpg',type='jpeg',quality=92)
    b.close()
s=Image.new('RGB',(1840,1150),'#999')
for i in range(N):s.paste(Image.open(f'1600-como-trabalhamos-{i+1}.jpg').resize((448,560)),(10+i%4*458,10+i//4*570))
s.save('folha.jpg',quality=90)
