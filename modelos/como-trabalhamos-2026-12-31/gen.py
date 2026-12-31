# Estilo MCG, imagem única. Como trabalhamos · O escritório: «O escudo e a espada» (31 dez. 2026).
# Composição: retrato verdadeiro do Dr. Miguel (fotos/miguel-oficial-secretaria.jpg, só recortado) + comparação lado a lado.
# Sem traço por baixo do título; assinatura em azul-marinho com «Advogado» a dourado (Dr. Miguel, 31 dez. 2026).
# Correr na raiz do repositório: FONTES=<pasta com node_modules/@fontsource> python3 modelos/como-trabalhamos-2026-12-31/gen.py
import os
from playwright.sync_api import sync_playwright
from PIL import Image
R=os.getcwd();F='file://'+os.environ.get('FONTES',R)+'/node_modules/@fontsource/';D=R+'/modelos/como-trabalhamos-2026-12-31/'
ff=''.join(f"@font-face{{font-family:C;font-weight:{w};font-style:{s};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-{s}.woff2)}}" for w,s in((400,'normal'),(700,'normal'),(400,'italic')))+''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in(400,600,800))
css=ff+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:36px;line-height:1.3;background:#F7F3E9;color:#14223B}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.08}.g{color:#8C6518}
.k{position:absolute;top:980px;width:450px;height:236px;border-radius:14px;padding:20px 30px;font-size:35px;line-height:1.28}.k b{display:block;font:700 48px/1.1 C;letter-spacing:-1px;margin-bottom:8px}'''
H=f'''<div class="a" style="left:0;top:0;width:1080px;height:770px;overflow:hidden"><img src="file://{R}/fotos/miguel-oficial-secretaria.jpg" style="position:absolute;width:1080px;left:0;top:-70px"></div>
<div class="a" style="left:0;top:0;width:1080px;height:230px;background:linear-gradient(#14223Bee,#14223B00)"></div>
<div class="a" style="left:80px;right:80px;top:66px;display:flex;justify-content:space-between;font-size:27px;font-weight:600;color:#fff"><span>Como trabalhamos · O escritório</span><span>@mcg.advogado</span></div>
<div class="a" style="left:80px;top:672px;background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px;box-shadow:0 10px 30px #0006">Com guia: comente CONSULTA</div>
<div class="a" style="left:80px;right:60px;top:800px"><h1 style="font-size:74px">O Advogado é <span class="g">o escudo<br>e a espada</span> do seu Cliente.</h1></div>
<div class="k" style="left:80px;background:#14223B;color:#fff"><b style="color:#E2C482">O escudo</b>Ler antes de assinar. Responder a tempo. Prevenir.</div>
<div class="k" style="left:550px;background:#E2C482"><b>A espada</b>Ir a tribunal, quando não há outro caminho.</div>
<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;font-size:28px;font-weight:600"><span>Miguel Costa Gomes, <span class="g">Advogado</span></span><span>Mais de 20 anos de experiência</span></div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    open(D+'t.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{H}');g.goto('file://'+D+'t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(500);g.screenshot(path=R+'/2026-12-31/1000-como-trabalhamos.jpg',type='jpeg',quality=92)
    b.close()
os.remove(D+'t.html')
s=Image.new('RGB',(1840,1150),'#999');s.paste(Image.open(R+'/2026-12-31/1000-como-trabalhamos.jpg').resize((880,1100)),(25,25))
for k,n in enumerate((2,7)):s.paste(Image.open(f'{R}/modelos/estilo-mcg/exemplos/magoou-se-{n}.jpg').resize((448,560)),(930+k*458,25))
s.save(D+'folha.jpg',quality=90)
