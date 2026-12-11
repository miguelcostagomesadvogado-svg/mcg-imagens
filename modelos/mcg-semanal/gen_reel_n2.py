"""Reel do MCG Semanal n.º 2: fotografia do tema em movimento lento de câmara (dois planos da mesma fotografia: uma senhora no carro, de mão na cabeça), gancho, botão Seguir e apelo final aos comentários."""
import os, sys, subprocess, numpy as np
from PIL import Image, ImageEnhance, ImageDraw
REPO=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
sys.path.insert(0, REPO+'/reels/kit'); sys.path.insert(0, REPO+'/modelos/reel-auto')
import marca, hook
W,H,FPS,DUR=1080,1920,30,15.0
T=os.path.dirname(os.path.abspath(__file__))
def abrir(nome,brilho=1.12):
    im=Image.open(REPO+'/fotos/'+nome).convert('RGB')
    im=ImageEnhance.Brightness(im).enhance(brilho); return ImageEnhance.Contrast(im).enhance(1.05)
FOTOS=[abrir('semanal-n2-reel-mulher-carro-mao-cabeca.jpg')]
# camadas
hook.TOPO=330
linhas,gaps,fundo=hook.desenhar('O que mudou na lei esta semana? Veja o resumo completo na legenda', 6, 62, 76, 'MCG SEMANAL · N.º 2', T+'/gancho.png')
print('gancho',linhas,gaps,fundo)
marca.seguir(T+'/seguir.png')
marca.comentarios('Aceitava a primeira proposta da seguradora? Sim ou não.', T+'/fecho.png', topo=330, fundo_max=700)
gancho=Image.open(T+'/gancho.png'); seguir=Image.open(T+'/seguir.png'); fecho=Image.open(T+'/fecho.png')
# sombra no topo e na base para leitura
grad=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(grad)
for y in range(0,420): gd.line((0,y,W,y),fill=(8,20,44,int(150*(1-y/420))))
for y in range(1500,H): gd.line((0,y,W,y),fill=(8,20,44,int(170*((y-1500)/420))))
def ease(t): return t*t*(3-2*t)
def frame(src,cx,cy,z):
    SW,SH=src.size
    # z=1 -> enquadramento que cobre o ecrã; (cx,cy) centro em fração da imagem
    sc=max(W/SW,H/SH)*z; cw,ch=W/sc,H/sc
    x0=min(max(cx*SW-cw/2,0),SW-cw); y0=min(max(cy*SH-ch/2,0),SH-ch)
    return src.transform((W,H),Image.AFFINE,(1/sc,0,x0,0,1/sc,y0),resample=Image.BICUBIC)
out=T+'/base.mp4'
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','23','-pix_fmt','yuv420p','-r',str(FPS),'-movflags','+faststart',out],stdin=subprocess.PIPE)
N=int(DUR*FPS); CUT=int(7.0*FPS)
for i in range(N):
    t=i/FPS
    if i<CUT:
        u=i/CUT; im=frame(FOTOS[0], float(os.environ.get('X1','0.50'))+0.04*u, 0.45, 1.02+0.14*u)          # plano 1: a senhora no carro, aproxima-se devagar
    else:
        u=(i-CUT)/(N-CUT); im=frame(FOTOS[0], 0.47-0.03*u, 0.43, 1.30+0.12*u)   # plano 2: mais perto do rosto e da mão na cabeça
    im=im.convert('RGBA'); im.alpha_composite(grad)
    if t<12.0:
        a=min(1.0,max(0.0,(t-0.15)/0.35))*min(1.0,max(0.0,(12.0-t)/0.25))
        g=gancho.copy(); g.putalpha(g.split()[3].point(lambda v:int(v*a))); im.alpha_composite(g)
    else:
        a=min(1.0,(t-12.0)/0.3); g=fecho.copy(); g.putalpha(g.split()[3].point(lambda v:int(v*a))); im.alpha_composite(g)
    im.alpha_composite(seguir)
    p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close(); p.wait(); print('base', p.returncode)
