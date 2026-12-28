# Estilo MCG, imagem única, linha boutique (pedido do Dr. Miguel a 28 dez. 2026: «mais boutique»). Avenças 8/8, Tailor-Made.
# Preparar: npm i @fontsource/libre-caslon-text @fontsource/public-sans (na pasta de trabalho); fotos/ct-tailor-1.jpg -> foto.jpg
import os
from playwright.sync_api import sync_playwright
from PIL import Image
F='node_modules/@fontsource/'
ff=''.join(f"@font-face{{font-family:C;font-weight:{w};font-style:{s};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-{s}.woff2)}}" for w,s in((400,'normal'),(700,'normal'),(400,'italic')))+''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in(400,600,800))
css=ff+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:36px;line-height:1.36;background:#14223B;color:#fff}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.05}.g{color:#E2C482}
.t{position:absolute;left:80px;right:80px;top:66px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.f{position:absolute;left:80px;right:80px;bottom:58px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.r{display:flex;align-items:flex-end;gap:14px;margin-top:8px;font-size:34px}.r i{flex:1;border-bottom:2px solid #c9b88f;height:10px;margin-bottom:9px}'''
Y0=int(os.environ.get('Y0',760))
Image.open('foto.jpg').convert('RGB').crop((0,Y0,2000,Y0+1326)).resize((920,610),Image.LANCZOS).save('corte.jpg',quality=95)
rows=''.join(f'<div class="r"><span>{x}</span><i></i></div>' for x in('Questões','Contratos','Reuniões','Outros'))
H=f'''<div class="t"><span>Como trabalhamos · Avenças</span><span>8/8</span></div>
<div class="a" style="left:80px;top:122px;right:60px"><h1 style="font-size:132px">Tailor-Made.</h1>
<p class="g" style="font:italic 400 47px/1.2 C;margin-top:14px">À medida da sua vida e dos seus negócios.</p>
<div style="width:96px;height:3px;background:#E2C482;margin:30px 0 24px"></div>
<p style="width:800px">Quando nenhum dos pacotes serve, fazemos uma proposta só para si.</p></div>
<img class="a" src="corte.jpg" style="left:80px;top:532px;width:920px;height:610px">
<div class="a" style="left:66px;top:518px;width:920px;height:610px;border:2px solid #E2C482"></div>
<div class="a" style="left:598px;width:422px;top:842px;background:#F7F3E9;color:#14223B;box-shadow:0 22px 60px #0009;padding:12px"><div style="border:1.5px solid #8C6518;padding:20px 24px 26px">
<p style="font:700 44px/1.1 C;letter-spacing:-1px">Proposta</p><p style="font-size:27px;color:#8C6518;font-weight:600;margin:2px 0 8px">Exemplo ilustrativo</p>{rows}</div></div>
<div class="a" style="left:80px;bottom:112px;background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px">Com guia: comente AVENÇA</div>
<div class="f"><span>Miguel Costa Gomes, Advogado</span><span>@mcg.advogado</span></div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    open('t.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{H}');g.goto('file://'+os.getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.screenshot(path='1000-como-trabalhamos.jpg',type='jpeg',quality=92)
    b.close()
s=Image.new('RGB',(1840,1150),'#999');s.paste(Image.open('1000-como-trabalhamos.jpg').resize((880,1100)),(25,25))
for k,n in enumerate((2,5)):s.paste(Image.open(f'{os.environ.get("EX",".")}/magoou-se-{n}.jpg').resize((448,560)),(930+k*458,25))
s.save('folha.jpg',quality=90)
