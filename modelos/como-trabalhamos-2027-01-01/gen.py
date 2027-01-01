# Estilo MCG, imagem única. Como trabalhamos 31, O Escritório: «O mesmo advogado, do princípio ao fim.» (1 jan. 2027)
# Refeita a pedido do Dr. Miguel a 1 jan.: a fotografia é a dele (o «mesmo advogado»), e não uma senhora a ouvir a cliente.
# Preparar: npm i @fontsource/libre-caslon-text @fontsource/public-sans (na pasta de trabalho); fotos/miguel-oficial-retrato.jpg -> foto.jpg (só recorte, sem retoque)
# Desenho: linha do tempo vertical com quatro pontos e o mesmo traço do princípio ao fim. Sem traço decorativo por baixo do título (31 dez. 2026).
import os
from playwright.sync_api import sync_playwright
from PIL import Image
F='node_modules/@fontsource/'
ff=''.join(f"@font-face{{font-family:C;font-weight:{w};font-style:{s};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-{s}.woff2)}}" for w,s in((400,'normal'),(700,'normal'),(400,'italic')))+''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in(400,600,800))
css=ff+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:35px;line-height:1.34;background:#14223B;color:#fff}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.06}.g{color:#E2C482}
.p{position:relative;padding-left:58px;height:78px;font-size:34px;font-weight:600}
.p i{position:absolute;left:0;top:6px;width:32px;height:32px;border-radius:50%;background:#E2C482}'''
X0,Y0,W=int(os.environ.get('X0',318)),int(os.environ.get('Y0',96)),int(os.environ.get('W',684))
Hc=round(W*1350/608)
Image.open('foto.jpg').convert('RGB').crop((X0,Y0,X0+W,Y0+Hc)).resize((608,1350),Image.LANCZOS).save('corte.jpg',quality=95)
pts=''.join(f'<div class="p"><i></i>{t}</div>' for t in('Primeiro contacto','Estudo do caso','Peças escritas','Tribunal'))
H=f'''<img class="a" src="corte.jpg" style="left:472px;top:0;width:608px;height:1350px">
<div class="a" style="left:472px;top:0;width:200px;height:1350px;background:linear-gradient(90deg,#14223B,#14223B00)"></div>
<div class="a" style="left:472px;bottom:0;width:608px;height:260px;background:linear-gradient(0deg,#14223Bf2,#14223B00)"></div>
<div class="a" style="left:80px;top:66px;font-size:27px;font-weight:600">Como trabalhamos · O escritório</div>
<div class="a" style="left:80px;top:132px;width:520px"><h1 style="font-size:84px">O mesmo<br>advogado,<br><span class="g">do princípio<br>ao fim.</span></h1>
<p style="width:420px;margin-top:34px">Quem o ouve no primeiro contacto é quem estuda o seu caso, escreve as peças e vai consigo a tribunal.</p></div>
<div class="a" style="left:80px;top:838px;width:440px"><div class="a" style="left:13px;top:20px;width:6px;height:236px;background:#E2C482"></div>{pts}</div>
<div class="a" style="left:80px;bottom:112px;background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px">Com guia: comente CONSULTA</div>
<div class="a" style="left:80px;right:80px;bottom:58px;display:flex;justify-content:space-between;font-size:27px;font-weight:600"><span>Miguel Costa Gomes, <span class="g">Advogado</span></span><span>@mcg.advogado</span></div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    open('t.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{H}');g.goto('file://'+os.getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.screenshot(path='1000-como-trabalhamos.jpg',type='jpeg',quality=92)
    b.close()
s=Image.new('RGB',(1840,1150),'#999');s.paste(Image.open('1000-como-trabalhamos.jpg').resize((880,1100)),(25,25))
for k,n in enumerate((2,7)):s.paste(Image.open(f'{os.environ.get("EX",".")}/magoou-se-{n}.jpg').resize((448,560)),(930+k*458,25))
s.save('folha.jpg',quality=90)
