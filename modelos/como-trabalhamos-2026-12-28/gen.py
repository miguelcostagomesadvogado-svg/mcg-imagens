# Estilo MCG, imagem única. Avenças 8/8, Tailor-Made (28 dez. 2026).
# Preparar: npm i @fontsource/libre-caslon-text @fontsource/public-sans (na pasta de trabalho); fotos/2026-12-28-apelido-d.jpg -> foto.jpg
import os
from playwright.sync_api import sync_playwright
from PIL import Image
F='node_modules/@fontsource/'
ff=''.join(f"@font-face{{font-family:C;font-weight:{w};font-style:{s};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-{s}.woff2)}}" for w,s in((400,'normal'),(700,'normal'),(400,'italic')))+''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in(400,600,800))
css=ff+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:38px;line-height:1.34;background:#F7F3E9;color:#14223B}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.05}.g{color:#8C6518}
.t{position:absolute;left:80px;right:80px;top:66px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.f{position:absolute;left:80px;right:80px;bottom:58px;display:flex;justify-content:space-between;font-size:27px;font-weight:600;color:#fff}
.r{display:flex;align-items:flex-end;gap:16px;margin-top:13px}.r i{flex:1;border-bottom:3px dashed #9aa3b2;height:10px;margin-bottom:9px}'''
im=Image.open('foto.jpg').convert('RGB').crop((0,60,1600,2398))  # sem a barra escura do topo
m=Image.linear_gradient('L').rotate(90,expand=True).resize(im.size).point(lambda v:min(255,int(v*255/56)))  # esbate a margem esquerda
mt=Image.linear_gradient('L').resize(im.size).point(lambda v:min(255,int(v*255/20)))  # e o topo
from PIL import ImageChops
im.putalpha(ImageChops.multiply(m,mt));im.save('foto.png')
rows=''.join(f'<div class="r"><span>{x}</span><i></i></div>' for x in('Questões','Contratos','Reuniões','Outros'))
H=f'''<img class="a" src="foto.png" style="width:850px;left:300px;top:110px;mix-blend-mode:multiply">
<div class="a" style="left:0;right:0;bottom:0;height:206px;background:#14223B"></div>
<div class="t"><span>Como trabalhamos · Avenças</span><span>8/8</span></div>
<div class="a" style="left:80px;top:128px;right:60px"><h1 style="font-size:136px">Tailor-Made.</h1></div>
<div class="a" style="left:80px;top:296px;width:500px"><h1 class="g" style="font-size:62px;letter-spacing:-1px;line-height:1.1">À medida da sua vida e dos seus negócios.</h1>
<p style="margin-top:26px">Quando nenhum dos pacotes serve, fazemos uma proposta só para si.</p></div>
<div class="a" style="left:66px;width:486px;top:722px;background:#fff;transform:rotate(-3deg);box-shadow:0 22px 60px #14223b55;padding:26px 38px 30px;font-size:35px">
<div style="border-bottom:4px solid #14223B;padding-bottom:10px"><b style="font-size:42px">Proposta</b><div style="font-size:27px;color:#5b6473">Exemplo ilustrativo</div></div>{rows}</div>
<div class="a" style="left:80px;bottom:112px;background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px">Com guia: comente AVENÇA</div>
<div class="f"><span>Miguel Costa Gomes, Advogado</span><span>@mcg.advogado</span></div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    open('t.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{H}');g.goto('file://'+os.getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.screenshot(path='1000-como-trabalhamos.jpg',type='jpeg',quality=92)
    b.close()
s=Image.new('RGB',(1840,1150),'#999');s.paste(Image.open('1000-como-trabalhamos.jpg').resize((880,1100)),(25,25))
for k,n in enumerate((2,5)):s.paste(Image.open(f'{os.environ.get("EX",".")}/magoou-se-{n}.jpg').resize((448,560)),(930+k*458,25))
s.save('folha.jpg',quality=90)
