# Estilo MCG. Como trabalhamos · Arrendamento (29 dez. 2026). Preparar: npm i @fontsource/libre-caslon-text @fontsource/public-sans (na pasta de trabalho);
# correr na pasta de trabalho com: fotos/ct-arrend-4.jpg -> capa.jpg, fotos/miguel-oficial-retrato.jpg -> eu.jpg
import os
from playwright.sync_api import sync_playwright
from PIL import Image
F='node_modules/@fontsource/'
ff=''.join(f"@font-face{{font-family:C;font-weight:{w};font-style:{s};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-{s}.woff2)}}" for w,s in((400,'normal'),(700,'normal'),(400,'italic')))+''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in(400,600,800))
css=ff+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:42px;line-height:1.36}
.n{background:#14223B;color:#fff}.c{background:#F7F3E9;color:#14223B}.o{background:#E2C482;color:#14223B}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.05}.g{color:#E2C482}.c .g{color:#8C6518}.o .g{color:#14223B;border-bottom:7px dashed #14223B}
.t{position:absolute;left:80px;right:80px;top:66px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.f{position:absolute;left:80px;right:80px;bottom:58px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}'''
N=6
fr=lambda i:f'<div class="t"><span>Como trabalhamos · Arrendamento</span><span>{i}/{N}</span></div><div class="f"><span>Miguel Costa Gomes, Advogado</span><span>@mcg.advogado</span></div>'
nm=lambda k:f'<b style="display:inline-flex;width:58px;height:58px;border-radius:50%;background:#B3372F;color:#fff;align-items:center;justify-content:center;font-size:32px;flex:none">{k}</b>'
ov=lambda w:f'<svg style="position:absolute;left:-46px;top:-24px" width="{w}" height="106" viewBox="0 0 440 110" preserveAspectRatio="none"><path d="M20 60C40 8 400 0 420 50S210 112 90 96 8 60 60 30" fill="none" stroke="#B3372F" stroke-width="7" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
S=[]
# 1 capa: fotografia de página inteira
S.append(('n','''<img class="a" src="capa.jpg" style="width:1080px;left:0;top:372px">
<div class="a" style="inset:0;background:linear-gradient(#14223B 0,#14223B 35%,#14223B00 47%,#14223B00 80%,#0b0f18f2)"></div>
<div class="a" style="left:80px;top:140px;right:60px"><h1 style="font-size:112px">Arrendamento.<br><span class="g">Antes da carta,<br>a conta e a data.</span></h1></div>
<div class="a" style="left:80px;bottom:128px;background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px">Com guia: comente SENHORIO</div>'''))
# 2 contrato com as datas assinaladas
S.append(('c',f'''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:104px">Primeiro,<br><span class="g">o contrato.</span></h1></div>
<div class="a" style="left:110px;width:860px;top:400px;height:480px;background:#fff;transform:rotate(-2.5deg);box-shadow:0 24px 70px #14223b44;padding:40px 56px;font-size:38px">
<div style="border-bottom:4px solid #14223B;padding-bottom:14px;display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:36px;white-space:nowrap">Contrato de arrendamento</b><span style="font-size:27px;color:#5b6473;white-space:nowrap">Exemplo ilustrativo</span></div>
<div style="display:grid;grid-template-columns:250px 1fr;row-gap:50px;margin-top:38px;column-gap:26px;color:#5b6473;align-items:center"><span>Renda</span><i style="height:18px;background:#dfe3e8;width:330px"></i><span>Início</span><div style="display:flex;gap:66px;align-items:center"><b style="color:#14223B;position:relative">dia, mês e ano{ov(372)}</b>{nm(1)}</div><span>Fim</span><div style="display:flex;gap:66px;align-items:center"><b style="color:#14223B;position:relative">data de fim{ov(310)}</b>{nm(2)}</div></div></div>
<div class="a" style="left:80px;right:80px;top:950px;display:grid;grid-template-columns:58px 1fr;gap:30px 26px;font-size:39px;line-height:1.3">{nm(1)}<p><b>Quando começou.</b> E o que ficou combinado por escrito.</p>{nm(2)}<p><b>Quando acaba.</b> Muitos prazos contam-se a partir desta data.</p></div>'''))
# 3 talão das rendas
rw=[('Janeiro','paga a 8',0),('Fevereiro','paga a 8',0),('Março','paga a 8',0),('Abril','por pagar',1),('Maio','paga a 8',0)]
it=''.join(f'<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px dashed #b9bec7;padding:11px 0"><span>{a}</span>'+(f'<b style="background:#B3372F;color:#fff;padding:2px 20px;border-radius:8px">{b}</b>' if r else f'<span style="color:#5b6473">{b}</span>')+'</div>' for a,b,r in rw)
S.append(('n',f'''<div class="a" style="left:80px;right:80px;top:140px"><h1 style="font-size:104px">Depois,<br><span class="g">as rendas.</span></h1></div>
<div class="a" style="left:150px;width:780px;top:404px;background:#fff;color:#14223B;padding:32px 54px 26px;transform:rotate(2deg);box-shadow:0 26px 70px #0007;font-size:40px"><p style="display:flex;justify-content:space-between;align-items:baseline;font-size:27px;color:#5b6473;margin-bottom:6px"><b style="font-size:34px;color:#14223B">Conta das rendas</b>Exemplo ilustrativo</p>{it}<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:22px"><span style="font-weight:800">Em falta</span><span style="font:700 92px/1 C">1 mês</span></div></div>
<div class="a" style="left:80px;right:80px;bottom:140px;font-size:40px;line-height:1.35">O que se pagou, quando e como. <b class="g">Mês a mês, com os comprovativos.</b></div>'''))
# 4 carta registada
S.append(('o',f'''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:104px">A carta certa,<br><span class="g">a tempo.</span></h1></div>
<div class="a" style="left:120px;width:840px;top:420px;height:440px;background:#fff;transform:rotate(-2deg);box-shadow:0 24px 60px #14223b55;overflow:hidden">
<svg class="a" width="840" height="440" viewBox="0 0 840 440"><path d="M0 0L420 210L840 0" fill="none" stroke="#dfe3e8" stroke-width="5"/></svg>
<div class="a" style="right:44px;top:34px;font-size:27px;color:#5b6473">Exemplo ilustrativo</div>
<div class="a" style="left:60px;top:54px;display:flex;gap:44px;align-items:center"><div style="border:6px solid #B3372F;border-radius:12px;padding:12px 26px;font-weight:800;font-size:34px;line-height:1.25;background:#fff">REGISTADA<br><span style="font-size:27px;font-weight:600">com aviso de receção</span></div>{nm(1)}</div>
<div class="a" style="left:330px;top:258px"><i style="display:block;height:18px;background:#dfe3e8;width:400px;margin-bottom:26px"></i><i style="display:block;height:18px;background:#dfe3e8;width:320px;margin-bottom:26px"></i><i style="display:block;height:18px;background:#dfe3e8;width:240px"></i></div>
<div class="a" style="left:60px;top:240px;display:flex;gap:22px;align-items:center"><div style="width:150px;height:150px;border-radius:50%;border:5px solid #B3372F;color:#B3372F;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:800;font-size:27px;line-height:1.15;transform:rotate(-12deg)"><span>DATA</span><span style="font-size:22px">de envio</span></div>{nm(2)}</div></div>
<div class="a" style="left:80px;right:80px;top:930px;display:grid;grid-template-columns:58px 1fr;gap:28px 26px;font-size:39px;line-height:1.3">{nm(1)}<p><b>A forma.</b> O que se escreve, quem assina e como se envia.</p>{nm(2)}<p><b>O prazo.</b> Uma carta fora de tempo pode não produzir efeito.</p></div>'''))
# 5 dois caminhos
S.append(('c','''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:104px">Sem acordo,<br><span class="g">dois caminhos.</span></h1></div>
<svg class="a" style="left:0;top:392px" width="1080" height="190" viewBox="0 0 1080 190"><path d="M540 28C540 110 300 80 300 180M540 28C540 110 780 80 780 180" fill="none" stroke="#8C6518" stroke-width="7" stroke-dasharray="4 20" stroke-linecap="round"/><circle cx="540" cy="28" r="22" fill="#B3372F"/></svg>
<div class="a" style="left:80px;top:572px;width:440px;height:440px;background:#14223B;color:#fff;border-radius:34px;padding:42px 38px"><p style="font-size:29px;font-weight:600;color:#E2C482">Caminho 1</p><p style="font:700 50px/1.12 C;margin:12px 0 22px">Procedimento especial de despejo</p><p style="font-size:38px;line-height:1.32">Só para os casos previstos na lei.</p></div>
<div class="a" style="left:560px;top:572px;width:440px;height:440px;border:6px solid #14223B;border-radius:34px;padding:38px 34px"><p style="font-size:29px;font-weight:600;color:#8C6518">Caminho 2</p><p style="font:700 50px/1.12 C;margin:12px 0 22px">Ação<br>no tribunal</p><p style="font-size:38px;line-height:1.32">Para os casos que não cabem no primeiro.</p></div>
<div class="a" style="left:80px;right:80px;top:1060px;font-size:40px;line-height:1.35">Senhorio ou inquilino, <b>explicamos qual serve o seu caso</b> e o que esperar de cada um.</div>'''))
# 6 fecho com retrato verdadeiro
S.append(('n','''<img class="a" src="eu.jpg" style="width:1080px;left:150px;top:270px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 30%)"><div class="a" style="inset:0;background:linear-gradient(#14223B 0,#14223B 21%,#14223B00 38%,#14223B00 66%,#14223Bf5 93%)"></div>
<div class="a" style="left:80px;top:140px;right:60px"><h1 style="font-size:76px">Contrato, rendas, cartas.<br><span class="g">Começamos por aí.</span></h1></div>
<div class="a" style="left:80px;bottom:178px;background:#E2C482;color:#14223B;border-radius:14px;padding:28px 40px;width:640px"><p style="font-size:34px;font-weight:600">Para receber o guia, comente</p><p style="font:700 84px/1.15 C;letter-spacing:-1px">SENHORIO</p><p style="font-size:29px;font-weight:600;line-height:1.3;margin-top:8px">«Senhorios: o inquilino deixou de pagar»</p></div><div class="a" style="left:80px;right:80px;bottom:112px;font-size:27px">Informação geral. Não dispensa a análise do caso por um advogado.</div>'''))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for i,(c,h) in enumerate(S,1):
        open('t.html','w').write(f'<meta charset=utf8><style>{css}</style><body class="{c}">{h}{fr(i)}');g.goto('file://'+os.getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.screenshot(path=f'1000-como-trabalhamos-{i}.jpg',type='jpeg',quality=92)
    b.close()
s=Image.new('RGB',(1384,1150),'#999')
for i in range(N):s.paste(Image.open(f'1000-como-trabalhamos-{i+1}.jpg').resize((448,560)),(10+i%3*458,10+i//3*570))
s.save('folha.jpg',quality=90)
