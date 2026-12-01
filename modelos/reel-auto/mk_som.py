# Cria som_auto.png: etiqueta pequena «Ligue o som» (navy/dourado) no canto superior direito, a partir do som10.png
from PIL import Image, ImageDraw, ImageFont
import os
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'reels', 'kit')
src = Image.open(os.path.join(K, 'som10.png')).convert('RGBA')
spk = src.crop((975, 222, 1036, 280))          # altifalante dourado
px = spk.load()
for yy in range(spk.height):
    for xx in range(spk.width):
        r, g, b, a = px[xx, yy]
        if not (r > 120 and r > b + 40):         # fica só o dourado
            px[xx, yy] = (0, 0, 0, 0)
NAVY = (14, 32, 64, 225); GOLD = (201, 162, 77, 255)
f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 29)
txt = 'Ligue o som'
d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
tw = d0.textlength(txt, font=f)
x1, y0, y1 = 1041, 219, 282
x0 = int(x1 - (28 + tw + 14 + spk.width + 10))
im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.rounded_rectangle((x0, y0, x1, y1), radius=31, fill=NAVY, outline=GOLD, width=3)
d.text((x0 + 28, 238), txt, font=f, fill=(255, 255, 255, 255))
im.alpha_composite(spk, (int(x0 + 28 + tw + 14), 222))
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'som_auto.png'))
im.crop((x0 - 5, y0 - 5, x1 + 5, y1 + 5)).save('/tmp/som_auto_crop.png')
print('ok', x0)
