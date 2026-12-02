#!/bin/bash
# Uso: render.sh VIDEO "TEXTO DO GANCHO" N_PALAVRAS_DOURADAS TAMANHO(54|57|60) ENTRELINHA(74|76) SAIDA.mp4 [DURACAO_MAX=23] ["PERGUNTA FINAL"]
# Antes, testar o gancho: python3 mkhook.py "texto" N TAM ENTRE /tmp/t.png  -> tem de dar 3 linhas, gaps <= ~45, fundo <= 1308
# OBRIGATÓRIO em todos os Reels (Dr. Miguel, 1 e 2 dez. 2026): botão «Seguir @mcg.advogado» do princípio ao fim e, nos últimos 3 s,
# o apelo aos comentários com a PERGUNTA FINAL (8.º argumento; até ~60 caracteres). Ver marca.py.
set -e
K="$(cd "$(dirname "$0")" && pwd)"
SRC="$1"; TXT="$2"; NG="$3"; SZ="$4"; LH="$5"; OUT="$6"; T="${7:-23}"; PERG="$8"
[ -n "$PERG" ] || { echo 'ERRO: falta a PERGUNTA FINAL (8.º argumento): apelo aos comentários, obrigatório em todos os Reels'; exit 1; }
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SRC"); T=$(python3 -c "print(min(float('$T'), float('$D')))")
S=$(python3 -c "print($T-3.3)"); S2=$(python3 -c "print($T-3.0)")
python3 "$K/mkhook.py" "$TXT" "$NG" "$SZ" "$LH" /tmp/ov.png
python3 "$K/marca.py" seguir /tmp/seguir.png
python3 "$K/marca.py" comentarios "$PERG" /tmp/fecho.png
ffmpeg -y -v error -t "$T" -i "$SRC" -loop 1 -i /tmp/ov.png -loop 1 -i "$K/cta2.png" -loop 1 -i "$K/arrow2.png" -loop 1 -i "$K/som10.png" -loop 1 -i /tmp/seguir.png -loop 1 -i /tmp/fecho.png -filter_complex "[0:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[b];[1:v]format=rgba,fade=out:st=$S:d=0.3:alpha=1[g];[2:v]format=rgba,fade=in:st=2.4:d=0.35:alpha=1,fade=out:st=$S:d=0.3:alpha=1[c];[3:v]format=rgba,fade=in:st=2.4:d=0.35:alpha=1,fade=out:st=$S:d=0.3:alpha=1[ar];[4:v]format=rgba,fade=in:st=0.2:d=0.3:alpha=1[s];[5:v]format=rgba,fade=in:st=0.2:d=0.3:alpha=1[sg];[6:v]format=rgba,fade=in:st=$S2:d=0.3:alpha=1[fe];[b][g]overlay=0:0:shortest=1[v1];[v1][c]overlay=0:0:shortest=1[v2];[v2][ar]overlay=x=522:y='1328+8*abs(sin(t*5))':shortest=1[v3];[v3][s]overlay=0:0:shortest=1[v4];[v4][sg]overlay=0:0:shortest=1[v5];[v5][fe]overlay=0:0:shortest=1,format=yuv420p[v]" -map "[v]" -an -c:v libx264 -preset veryfast -crf 20 -r 30 -movflags +faststart "$OUT"
echo "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
echo "erros: $(ffmpeg -v error -i "$OUT" -f null - 2>&1 | wc -l)"
