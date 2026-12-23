"""Uso: montar.py N DATA(AAAA-MM-DD) RENDER MUSICA  -> monta o Reel N do plano, cria a ficha da agenda e uma folha de verificação."""
import json, subprocess, sys, os
n, data, render, musica = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
os.chdir('/home/claude/mcg-imagens')
P = 'reels/avatar/serie-30/plano.json'; pl = json.load(open(P)); r = pl[n - 1]
v = f"reels/avatar/{data}-1800-{r['slug']}.mp4"; capa = v[:-4] + '-capa.jpg'
out = subprocess.run(['python3', 'reels/avatar/reel.py', render, v, r['guia'], os.environ.get('GUIAO', r['guiao']), r['gancho1'], r['gancho2'], musica], capture_output=True, text=True)
print(out.stdout.strip().splitlines()[-1] if out.stdout.strip() else '', out.stderr[-600:])
if out.returncode: sys.exit(1)
ag = f"agenda/{data}-1800-reel-avatar-{r['slug']}.json"
assert not [f for f in os.listdir('agenda') if f.startswith(f'{data}-1800') and f != os.path.basename(ag)], 'já há peça às 18h00'
ja = any(os.path.basename(v) in l for l in open('musica/USADAS.md'))
json.dump({"quando": f"{data}T18:00", "redes": ["instagram", "facebook"], "tipo": "reel", "video": v, "capa": capa, "capa_ms": 300,
           "legenda": r['legenda'], "aprovado": True, "comentario": r['comentario'], "formato": "reel", "angulo": r['angulo']},
          open(ag, 'w'), ensure_ascii=False, indent=2)
r['estado'] = 'agendado'; r['saida'] = f'{data}T18:00'; json.dump(pl, open(P, 'w'), ensure_ascii=False, indent=1)
ja or open('musica/USADAS.md', 'a').write(f"- {os.path.basename(musica)} · 2026-12-23 · {os.path.basename(v)}\n")
t = f'/tmp/out/v{n}.jpg'
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', v, '-vf', 'fps=0.8,scale=216:384,tile=9x1', '-frames:v', '1', '/tmp/out/a.jpg'])
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/out/a.jpg', '-i', capa, '-filter_complex', '[1:v]scale=216:384[c];[0:v][c]hstack', t])
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', capa, '-vf', 'crop=1080:1080:0:120,scale=420:420', f'/tmp/out/capa{n}.jpg'])
print('folha', t, '| capa ampliada (conferir olhos abertos e boca fechada):', f'/tmp/out/capa{n}.jpg')
