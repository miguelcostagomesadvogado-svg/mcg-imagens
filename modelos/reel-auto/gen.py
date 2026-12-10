"""Reel automático MCG (vídeo real de banco gratuito + caixa do gancho + música livre de direitos).

Uso: python3 modelos/reel-auto/gen.py peca.json
peca.json (exemplo em exemplo.json):
{
  "clips": [{"ficheiro": "videos/x.mp4", "inicio": 0.5, "dur": 5.5, "x": 0.5}, ...],   # 2 a 3 planos, cortes secos
  "gancho": "Texto do gancho, 60 a 72 caracteres", "dourado": 2,
  "selo": "O ADVOGADO COMENTA",
  "pergunta": "Com que idade gostava de se reformar?",   # OBRIGATÓRIO: pergunta do apelo final aos comentários (até ~60 caracteres)
  "guia": "ACIDENTE",   # em vez da pergunta, quando o tema tem um guia ATIVO em guias/guias.json: «Escreva ACIDENTE nos comentários e receba o guia»
  "musica": "musica/x.mp3", "musica_inicio": "auto",   # "auto" salta a introdução parada (não escolhe o trecho mais forte)
  "saida": "reels/auto/AAAA-MM-DD-1800-slug.mp4",
  "jornal": {"imagem": "fotos/jornal-AAAA-MM-DD-jn.jpg", "legenda": "JORNAL DE NOTÍCIAS · 10 DEZ 2026", "ate": 6},
      # opcional («O Advogado comenta», Dr. Miguel, 10 dez. 2026): primeira página ou página interior do jornal em que saiu
      # a notícia, num cartão por cima do vídeo, acima da caixa do gancho, do início até "ate" segundos (por omissão 6)
  "curto": true   # opcional: Reel curto de 6 a 9 s (1 ou 2 planos); "lento" (ex.: 1.4) em cada plano abranda-o (5 s -> 7 s)
}
"x" (0 a 1) é onde se corta na horizontal quando o plano é deitado (0.5 = centro).
Duração total entre 12 e 18 s (regra do Dr. Miguel: no máximo 18 s).
O gerador põe SEMPRE (regra do Dr. Miguel): o botão «Seguir @mcg.advogado» com a fotografia de perfil, do princípio ao fim,
e, nos últimos 3 s, o cartão «COMENTE» com a pergunta e «Responda nos comentários» (reels/kit/marca.py).
Corre a partir da raiz do repositório. No fim verifica o vídeo e gera uma folha de fotogramas (saida + .jpg).
"""
import json, os, subprocess, sys
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(AQUI, '..', '..', 'reels', 'kit')
sys.path.insert(0, AQUI)
sys.path.insert(0, KIT)
from hook import desenhar
import marca


def corre(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit('ERRO ffmpeg: ' + r.stderr[-1500:])
    return r.stdout


def inicio_musica(ficheiro, total):
    """Escolhe o primeiro trecho em que a música já está instalada (energia igual à mediana da faixa), nos primeiros 90 s.
    Não vai buscar o trecho mais forte (regra do Dr. Miguel de 2 dez. 2026: música calma e confiante, nunca estridente);
    só salta silêncios e introduções paradas."""
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-t', '90', '-i', ficheiro, '-ac', '1', '-ar', '8000', '-f', 's16le', '-'],
                         capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
    if len(a) < 8000 * (total + 1):
        return 0.0
    seg = (a[:len(a) // 4000 * 4000].reshape(-1, 4000) ** 2).mean(axis=1)  # energia por meio segundo
    janela = int(total * 2)
    somas = np.convolve(seg, np.ones(janela), 'valid')
    bons = np.nonzero(somas >= np.median(somas))[0]
    return float(bons[0]) / 2 if len(bons) else 0.0


def gancho(p, ov):
    for tam, entre in ((60, 76), (57, 74), (54, 72)):
        linhas, gaps, fundo = desenhar(p['gancho'], p.get('dourado', 2), tam, entre, p.get('selo', 'MCG ADVOGADO'), ov)
        if len(linhas) == 3 and len(linhas[-1].split()) >= 2 and fundo <= 1308 and all(g <= 45 for g in gaps):
            print('gancho', tam, linhas, 'espaços', gaps, 'fundo', fundo)
            return
    sys.exit(f'ERRO: o gancho não cabe em 3 linhas com espaços normais ({linhas}, {gaps}). Reescreva-o (60 a 72 caracteres, sem palavra sozinha na última linha).')


def cartao_jornal(j, saida):
    """Cartão com a página do jornal (primeira página ou página interior), acima da caixa do gancho (que começa em y=960)."""
    from PIL import ImageDraw, ImageFont, ImageFilter
    NAVY = (14, 32, 64); GOLD = (201, 162, 77)
    pag = Image.open(j['imagem']).convert('RGB')
    if min(pag.size) < 300:
        sys.exit('ERRO: a imagem do jornal é demasiado pequena para se ler (menos de 300 px)')
    esc = min(900 / pag.width, 560 / pag.height)
    pag = pag.resize((round(pag.width * esc), round(pag.height * esc)), Image.LANCZOS)
    m = 14  # moldura branca
    cw, ch = pag.width + 2 * m, pag.height + 2 * m
    x0 = (1080 - cw) // 2; y1 = 850; y0 = y1 - ch
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    sombra = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle((x0 + 6, y0 + 12, x0 + cw + 6, y1 + 12), radius=14, fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im, sombra.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x0 + cw, y1), radius=14, fill=(255, 255, 255, 255))
    im.paste(pag, (x0 + m, y0 + m))
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 30)
    t = j.get('legenda', '').upper()
    if t:
        tw = d.textlength(t, font=f)
        px = (1080 - tw) / 2
        d.rounded_rectangle((px - 26, y1 + 18, px + tw + 26, y1 + 76), radius=29, fill=NAVY + (235,))
        d.text((px, y1 + 28), t, font=f, fill=GOLD)
    im.save(saida)
    return saida


def main(spec):
    p = json.load(open(spec, encoding='utf-8'))
    total = round(sum(c['dur'] * c.get('lento', 1) for c in p['clips']), 2)
    if p.get('curto'):  # Reel curto (decidido pelo Dr. Miguel a 7 dez. 2026): 1 cena de ~5 s, abrandada para 6 a 9 s
        if not 6 <= total <= 9:
            sys.exit(f'ERRO: Reel curto com {total} s (tem de estar entre 6 e 9 s)')
        if not 1 <= len(p['clips']) <= 2:
            sys.exit('ERRO: Reel curto usa 1 ou 2 planos')
    else:
        if not 12 <= total <= 18:
            sys.exit(f'ERRO: duração total {total} s (tem de estar entre 12 e 18 s)')
        if not 2 <= len(p['clips']) <= 4:
            sys.exit('ERRO: use 2 a 4 planos')
    out = p['saida']; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    if not str(p.get('pergunta', '')).strip() and not p.get('guia'):
        sys.exit('ERRO: falta o campo "pergunta" (apelo final aos comentários, obrigatório em todos os Reels): '
                 'uma pergunta curta e fácil de responder, ligada ao tema, até ~60 caracteres. Pode ser a do primeiro comentário.')
    ov = '/tmp/reel_auto_gancho.png'
    vazio = '/tmp/reel_auto_vazio.png'
    Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)).save(vazio)
    gancho(p, ov)
    seg_png = marca.seguir('/tmp/reel_auto_seguir.png')
    fecho_png = (marca.comentarios_guia(p['guia'], '/tmp/reel_auto_fecho.png') if p.get('guia')
                 else marca.comentarios(p['pergunta'], '/tmp/reel_auto_fecho.png'))
    sai = total - 3.3  # o gancho sai e entra o apelo aos comentários
    if p.get('musica_inicio', 'auto') == 'auto':
        p['musica_inicio'] = inicio_musica(p['musica'], total)
        print('música a partir de', p['musica_inicio'], 's')
    cmd = ['ffmpeg', '-y', '-v', 'error']
    for c in p['clips']:
        cmd += ['-ss', str(c.get('inicio', 0)), '-t', str(c['dur']), '-i', c['ficheiro']]
    n = len(p['clips'])
    cmd += ['-loop', '1', '-i', ov,
            '-loop', '1', '-i', os.path.join(KIT, 'cta2.png'),
            '-loop', '1', '-i', os.path.join(KIT, 'arrow2.png'),
            '-loop', '1', '-i', os.path.join(AQUI, 'som_auto.png') if p.get('ligue_o_som') else vazio,  # «Ligue o som» só nos Reels de bom dia (Dr. Miguel, 7 dez. 2026)
            '-loop', '1', '-i', seg_png,
            '-loop', '1', '-i', fecho_png,
            '-ss', str(p.get('musica_inicio', 0)), '-i', p['musica']]
    jor = p.get('jornal')
    if jor:
        cmd += ['-loop', '1', '-i', cartao_jornal(jor, '/tmp/reel_auto_jornal.png')]
    fc = []
    for i, c in enumerate(p['clips']):
        x = float(c.get('x', 0.5))
        fc.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,"
                  f"crop=1080:1920:(iw-1080)*{x}:(ih-1920)/2,setsar=1,fps=30,format=yuv420p,"
                  f"setpts=(PTS-STARTPTS)*{c.get('lento', 1)},trim=duration={c['dur'] * c.get('lento', 1)},setpts=PTS-STARTPTS[c{i}]")
    fc.append(''.join(f'[c{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[b]')
    fc.append(f'[{n}:v]format=rgba,fade=out:st={sai}:d=0.3:alpha=1[gan]')
    fc.append(f'[{n+1}:v]format=rgba,fade=in:st=2.4:d=0.35:alpha=1,fade=out:st={sai}:d=0.3:alpha=1[cta]')
    fc.append(f'[{n+2}:v]format=rgba,fade=in:st=2.4:d=0.35:alpha=1,fade=out:st={sai}:d=0.3:alpha=1[ar]')
    fc.append(f'[{n+3}:v]format=rgba,fade=in:st=0.2:d=0.3:alpha=1[som]')
    fc.append(f'[{n+4}:v]format=rgba,fade=in:st=0.2:d=0.3:alpha=1[seg]')
    fc.append(f'[{n+5}:v]format=rgba,fade=in:st={sai+0.3}:d=0.3:alpha=1[fecho]')
    fc.append('[b][gan]overlay=0:0:shortest=1[v1]')
    fc.append('[v1][cta]overlay=0:0:shortest=1[v2]')
    fc.append("[v2][ar]overlay=x=522:y='1328+8*abs(sin(t*5))':shortest=1[v3]")
    fc.append('[v3][som]overlay=0:0:shortest=1[v4]')
    fc.append('[v4][seg]overlay=0:0:shortest=1[v5]')
    if jor:
        ate = min(float(jor.get('ate', 6)), sai)
        fc.append(f'[{n+7}:v]format=rgba,fade=in:st=0.15:d=0.35:alpha=1,fade=out:st={ate}:d=0.35:alpha=1[jor]')
        fc.append("[v5][jor]overlay=x=0:y='if(lt(t,0.5),(0.5-t)*60,0)':shortest=1[v5j]")
    fc.append(f"[{'v5j' if jor else 'v5'}][fecho]overlay=0:0:shortest=1,format=yuv420p[v]")
    fc.append(f'[{n+6}:a]atrim=duration={total},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.15,'
              f'afade=t=out:st={total-1.2}:d=1.2,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]')
    cmd += ['-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-t', str(total),
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-r', '30', '-g', '60', '-keyint_min', '60', '-sc_threshold', '0', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-ar', '48000', '-movflags', '+faststart', out]
    corre(cmd)
    verificar(out, total)


def verificar(out, total):
    info = json.loads(corre(['ffprobe', '-v', 'error', '-show_entries',
                             'stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate:format=duration,size',
                             '-of', 'json', out]))
    v = [s for s in info['streams'] if s['codec_type'] == 'video'][0]
    a = [s for s in info['streams'] if s['codec_type'] == 'audio']
    dur = float(info['format']['duration'])
    erros = subprocess.run(['ffmpeg', '-v', 'error', '-i', out, '-f', 'null', '-'], capture_output=True, text=True).stderr.strip()
    vol = subprocess.run(['ffmpeg', '-i', out, '-af', 'volumedetect', '-vn', '-f', 'null', '-'], capture_output=True, text=True).stderr
    media = [l.split(':')[-1].strip() for l in vol.splitlines() if 'mean_volume' in l]
    ok = (v['codec_name'] == 'h264' and (v['width'], v['height']) == (1080, 1920) and a and a[0]['codec_name'] == 'aac'
          and abs(dur - total) < 0.3 and not erros and media and float(media[0].split()[0]) > -30)
    print(f"verificação: {'OK' if ok else 'FALHOU'} | {v['width']}x{v['height']} {v['codec_name']} | áudio {a[0]['codec_name'] if a else 'NENHUM'} "
          f"| {dur:.2f} s | {int(info['format']['size'])//1024} KB | volume médio {media[0] if media else '?'} | erros: {erros or 'nenhum'}")
    # folha de fotogramas para ver (Read): início, cada corte e fim
    tempos = [0.3, min(3.0, total * 0.4), total * 0.45, total * 0.7, total - 2.4, total - 0.3]
    fotos = []
    for i, t in enumerate(tempos):
        f = f'/tmp/reel_auto_f{i}.jpg'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.2f}', '-i', out, '-frames:v', '1', '-vf', 'scale=360:640', f])
        fotos.append(Image.open(f))
    folha = Image.new('RGB', (360 * 3 + 20, 640 * 2 + 10), (255, 255, 255))
    for i, im in enumerate(fotos):
        folha.paste(im, ((i % 3) * 370, (i // 3) * 650))
    folha.save(out + '.jpg', quality=85)
    print('folha:', out + '.jpg')
    if not ok:
        sys.exit(1)


if __name__ == '__main__':
    main(sys.argv[1])
