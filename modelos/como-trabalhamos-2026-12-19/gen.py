# «Como trabalhamos» 19 dez. 2026 · imagem única · AVENÇAS — «Qual pacote para quem?» (11h00)
# Base: modelos/como-trabalhamos-2026-12-17/gen.py (selo, rodapé, CTA) + tipografia da linha Avenças (Playfair, filetes dourados).
# Fotografia pequena no topo, recortada acima do portátil (o símbolo da marca fica fora). Sem valores: só nomes e a quem se destinam.
import os
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/mcg-imagens'; F=R+'/fotos/'; OUT=R+'/2026-12-19/'; B='/home/claude/build/ct19/'
os.makedirs(OUT,exist_ok=True); os.makedirs(B,exist_ok=True)
G='/usr/share/fonts/truetype/google-fonts/ofl/'; PF='/home/claude/fonts/package/files/'
FOTO='ct-pacotes-mesa.jpg'; SAIDA='1100-como-trabalhamos-1.jpg'
LINHAS=[('Dúvidas do dia a dia','Essential'),
 ('Documentos para analisar','Essential Plus Videoconferência'),
 ('Traduções regulares PT ↔ EN','Certified Translations'),
 ('Assuntos todos os meses','Personal Lawyer Premium'),
 ('Vive fora de Portugal','Personal Lawyer Premium Emigrantes'),
 ('Família e ações em tribunal','Personal Lawyer Super Premium'),
 ('Vive fora, com património em Portugal','Personal Lawyer Super Premium Emigrantes'),
 ('Outra necessidade','Tailor-Made')]
CTA='vive em Portugal ou no estrangeiro?'
CSS=f"""
@font-face{{font-family:AB;src:url(file://{G}archivoblack/ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:Mono;src:url(file://{G}anonymouspro/AnonymousPro-Bold.ttf)}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-400-italic.woff2);font-style:italic}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf);font-weight:400}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf);font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:radial-gradient(circle at 100% 0%,rgba(227,193,103,.10),transparent 45%),linear-gradient(170deg,#0f1f3d 0%,#172d5e 100%);font-family:Inter;color:#eef0f7;position:relative;overflow:hidden}}
.ph{{position:absolute;left:0;right:0;top:0;height:440px;overflow:hidden}}
.ph .bg{{position:absolute;inset:0;background:url(file://{F}{FOTO}) center 25%/cover;filter:blur(28px) brightness(.5);transform:scale(1.15)}}
.ph img{{position:absolute;left:330px;top:-150px;width:760px;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 16%,#000 100%)}}
.shade{{position:absolute;left:0;right:0;top:0;height:442px;background:linear-gradient(180deg,rgba(15,31,61,.8) 0%,rgba(15,31,61,.3) 20%,rgba(15,31,61,0) 36%,rgba(15,31,61,0) 70%,rgba(17,35,74,.92) 93%,#11234a 100%),linear-gradient(90deg,rgba(15,31,61,.6) 0%,rgba(15,31,61,0) 42%)}}
.seal{{position:absolute;top:46px;left:80px;z-index:6}}
.seal .s1{{font-family:AB;font-size:30px;letter-spacing:4px;color:#e3c167;text-shadow:0 2px 10px rgba(15,31,61,.8)}}
.seal .s2{{margin-top:10px;font-family:Mono;font-size:24px;letter-spacing:4px;color:#eef0f7;border-top:2px solid #e3c167;padding-top:10px;display:inline-block;text-shadow:0 2px 10px rgba(15,31,61,.8)}}
.main{{position:absolute;left:80px;right:80px;top:286px;z-index:3}}
h1{{font-family:PF;font-weight:700;font-size:64px;line-height:1.08;color:#fff;text-shadow:0 2px 14px rgba(15,31,61,.9)}}
h1 em{{font-style:italic;font-weight:400;color:#e3c167}}
.idx{{margin-top:20px;border-top:1px solid rgba(227,193,103,.6)}}
.idx div{{padding:9px 0 10px;border-bottom:1px solid rgba(227,193,103,.28)}}
.idx .q{{font-size:27px;line-height:1.25;color:#dfe6f5}}
.idx .n{{font-family:PF;font-weight:700;font-size:33px;line-height:1.22;color:#e3c167}}
.cta{{margin-top:18px;font-size:28px;line-height:1.35;display:flex;justify-content:space-between;align-items:baseline}}
.cta b{{color:#e3c167}}
.cta .g{{font-family:Mono;font-size:22px;letter-spacing:2px;color:#e3c167;white-space:nowrap}}
.foot{{position:absolute;left:70px;right:70px;bottom:40px;display:flex;justify-content:space-between;font-weight:600;font-size:21px;letter-spacing:4px;color:#b9c3dc;z-index:5}}
.foot span:last-child{{color:#e3c167}}
"""
rows=''.join(f'<div><p class="q">{q}</p><p class="n">{n}</p></div>' for q,n in LINHAS)
BODY=f'''<div class="ph"><div class="bg"></div><img src="file://{F}{FOTO}"></div><div class="shade"></div>
<div class="seal"><div class="s1">COMO TRABALHAMOS</div><div class="s2">AVENÇAS</div></div>
<div class="main"><h1>Qual pacote<br><em>para quem?</em></h1>
<div class="idx">{rows}</div>
<div class="cta"><span><b>Comente:</b> {CTA}</span><span class="g">GUARDE E PARTILHE</span></div></div>
<div class="foot"><span>MIGUEL COSTA GOMES · ADVOGADO</span><span>@MCG.ADVOGADO</span></div>'''
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    open(B+'p.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{BODY}</body></html>')
    pg.goto('file://'+B+'p.html'); pg.wait_for_timeout(900)
    print('main_end',pg.evaluate("Math.round(document.querySelector('.main').getBoundingClientRect().bottom)"))
    pg.screenshot(path=B+'p.png'); Image.open(B+'p.png').convert('RGB').save(OUT+SAIDA,quality=92); b.close()
im=Image.open(OUT+SAIDA); print(im.size,[im.getpixel(xy) for xy in ((20,1300),(1060,1000),(540,1330))])
im.save(B+'folha-como-trabalhamos-2026-12-19.jpg',quality=88)
