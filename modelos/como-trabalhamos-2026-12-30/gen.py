# Estilo MCG. Como trabalhamos · Avenças, condições comuns (30 dez. 2026). Preparar: npm i @fontsource/libre-caslon-text @fontsource/public-sans (na pasta de trabalho);
# correr na pasta de trabalho com: fotos/ct-sp-f4-11.jpg -> capa.jpg, fotos/miguel-oficial-retrato.jpg -> eu.jpg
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
fr=lambda i:f'<div class="t"><span>Como trabalhamos · Avenças</span><span>{i}/{N}</span></div><div class="f"><span>Miguel Costa Gomes, Advogado</span><span>@mcg.advogado</span></div>'
S=[]
# 1 capa: fotografia de página inteira, título em baixo
S.append(('n','''<img class="a" src="capa.jpg" style="width:1080px;left:0;top:-200px">
<div class="a" style="inset:0;background:linear-gradient(#14223Bcc 0,#14223B00 13%,#14223B00 53%,#14223Bee 62%,#14223B 66%)"></div>
<div class="a" style="left:80px;top:842px;right:40px"><h1 style="font-size:86px;line-height:1.08">Avenças.<br><span class="g">Tudo às claras,<br>desde o primeiro dia.</span></h1></div>
<div class="a" style="left:80px;bottom:128px;background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px">Com guia: comente AVENÇA</div>'''))
# 2 três passos
num=lambda k:f'<b style="display:flex;width:96px;height:96px;border-radius:50%;background:#14223B;color:#E2C482;align-items:center;justify-content:center;font:700 54px/1 C;flex:none;position:relative">{k}</b>'
i1='<svg width="150" height="150" viewBox="0 0 150 150"><rect x="14" y="8" width="122" height="134" rx="10" fill="#fff" stroke="#14223B" stroke-width="5"/><g stroke="#c9ced6" stroke-width="9" stroke-linecap="round"><path d="M62 40h54M62 110h54"/></g><path d="M62 75h54" stroke="#14223B" stroke-width="9" stroke-linecap="round"/><g fill="none" stroke="#c9ced6" stroke-width="5"><rect x="30" y="28" width="22" height="22" rx="4"/><rect x="30" y="98" width="22" height="22" rx="4"/></g><rect x="30" y="63" width="22" height="22" rx="4" fill="#8C6518"/><path d="M34 74l6 6 9-11" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
i2='<svg width="150" height="150" viewBox="0 0 150 150"><rect x="38" y="6" width="74" height="138" rx="14" fill="#14223B"/><rect x="46" y="22" width="58" height="104" rx="4" fill="#fff"/><rect x="56" y="34" width="38" height="48" rx="3" fill="#F7F3E9" stroke="#8C6518" stroke-width="4"/><path d="M63 48h24M63 58h24M63 68h14" stroke="#8C6518" stroke-width="4" stroke-linecap="round"/><rect x="56" y="94" width="38" height="18" rx="9" fill="#8C6518"/></svg>'
i3='<svg width="150" height="150" viewBox="0 0 150 150"><circle cx="75" cy="75" r="62" fill="#8C6518"/><path d="M46 77l20 20 38-44" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></svg>'
st=[(1,'Escolhe o pacote.','No site, com as condições à vista.',i1),(2,'Recebe o contrato.','Por WhatsApp, com a ligação de pagamento.',i2),(3,'Começa.','Feito o pagamento, o acompanhamento arranca.',i3)]
rows=''.join(f'<div style="display:grid;grid-template-columns:96px 1fr 150px;column-gap:34px;align-items:center;height:232px">{num(k)}<p style="font-size:38px;line-height:1.28"><b style="font-size:48px;display:block;margin-bottom:6px">{a}</b>{b}</p>{ic}</div>' for k,a,b,ic in st)
S.append(('c',f'''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:104px">Simples, fácil<br><span class="g">e direto.</span></h1></div>
<div class="a" style="left:126px;top:520px;height:520px;border-left:6px dashed #8C6518"></div>
<div class="a" style="left:80px;right:80px;top:420px">{rows}</div>
<div class="a" style="left:80px;right:80px;top:1146px;font-size:40px;font-weight:600;color:#8C6518">Três passos. Sem deslocações.</div>'''))
# 3 calendário de 12 meses, os dois últimos a vermelho
ce=''.join(f'<div style="height:104px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:36px;color:{"#fff" if k>10 else "#14223B"};background:{"#B3372F" if k>10 else "#fff"}">{k}.º mês</div>' for k in range(1,13))
S.append(('n',f'''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:104px">Um ano<br><span class="g">de cada vez.</span></h1></div>
<div class="a" style="left:80px;right:80px;top:392px;font-size:40px">Contrato anual, renovado automaticamente.</div>
<div class="a" style="left:80px;right:80px;top:478px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px">{ce}</div>
<div class="a" style="left:548px;width:452px;top:846px;text-align:center;font-size:30px;font-weight:800;color:#fff"><div style="height:16px;border:5px solid #B3372F;border-top:0;border-radius:0 0 10px 10px;margin-bottom:8px"></div>últimos 60 dias</div>
<div class="a" style="left:80px;right:80px;top:950px;font-size:42px;line-height:1.3">Para não renovar: carta registada <b class="g">até 60 dias antes do fim.</b></div>
<div class="a" style="left:80px;right:80px;top:1100px;font-size:34px;line-height:1.32;border-top:2px solid #ffffff44;padding-top:22px">Na renovação, o valor é atualizado pelo índice de preços no consumidor.</div>'''))
# 4 número gigante e linha do tempo
dots=''.join((f'<circle cx="{40+k*76}" cy="60" r="{34 if k==3 else 20}" fill="{"#14223B" if k>=3 else "none"}" stroke="#14223B" stroke-width="6"/>'+(f'<text x="{40+k*76}" y="72" text-anchor="middle" font-family="P" font-weight="800" font-size="34" fill="#E2C482">4</text>' if k==3 else '')) for k in range(12))
S.append(('o',f'''<div class="a" style="left:80px;right:80px;top:120px;display:flex;align-items:flex-end;gap:36px"><h1 style="font-size:400px;line-height:.92;letter-spacing:-14px">4.º</h1><h1 style="font-size:132px;padding-bottom:44px">mês</h1></div>
<div class="a" style="left:80px;top:520px;font-size:34px;font-weight:800;letter-spacing:1px">NAS AÇÕES EM TRIBUNAL</div>
<svg class="a" style="left:82px;top:590px" width="916" height="170" viewBox="0 0 916 170"><path d="M40 60H876" stroke="#14223B" stroke-width="6"/>{dots.replace('fill="none"','fill="#E2C482"')}<g font-family="P" font-weight="600" font-size="29" fill="#14223B"><text x="20" y="140">Adesão</text><text x="268" y="140" font-weight="800">A partir daqui</text><text x="896" y="140" text-anchor="end">12.º mês</text></g></svg>
<div class="a" style="left:80px;right:80px;top:810px;font-size:44px;line-height:1.3">A redução nos honorários fixos aplica-se <b>a partir do 4.º mês</b>, a assuntos surgidos depois da adesão.</div>
<div class="a" style="left:80px;right:80px;top:1050px;font-size:38px;font-weight:600;border-top:3px solid #14223B;padding-top:20px">De 10 a 40 %, conforme o pacote.</div>'''))
# 5 dois talões lado a lado
tal=lambda rot,tit,val,l1,l2,q:f'<div style="width:440px;background:#fff;padding:30px 34px 34px;transform:rotate({rot}deg);box-shadow:0 22px 56px #14223b3d"><p style="font-size:27px;font-weight:600;color:#8C6518">{tit}</p><p style="font:700 78px/1.1 C;letter-spacing:-2px;margin:8px 0 14px;white-space:nowrap">{val}</p><div style="border-top:2px dashed #b9bec7;padding-top:16px;font-size:34px;line-height:1.28"><b>{l1}</b><br>{l2}</div><div style="border-top:2px dashed #b9bec7;margin-top:18px;padding-top:16px;font-size:29px;line-height:1.3;color:#5b6473">{q}</div></div>'
S.append(('c',f'''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:104px">Por ano<br><span class="g">ou por mês.</span></h1></div>
<div class="a" style="left:80px;right:80px;top:384px;font-size:27px;color:#5b6473">Exemplo ilustrativo: Personal Lawyer Premium</div>
<div class="a" style="left:70px;top:446px">{tal(-2,'POR ANO','1.200 €','De uma vez,','ou em prestações no cartão de crédito.','Em todos os pacotes.')}</div>
<div class="a" style="left:572px;top:470px">{tal(2,'POR MÊS','12 × 130 €','Mês a mês,','com compromisso de 12 meses.','No Personal Lawyer Premium e no Personal Lawyer Premium Emigrantes.')}</div>
<div class="a" style="left:80px;right:80px;top:1075px;font-size:50px;line-height:1.25"><b>Todos os valores são finais.</b></div>'''))
# 6 fecho com retrato verdadeiro, em janela
S.append(('n','''<div class="a" style="left:80px;top:140px;right:70px"><h1 style="font-size:66px;line-height:1.1">Um advogado que já conhece a sua família e os seus negócios, <span class="g">o ano inteiro.</span></h1></div>
<div class="a" style="left:80px;right:80px;top:452px;height:470px;border-radius:18px;overflow:hidden;border:4px solid #E2C482"><img src="eu.jpg" style="width:920px;margin-top:-150px;display:block"></div>
<div class="a" style="left:80px;right:80px;top:952px;background:#E2C482;color:#14223B;border-radius:14px;padding:22px 40px 24px"><p style="font-size:34px;font-weight:600">Para receber o guia, comente</p><p style="font:700 84px/1.12 C;letter-spacing:-1px">AVENÇA</p><p style="font-size:29px;font-weight:600;line-height:1.3;margin-top:4px">«Avenças: como funcionam e como escolher»</p></div><div class="a" style="left:80px;right:80px;bottom:108px;font-size:27px">Informação geral. As condições completas constam do contrato.</div>'''))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for i,(c,h) in enumerate(S,1):
        open('t.html','w').write(f'<meta charset=utf8><style>{css}</style><body class="{c}">{h}{fr(i)}');g.goto('file://'+os.getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.screenshot(path=f'1000-como-trabalhamos-{i}.jpg',type='jpeg',quality=92)
    b.close()
s=Image.new('RGB',(1384,1150),'#999')
for i in range(N):s.paste(Image.open(f'1000-como-trabalhamos-{i+1}.jpg').resize((448,560)),(10+i%3*458,10+i//3*570))
s.save('folha.jpg',quality=90)
