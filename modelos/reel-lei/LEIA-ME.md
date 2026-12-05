# Reels «MITO OU LEI?» (formato novo, 5 dez. 2026)

Pedido do Dr. Miguel a 5 dez. 2026: um formato novo de Reels, com a qualidade do escritório, **sem música**
(cancelou a série «Como trabalho» e não quer música posta pelo Claude). O vídeo sai sem som e a música, se a quiser,
junta-a ele no editor do Instagram.

Estrutura (17 s, 1080x1920, 30 fps), sempre vídeo real do Mixkit (Free License) com gradação navy e movimento lento de câmara:
1. Gancho: pergunta neutra em Playfair Display, linhas a subir, últimas palavras a dourado.
2. «O que muita gente pensa»: o erro comum, riscado a dourado, com o selo MITO (bordô).
3. «O que diz a lei»: a regra em linguagem simples e a fonte legal (só artigos confirmados no texto oficial no próprio dia).
4. «Atenção»: o cuidado ou a exceção, com a fonte.
5. Fecho: cartão «COMENTE» e «Responda nos comentários» (reels/kit/marca.py).
Sempre: botão «Seguir @mcg.advogado» em baixo, à esquerda (pedido do Dr. Miguel, 5 dez. 2026), etiqueta «MITO OU LEI? · ÁREA» e barra de progresso.

Gerar: `python3 modelos/reel-lei/gen.py modelos/reel-lei/pecas/<peça>.json` → `reels/lei/<data>-<slug>.mp4` e folha de fotogramas `.jpg`.
Só serve se disser «verificação: OK»; ver a folha antes de entregar.

Regras: gancho sem perguntas sobre atributos pessoais (regras da Meta: nada de «Foi constituída arguida?»); texto no género da protagonista;
Estatuto da OA (sem convite ao contacto, sem promessas, sem «especialista»); temas não repetidos em 60 dias; vídeos nunca repetidos (videos/USADOS.md).
Legendas em `modelos/reel-lei/legendas.md`.

Decisões do Dr. Miguel (5 dez. 2026, ao aprovar o 1.º exemplo: «Adorei, finalmente!»):
- Temas penais com protagonista masculino (a maior parte dos arguidos são homens); texto no masculino. Nunca associar uma etnia ao crime.
- Botão «Seguir» em baixo, à esquerda (y 1428), por cima da zona da legenda do Instagram; o texto acaba em y 1400.
- Sempre que possível, o Reel inteiro com o mesmo protagonista (vários trechos e enquadramentos do mesmo plano; `espelho` para reaproveitar um trecho no fecho).
