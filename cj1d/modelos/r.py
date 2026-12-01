from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n,w,h in (('capa',1080,1350),('interior',1080,1350),('story',1080,1920),('cover',1640,1024)):
        pg=b.new_page(viewport={'width':w,'height':h}); pg.goto(f'file:///tmp/lay2/{n}.html'); pg.wait_for_timeout(700); pg.screenshot(path=f'{n}.jpg',type='jpeg',quality=92)
    b.close()
H=1000; ims=[Image.open(f'{n}.jpg') for n in ('capa','interior','story')]
ims=[i.resize((int(i.width*H/i.height),H)) for i in ims]
W=sum(i.width for i in ims)+160; out=Image.new('RGB',(W,H+80),'#e9e4d8'); x=40
for i in ims: out.paste(i,(x,40)); x+=i.width+40
out.save('layout-cj1d-v2.jpg',quality=90)
