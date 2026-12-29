from playwright.sync_api import sync_playwright
from PIL import Image
import os
F='node_modules/@fontsource/'
ff=''.join(f"@font-face{{font-family:C;font-weight:{w};font-style:{s};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-{s}.woff2)}}" for w,s in((400,'normal'),(700,'normal'),(400,'italic')))+''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in(400,600,800))
css=ff+'''*{box-sizing:border-box;margin:0;hyphens:none}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:42px;line-height:1.36}
.n{background:#14223B;color:#fff}.c{background:#F7F3E9;color:#14223B}.o{background:#E2C482;color:#14223B}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.07}.g{color:#E2C482}.c .g,.o .g{color:#8C6518}.o .g{color:#fff}
.t{position:absolute;left:80px;right:80px;top:66px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.f{position:absolute;left:80px;right:80px;bottom:58px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.lei{font-size:27px;font-weight:600;border:2px solid currentColor;border-radius:40px;padding:9px 24px;display:inline-block}
.gu{background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px;display:inline-block}
.ex{font-size:27px;color:#5b6473}'''
def fr(area,i,n):
    k=f'<span>{i}/{n}</span>' if n else '<span></span>'
    return f'<div class="t"><span>{area}</span>{k}</div><div class="f"><span>Miguel Costa Gomes, Advogado</span><span>@mcg.advogado</span></div>'
nm=lambda k,bg='#B3372F':f'<b style="display:inline-flex;width:58px;height:58px;border-radius:50%;background:{bg};color:#fff;align-items:center;justify-content:center;font-size:32px;flex:none">{k}</b>'
OUT={}
# ---------- 10h30 imagem ----------
def casa(x,ok):
    cone=f'<path d="M{x+230} 112L{x+150} 196H{x+310}Z" fill="#E2C482"/>' if ok else f'<path d="M{x+230} 112L{x+40} 330H{x+420}Z" fill="#B3372F" fill-opacity=".85"/>'
    return f'<rect x="{x}" y="0" width="460" height="200" rx="10" fill="#fff" stroke="#14223B" stroke-width="3"/>{cone}<rect x="{x+110}" y="50" width="240" height="62" fill="#14223B"/><text x="{x+230}" y="91" fill="#fff" font-size="27" font-weight="600" text-anchor="middle">Casa</text><circle cx="{x+230}" cy="112" r="11" fill="#14223B" stroke="#fff" stroke-width="3"/>'
dia=f'''<svg class="a" style="left:80px;top:672px" width="920" height="330" viewBox="0 0 920 330" font-family="P">
<rect x="0" y="200" width="920" height="50" fill="#d9d3c3"/><rect x="0" y="250" width="920" height="80" fill="#5b6473"/><path d="M20 290H900" stroke="#fff" stroke-width="4" stroke-dasharray="30 26"/>
{casa(0,True)}{casa(460,False)}
<text x="18" y="235" font-size="26" font-weight="600" fill="#14223B">Passeio</text><text x="18" y="282" font-size="26" font-weight="600" fill="#fff">Rua</text>
<g font-size="27" font-weight="800"><text x="14" y="36" fill="#14223B">Só a entrada: pode</text><text x="474" y="36" fill="#B3372F">Apanha a rua: não pode</text></g></svg>'''
OUT['1030-imagem']=('c',f'''<div class="a" style="left:80px;right:60px;top:128px"><h1 style="font-size:86px">Posso pôr uma câmara virada <span class="g">para a rua?</span></h1></div>
<div class="a" style="left:80px;top:340px;width:920px;height:300px;overflow:hidden;border-radius:10px"><img src="cam.jpg" style="width:920px;margin-top:-190px"></div>
<div class="a" style="left:80px;top:500px;background:#14223B;color:#fff;padding:12px 34px 6px;border-radius:0 10px 0 10px"><h1 style="font-size:92px">NÃO <span class="g" style="color:#E2C482">PODE.</span></h1></div>
{dia}
<div class="a" style="left:80px;right:80px;top:1022px;font-size:36px;line-height:1.3">Pode ter câmaras para proteger a sua casa. <b>Não podem apanhar a rua, o passeio nem a casa do vizinho.</b></div>
<div class="a" style="left:80px;right:80px;top:1172px;display:flex;justify-content:space-between;align-items:center"><span class="gu">Com guia: comente CONSULTA</span><span class="lei">Lei n.º 58/2019</span></div>'''+fr('Pode ou não pode?',0,0))
# ---------- 12h30 Carrossel A ----------
A='Família'
G='<div class="a" style="inset:0;background:linear-gradient(#14223Bfa 0,#14223Bee 34%,#14223B88 44%,#14223B00 56%,#14223B00 80%,#14223Bf2)"></div>'
a=[]
a.append(('n','<img class="a" src="pai.jpg" style="width:1080px;left:0;top:-70px">'+G+'''<div class="a" style="left:80px;top:132px;right:60px"><h1 style="font-size:112px">Cria-o desde bebé. <span class="g">Pode decidir por ele?</span></h1><p style="margin-top:26px"><span class="gu">Com guia: comente GUARDA</span></p></div>'''))
a.append(('c',f'''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:100px">No hospital, <span class="g">a caneta parou.</span></h1></div>
<div class="a" style="left:110px;width:860px;top:410px;height:500px;background:#fff;transform:rotate(-2.5deg);box-shadow:0 24px 70px #14223b44;padding:38px 54px;font-size:36px">
<div style="border-bottom:4px solid #14223B;padding-bottom:14px;display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:40px">Autorização</b><span class="ex">Exemplo ilustrativo</span></div>
<div style="display:grid;grid-template-columns:230px 1fr;row-gap:36px;margin-top:32px;color:#5b6473;align-items:center"><span>Criança</span><i style="height:18px;background:#dfe3e8;width:330px"></i><span>Mãe</span><i style="height:18px;background:#dfe3e8;width:260px"></i></div>
<div style="margin-top:36px;color:#14223B;font-weight:600;font-size:31px;line-height:1.25">Assinatura de quem tem<br>as responsabilidades parentais</div>
<div style="margin-top:14px;height:64px;border:5px solid #B3372F;border-radius:40px;position:relative"><span style="position:absolute;right:-24px;top:-30px">{nm(1)}</span></div></div>
<div class="a" style="left:80px;right:80px;top:985px;font-size:40px;line-height:1.34">O Nuno cria o Tomás há dez anos. A mãe estava fora e pediram-lhe esta assinatura.<br><b>Ele não a podia dar.</b></div>'''))
def arv(solid,stroke,txt,lab,w=920):
    l2=f'<path d="M700 250L500 400" stroke="{stroke}" stroke-width="8" '+('' if solid else 'stroke-dasharray="6 22" stroke-linecap="round"')+'/>'
    q='' if solid else '<circle cx="600" cy="325" r="36" fill="#B3372F"/><text x="600" y="341" fill="#fff" font-size="44" font-weight="800" text-anchor="middle">?</text>'
    tb=f'<rect x="500" y="294" width="200" height="62" rx="31" fill="#14223B"/><text x="600" y="336" fill="#fff" font-size="30" font-weight="800" text-anchor="middle">Tribunal</text>' if solid else ''
    def p(x,y,nome,sub,ab=True):
        ny=y-125 if ab else y+118
        return f'<circle cx="{x}" cy="{y}" r="74" fill="{lab}"/><circle cx="{x}" cy="{y-18}" r="24" fill="{txt}"/><path d="M{x-40} {y+48}a40 34 0 0 1 80 0z" fill="{txt}"/><text x="{x}" y="{ny}" fill="{lab}" font-size="36" font-weight="800" text-anchor="middle">{nome}</text><text x="{x}" y="{ny+35}" fill="{lab}" font-size="27" font-weight="600" text-anchor="middle">{sub}</text>'
    return f'<svg width="{w}" height="{w*600//920}" viewBox="0 0 920 600" font-family="P"><path d="M220 250L420 400" stroke="{stroke}" stroke-width="8"/>{l2}{q}{tb}<text x="296" y="356" fill="{lab}" font-size="27" font-weight="600" text-anchor="end">no registo</text>{p(200,190,"Mãe","")}{p(720,190,"Nuno","companheiro da mãe")}{p(460,440,"Tomás","",False)}</svg>'
a.append(('n',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:84px">«Sou eu que o crio. <span class="g">Isso já me dá direitos.»</span></h1></div>
<div class="a" style="left:80px;top:400px">{arv(False,"#E2C482","#14223B","#fff")}</div>
<div class="a" style="left:80px;right:80px;top:1040px;font-size:40px;line-height:1.34">Muita gente pensa assim. Para a lei, criar não chega: no registo, o Tomás só tem mãe.</div>'''))
a.append(('o',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:104px">Há uma porta: <span class="g">o tribunal.</span></h1></div>
<div class="a" style="left:140px;top:370px">{arv(True,"#14223B","#E2C482","#14223B",800)}</div>
<div class="a" style="left:80px;right:80px;top:915px;font-size:39px;line-height:1.33">Se só um dos pais está no registo, o tribunal pode dar as responsabilidades parentais também ao marido ou companheiro. <b>Têm de pedir os dois.</b></div>
<div class="a" style="left:80px;top:1150px"><span class="lei">Código Civil</span></div>'''))
a.append(('c','''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:96px">Atenção: <span class="g">não serve para todos.</span></h1></div>
<div class="a" style="left:80px;right:80px;top:440px;display:grid;grid-template-columns:1fr 1fr;gap:28px;font-size:36px;line-height:1.3">
<div style="background:#fff;border-radius:14px;padding:36px 34px;height:600px;border-top:14px solid #8C6518"><p class="ex" style="font-weight:600">No registo</p><p style="font:700 58px/1.1 C;margin:10px 0 26px">Só a mãe</p><svg width="150" height="150" viewBox="0 0 150 150"><circle cx="75" cy="75" r="70" fill="#E2C482"/><path d="M42 78l22 22 44-48" fill="none" stroke="#14223B" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></svg><p style="margin-top:28px"><b>Pode pedir-se</b> ao tribunal.</p></div>
<div style="background:#14223B;color:#fff;border-radius:14px;padding:36px 34px;height:600px;border-top:14px solid #B3372F"><p style="font-size:27px;font-weight:600;color:#c9cfd9">No registo</p><p style="font:700 58px/1.1 C;margin:10px 0 26px">Pai e mãe</p><svg width="150" height="150" viewBox="0 0 150 150"><circle cx="75" cy="75" r="70" fill="#B3372F"/><path d="M50 50l50 50M100 50l-50 50" stroke="#fff" stroke-width="13" stroke-linecap="round"/></svg><p style="margin-top:28px"><b>Este caminho não se aplica,</b> mesmo que o pai nunca apareça.</p></div></div>
<div class="a" style="left:80px;right:80px;top:1080px;font-size:38px;line-height:1.33">E, se o casal se separar, valem as regras dos pais separados, com adaptações.</div>'''))
cards=''.join(f'<div style="position:absolute;left:{l}px;top:{t}px;width:560px;height:210px;background:#fff;color:#14223B;border-radius:8px;transform:rotate({r}deg);box-shadow:0 20px 50px #0007;padding:30px 36px;display:flex;gap:26px;align-items:center;font:700 50px/1.1 C">{nm(k,"#14223B")}<span>{x}</span></div>' for k,x,l,t,r in((1,'Boletim de saúde',0,0,-4),(2,'Contactos da escola',330,150,3),(3,'Fotografias com data',60,330,-2)))
a.append(('n',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:92px">Guarde o que mostra <span class="g">o dia a dia.</span></h1></div>
<div class="a" style="left:90px;top:440px;width:900px;height:560px">{cards}</div>
<div class="a" style="left:80px;right:80px;top:1060px;font-size:40px;line-height:1.34">É isto que mostra quem cuida da criança. Sempre que possível, o juiz ouve-a.</div>'''))
a.append(('n" style="background:#08080a','''<img class="a" src="eu.jpg" style="width:1080px;left:36px;top:50px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 12%)"><div class="a" style="inset:0;background:linear-gradient(transparent 74%,#0b0f18 97%)"></div>
<div class="a" style="left:80px;top:170px;width:600px"><h1 style="font-size:76px">Quem cria<br>pode vir a<br><span class="g">decidir.</span></h1></div>
<div class="a" style="left:80px;bottom:206px;background:#E2C482;color:#14223B;border-radius:14px;padding:28px 40px;width:640px"><p style="font-size:34px;font-weight:600">Para receber o guia, comente</p><p style="font:700 84px/1.15 C;letter-spacing:-1px">GUARDA</p><p style="font-size:29px;font-weight:600;line-height:1.3;margin-top:8px">Basta a palavra, sem contar o seu caso.</p></div><div class="a" style="left:80px;right:80px;bottom:112px;font-size:27px;line-height:1.3">Caso ilustrativo, com nome fictício.<br>Informação geral. Não dispensa a análise do caso por um advogado.</div>'''))
for i,(c,h) in enumerate(a,1):OUT[f'1230-carrossel-{i}']=(c,h+fr(A,i,7))
# ---------- 20h00 Carrossel B ----------
B='Património';b=[]
b.append(('c','''<div class="a" style="left:80px;right:60px;top:150px"><h1 style="font-size:70px;letter-spacing:-1.5px;line-height:1.12">Compraram casa juntos.<br>Separaram-se.<br><span class="g">E agora?</span></h1></div>
<div class="a" style="left:104px;top:560px;width:896px;height:680px;border:4px solid #8C6518"></div>
<div class="a" style="left:80px;top:536px;width:896px;height:680px;overflow:hidden"><img src="casa.jpg" style="width:896px;margin-top:-150px"></div>
<div class="a" style="left:80px;top:1150px"><span class="gu" style="border-radius:0 8px 0 0">Com guia: comente CONSULTA</span></div>'''))
b.append(('n','''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:104px">De quem <span class="g">é a casa?</span></h1></div>
<svg class="a" style="left:140px;top:360px" width="800" height="560" viewBox="0 0 800 560" font-family="C" font-weight="700"><path d="M390 20L60 250h70v290h260z" fill="#E2C482"/><path d="M410 20l330 230h-70v290H410z" fill="#fff"/><text x="262" y="400" font-size="92" fill="#14223B" text-anchor="middle">50 %</text><text x="538" y="400" font-size="92" fill="#14223B" text-anchor="middle">50 %</text><g font-family="P" font-size="30" font-weight="800" fill="#14223B" text-anchor="middle"><text x="262" y="460">Sofia</text><text x="538" y="460">Rui</text></g></svg>
<div class="a" style="left:80px;right:80px;top:960px;font-size:40px;line-height:1.34">Compraram os dois, sem casar. Se a escritura não disser outra coisa, a lei presume <b>partes iguais.</b></div>
<div class="a" style="left:80px;top:1186px"><span class="lei">Código Civil</span></div>'''))
b.append(('c','''<div class="a" style="left:80px;top:90px;font:700 420px/1 C;color:#E2C482">“</div>
<div class="a" style="left:80px;right:80px;top:330px"><h1 style="font-size:92px">Enquanto ele não quiser vender, <span class="g">não posso fazer nada.</span></h1></div>
<div class="a" style="left:80px;top:860px;width:300px;height:300px;border-radius:50%;overflow:hidden;border:8px solid #E2C482"><img src="casa.jpg" style="width:760px;margin:-190px 0 0 -330px"></div>
<div class="a" style="left:420px;right:80px;top:900px;font-size:42px;line-height:1.32">A Sofia pensava assim.<br>Muita gente pensa.<br><b>A lei diz outra coisa.</b></div>'''))
st=''.join(f'<div style="display:flex;gap:30px;align-items:center;position:relative">{nm(k,"#14223B")}<div style="background:#F7F3E9;border-radius:12px;padding:20px 30px;flex:1"><b style="font:700 46px/1.1 C">{x}</b><br><span style="font-size:34px">{y}</span></div></div>' for k,x,y in((1,'Acordo','Um fica com a casa e paga a parte do outro.'),(2,'Venda','Vendem a terceiros e dividem o valor.'),(3,'Tribunal','Sem acordo, qualquer um pode pedir a divisão.')))
b.append(('o',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:84px">Ninguém é obrigado a ficar <span class="g">dono em conjunto.</span></h1></div>
<div class="a" style="left:107px;top:500px;width:4px;height:480px;background:#14223B"></div>
<div class="a" style="left:80px;right:80px;top:450px;display:grid;gap:34px;line-height:1.25">{st}</div>
<div class="a" style="left:80px;right:80px;top:1070px;font-size:34px;line-height:1.3">Salvo se combinaram manter a casa em comum por um tempo.</div>
<div class="a" style="left:80px;top:1180px"><span class="lei">Código Civil</span></div>'''))
def pap(tit,sub,linhas,rot,l):return f'<div style="position:absolute;left:{l}px;top:0;width:430px;height:500px;background:#fff;color:#14223B;transform:rotate({rot}deg);box-shadow:0 24px 60px #0008;padding:34px 36px"><p class="ex">Exemplo ilustrativo</p><p style="font:700 56px/1.1 C;margin-top:8px;border-bottom:4px solid #14223B;padding-bottom:14px">{tit}</p>'+''.join(f'<i style="display:block;height:16px;background:#dfe3e8;width:{w}px;margin-top:26px"></i>' for w in linhas)+f'<p style="position:absolute;left:36px;right:30px;bottom:30px;font-size:36px;font-weight:800;line-height:1.2;color:#8C6518">{sub}</p></div>'
b.append(('n',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:88px">A casa é uma coisa. <span class="g">O crédito é outra.</span></h1></div>
<div class="a" style="left:80px;top:440px;width:920px;height:520px">{pap("Escritura","Diz quem é dono.",(300,340,240),-3,10)}{pap("Crédito","Diz quem deve ao banco.",(320,260,330),3,480)}</div>
<div class="a" style="left:80px;right:80px;top:1030px;font-size:39px;line-height:1.33">Enquanto os dois estiverem no contrato, o banco pode pedir a prestação a qualquer um.</div>'''))
fo=''.join(f'<div style="position:absolute;left:{l}px;top:{t}px;width:600px;height:330px;background:#fff;border-radius:6px;box-shadow:0 8px 24px #14223b33;transform:rotate({r}deg);padding:26px 34px;font:700 44px/1.1 C">{x}</div>' for x,l,t,r in(('Extratos bancários',230,0,1.5),('Contrato do crédito',130,88,-1),('Escritura',40,176,.5)))
b.append(('c',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:100px">O que <span class="g">juntar.</span></h1></div>
<div class="a" style="left:80px;top:330px;width:920px;height:640px">{fo}<div style="position:absolute;left:0;top:300px;width:920px;height:330px;background:#14223B;border-radius:0 16px 16px 16px"></div><div style="position:absolute;left:0;top:262px;width:330px;height:60px;background:#14223B;border-radius:16px 16px 0 0"></div><p style="position:absolute;left:44px;top:420px;color:#E2C482;font:700 64px/1.1 C">A casa em comum</p><p style="position:absolute;left:44px;top:510px;color:#fff;font-size:30px;font-weight:600">Exemplo ilustrativo</p></div>
<div class="a" style="left:80px;right:80px;top:1030px;font-size:39px;line-height:1.33">Até à divisão, os dois podem usar a casa, desde que nenhum impeça o outro.</div>'''))
b.append(('c','''<div class="a" style="left:0;top:0;width:1080px;height:700px;overflow:hidden"><img src="eu2.jpg" style="width:1080px;margin-top:-60px"></div><div class="a" style="left:0;top:0;width:1080px;height:180px;background:linear-gradient(#14223Bcc,#14223B00)"></div>
<div class="a" style="left:80px;right:70px;top:740px"><h1 style="font-size:68px">Tinha direito a sair <span class="g">da casa em comum.</span></h1></div>
<div class="a" style="left:80px;right:80px;top:930px;background:#14223B;color:#fff;border-radius:14px;padding:24px 40px;display:flex;align-items:center;justify-content:space-between"><p style="font-size:34px;font-weight:600;line-height:1.25">Para receber<br>o guia, comente</p><p style="font:700 84px/1.15 C;letter-spacing:-1px;color:#E2C482">CONSULTA</p></div>
<div class="a" style="left:80px;right:80px;top:1140px;font-size:27px;line-height:1.3">Caso ilustrativo, com nomes fictícios.<br>Informação geral. Não dispensa a análise do caso por um advogado.</div>'''))
for i,(c,h) in enumerate(b,1):
    x=fr(B,i,7)
    if i==7:x=x.replace('<div class="t">','<div class="t" style="color:#fff">')
    OUT[f'2000-carrossel-{i}']=(c,h+x)
D='/home/claude/mcg-imagens/2026-12-29/';os.makedirs(D,exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':1080,'height':1350})
    for k,(c,h) in OUT.items():
        open('t.html','w').write(f'<meta charset=utf8><style>{css}</style><body class="{c}">{h}');g.goto('file://'+os.getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(150);g.screenshot(path=D+k+'.jpg',type='jpeg',quality=92)
    br.close()
ks=list(OUT);s=Image.new('RGB',(5*436+10,3*545+10),'#999')
for i,k in enumerate(ks):s.paste(Image.open(D+k+'.jpg').resize((426,533)),(10+i%5*436,10+i//5*545))
s.save('folha.jpg',quality=88)
