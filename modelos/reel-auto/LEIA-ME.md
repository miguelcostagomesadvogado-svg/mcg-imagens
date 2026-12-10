# Reel automático diário (18h00) — decidido pelo Dr. Miguel a 1 dez. 2026

Substitui a imagem única das 18h00 («O Advogado comenta»; ao sábado «Portugueses no estrangeiro»).
Sai sozinho pela Action «Publicar nas redes» (tipo `reel`), no Instagram e no Facebook, com música livre de direitos já no vídeo.
Desde 1 dez. 2026 o Dr. Miguel não põe música nem publica nenhum Reel: os Reels de bom dia (08h30; de noite 21h45) e da série «Como trabalho» (19h30, dias ímpares) também levam música posta pelo Claude com `modelos/reel-auto/por_musica.py` e saem sozinhos pela agenda (tipo `reel`).

## Obrigatório em TODOS os Reels (Dr. Miguel, 1 e 2 dez. 2026; faltou nos primeiros e ele reclamou)
- **Botão «Seguir @mcg.advogado» com a fotografia de perfil dentro do vídeo**, do princípio ao fim.
- **Apelo final aos comentários**: nos últimos 3 s sai o gancho e entra o cartão «COMENTE» com uma pergunta curta e fácil de responder (até ~60 caracteres, ligada ao tema; pode ser a do primeiro comentário) e a pílula «Responda nos comentários».
- Os geradores já os põem sozinhos (`reels/kit/marca.py`): `gen.py` exige o campo `"pergunta"` na peça; `reels/kit/render.sh` (bom dia) exige a pergunta no 8.º argumento; `modelos/reels-pesquisa/gen.py` («Como trabalho») usa o campo `"pergunta"` da entrada (uma linha, até ~48 caracteres). Um Reel feito por outro caminho (ex.: MCG Semanal) tem de usar `marca.seguir()` e `marca.comentarios()`.
- **Guias por palavra-chave: desligados** (2 dez. 2026). Usar sempre `"pergunta"`. O campo `"guia"` só serve quando houver um guia com `"ativo": true` em `guias/guias.json` (o gerador recusa os outros); ver `guias/LEIA-ME.md`.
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

## Página do jornal no «O Advogado comenta» (Dr. Miguel, 10 dez. 2026)
Gostou muito do formato em que a notícia aparece com a primeira página (ou a página interior) do jornal: «dá autoridade, mostra conhecimento e atualidade». Quer isto de forma regular, idealmente todos os dias.
- Campo opcional `"jornal"` na peça: `{"imagem": "fotos/jornal-AAAA-MM-DD-<jornal>.jpg", "legenda": "JORNAL DE NOTÍCIAS · 10 DEZ 2026", "ate": 6}`. O gerador põe a página num cartão branco por cima do vídeo, acima da caixa do gancho, com o nome do jornal e a data numa pílula, do início até `ate` segundos.
- A imagem tem de se ler: de preferência o recorte com o cabeçalho do jornal e o título da notícia (ex.: `fotos/2026-12-09-capa-jn.jpg`); a página inteira só se o título se ler no telemóvel. Ver sempre o fotograma dos 4 s antes de agendar.
- Imagens de jornal no ficheiro fetch: linha `jornal-AAAA-MM-DD-<jornal>.jpg <url direto da imagem>` (vai para `fotos/`). Páginas interiores são de acesso pago: só com fotografia enviada pelo Dr. Miguel.
- O cabeçalho do jornal é a exceção à regra «sem marcas de terceiros»: identifica a fonte. A legenda indica sempre o jornal e a data.
- Sem página disponível ou legível, o Reel sai como antes, sem cartão.
