from playwright.sync_api import sync_playwright
from PIL import Image
import os
F='node_modules/@fontsource/'
ff=''.join(f"@font-face{{font-family:C;font-weight:{w};font-style:{s};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-{s}.woff2)}}" for w,s in((400,'normal'),(700,'normal'),(400,'italic')))+''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in(400,600,800))
css=ff+'''*{box-sizing:border-box;margin:0;hyphens:none}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:42px;line-height:1.36}
.n{background:#14223B;color:#fff}.c{background:#F7F3E9;color:#14223B}.o{background:#E2C482;color:#14223B}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.07}.g{color:#E2C482}.c .g,.o .g{color:#8C6518}
.t{position:absolute;left:80px;right:80px;top:66px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.f{position:absolute;left:80px;right:80px;bottom:58px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}
.lei{font-size:27px;font-weight:600;border:2px solid currentColor;border-radius:40px;padding:9px 24px;display:inline-block}
.tag{background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px;display:inline-block}.c .tag,.o .tag{background:#14223B;color:#E2C482}
.ex{font-size:27px;color:#5b6473;font-weight:400}'''
def fr(area,i=None,n=None):
    return f'<div class="t"><span>{area}</span><span>{f"{i}/{n}" if i else ""}</span></div><div class="f"><span>Miguel Costa Gomes, Advogado</span><span>@mcg.advogado</span></div>'
def fim(area,i,n,img,tit,pal,extra='',w=1080,l=36,tp=50):
    return ('n" style="background:#08080a',f'''<img class="a" src="{img}" style="width:{w}px;left:{l}px;top:{tp}px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%)"><div class="a" style="inset:0;background:linear-gradient(90deg,#08080aee 0,#08080a99 38%,#08080a00 62%),linear-gradient(transparent 72%,#0b0f18 96%)"></div>
<div class="a" style="left:80px;top:170px;width:540px"><h1 style="font-size:66px">{tit}</h1></div>
<div class="a" style="left:80px;bottom:{208 if extra else 178}px;background:#E2C482;color:#14223B;border-radius:14px;padding:28px 40px;width:640px"><p style="font-size:34px;font-weight:600">Para receber o guia, comente</p><p style="font:700 80px/1.15 C;letter-spacing:-1px">{pal}</p><p style="font-size:29px;font-weight:600;line-height:1.3;margin-top:8px">Basta a palavra, sem contar o seu caso.</p></div><div class="a" style="left:80px;right:80px;bottom:112px;font-size:27px;line-height:1.3">{extra}Informação geral. Não dispensa a análise do caso por um advogado.</div>'''+fr(area,i,n))
P={}
# ---------- 10h30 PODE OU NÃO PODE ----------
def bed(x,ok=True):
    col='#8C6518' if ok else '#b9bec7'
    s=f'<g transform="translate({x},0)"><rect x="0" y="10" width="14" height="92" rx="5" fill="{col}"/><rect x="14" y="52" width="150" height="34" rx="8" fill="{col}"/><rect x="24" y="34" width="44" height="20" rx="8" fill="{col}"/><rect x="150" y="60" width="12" height="42" rx="4" fill="{col}"/>'
    if not ok: s+='<path d="M30 6L140 108M140 6L30 108" stroke="#B3372F" stroke-width="12" stroke-linecap="round"/>'
    return s+'</g>'
P['1030-imagem']=[('c',f'''<div class="a" style="left:80px;right:80px;top:132px"><h1 style="font-size:66px">Vivo numa casa arrendada. Posso receber <span class="g">hóspedes no quarto vago?</span></h1></div>
<img class="a" src="cama.jpg" style="left:80px;top:440px;width:420px;height:540px;object-fit:cover;object-position:50% 8%;border-radius:10px">
<div class="a" style="left:540px;right:80px;top:432px"><h1 style="font-size:124px;line-height:1">PODE,</h1><p style="font-size:42px;font-weight:800;line-height:1.2;margin-top:8px">se o contrato não o proibir.</p>
<svg width="460" height="260" viewBox="0 0 400 250" style="margin-top:36px;background:#fff;border-radius:14px">{''.join('<g transform="translate(%d,%d)">%s</g>'%(24+(k%2)*190,12+(k//2)*122,bed(0,k<3)) for k in range(4))}</svg></div>
<div class="a" style="left:80px;right:80px;top:996px;font-size:35px;line-height:1.28">Na casa arrendada para habitação, o inquilino pode ter até três hóspedes. A não ser que o contrato diga o contrário.</div>
<div class="a" style="left:80px;bottom:118px"><span class="tag">Com guia: comente CONSULTA</span></div><div class="a" style="right:80px;bottom:122px"><span class="lei">Código Civil</span></div>'''+fr('Pode ou não pode?'))]
# ---------- 12h30 CARROSSEL A ----------
A='Heranças';N=7
G='<div class="a" style="inset:0;background:linear-gradient(#14223B 0,#14223Bf5 30%,#14223B88 42%,#14223B00 54%,#14223B00 80%,#14223Bf2)"></div>'
ln=lambda a,b,red=False:f'<div style="display:flex;justify-content:space-between;border-bottom:2px dashed #b9bec7;padding:13px 0;position:relative"><span>{a}</span><b>{b}</b>{"<i style=\'position:absolute;left:-14px;right:-14px;top:6px;bottom:6px;background:#B3372F;border-radius:6px\'></i>" if red else ""}</div>'
c1=('n',f'<img class="a" src="extrato.jpg" style="height:960px;left:-110px;bottom:0">'+G+f'''<div class="a" style="left:80px;top:140px;right:60px"><h1 style="font-size:104px">O irmão <span class="g">escondeu dinheiro</span> da herança?</h1><p style="margin-top:22px;font-size:44px;font-weight:600">O que diz a lei.</p></div><div class="a" style="left:80px;bottom:128px"><span class="tag">Com guia: comente EMIGRANTE</span></div>'''+fr(A,1,N))
c2=('c',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:92px">«Não havia mais nada.» <span class="g">Havia uma conta.</span></h1></div>
<div class="a" style="left:120px;width:840px;top:470px;background:#fff;transform:rotate(-2.5deg);box-shadow:0 24px 70px #14223b44;padding:36px 54px 30px;font-size:38px"><div style="border-bottom:4px solid #14223B;padding-bottom:12px;display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:42px">Lista dos bens</b><span class="ex">Exemplo ilustrativo</span></div>{ln('Casa da família','1')}{ln('Terreno','1')}{ln('Conta bancária','1',True)}{ln('Automóvel','1')}</div>
<div class="a" style="left:80px;right:80px;top:960px;font-size:40px;line-height:1.34">A Fátima vive fora. O irmão tratou de tudo e entregou a lista dos bens do pai. <b>Faltava lá uma conta.</b></div>'''+fr(A,2,N))
c3=('o',f'''<div class="a" style="left:80px;top:150px;font-size:40px;font-weight:800">Muita gente pensa:</div><div class="a" style="left:60px;top:150px;font:700 420px/1 C;color:#14223B22">“</div>
<div class="a" style="left:80px;right:80px;top:300px"><h1 style="font-size:98px;font-style:normal">«Se ele já gastou o dinheiro, não há nada a fazer.»</h1></div>
<div class="a" style="left:80px;right:80px;top:900px;display:flex;align-items:center;gap:36px"><h1 style="font-size:230px;line-height:1">Há.</h1><p style="font-size:42px;line-height:1.3;font-weight:600">A lei tem um nome para isto: sonegação de bens.</p></div>'''+fr(A,3,N))
pie='''<svg class="a" style="left:80px;top:500px" width="920" height="430" viewBox="0 0 920 430"><circle cx="215" cy="215" r="195" fill="#E2C482"/><path d="M215 215V20A195 195 0 0 1 215 410Z" fill="#F7F3E9"/><path d="M215 20V410" stroke="#14223B" stroke-width="6"/><path d="M250 100L370 330M370 100L250 330" stroke="#B3372F" stroke-width="16" stroke-linecap="round"/><g font-family="P" font-weight="800" font-size="34" text-anchor="middle"><text x="115" y="225" fill="#14223B">Fátima</text></g><path d="M440 215h90" stroke="#E2C482" stroke-width="8" stroke-linecap="round"/><path d="M515 195l24 20-24 20" fill="none" stroke="#E2C482" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><g fill="#fff" font-family="P" font-size="36"><text x="570" y="150" font-weight="800" fill="#E2C482">A conta escondida</text><text x="570" y="212">A parte do irmão</text><text x="570" y="260">nesse dinheiro</text><text x="570" y="308" font-weight="800">passa para ela.</text></g></svg>'''
c4=('n',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:98px">Quem esconde <span class="g">perde a sua parte</span> nesses bens.</h1></div>{pie}
<div class="a" style="left:80px;right:80px;top:970px;font-size:38px;line-height:1.34">O herdeiro que esconde de propósito bens da herança perde, a favor dos outros herdeiros, o direito que teria sobre eles.</div><div class="a" style="left:80px;bottom:126px"><span class="lei">Código Civil, art. 2096.º, n.º 1</span></div>'''+fr(A,4,N))
card=lambda t,s,x,red:f'<div style="background:{"#14223B;color:#fff" if red else "#fff"};border-radius:16px;padding:40px 36px;height:440px"><p style="font:700 66px/1.1 C;{"color:#E2C482" if red else ""}">{t}</p><p style="font-size:36px;line-height:1.3;margin-top:24px">{s}</p><p style="font-size:36px;line-height:1.3;margin-top:24px;font-weight:800">{x}</p></div>'
c5=('c',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:100px">Atenção. Esquecer <span class="g">não é esconder.</span></h1></div>
<div class="a" style="left:80px;right:80px;top:470px;display:grid;grid-template-columns:1fr 1fr;gap:24px">{card('Esqueceu','Um bem que ficou fora da lista por lapso.','Junta-se à lista.',False)}{card('Escondeu','Sabia que o bem existia e calou-se.','Perde a parte nesse bem.',True)}</div>
<div class="a" style="left:80px;right:80px;top:960px;font-size:40px;line-height:1.34">É preciso mostrar que foi de propósito. <b>E isso <span style="white-space:nowrap">faz-se</span> com papéis.</b></div>'''+fr(A,5,N))
mv=lambda d,t,v,r=False:f'<div style="display:grid;grid-template-columns:150px 1fr auto;padding:13px 0;border-bottom:2px dashed #b9bec7;align-items:center;position:relative"><span style="color:#5b6473">{d}</span><span>{t}</span><b>{v}</b>{"<i style=\'position:absolute;left:-16px;right:-16px;top:3px;bottom:3px;border:5px solid #B3372F;border-radius:40px\'></i>" if r else ""}</div>'
c6=('n',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:100px">A prova está <span class="g">nos papéis.</span></h1></div>
<div class="a" style="left:130px;width:820px;top:400px;background:#fff;color:#14223B;padding:32px 50px 28px;transform:rotate(2deg);box-shadow:0 26px 70px #0007;font-size:36px"><p style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px"><b style="font-size:40px">Extrato da conta</b><span class="ex">Exemplo ilustrativo</span></p>{mv('Dia 3','Data do óbito','')}{mv('Dia 4','Levantamento','− €',True)}{mv('Dia 6','Levantamento','− €',True)}{mv('Dia 30','Saldo','0 €')}</div>
<div class="a" style="left:80px;right:80px;top:880px;font-size:37px;line-height:1.34">Extratos da data do óbito, levantamentos dos dias seguintes, a lista entregue nas Finanças, mensagens.<br><b class="g">Peça-os por escrito e guarde as respostas.</b></div>'''+fr(A,6,N))
c7=fim(A,7,N,'eu.jpg','A Fátima tinha direito a saber <span class="g">tudo o que havia.</span>','EMIGRANTE','Caso ilustrativo, com nome fictício.<br>')
P['1230-carrossel']=[c1,c2,c3,c4,c5,c6,c7]
# ---------- 18h00 O ADVOGADO COMENTA ----------
dia='''<svg width="440" height="420" viewBox="0 0 440 420"><path d="M110 150L220 300" stroke="#fff" stroke-opacity=".35" stroke-width="6" stroke-dasharray="4 16" stroke-linecap="round"/><path d="M330 150L220 300" stroke="#E2C482" stroke-width="9" stroke-linecap="round"/><circle cx="110" cy="90" r="62" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="5" stroke-dasharray="10 12"/><circle cx="330" cy="90" r="64" fill="#E2C482"/><circle cx="220" cy="330" r="50" fill="#F7F3E9"/><g font-family="P" font-weight="800" font-size="30" text-anchor="middle"><text x="110" y="100" fill="#fff" fill-opacity=".6">Morreu</text><text x="330" y="100" fill="#14223B">Decide</text><text x="220" y="340" fill="#14223B">Filho</text></g></svg>'''
P['1800-imagem']=[('n',f'''<div class="a" style="left:80px;right:60px;top:132px"><h1 style="font-size:74px">Quando um dos pais morre, as decisões sobre o filho <span class="g">ficam com o outro.</span></h1></div>
<img class="a" src="pai.jpg" style="left:80px;top:520px;width:460px;height:420px;object-fit:cover;object-position:62% 30%;border-radius:10px"><div class="a" style="left:560px;top:520px">{dia}</div>
<div class="a" style="left:80px;right:80px;top:968px;font-size:36px;line-height:1.32">Não passam para os avós. Se o outro também estiver impedido, é o tribunal que decide a quem confiar a criança.</div>
<div class="a" style="left:80px;bottom:118px"><span class="tag">Com guia: comente GUARDA</span></div><div class="a" style="right:80px;bottom:122px"><span class="lei">Código Civil</span></div>'''+fr('O Advogado comenta'))]
# ---------- 20h00 CARROSSEL B PATRIMÓNIO ----------
B='Património';M=6
b1=('c',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:94px">A casa é só dele. <span class="g">Pode vendê-la sem ela saber?</span></h1></div>
<div class="a" style="left:80px;top:560px;width:500px;height:610px;border:6px solid #E2C482;padding:14px;background:#fff"><img src="janela.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 0"></div>
<div class="a" style="left:630px;right:70px;top:610px;font-size:40px;line-height:1.34">A Cristina vive nesta casa há vinte anos. O nome dela não está na escritura.</div>
<div class="a" style="left:630px;top:1040px;width:380px"><span class="tag" style="line-height:1.25">Com guia: comente DIVÓRCIO</span></div>'''+fr(B,1,M))
b2=('o',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:92px">Soube pelo vizinho. Andavam a fotografar a casa.</h1></div>
<svg class="a" style="left:240px;top:560px" width="600" height="470" viewBox="0 0 600 470"><rect x="286" y="0" width="28" height="470" fill="#14223B"/><rect x="40" y="60" width="520" height="250" rx="14" fill="#14223B"/><text x="300" y="215" font-family="C" font-weight="700" font-size="96" fill="#F7F3E9" text-anchor="middle">Vende-se</text><circle cx="520" cy="70" r="62" fill="#F7F3E9" stroke="#14223B" stroke-width="6"/><text x="520" y="104" font-family="C" font-weight="700" font-size="96" fill="#8C6518" text-anchor="middle">?</text></svg>
<div class="a" style="left:80px;right:80px;top:1080px;font-size:40px;line-height:1.3;font-weight:600">Ele dizia: «A casa é minha, vendo-a quando quiser.»</div>'''+fr(B,2,M))
sig=lambda t,ok:f'<div style="flex:1"><div style="height:90px;border-bottom:4px solid #14223B;position:relative">{"<svg width=260 height=86 viewBox=\'0 0 260 86\'><path d=\'M10 60C40 10 60 80 90 40S130 20 150 55 200 30 250 44\' fill=none stroke=#14223B stroke-width=5 stroke-linecap=round /></svg>" if ok else "<i style=\'position:absolute;left:-10px;right:-10px;top:8px;bottom:-16px;border:6px solid #B3372F;border-radius:50px\'></i>"}</div><p style="font-size:30px;color:#5b6473;margin-top:10px">{t}</p></div>'
b3=('n',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:96px">Sem a assinatura dela, <span class="g">a casa não se vende.</span></h1></div>
<div class="a" style="left:130px;width:820px;top:520px;background:#fff;color:#14223B;padding:36px 52px 34px;transform:rotate(-2deg);box-shadow:0 26px 70px #0007;font-size:36px"><p style="display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:40px">Venda da casa</b><span class="ex">Exemplo ilustrativo</span></p><i style="display:block;height:16px;background:#dfe3e8;margin-top:26px"></i><i style="display:block;height:16px;background:#dfe3e8;margin-top:18px;width:70%"></i><div style="display:flex;gap:60px;margin-top:20px">{sig('O dono',True)}{sig('O cônjuge',False)}</div></div>
<div class="a" style="left:80px;right:80px;top:960px;font-size:38px;line-height:1.34">Entre casados, vender a casa onde a família vive precisa do acordo dos dois. Mesmo que só um seja o dono.</div><div class="a" style="left:80px;bottom:126px"><span class="lei">Código Civil</span></div>'''+fr(B,3,M))
b4=('c',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:96px">E se ele vender <span class="g">sem ela assinar?</span></h1></div>
<svg class="a" style="left:80px;top:500px" width="920" height="300" viewBox="0 0 920 300"><path d="M70 110H850" stroke="#14223B" stroke-width="8" stroke-linecap="round"/><path d="M460 110H850" stroke="#B3372F" stroke-width="14" stroke-linecap="round"/><circle cx="70" cy="110" r="30" fill="#14223B"/><circle cx="460" cy="110" r="30" fill="#8C6518"/><circle cx="850" cy="110" r="30" fill="#B3372F"/><g font-family="P" font-weight="800" font-size="34" fill="#14223B"><text x="40" y="200">A venda</text><text x="460" y="200" text-anchor="middle">Ela soube</text><text x="880" y="200" text-anchor="end" fill="#B3372F">Fim do prazo</text></g><text x="655" y="70" font-family="P" font-weight="600" font-size="30" fill="#B3372F" text-anchor="middle">para pedir a anulação</text></svg>
<div class="a" style="left:80px;right:80px;top:800px;font-size:40px;line-height:1.34">A venda pode ser anulada a pedido do cônjuge que não deu o acordo.<br><br><b>A lei dá um prazo curto, que conta desde o dia em que soube.</b></div>'''+fr(B,4,M))
ck=lambda k,t:f'<div style="display:flex;align-items:center;gap:28px;background:#1d2e4d;border-radius:14px;padding:26px 32px"><b style="font:700 70px/1 C;color:#E2C482;width:56px">{k}</b><span style="font-size:38px;line-height:1.25">{t}</span></div>'
b5=('n',f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:96px">Três papéis <span class="g">a ter à mão.</span></h1></div>
<div class="a" style="left:80px;right:80px;top:440px;display:grid;gap:20px">{ck(1,'Certidão de casamento')}{ck(2,'Certidão do registo predial da casa')}{ck(3,'Prova de que a família vive lá')}</div>
<div class="a" style="left:80px;right:80px;top:900px;font-size:38px;line-height:1.34">E o contrário também existe. Se a recusa em assinar for injusta, o tribunal pode autorizar a venda no lugar de quem recusa.</div>'''+fr(B,5,M))
b6=fim(B,6,M,'eu.jpg','Não era dona. Tinha direito a <span class="g">uma palavra sobre a casa.</span>','DIVÓRCIO','Caso ilustrativo, com nome fictício.<br>')
P['2000-carrossel']=[b1,b2,b3,b4,b5,b6]
os.makedirs('out',exist_ok=True);names=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1350})
    for k,sl in P.items():
        for i,(c,h) in enumerate(sl,1):
            nm=f'out/{k}.jpg' if len(sl)==1 else f'out/{k}-{i}.jpg'
            open('t.html','w').write(f'<meta charset=utf8><style>{css}</style><body class="{c}">{h}');g.goto('file://'+os.getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(150);g.screenshot(path=nm,type='jpeg',quality=92);names.append(nm)
    b.close()
W,H=432,540
s=Image.new('RGB',(W*5,H*3),'#999')
for i,f in enumerate(names):s.paste(Image.open(f).resize((W,H)),(i%5*W,i//5*H))
s.save('folha.jpg',quality=85);print(len(names))
