# Estilo MCG (26 dez. 2026). Preparar: npm i @fontsource/libre-caslon-text @fontsource/public-sans; copiar de fotos/ para esta pasta: acidtrab-colega-ampara-obra.jpg como ferido.jpg, acidtrab-ligadura-operario.jpg como ligadura.jpg, 2026-12-14-transito-a.jpg como estrada.jpg, miguel-cover.jpg como eu.jpg.
from playwright.sync_api import sync_playwright
from PIL import Image
F='node_modules/@fontsource/'
ff=''.join(f"@font-face{{font-family:C;font-weight:{w};font-style:{s};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-{s}.woff2)}}" for w,s in((400,'normal'),(700,'normal'),(400,'italic')))+''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in(400,600,800))
css=ff+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:42px;line-height:1.36}
.n{background:#14223B;color:#fff}.c{background:#F7F3E9;color:#14223B}.o{background:#E2C482;color:#14223B}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.05}.g{color:#E2C482}.c .g{color:#8C6518}
.t{position:absolute;left:80px;right:80px;top:66px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.f{position:absolute;left:80px;right:80px;bottom:58px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.lei{font-size:27px;font-weight:600;border:2px solid currentColor;border-radius:40px;padding:9px 24px;display:inline-block}'''
def fr(i,lei=''):return f'<div class="t"><span>Acidentes de trabalho</span><span>{i}/7</span></div><div class="f"><span>Miguel Costa Gomes, Advogado</span><span>@mcg.advogado</span></div>'
S=[]
TIT='<div class="a" style="left:80px;top:140px;right:60px"><h1 style="font-size:138px">Magoou-se<br>no <span class="g">trabalho?</span></h1><p style="margin-top:26px;font-size:44px;font-weight:600">5 pontos a conhecer antes de decidir.</p></div><div class="a" style="left:80px;bottom:128px;background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px">Com guia: comente ACIDENTE</div>'
G='<div class="a" style="inset:0;background:linear-gradient(#14223Bfa 0,#14223Bf0 30%,#14223B99 43%,#14223B00 58%,#14223B00 78%,#14223Bf2)"></div>'
S.append(('n','<img class="a" src="ferido.jpg" style="width:1840px;left:-560px;top:-290px">'+G+TIT+fr(1)))
ALT=('n','<img class="a" src="ligadura.jpg" style="height:960px;left:-60px;bottom:-10px">'+G+TIT+fr(1))
S.append(('c','''<div class="a" style="left:80px;right:80px;top:150px"><h1 style="font-size:100px">Deram-lhe alta e <span class="g">não concorda?</span></h1><p style="margin-top:32px">Pode contestar. E, no tribunal, se não aceitar a perícia, pode pedir uma <b>junta médica</b>.</p></div>
<div class="a" style="right:-50px;bottom:165px;width:850px;height:560px;background:#fff;transform:rotate(-7deg);box-shadow:0 24px 70px #14223b44;padding:56px 60px;font-size:30px">
<div style="border-bottom:4px solid #14223B;padding-bottom:16px;font-weight:800;font-size:40px">Boletim de alta</div>
<div style="display:grid;grid-template-columns:270px 1fr;row-gap:24px;margin-top:30px;color:#5b6473"><span>Sinistrado</span><i style="height:16px;background:#dfe3e8;margin-top:12px;width:300px"></i><span>Data da alta</span><i style="height:16px;background:#dfe3e8;margin-top:12px;width:190px"></i><span>Situação</span><b style="color:#14223B">Curado, sem incapacidade</b></div>
<svg class="a" style="left:300px;top:246px" width="440" height="110"><path d="M20 60C40 8 400 0 420 50S210 112 90 96 8 60 60 30" fill="none" stroke="#B3372F" stroke-width="7" stroke-linecap="round"/></svg>
<div class="a" style="left:560px;top:350px;font:italic 400 84px C;color:#B3372F">Não.</div></div>
<div class="a" style="left:80px;top:556px"><span class="lei">Lei n.º 98/2009, art. 33.º</span></div>'''+fr(2)))
S.append(('n','''<img class="a" src="estrada.jpg" style="width:1200px;left:-60px;bottom:-120px;filter:brightness(1.55) saturate(1.15)"><div class="a" style="inset:0;background:linear-gradient(#14223B 22%,#14223bcc 44%,#14223b00 72%,#14223bdd)"></div>
<div class="a" style="left:80px;right:80px;top:160px"><h1 style="font-size:124px">O caminho <span class="g">também conta.</span></h1><p style="margin-top:36px;font-size:46px">Um acidente na ida para o trabalho, ou no regresso, também pode ser acidente de trabalho.</p><p style="margin-top:36px"><span class="lei">Lei n.º 98/2009, art. 9.º</span></p></div>'''+fr(3)))
import math
tk=''.join(f'<line x1="{540+470*math.sin(math.radians(a))}" y1="{560-470*math.cos(math.radians(a))}" x2="{540+(430 if a%30 else 405)*math.sin(math.radians(a))}" y2="{560-(430 if a%30 else 405)*math.cos(math.radians(a))}" stroke="#14223B" stroke-width="{4 if a%30 else 10}"/>' for a in range(0,360,6))
S.append(('o',f'''<svg class="a" width="1080" height="1100" style="top:62px;left:86px" viewBox="0 0 1284 1308">{tk}</svg><div class="a" style="left:0;right:0;top:310px;text-align:center"><h1 style="font-size:390px;line-height:.95;letter-spacing:-18px">48</h1><p style="font-weight:800;font-size:66px;line-height:1">horas</p></div>
<div class="a" style="left:80px;right:80px;top:1040px;text-align:center;font-size:42px;line-height:1.3">Para comunicar o acidente ao empregador, salvo se ele o presenciou. Guarde prova.<br><b style="font-size:29px">Lei n.º 98/2009, art. 86.º</b></div>'''+fr(4)))
it=''.join(f'<div style="display:flex;justify-content:space-between;border-bottom:2px dashed #b9bec7;padding:14px 0"><span>{x}</span><b>0 €</b></div>' for x in('Consultas e cirurgia','Hospital','Medicamentos','Fisioterapia'))
S.append(('n',f'''<div class="a" style="left:80px;right:80px;top:150px"><h1 style="font-size:102px">O tratamento não é <span class="g">por sua conta.</span></h1></div>
<div class="a" style="left:150px;width:780px;top:410px;background:#fff;color:#14223B;padding:36px 54px 34px;transform:rotate(2deg);box-shadow:0 26px 70px #0007;font-size:40px"><p style="font-weight:800;font-size:32px">A pagar pelo sinistrado</p>{it}<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:22px"><span style="font-weight:800">Total</span><span style="font:700 104px/1 C">0 €</span></div></div>
<div class="a" style="left:80px;right:80px;bottom:134px;font-size:36px;line-height:1.35">O tratamento necessário cabe à entidade responsável, em regra a seguradora.<br><b class="g" style="font-size:28px">Lei n.º 98/2009, arts. 23.º e 25.º</b></div>'''+fr(5)))
m='Jan Fev Mar Abr Mai Jun Jul Ago Set Out Nov Dez'.split()
ce=''.join(f'<div style="height:112px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:36px;background:{"#14223B;color:#fff" if i in(0,) else "#B3372F;color:#fff" if i==12 else "#fff"}">{x}</div>' for i,x in enumerate(['Alta']+[f'{k}.º mês' for k in range(1,12)]+['Fim']) )
S.append(('c',f'''<div class="a" style="left:80px;right:80px;top:140px;display:flex;align-items:center;gap:44px"><h1 style="font-size:390px;line-height:.9">1</h1><div><h1 class="g" style="font-size:150px">ano</h1><p style="font-size:44px;line-height:1.3">para agir, a contar da alta formalmente comunicada.</p></div></div>
<div class="a" style="left:80px;right:80px;top:560px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px">{ce}<div style="grid-column:span 3;display:flex;align-items:center;padding-left:14px;font-size:35px;line-height:1.25;font-weight:600">Depois, o direito de ação caduca.</div></div>
<div class="a" style="left:80px;right:80px;top:1096px;font-size:40px">Guarde o boletim de alta. &nbsp;<span class="lei">Lei n.º 98/2009, art. 179.º</span></div>'''+fr(6)))
S.append(('n" style="background:#08080a','''<img class="a" src="eu.jpg" style="width:1080px;left:36px;top:50px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 12%)"><div class="a" style="inset:0;background:linear-gradient(transparent 74%,#0b0f18 97%)"></div>
<div class="a" style="left:80px;top:170px;width:600px"><h1 style="font-size:80px">Trabalhou.<br>Magoou-se?<br><span class="g">Tem direitos.</span></h1></div>
<div class="a" style="left:80px;bottom:150px;background:#E2C482;color:#14223B;border-radius:14px;padding:30px 40px;width:610px"><p style="font-size:34px;font-weight:600">Para receber o guia, comente</p><p style="font:700 84px/1.15 C;letter-spacing:-1px">ACIDENTE</p></div>'''+fr(7).replace('</body>','')))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1350})
    for i,(c,h) in enumerate(S+[ALT],1):
        open('t.html','w').write(f'<meta charset=utf8><style>{css}</style><body class="{c}">{h}');g.goto('file://'+__import__('os').getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.screenshot(path=f'magoou-se-{i}.jpg',type='jpeg',quality=93)
    b.close()
s=Image.new('RGB',(1840,1150),'#999')
for i in range(7):s.paste(Image.open(f'magoou-se-{i+1}.jpg').resize((448,560)),(10+i%4*458,10+i//4*570))
s.save('folha.jpg',quality=90)
