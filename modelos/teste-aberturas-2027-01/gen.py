# Uso: python3 gen.py [índices]. Gera 15 carrosséis de 6 diapositivos e folhas de contacto.
import sys,os
from dados import *
from playwright.sync_api import sync_playwright
from PIL import Image
AQ=os.getcwd();R=os.path.abspath('../..')
ids=[int(x) for x in sys.argv[1:]] or range(len(P))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1350})
    for j in ids:
        dia,slug,ab,area,pal,fd,cp,meio,fe,*_=P[j][0]
        S=[(fd,capa(pal=pal,**cp))]+meio+[('n',fecho(*fe,pal))]
        os.makedirs(f'{R}/{dia}',exist_ok=True);f=Image.new('RGB',(6*370,460),'#999')
        for i,(c,h) in enumerate(S,1):
            open('t.html','w').write(f'<!doctype html><meta charset=utf8><style>{css}</style><body class="{c}">{h}{topo(area,i)}');g.goto(f'file://{AQ}/t.html');g.evaluate('document.fonts.ready')
            g.evaluate('''()=>{let m=document.querySelector('.m');if(!m)return;let u=()=>[...m.children].reduce((s,x)=>s+x.getBoundingClientRect().height,0);for(let k=1;k<=2;k+=.05){document.body.style.setProperty('--g',k);if(m.clientHeight-u()<100){document.body.style.setProperty('--g',Math.max(1,k-.05));break}}}''')
            e=g.evaluate('''()=>{let m=document.querySelector('.m'),o=[];if(m){let k=[...m.children],u=k.reduce((s,x)=>s+x.getBoundingClientRect().height,0);if(u>m.clientHeight-30)o.push('alto '+Math.round(u)+'/'+m.clientHeight)}
            document.querySelectorAll('h1,p,span,b,div').forEach(x=>{if(x.scrollWidth>x.clientWidth+3&&x.clientWidth>0&&getComputedStyle(x).display!='inline'&&!x.querySelector('svg,img'))o.push('largo '+x.textContent.slice(0,30))});return [...new Set(o)].slice(0,4)}''')
            if e:print(j,slug,i,e)
            q=f'{R}/{dia}/1230-carrossel-{i}.jpg';g.screenshot(path=q,type='jpeg',quality=93)
            f.paste(Image.open(q).resize((360,450)),((i-1)*370+5,5))
        f.save(f'/tmp/w/f{j}.jpg',quality=88)
    b.close()
