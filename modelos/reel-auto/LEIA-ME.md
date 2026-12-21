> **SÓ REELS COM AVATAR HEYGEN (Dr. Miguel, 21 dez. 2026):** os Reels feitos com vídeos do Mixkit, fotografias animadas ou diapositivos eram fracos e acabaram. Não se fazem nem se agendam mais Reels, a não ser os do avatar HeyGen (`reels/avatar/`). Acabaram: o Reel automático das 18h00 (nos dias sem Reel com avatar, às 18h00 sai a imagem única «O Advogado comenta»), o Reel bilingue PT/EN de quinta (passa a carrossel em inglês), o Reel do MCG Semanal de domingo, os Reels de bom dia, «Como trabalho» e os Reels de teste. Prevalece sobre qualquer outra regra deste repositório.

> **Reels com o avatar (Dr. Miguel, 15 dez. 2026):** de 16 a 20 dez. 2026 o Reel das 18h00 é o Reel com o avatar HeyGen, já agendado (`agenda/AAAA-MM-DD-1800-reel-avatar-*.json`, vídeos em `reels/avatar/`). Nesses dias NÃO se faz o Reel automático das 18h00 nem outra peça às 18h00. Sempre que já existir em `agenda/` uma peça para as 18h00 do dia, a tarefa diária não faz o Reel automático. Os Reels com avatar levam no ecrã e na legenda «Vídeo gerado com IA a partir do avatar autorizado de Miguel Costa Gomes».

# Reel automático diário (18h00) — decidido pelo Dr. Miguel a 1 dez. 2026

Substitui a imagem única das 18h00 («O Advogado comenta»; ao sábado «Portugueses no estrangeiro»).
Sai sozinho pela Action «Publicar nas redes» (tipo `reel`), no Instagram e no Facebook, com música livre de direitos já no vídeo.
Desde 1 dez. 2026 o Dr. Miguel não põe música nem publica nenhum Reel: os Reels de bom dia (08h30; de noite 21h45) e da série «Como trabalho» (19h30, dias ímpares) também levam música posta pelo Claude com `modelos/reel-auto/por_musica.py` e saem sozinhos pela agenda (tipo `reel`).

## Obrigatório em TODOS os Reels (Dr. Miguel, 1 e 2 dez. 2026; faltou nos primeiros e ele reclamou)
- **Botão «Seguir @mcg.advogado» com a fotografia de perfil dentro do vídeo**, do princípio ao fim.
- **Apelo final aos comentários**: nos últimos 3 s sai o gancho e entra o cartão «COMENTE» com uma pergunta curta e fácil de responder (até ~60 caracteres, ligada ao tema; pode ser a do primeiro comentário) e a pílula «Responda nos comentários».
- Os geradores já os põem sozinhos (`reels/kit/marca.py`): `gen.py` exige o campo `"pergunta"` na peça; `reels/kit/render.sh` (bom dia) exige a pergunta no 8.º argumento; `modelos/reels-pesquisa/gen.py` («Como trabalho») usa o campo `"pergunta"` da entrada (uma linha, até ~48 caracteres). Um Reel feito por outro caminho (ex.: MCG Semanal) tem de usar `marca.seguir()` e `marca.comentarios()`.
- **Guias por palavra-chave: obrigatórios** (Dr. Miguel, 21 dez. 2026). Usar sempre `"guia": "PALAVRA"` com um guia `"ativo": true` de `guias/guias.json` (o gerador recusa os outros), em vez de `"pergunta"`; ver a regra no topo de `agenda/README.md`.
- Na folha de fotogramas, confirmar sempre que o botão e o cartão final lá estão antes de agendar. O apelo é a comentar ou a seguir, nunca a contactar (Estatuto da OA).

## Regras
- 12 a 18 s, 2 a 3 planos com cortes secos, ritmo rápido. Vídeo real de pessoas em ação, nunca diapositivos nem colagens de cartões.
- Vídeo: só do Mixkit com **Mixkit Stock Video Free License** (confirmar na página do vídeo; nunca «Restricted»). Coerente com o tema e com o género do texto; privilegiar senhoras; sem marcas, matrículas ou bandeiras visíveis; temas penais sem associar etnia ao crime; temas tristes sem pessoas a rir. Nunca repetir vídeos (`videos/USADOS.md` e `grep` do id em `fetch/*.txt`).
- Música: `musica/` (Mixkit Stock Music Free License, lista em `musica/LISTA.md`). Rodar faixas (registo em `musica/USADAS.md`); `musica_inicio: "auto"` salta a introdução parada, sem ir buscar o trecho mais forte.
- **Regra da música (Dr. Miguel, 2 dez. 2026):** achou as primeiras faixas «horríveis, estridentes e irritantes» e não quer «guitarradas». A música tem de transmitir **confiança, calma, ponderação, estabilidade, ritmo e alegria** (piano, cordas, fundo institucional positivo), num volume discreto. **Proibido:** guitarra elétrica, rock, metal, hip-hop, trap, EDM/house/techno e as etiquetas Energetic, Powerful, Propulsive, Restless, Tension. Nunca descarregar uma etiqueta inteira às cegas (`musica-mixkit` já não se usa).
- Gancho: 60 a 72 caracteres, 3 linhas, neutro (sem perguntas sobre atributos pessoais, por causa das regras da Meta), evitar palavras com hífen, últimas palavras a dourado.
- Estatuto da OA: sem convite ao contacto, sem promessas, sem «especialista».

## Como fazer
1. Vídeos: `WebFetch https://mixkit.co/free-stock-video/<termo-em-inglês>/` dá títulos e ids; na página de cada vídeo confirmar a licença. No ficheiro fetch do dia, uma linha por plano:
   `AAAA-MM-DD-reel-1.mp4 https://assets.mixkit.co/videos/<id>/<id>-1080.mp4`
   A Action «Descarregar fotografias» guarda em `videos/` (corta a 15 s, sem som; se não houver 1080p usa 720p).
2. Música nova (só se `musica/` tiver menos de 6 faixas): escolher faixa a faixa dentro da regra acima (género e ambiente de cada uma nas páginas `https://mixkit.co/free-stock-music/tag/piano/`, `/tag/uplifting/`, `/tag/corporate/`, `/tag/calm/`) e pôr uma linha por faixa: `mixkit-<id>.mp3 https://assets.mixkit.co/music/<id>/<id>.mp3`. Acrescentar a faixa a `musica/LISTA.md` com título, género e ambiente.
3. Ver os planos (fotogramas com ffmpeg + Read) e escrever `peca.json` (ver docstring de `gen.py`; `x` = ponto de corte horizontal nos planos deitados).
4. `python3 modelos/reel-auto/gen.py peca.json` → `reels/auto/AAAA-MM-DD-1800-<slug>.mp4` e a folha de fotogramas `….mp4.jpg`. Só serve se disser «verificação: OK»; ver a folha (Read) antes de agendar.
5. Agenda (`agenda/README.md`, tipo `reel`): `"video"`, `"capa_ms": 1500`, legenda, `"comentario"`, `"aprovado": true`.
6. Registar o id dos vídeos em `videos/USADOS.md` e a faixa em `musica/USADAS.md`.

## Teste sem publicar
Uma peça com `"tipo": "reel"` e `"teste": true` faz o publicador criar o contentor no Instagram e confirmar que o vídeo é aceite, sem publicar. Resultado em `agenda/testes/` (campo `teste_resultado`).

## Apelo aos comentários no fim (5 dez. 2026)
Obrigatório em todos os Reels: caixa final no ecrã com uma pergunta curta e "Comente", e a legenda a fechar com a pergunta e "Responda nos comentários." antes de "Guarde e partilhe.". Regras completas em `agenda/README.md`, secção "Apelo aos comentários no fim".

## Guia de criativos da Meta (8 dez. 2026)
Seguir também `agenda/CRIATIVOS-META.md`: gancho todo legível até 1,5 s, marca visível desde o início, texto entre y 220 e y 1400, cortes secos, campos `"formato"` e `"angulo"` na peça. Reels curtos (`reel-curto`): 7 a 10 s.

## Reel bilingue PT/EN (11 dez. 2026)
Campo opcional `"traducao"` (até 2 linhas, ~70 caracteres) com `"lingua": "en"` (ou `"fr"`): legenda traduzida do gancho numa caixa por cima dele, com o rótulo EN/FR. Usado no Reel bilingue de quinta às 16h00; regras em `agenda/LINGUAS.md`.
