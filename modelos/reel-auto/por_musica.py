"""Põe música livre de direitos (pasta musica/, Mixkit Stock Music Free License) num Reel sem som.

Uso (a partir da raiz do repositório):
  python3 modelos/reel-auto/por_musica.py VIDEO_SEM_SOM.mp4 SAIDA.mp4 [musica/faixa.mp3]
Sem faixa indicada, escolhe a que não foi usada há mais tempo (musica/USADAS.md) e regista o uso.
Escolhe sozinho o trecho com mais energia, faz fade de saída, normaliza o volume (-14 LUFS), AAC 48 kHz,
e verifica o resultado (duração, som, erros). Serve para os Reels de bom dia, «Como trabalho» e automáticos.
"""
import datetime, glob, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import inicio_musica, corre

USADAS = 'musica/USADAS.md'


def escolher():
    faixas = sorted(glob.glob('musica/*.mp3'))
    if not faixas:
        sys.exit('ERRO: não há faixas em musica/ (pôr «musica-mixkit <url> 8» num ficheiro fetch)')
    texto = open(USADAS, encoding='utf-8').read() if os.path.exists(USADAS) else ''
    ultima = {}
    for n, linha in enumerate(texto.splitlines()):
        m = re.search(r'(mixkit-[\w-]+\.mp3|[\w-]+\.mp3)', linha)
        if m:
            ultima[m.group(1)] = n
    return min(faixas, key=lambda f: ultima.get(os.path.basename(f), -1))


def main():
    video, saida = sys.argv[1], sys.argv[2]
    faixa = sys.argv[3] if len(sys.argv) > 3 else escolher()
    dur = float(corre(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video]).strip())
    ini = inicio_musica(faixa, dur)
    corre(['ffmpeg', '-y', '-v', 'error', '-i', video, '-ss', str(ini), '-i', faixa,
           '-filter_complex', f'[1:a]atrim=duration={dur},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.15,'
           f'afade=t=out:st={max(dur-1.2, 0)}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]',
           '-map', '0:v:0', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-ar', '48000',
           '-t', str(dur), '-movflags', '+faststart', saida])
    info = json.loads(corre(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,codec_name:format=duration',
                             '-of', 'json', saida]))
    tipos = {s['codec_type']: s['codec_name'] for s in info['streams']}
    erros = subprocess.run(['ffmpeg', '-v', 'error', '-i', saida, '-f', 'null', '-'], capture_output=True, text=True).stderr.strip()
    vol = subprocess.run(['ffmpeg', '-i', saida, '-af', 'volumedetect', '-vn', '-f', 'null', '-'], capture_output=True, text=True).stderr
    media = re.search(r'mean_volume: (-?[\d.]+)', vol)
    ok = tipos.get('audio') == 'aac' and 'video' in tipos and not erros and media and float(media.group(1)) > -30 \
        and abs(float(info['format']['duration']) - dur) < 0.3
    print(f"{'OK' if ok else 'FALHOU'} | {os.path.basename(faixa)} a partir de {ini} s | {float(info['format']['duration']):.2f} s | "
          f"volume médio {media.group(1) if media else '?'} dB | erros: {erros or 'nenhum'}")
    if not ok:
        sys.exit(1)
    with open(USADAS, 'a', encoding='utf-8') as f:
        f.write(f"- {os.path.basename(faixa)} · {datetime.date.today()} · {os.path.basename(saida)}\n")


if __name__ == '__main__':
    main()
