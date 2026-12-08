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
- VÁRIAS CENAS (Dr. Miguel, 5 dez. 2026, depois de ver os três primeiros: o da arguida «estava muito melhor, com várias cenas»): cada Reel usa 4 a 5 planos DIFERENTES (cenas distintas: telefone, sala à noite, cama com portátil, janela…), todos coerentes com o tema e com o género do texto; podem ser pessoas diferentes. Nunca fazer o Reel todo com o mesmo plano. REEL-MODELO PARA TODOS (Dr. Miguel, 5 dez. 2026): reels/lei/2026-12-05-arguida-silencio.mp4 (peça pecas/2026-12-05-arguida-silencio.json), com o botão «Seguir» em baixo à esquerda: cenas diferentes, senhoras, texto no feminino.

## Variante «Como trabalhamos» (modo passos)
Mesma estética, com `"passos"` (6 pares [título, subtítulo], 2 por bloco), `"titulo_passos"` (ex.: «O QUE ACONTECE A SEGUIR») e
`"tempos": [3.3, 3.6, 3.6, 3.6, 3.1]`. A etiqueta passa a «COMO TRABALHAMOS · ÁREA». Conteúdo: `series/como-trabalhamos/reels.json`
(áreas e consulta: os 6 passos do fluxo da consulta, com os documentos da área no passo 4; avenças: os `passos` da entrada;
valores das avenças só na legenda e só como em https://mcgadvogado.pt/avencas.html, confirmado no dia). Exemplo: `pecas/2026-12-05-ct-arrendamento.json`.

## Produção diária de Reels de teste (decisão do Dr. Miguel, 5 dez. 2026)
10 por dia, sem música, publicados como **Reels de teste do Instagram** (`"reel_teste": true`, só Instagram; ver agenda/README.md).
Ao fim de 3 dias, lista ordenada ao Dr. Miguel; ele partilha os melhores com todos e promove-os.

- Mistura diária: 7 «Mito ou lei?» + 3 «Como trabalhamos».
- Temas «Mito ou lei?»: regras jurídicas já tratadas nas peças publicadas (`agenda/publicado/`: pode-, mito-, carrossel-, comenta-, estrangeiro-, noite-),
  que já tiveram verificação; o artigo volta a ser confirmado no texto oficial (PGDL/DRE) no próprio dia antes de entrar no vídeo.
  Áreas variadas no mesmo dia (trabalho, acidentes, família, heranças, arrendamento, consumo, penal, emigrantes). Nada de temas já feitos
  em Reel de teste nos últimos 30 dias (`FEITOS.md`).
- Gancho: pergunta neutra, sem «você foi…» sobre atributos pessoais (regras da Meta: registo criminal, saúde, finanças, etc.).
- Protagonistas (Dr. Miguel, 5 dez. 2026): temas penais sempre homens; nos restantes, cerca de 80% senhoras e 20% homens (em 10 Reels: ~8 com senhoras, ~2 com homens, contando só os não penais); nunca associar uma etnia ao crime; senhoras atraentes e cuidadas nos outros temas, coerentes com o tema;
  texto no género da protagonista; temas tristes sem pessoas a rir; sem marcas, matrículas ou bandeiras.
- Vídeos: só Mixkit com «Mixkit Stock Video Free License» (confirmar na página; quase metade é «Restricted»). Banco em `videos/BANCO.md`
  (ficheiro, id, pessoa, ambiente, temas a que serve). Nos Reels de teste pode-se reutilizar um plano noutro Reel, nunca no mesmo dia.
  Cada Reel com 4 a 5 cenas diferentes (planos distintos), coerentes com o tema e o género; nunca o Reel todo com o mesmo plano.
- Horas: 09:10, 10:30, 11:50, 13:10, 14:30, 15:50, 17:10, 18:30, 19:50, 21:10. Ficheiros `agenda/AAAA-MM-DD-HHMM-reel-teste-<slug>.json`.
- Legenda: gancho; o texto (Mito ou lei?: o erro comum, a regra com os artigos confirmados, a exceção; Como trabalhamos: os 6 passos);
  pergunta + «Responda nos comentários.»; «Guarde e partilhe.»; bloco de contactos; nota; exatamente 5 hashtags. Primeiro comentário diferente
  da pergunta, nunca repetido (grep em agenda/), máx. 1 emoji. Regras da Ordem como sempre.
- Registo: `FEITOS.md` (data, hora, slug, série, área, tema, planos usados).

## Guia de criativos da Meta (8 dez. 2026)
Seguir também `agenda/CRIATIVOS-META.md`: peças com `"formato": "mito-ou-lei"` (ou `"como-trabalhamos"`) e um `"angulo"`; nos 10 Reels de teste do dia, usar os seis ângulos, para o ranking mostrar qual motivo o público prefere. Continuam sem música (decisão de 5 dez.).
