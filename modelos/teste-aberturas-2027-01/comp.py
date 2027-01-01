# Componentes do teste de aberturas (11 jan. a 1 fev. 2027), a partir de modelos/estilo-mcg/gen.py.
import re,math
F='node_modules/@fontsource/'
ff=''.join(f"@font-face{{font-family:C;font-weight:{w};font-style:{s};src:url({F}libre-caslon-text/files/libre-caslon-text-latin-{w}-{s}.woff2)}}" for w,s in((400,'normal'),(700,'normal'),(400,'italic')))+''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({F}public-sans/files/public-sans-latin-{w}-normal.woff2)}}" for w in(400,600,800))
css=ff+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;font-size:40px;line-height:1.34}
.n{background:#14223B;color:#fff}.c{background:#F7F3E9;color:#14223B}.o{background:#E2C482;color:#14223B}.w{background:#fff;color:#14223B}
.a{position:absolute}h1{font-family:C;font-weight:700;letter-spacing:-2px;line-height:1.06}.g{color:#E2C482}.c .g,.w .g,.o .g,.p .g{color:#8C6518}.o .g{color:#14223B;text-decoration:underline;text-decoration-color:#B3372F;text-decoration-thickness:7px;text-underline-offset:10px}
.t,.f{position:absolute;left:80px;right:80px;display:flex;justify-content:space-between;font-size:27px;font-weight:600}.t{top:66px}.f{bottom:58px}
.lei{font-size:27px;font-weight:600;border:2px solid currentColor;border-radius:40px;padding:9px 24px;display:inline-block;margin-top:22px}
.m{position:absolute;left:80px;right:80px;top:150px;bottom:128px;display:flex;flex-direction:column;justify-content:space-between}
.p{background:#fff;color:#14223B;box-shadow:0 22px 60px #0004}body{--g:1}.ei{font-size:27px;color:#5b6473;font-weight:400}.r{color:#B3372F}'''
au=lambda s,c='g':re.sub(r'\*(.+?)\*',rf'<span class="{c}">\1</span>',s).replace('|','<br>')
def topo(area,i,n=6):return f'<div class="t"><span>{area}</span><span>{i}/{n}</span></div><div class="f"><span>Miguel Costa Gomes, Advogado</span><span>@mcg.advogado</span></div>'
def corpo(h,comp,txt,lei='',s=88):
    return f'<div class="m"><h1 style="font-size:{s}px">{au(h)}</h1><div>{comp}</div><div><p>{txt}</p>'+(f'<span class="lei">{lei}</span>' if lei else '')+'</div></div>'
nm=lambda k,c='#B3372F':f'<b style="display:inline-flex;width:56px;height:56px;border-radius:50%;background:{c};color:#fff;align-items:center;justify-content:center;font-size:32px;flex:none">{k}</b>'
def ov():return '<svg style="position:absolute;left:-26px;top:-16px;width:calc(100% + 52px);height:calc(100% + 32px)" viewBox="0 0 440 110" preserveAspectRatio="none"><path d="M20 60C40 8 400 0 420 50S210 112 90 96 8 60 60 30" fill="none" stroke="#B3372F" stroke-width="6" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
def doc(tit,rows,rot=-2,fs=36):
    """linhas (rótulo, valor); valor começado por ! fica assinalado; '' é linha por preencher"""
    o=''
    for a,b in rows:
        if b=='':v='<i style="display:block;height:18px;background:#dfe3e8;width:78%"></i>'
        elif b[0]=='!':v=f'<b style="position:relative;display:inline-block">{b[1:]}{ov()}</b>'
        else:v=f'<b>{b}</b>'
        o+=f'<span style="color:#5b6473">{a}</span><div>{v}</div>'
    return f'<div class="p" style="margin:0 16px;padding:calc(36px*var(--g)) 48px calc(40px*var(--g));transform:rotate({rot}deg);font-size:{fs}px"><div style="border-bottom:4px solid #14223B;padding-bottom:14px;display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:42px">{tit}</b><span class="ei">Exemplo ilustrativo</span></div><div style="display:grid;grid-template-columns:270px 1fr;row-gap:calc(36px*var(--g));margin-top:calc(34px*var(--g));align-items:center">{o}</div></div>'
def lados(a,b,ic=('✓','✕')):
    """duas colunas: (título, [pontos], conclusão)"""
    def col(x,bom,i):
        bg='#14223B' if bom else '#B3372F'
        return f'<div class="p" style="border-radius:16px;overflow:hidden;display:flex;flex-direction:column"><div style="background:{bg};color:#fff;padding:20px 28px;font-weight:800;font-size:38px;display:flex;justify-content:space-between;align-items:center;min-height:110px;line-height:1.15">{x[0]}<span style="font-size:44px">{i}</span></div><div style="padding:calc(20px*var(--g)) 28px;font-size:calc(31px + 3px*var(--g));line-height:1.3;flex:1">'+''.join(f'<p style="padding:calc(12px*var(--g)) 0;border-bottom:2px solid #e6e0d2">{y}</p>' for y in x[1])+f'</div><div style="padding:0 28px 28px;font-size:34px;line-height:1.28;font-weight:800">{x[2]}</div></div>'
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:28px">{col(a,1,ic[0])}{col(b,0,ic[1])}</div>'
def passos(L,cor='#E2C482',tx='#14223B'):
    """linha vertical"""
    return '<div style="position:relative">'+f'<i class="a" style="left:40px;top:40px;bottom:60px;width:6px;background:{cor}"></i>'+''.join(f'<div style="position:relative;display:flex;gap:34px;padding-bottom:calc(30px*var(--g));align-items:flex-start"><b style="flex:none;width:86px;height:86px;border-radius:50%;background:{cor};color:{tx};display:flex;align-items:center;justify-content:center;font:700 44px C">{i}</b><div style="padding-top:4px"><b style="font-size:42px">{a}</b><p style="font-size:35px;line-height:1.3">{b}</p></div></div>' for i,(a,b) in enumerate(L,1))+'</div>'
def cal(n,ini=0,uteis=False,cols=7,fim=True,sem=None):
    """n quadrados contados (uteis: só os dias de semana contam)"""
    o='';k=0;d=0
    if uteis:o+=''.join(f'<b style="text-align:center;font-size:30px">{x}</b>' for x in 'STQQSSD')
    while k<n:
        fds=uteis and d%7>4
        if not fds:k+=1
        ult=k==n and fim
        st='background:#B3372F;color:#fff' if ult else ('background:#c9ced6;color:#5b6473' if fds else 'background:#fff;color:#14223B')
        o+=f'<div style="height:calc({112 if n>20 else 124}px*var(--g));border-radius:12px;display:flex;align-items:center;justify-content:center;font:700 46px C;{st}">{"" if fds else k}</div>';d+=1
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:14px">{o}</div>'
def talao(tit,L,tot=None,rot=2):
    o=''.join(f'<div style="display:flex;justify-content:space-between;gap:20px;border-bottom:2px dashed #b9bec7;padding:calc(14px*var(--g)) 0"><span>{a}</span><b class="{"r" if b.startswith("!") else ""}">{b.strip("!")}</b></div>' for a,b in L)
    t=f'<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:22px"><b>{tot[0]}</b><span style="font:700 76px/1 C">{tot[1]}</span></div>' if tot else ''
    return f'<div class="p" style="margin:0 70px;padding:34px 50px 34px;transform:rotate({rot}deg);font-size:38px"><p style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8px"><b>{tit}</b><span class="ei">Exemplo ilustrativo</span></p>{o}{t}</div>'
def msg(quem,tx,resp=None):
    b=lambda t,me:f'<div style="max-width:86%;{"margin-left:auto;background:#E2C482;border-radius:34px 34px 6px 34px" if me else "background:#fff;border-radius:34px 34px 34px 6px"};color:#14223B;padding:calc(28px*var(--g)) 36px;font-size:calc(32px + 4px*var(--g));line-height:1.34;margin-top:24px;box-shadow:0 12px 30px #0002">{t}</div>'
    return f'<div style="border:3px solid #E2C482;border-radius:44px;padding:calc(30px*var(--g)) 34px calc(38px*var(--g));background:#1d2f50"><p style="display:flex;justify-content:space-between;align-items:baseline;color:#fff"><b style="font-size:34px">{quem}</b><span style="font-size:27px;color:#c9ced6">Exemplo ilustrativo</span></p>{b(tx,1)}{b(resp,0) if resp else ""}</div>'
def pasta(tit,L):
    o=''.join(f'<div style="display:flex;gap:24px;align-items:center;padding:calc(17px*var(--g)) 0;border-bottom:2px solid #8C651855;line-height:1.2"><svg width="50" height="50" viewBox="0 0 50 50" style="flex:none"><rect x="3" y="3" width="44" height="44" rx="7" fill="#fff" stroke="#14223B" stroke-width="4"/><path d="M13 26l9 9 16-20" fill="none" stroke="#B3372F" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg><div>{x}</div></div>' for x in L)
    return f'<div><div style="display:inline-block;background:#E2C482;color:#14223B;font-weight:800;font-size:36px;padding:18px 44px;border-radius:18px 46px 0 0">{tit}</div><div style="background:#E2C482;color:#14223B;border-radius:0 18px 18px 18px;padding:18px 44px 26px;font-size:38px;box-shadow:0 20px 50px #0003">{o}</div></div>'
def barras(L,mx):
    return '<div>'+''.join(f'<div style="margin-bottom:calc(34px*var(--g))"><p style="font-size:36px;font-weight:600;margin-bottom:10px">{a}</p><div style="display:flex;align-items:center;gap:24px"><i style="height:calc(96px*var(--g));border-radius:0 14px 14px 0;background:{c};width:{int(v/mx*640)}px;flex:none"></i><b style="font:700 62px/1 C;white-space:nowrap">{t}</b></div></div>' for a,v,t,c in L)+'</div>'
def linha(L,marc=-1):
    n=len(L);o='';H=300 if n==2 else 170 if n==4 else 200
    for i,(a,b) in enumerate(L):
        c='#B3372F' if i==marc else '#E2C482';k='#fff' if i==marc else '#14223B'
        o+=f'<div style="text-align:center;position:relative"><div style="margin:0 auto 24px;min-width:{H}px;width:max-content;height:{H}px;padding:0 24px;border-radius:{H//2}px;background:{c};color:{k};display:flex;align-items:center;justify-content:center;font:700 {58 if len(a)<5 else 36 if n>2 else 58}px/1 C">{a}</div><p style="font-size:34px;line-height:1.25">{b}</p></div>'
    return f'<div style="position:relative"><i class="a" style="left:12%;right:12%;top:{H//2-3}px;height:6px;background:#8C6518"></i><div style="position:relative;display:grid;grid-template-columns:repeat({n},1fr);gap:22px">{o}</div></div>'
def soma(a,b,c):
    bx=lambda t,bg,k:f'<div style="background:{bg};color:{k};border-radius:18px;padding:calc(28px*var(--g)) 38px;font-size:38px;line-height:1.3">{t}</div>'
    s=lambda x:f'<div style="text-align:center;font:700 74px/1.15 C">{x}</div>'
    return bx(a,'#fff','#14223B')+s('+')+bx(b,'#fff','#14223B')+s('=')+bx(c,'#B3372F','#fff')
def capa(img,tit,sub,pal,modo='T',s=112,pos='50% 50%',zoom=1,h=760,org='50% 50%'):
    et=f'<div style="display:inline-block;background:#E2C482;color:#14223B;font-weight:800;font-size:30px;padding:14px 26px;border-radius:8px">Com guia: comente {pal}</div>'
    im=lambda st:f'<div class="a" style="overflow:hidden;{st}"><img src="../../fotos/{img}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};transform:scale({zoom});transform-origin:{org}"></div>'
    T=f'<h1 style="font-size:{s}px">{au(tit)}</h1><p style="margin-top:22px;font-size:42px;font-weight:600">{sub}</p>'
    if modo=='T':return im('inset:0')+'<div class="a" style="inset:0;background:linear-gradient(#14223Bfa 0,#14223Bee 27%,#14223B88 41%,#14223B00 54%,#14223B00 76%,#14223Bf5 94%)"></div>'+f'<div class="a" style="left:80px;right:60px;top:145px">{T}</div><div class="a" style="left:80px;bottom:126px">{et}</div>'
    if modo=='B':return im('inset:0')+'<div class="a" style="inset:0;background:linear-gradient(#14223Bdd 0,#14223B00 14%,#14223B00 42%,#14223Bdd 62%,#14223B 78%)"></div>'+f'<div class="a" style="left:80px;right:60px;bottom:130px">{T}<div style="margin-top:28px">{et}</div></div>'
    return im(f'left:0;right:0;bottom:0;height:{h}px')+f'<div class="a" style="left:0;right:0;bottom:0;height:190px;background:linear-gradient(#14223B00,#14223Bf2)"></div><div class="a" style="left:80px;right:60px;top:145px">{T}</div><div class="a" style="left:80px;bottom:126px">{et}</div><style>.f{{color:#fff}}</style>'
def fecho(k,tit,pal,caso=True):
    cx=lambda w:f'<div style="background:#E2C482;color:#14223B;border-radius:14px;padding:26px 38px;width:{w}px"><p style="font-size:34px;font-weight:600">Para receber o guia, comente</p><p style="font:700 {78 if len(pal)<10 else 66 if w>700 else 58}px/1.2 C;letter-spacing:-1px">{pal}</p>'+('<p style="font-size:29px;font-weight:600;line-height:1.3;margin-top:6px">Basta a palavra, sem contar o seu caso.</p>' if caso else '')+'</div>'
    av='<div class="a" style="left:80px;right:80px;bottom:108px;font-size:27px">Informação geral. Não dispensa a análise do caso por um advogado.</div>'
    if k==0:return '<style>body{background:#08080a!important}</style><img class="a" src="../../fotos/miguel-cover.jpg" style="width:1080px;left:36px;top:50px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 12%)"><div class="a" style="inset:0;background:linear-gradient(transparent 72%,#0b0f18 95%)"></div>'+f'<div class="a" style="left:80px;top:160px;width:620px"><h1 style="font-size:74px">{au(tit)}</h1></div><div class="a" style="left:80px;bottom:172px">{cx(640)}</div>'+av
    ft=('miguel-oficial-secretaria.jpg','miguel-oficial-retrato.jpg')[k-1]
    return f'<div class="a" style="right:80px;top:150px;width:{430 if k==2 else 920}px;height:{690 if k==2 else 500}px;overflow:hidden;border-radius:16px"><img src="../../fotos/{ft}" style="width:100%;height:100%;object-fit:cover;object-position:50% {"20" if k==2 else "22"}%"></div>'+(f'<div class="a" style="left:80px;top:160px;width:470px"><h1 style="font-size:70px">{au(tit)}</h1></div><div class="a" style="left:80px;right:80px;bottom:190px">{cx(920)}</div>' if k==2 else f'<div class="a" style="left:80px;right:60px;top:690px"><h1 style="font-size:80px">{au(tit)}</h1></div><div class="a" style="left:80px;bottom:172px">{cx(920)}</div>')+av
