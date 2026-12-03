# Carrossel «O que é uma avença» + os 8 pacotes (3 dez. 2026), 11 diapositivos 1080x1350.
# Dados confirmados em https://mcgadvogado.pt/avencas.html a 3 dez. 2026.
import os, json
from playwright.sync_api import sync_playwright
from PIL import Image
R = '/home/claude/mcg-imagens'; F = R + '/fotos/'; OUT = R + '/2026-12-03/'; B = '/home/claude/build/ct03c/'
os.makedirs(OUT, exist_ok=True); os.makedirs(B, exist_ok=True)
G = '/usr/share/fonts/truetype/google-fonts/ofl/'; PF = '/home/claude/fonts/package/files/'
N = 11
CSS = f"""
@font-face{{font-family:AB;src:url(file://{G}archivoblack/ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:Mono;src:url(file://{G}anonymouspro/AnonymousPro-Bold.ttf)}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:PF;src:url(file://{PF}playfair-display-latin-400-italic.woff2);font-style:italic}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf);font-weight:400}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf);font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:linear-gradient(170deg,#0f1f3d 0%,#172d5e 100%);font-family:Inter;color:#eef0f7;position:relative;overflow:hidden}}
.photo{{position:absolute;left:0;right:0;top:0;background-size:cover;-webkit-mask-image:linear-gradient(to bottom,#000 0,#000 62%,transparent 100%);mask-image:linear-gradient(to bottom,#000 0,#000 62%,transparent 100%)}}
.scrim{{position:absolute;left:0;right:0;top:0;height:230px;background:linear-gradient(180deg,rgba(15,31,61,.86),rgba(15,31,61,0));z-index:2}}
.seal{{position:absolute;top:52px;left:80px;z-index:6}}
.seal .s1{{font-family:AB;font-size:30px;letter-spacing:4px;color:#e3c167;text-shadow:0 2px 10px rgba(15,31,61,.7)}}
.seal .s2{{margin-top:10px;font-family:Mono;font-size:24px;letter-spacing:4px;color:#eef0f7;border-top:2px solid #e3c167;padding-top:10px;display:inline-block;text-shadow:0 2px 10px rgba(15,31,61,.7)}}
.pg{{position:absolute;top:58px;right:80px;font-family:Mono;font-size:26px;letter-spacing:3px;color:#e3c167;z-index:6;text-shadow:0 2px 10px rgba(15,31,61,.7)}}
.bottom{{position:absolute;left:90px;right:90px;bottom:128px;z-index:3}}
.rule{{height:1px;background:#e3c167;opacity:.85}}
.rule.s{{width:120px;margin-bottom:26px}}
h1{{font-family:PF;font-weight:700;font-size:60px;line-height:1.15;color:#fff}}
h1 em{{font-style:italic;font-weight:400;color:#e3c167}}
h2{{font-family:PF;font-weight:700;font-size:54px;line-height:1.14;color:#e3c167}}
.tag{{font-family:PF;font-style:italic;font-size:33px;line-height:1.3;color:#fff;margin-top:14px}}
ul{{list-style:none;margin-top:26px;border-top:1px solid rgba(227,193,103,.55)}}
li{{position:relative;padding:15px 0 15px 34px;font-size:29px;line-height:1.38;text-align:justify;hyphens:none;border-bottom:1px solid rgba(227,193,103,.28)}}
li:before{{content:'';position:absolute;left:4px;top:29px;width:9px;height:9px;background:#e3c167;transform:rotate(45deg)}}
li b{{color:#fff;font-weight:600}}
li.one:before{{top:24px}}
.val{{margin-top:24px;display:flex;align-items:baseline;justify-content:space-between}}
.val .v{{font-family:PF;font-weight:700;font-size:58px;color:#fff}}
.val .v small{{font-family:PF;font-weight:400;font-style:italic;font-size:32px;color:#e3c167;margin-left:12px}}
.val .o{{font-family:PF;font-style:italic;font-size:30px;color:#e3c167;text-align:right}}
p.body{{font-size:33px;line-height:1.5;text-align:justify;hyphens:none;margin-top:28px;color:#e6e9f2}}
.swipe{{margin-top:30px;font-family:Mono;font-size:28px;letter-spacing:4px;color:#e3c167}}
.idx{{margin-top:34px;border-top:1px solid rgba(227,193,103,.55);columns:1}}
.idx div{{display:flex;justify-content:space-between;align-items:baseline;padding:14px 0;border-bottom:1px solid rgba(227,193,103,.28);font-family:PF;font-size:29px;color:#fff}}
.idx div span:last-child{{font-style:italic;color:#e3c167;font-size:28px;white-space:nowrap}}
.contact{{margin-top:24px;font-size:26px;line-height:1.6;border-top:1px solid rgba(227,193,103,.6);padding-top:18px}}
.contact b{{color:#e3c167;font-weight:600}}
.site{{margin-top:22px;font-family:PF;font-style:italic;font-size:30px;color:#e3c167}}
.foot{{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;font-weight:600;font-size:21px;letter-spacing:4px;color:#b9c3dc;z-index:5}}
.foot span:last-child{{color:#e3c167}}
"""
FOOT = '<div class="foot"><span>MIGUEL COSTA GOMES · ADVOGADO</span><span>@MCG.ADVOGADO</span></div>'
def seal(lbl): return f'<div class="seal"><div class="s1">COMO TRABALHAMOS</div><div class="s2">{lbl}</div></div>'
def photo(f, pos, size='cover', mask=62): return f'<div class="photo" id="ph" style="background-image:url(file://{F}{f});background-position:{pos};background-size:{size};-webkit-mask-image:linear-gradient(to bottom,#000 0,#000 {mask}%,transparent 100%)"></div><div class="scrim"></div>'
def pacote(n, foto, pos, nome, tag, itens, valor, extra='', size='cover', h2=54, mask=62):
    lis = ''.join(f'<li>{i}</li>' for i in itens)
    o = f'<span class="o">{extra}</span>' if extra else ''
    return (f'AVENÇAS · {n}/8', photo(foto, pos, size, mask) + f'<div class="bottom"><div class="rule s"></div><h2 style="font-size:{h2}px">{nome}</h2><div class="tag">{tag}</div><ul>{lis}</ul><div class="val"><span class="v">{valor}</span>{o}</div></div>')

S = []
# 1. Capa (imagem Portugal/Paris enviada pelo Dr. Miguel, sem os dizeres)
S.append(('AVENÇAS', f'<div class="photo" style="height:812px;background-image:url(file://{F}avenca-pt-paris-capa.jpg);background-size:100% auto;background-position:top center;-webkit-mask-image:linear-gradient(to bottom,#000 0,#000 76%,transparent 100%)"></div><div class="scrim"></div>' + '''<div class="bottom" style="bottom:140px"><div class="rule s"></div>
<h1 style="font-size:62px">Uma avença é ter um advogado que <em>já conhece o seu caso.</em></h1>
<p class="body" style="text-align:left">Há 8&nbsp;pacotes, para quem vive em Portugal e para quem vive fora. Vemos um a um.</p>
<div class="swipe">DESLIZE ▶▶</div></div>'''))
# 2. O que é
S.append(('AVENÇAS', '''<div class="bottom" style="top:262px;bottom:auto"><div class="rule s"></div>
<h1 style="font-size:64px">O que é <em>uma avença?</em></h1>
<p class="body">Paga um valor por ano e conta com acompanhamento jurídico continuado. Conforme o pacote, inclui questões por escrito, análise de documentos, revisão de contratos e redução nos honorários das ações.</p>
<div class="idx">
<div><span>Essential</span><span>240&nbsp;€ por ano</span></div>
<div><span>Essential Plus Videoconferência</span><span>480&nbsp;€ por ano</span></div>
<div><span>Certified Translations</span><span>600&nbsp;€ por ano</span></div>
<div><span>Personal Lawyer Premium</span><span>1.200&nbsp;€ por ano</span></div>
<div><span>Personal Lawyer Premium Emigrantes</span><span>1.200&nbsp;€ por ano</span></div>
<div><span>Personal Lawyer Super Premium</span><span>5.000&nbsp;€ por ano</span></div>
<div><span>Personal Lawyer Super Premium Emigrantes</span><span>5.000&nbsp;€ por ano</span></div>
<div><span>Tailor-Made</span><span>sob proposta</span></div>
</div></div>'''))
# 3-10. Pacotes
S.append(pacote(1, 'avenca-capa-portatil-carta.jpg', '0 -130px;background-repeat:no-repeat', 'Essential', 'Uma questão por mês, respondida por escrito.', [
 '<b>12&nbsp;consultas escritas por ano.</b> As que não usar acumulam até três.',
 'Uma questão por consulta, sem anexos, enviada através do formulário do site.',
 'Abrange o titular, o cônjuge e os filhos que vivem consigo.',
 'Redução de 10&nbsp;% nos honorários fixos de ações.'], '240&nbsp;€<small>por ano</small>', size='1080px 720px', mask='525px,transparent 590px,transparent 100'))
S.append(pacote(2, 'av8-plus-a.jpg', 'center 72%', 'Essential Plus Videoconferência', 'Questões por escrito, documentos analisados e conversa por vídeo.', [
 'As <b>12&nbsp;consultas escritas</b> por ano do Essential.',
 '<b>12&nbsp;análises de documentos por ano:</b> um PDF até 10&nbsp;páginas, com parecer escrito.',
 'Se restarem dúvidas, videoconferência até 30&nbsp;minutos.',
 'Redução de 20&nbsp;% nos honorários fixos de ações.'], '480&nbsp;€<small>por ano</small>', h2=50))
S.append(pacote(3, 'av8-miguel-traducoes.jpg', 'center 100%', 'Certified Translations', 'Traduções entre português e inglês, revistas e certificadas por advogado.', [
 '<b>3&nbsp;documentos por trimestre.</b> Os que não usar não passam para o trimestre seguinte.',
 'Até 10&nbsp;páginas por documento. Cada bloco adicional de 10&nbsp;páginas conta como um documento.',
 'Redução de 10&nbsp;% nos honorários fixos de ações.'], '600&nbsp;€<small>por ano</small>', mask=74))
S.append(pacote(4, 'av8-miguel-premium-videochamada.jpg', 'center 40%', 'Personal Lawyer Premium', 'Um advogado pessoal, cerca de 2&nbsp;horas por mês.', [
 '<b>Cerca de 2&nbsp;horas por mês,</b> em blocos de 15&nbsp;minutos que não acumulam.',
 'Questões primeiro por escrito. WhatsApp respondido às terças e sextas, das 17h às 19h.',
 'Até 4&nbsp;chamadas agendadas e uma carta ou requerimento por mês. 4&nbsp;revisões de contratos por ano.',
 'Abrange o titular. Redução de 30&nbsp;% nos honorários fixos de ações.'], '1.200&nbsp;€<small>por ano</small>', 'ou 12&nbsp;×&nbsp;130&nbsp;€'))
# 7. Premium Emigrantes: fotografia enviada pelo Dr. Miguel (3 dez.), quase inteira em moldura, texto em três linhas
S.append(('AVENÇAS · 5/8', f'''<div style="position:absolute;top:160px;left:50%;transform:translateX(-50%);width:682px;height:640px;background-image:url(file://{F}av8-miguel-premium-emigrantes-quadro.jpg);background-size:cover;background-position:center;outline:1px solid #e3c167;outline-offset:10px;box-shadow:0 18px 40px rgba(6,14,32,.55)"></div>
<div class="bottom"><h2 style="font-size:40px;white-space:nowrap">Personal Lawyer Premium Emigrantes</h2>
<div class="tag" style="font-size:30px;margin-top:8px">Um advogado em Portugal, onde quer que viva.</div>
<ul style="margin-top:18px"><li class="one" style="text-align:left;padding:11px 0 11px 34px;font-size:28px">O que o Personal Lawyer Premium inclui, <b>para quem vive fora.</b></li>
<li class="one" style="text-align:left;padding:11px 0 11px 34px;font-size:28px"><b>Representação fiscal</b> e notificações das Finanças.</li>
<li class="one" style="text-align:left;padding:11px 0 11px 34px;font-size:28px">Não inclui representação global nem ações judiciais.</li></ul>
<div class="val" style="margin-top:16px"><span class="v" style="font-size:52px">1.200&nbsp;€<small>por ano</small></span><span class="o">ou 12&nbsp;×&nbsp;130&nbsp;€</span></div></div>'''))
S.append(pacote(6, 'av8-miguel-super-premium.jpg', 'center 12%', 'Personal Lawyer Super Premium', 'Acompanhamento próximo, com ações em tribunal incluídas.', [
 'Utilização razoável <b>até 4&nbsp;horas por mês.</b> Contacto direto nos dias úteis, das 17h às 19h.',
 '<b>4&nbsp;ações em tribunal por ano,</b> uma por trimestre: família, cível, trabalho e penal, sem limite de valor. A primeira a partir do 4.º&nbsp;mês.',
 'Contacto com o titular. Ações para o agregado familiar. Ficam de fora a cobrança de dívidas e a parte dos honorários que dependa do resultado.',
 '8&nbsp;revisões de contratos por ano. Redução de 40&nbsp;% nos honorários fixos das ações não incluídas.'], '5.000&nbsp;€<small>por ano</small>', h2=50))
# 9. Super Premium Emigrantes: a pedido do Dr. Miguel (3 dez.), fotografia quase inteira em moldura e texto reduzido a duas linhas
S.append(('AVENÇAS · 7/8', f'''<div style="position:absolute;top:160px;left:50%;transform:translateX(-50%);width:648px;height:696px;background-image:url(file://{F}av8-miguel-super-premium-emigrantes-quadro.jpg);background-size:cover;background-position:center;outline:1px solid #e3c167;outline-offset:10px;box-shadow:0 18px 40px rgba(6,14,32,.55)"></div>
<div class="bottom"><h2 style="font-size:40px;white-space:nowrap">Personal Lawyer Super Premium Emigrantes</h2>
<div class="tag" style="font-size:30px;margin-top:8px">Representação em Portugal, com ações incluídas.</div>
<ul style="margin-top:18px"><li class="one" style="text-align:left;padding:11px 0 11px 34px;font-size:28px">O que o Super Premium inclui, <b>para quem vive fora.</b></li>
<li class="one" style="text-align:left;padding:11px 0 11px 34px;font-size:28px"><b>Representação fiscal</b> (sem IRS) e representação global.</li></ul>
<div class="val" style="margin-top:16px"><span class="v" style="font-size:52px">5.000&nbsp;€<small>por ano</small></span></div></div>'''))
S.append(pacote(8, 'av8-miguel-tailor-made.jpg', 'center 30%', 'Tailor-Made', 'Quando nenhum dos pacotes serve, uma proposta à medida.', [
 'Proposta feita para a sua situação.',
 'Sem valor mínimo.',
 'Por um valor substancialmente inferior à soma dos serviços contratados à parte.'], 'Sob proposta', mask=70))
# 11. Fecho
S.append(('AVENÇAS', photo('miguel-cover.jpg', 'center 4%') + '<div id="tint" style="position:absolute;left:0;right:0;top:0;height:900px;background:#12244a;mix-blend-mode:lighten"></div>' + '''<div class="bottom"><div class="rule s"></div>
<h1 style="font-size:52px">Comum aos <em>8&nbsp;pacotes</em></h1>
<ul>
<li>Contrato anual, renovado automaticamente.</li>
<li>A redução nos honorários aplica&#8209;se a partir do 4.º&nbsp;mês, a assuntos surgidos depois da adesão.</li>
<li>Pagamento anual, de uma só vez, ou em prestações no cartão de crédito.</li>
</ul>
<div class="site">Condições completas em mcgadvogado.pt/avencas.html</div>
<div class="contact"><b>Miguel Costa Gomes</b> · Advogado · C.P. 11209P<br>miguelcostagomes-11209P@adv.oa.pt · +351 960 225 890</div></div>'''))

JS = """()=>{const b=document.querySelector('.bottom');const ph=document.getElementById('ph');const r=b.getBoundingClientRect();
if(ph){ph.style.height=Math.min(1000,Math.round(r.top+150))+'px';}
let mx=0,bad='';document.querySelectorAll('li,p.body').forEach(p=>{if(getComputedStyle(p).textAlign!='justify')return;
const w=document.createTreeWalker(p,NodeFilter.SHOW_TEXT);const rs=[];let n;while(n=w.nextNode()){const t=n.textContent;let i=0;t.split(/( )/).forEach(tok=>{if(tok.trim().length){const rg=document.createRange();rg.setStart(n,i);rg.setEnd(n,i+tok.length);const q=rg.getBoundingClientRect();rs.push(q)}i+=tok.length})}
const L={};rs.forEach(q=>{(L[Math.round(q.top/8)]=L[Math.round(q.top/8)]||[]).push(q)});const ks=Object.keys(L).map(Number).sort((a,b)=>a-b);
ks.slice(0,-1).forEach(k=>{const a=L[k].sort((x,y)=>x.left-y.left);for(let i=1;i<a.length;i++){const g=a[i].left-a[i-1].right;if(g>mx){mx=g;bad=p.textContent.slice(0,30)}}})});
return {top:Math.round(r.top),bottom:Math.round(r.bottom),gap:Math.round(mx),onde:bad}}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, (lbl, body) in enumerate(S, 1):
        html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}{seal(lbl)}<div class="pg">{i}/{N}</div>{FOOT}</body></html>'
        open(f'{B}s{i}.html', 'w').write(html); pg.goto(f'file://{B}s{i}.html'); pg.wait_for_timeout(500)
        m = pg.evaluate(JS); pg.wait_for_timeout(200)
        pg.screenshot(path=f'{B}s{i}.png'); im = Image.open(f'{B}s{i}.png').convert('RGB'); im.save(f'{OUT}0900-como-trabalhamos-{i}.jpg', quality=92)
        print(i, m, [im.getpixel(xy) for xy in [(6, 1344), (1074, 1344), (540, 1300)]])
    b.close()
ims = [Image.open(f'{OUT}0900-como-trabalhamos-{i}.jpg') for i in range(1, N + 1)]
for part, idx in enumerate([range(0, 6), range(6, 11)]):
    sh = Image.new('RGB', (1620, 1350), (255, 255, 255))
    for k, j in enumerate(idx): sh.paste(ims[j].resize((540, 675)), ((k % 3) * 540, (k // 3) * 675))
    sh.save(f'{B}folha-{part+1}.jpg', quality=88)
