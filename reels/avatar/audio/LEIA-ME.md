# Áudio dos Reels com a voz gravada pelo Dr. Miguel

Atualizado a 23 dez. 2026, 11h08. Este ficheiro manda sobre o que estiver escrito nas tarefas agendadas quanto a volume e música.

## Voz
- `natal-2026.mp3`: leitura 3 do Reel de Natal, escolhida por ele, cortada, limpa e acelerada 8 % a pedido dele, para ficar mais fluida (cerca de 31 s). É este o áudio a carregar no HeyGen, sem música e sem mexer mais na velocidade.
- `natal-2026-velocidade-normal.mp3`: a mesma leitura à velocidade original (cerca de 34 s), de reserva.
- `natal-2026-leitura1.mp3` e `natal-2026-leitura3.mp3`: reservas, não usar sem ele pedir.
- `bom-ano-2027.*`: quando existir, é a voz do Reel de Bom Ano.

## Música de fundo
- `musica-fundo-mcg.mp3` (52 s): original da MCG, gerada por `musica-fundo-mcg.py`; não tem direitos de terceiros. Versão 2, pedida por ele («um pouco mais alta, mais emoção e confiança»): cordas, melodia lenta e crescendo dos 6 aos 28 s, a resolver no fim.
- Junta-se só na montagem, nunca no HeyGen.
- Início da música no segundo 0 do vídeo; a voz entra cerca de 0,6 s depois.
- Volume: volume médio da música cerca de 11 a 12 dB abaixo do volume médio da voz (medir os dois com `volumedetect` e ajustar). Não baixar mais do que isto sem ele pedir.
- A música continua por baixo do cartão final e sai em fundo decrescente de 2 a 3 s. Limitador no fim, para não distorcer.
- Conferir que nenhuma palavra fica tapada; guardar também a versão sem música.
