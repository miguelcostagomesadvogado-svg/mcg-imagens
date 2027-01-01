# Estilo MCG, imagem única. Como trabalhamos 31, O Escritório: «O mesmo advogado, do princípio ao fim.» (1 jan. 2027)
# Preparar: npm i @fontsource/libre-caslon-text @fontsource/public-sans (na pasta de trabalho); fotos/ct-mesmo-2.jpg -> foto.jpg
# Desenho: linha do tempo com quatro pontos e o mesmo traço do princípio ao fim. Sem traço decorativo por baixo do título (Dr. Miguel, 31 dez. 2026).
import os
from playwright.sync_api import sync_playwright
from PIL import Image
F='node_modules/@fontsource/'
ff=''.join(f"@font-face{{font-family:C;font-weight:{w};font-style:{s};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-{s}.woff2)}}" for w,s in((400,'normal'),(700,'normal'),(400,'italic')))+''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in(400,600,800))
css=ff+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:36px;line-height:1.36;background:#F7F3E9;color:#14223B}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.06}.g{color:#8C6518}
.t{position:absolute;left:80px;right:80px;top:66px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.f{position:absolute;left:80px;right:80px;bottom:58px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.f b{font-weight:600;color:#8C6518}
.p{position:absolute;top:0;width:230px;text-align:center;font-size:30px;font-weight:600;line-height:1.15}
.p i{display:block;width:34px;height:34px;border-radius:50%;background:#E2C482;border:5px solid #14223B;margin:0 auto 14px}'''
X0,Y0,W=int(os.environ.get('X0',0)),int(os.environ.get('Y0',150)),int(os.environ.get('W',2000))
Hc=round(W*430/920)
Image.open('foto.jpg').convert('RGB').crop((X0,Y0,X0+W,Y0+Hc)).resize((920,430),Image.LANCZOS).save('corte.jpg',quality=95)
xs=(0,230,460,690)
pts=''.join(f'<div class="p" style="left:{x}px"><i></i>{t}</div>' for x,t in zip(xs,('Primeiro<br>contacto','Estudo<br>do caso','Peças<br>escritas','Tribunal')))
H=f'''<div class="t"><span>Como trabalhamos · O escritório</span></div>
<div class="a" style="left:80px;top:128px;right:60px"><h1 style="font-size:92px">O mesmo advogado,<br><span class="g">do princípio ao fim.</span></h1>
<p style="width:900px;margin-top:30px">Quem a ouve no primeiro contacto é quem estuda o seu caso, escreve as peças e vai consigo a tribunal.</p></div>
<img class="a" src="corte.jpg" style="left:80px;top:532px;width:920px;height:430px">
<div class="a" style="left:80px;top:1004px;width:920px;height:150px">
<div class="a" style="left:115px;top:13px;width:690px;height:8px;background:#14223B"></div>{pts}</div>
<div class="a" style="left:80px;bottom:112px;background:#14223B;color:#E2C482;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px">Com guia: comente CONSULTA</div>
<div class="f"><span>Miguel Costa Gomes, <b>Advogado</b></span><span>@mcg.advogado</span></div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    open('t.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{H}');g.goto('file://'+os.getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.screenshot(path='1000-como-trabalhamos.jpg',type='jpeg',quality=92)
    b.close()
s=Image.new('RGB',(1840,1150),'#999');s.paste(Image.open('1000-como-trabalhamos.jpg').resize((880,1100)),(25,25))
for k,n in enumerate((2,6)):s.paste(Image.open(f'{os.environ.get("EX",".")}/magoou-se-{n}.jpg').resize((448,560)),(930+k*458,25))
s.save('folha.jpg',quality=90)
