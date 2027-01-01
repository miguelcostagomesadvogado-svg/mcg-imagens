> **FRANCÊS À SEXTA, NÃO AO SÁBADO (Dr. Miguel, 1 jan. 2027) — PREVALECE SOBRE O QUADRO ABAIXO:** ao sábado, ao domingo e nos feriados nacionais não sai nenhuma peça jurídica (regra «Sábados, domingos e feriados sem Direito · Proximidade», no topo de `agenda/README.md`). O carrossel em francês passa de sábado para **sexta às 16h00** (17h00 em França). Não agendar nada em inglês nem em francês ao sábado ou ao domingo. Na semana de 4 a 10 jan. 2027 a peça em francês é a de segunda, 4 jan., 16h00 (adiada de 2 jan.): não fazer outra nessa semana.

> **ESTILO MCG (Dr. Miguel, 26 dez. 2026):** «A partir de agora os nossos posts e carrosséis e reels são assim.» O desenho segue `modelos/estilo-mcg/LEIA-ME.md` e os exemplos dessa pasta, e não os geradores antigos nem as regras visuais mais abaixo que o contrariem (texto justificado, tudo em azul, vários pedidos no último diapositivo). Textos, valores, calendário, fotografias e regras da Ordem mantêm-se.

> **SÓ REELS COM AVATAR HEYGEN (Dr. Miguel, 21 dez. 2026):** os Reels feitos com vídeos do Mixkit, fotografias animadas ou diapositivos eram fracos e acabaram. Não se fazem nem se agendam mais Reels, a não ser os do avatar HeyGen (`reels/avatar/`). Acabaram: o Reel automático das 18h00 (nos dias sem Reel com avatar, às 18h00 sai a imagem única «O Advogado comenta»), o Reel bilingue PT/EN de quinta (passa a carrossel em inglês), o Reel do MCG Semanal de domingo, os Reels de bom dia, «Como trabalho» e os Reels de teste. Prevalece sobre qualquer outra regra deste repositório.

# Peças em inglês e francês (pedido do Dr. Miguel, 11 dez. 2026)

Objetivo: atrair estrangeiros que vivem em Portugal, ganhar autoridade e projeção, e ser encontrado por quem está no estrangeiro (emigrantes e estrangeiros com ligações a Portugal). Não se traduz tudo: entra uma cadência fixa e moderada, que se soma ao plano diário em português e não o substitui.

## Cadência (3 peças por semana, todas às 16h00 de Lisboa)

| Dia | Peça | Público | `lingua` |
|---|---|---|---|
| Terça | Carrossel de 6 diapositivos **todo em inglês** | Estrangeiros que vivem ou compram casa em Portugal | `en` |
| Quinta | **Carrossel todo em inglês** (desde 21 dez. 2026; o Reel bilingue acabou), tema diferente do de terça | Estrangeiros residentes, emigrantes | `en` |
| Sábado | Carrossel de 6 diapositivos **todo em francês** | Emigrantes em França, Suíça, Bélgica e Luxemburgo, e franceses a viver em Portugal | `fr` |

- 16h00 porque é uma das horas extra do `agenda/README.md` (fora das 10h, 10h30, 12h30, 18h, 19h30 e 20h do plano diário) e ainda está dentro da boa hora do Facebook. Ao sábado as 16h00 de Lisboa são 17h00 em França.
- Quem faz: a tarefa agendada semanal «Peças em inglês e francês» (segunda às 07h17), que prepara as três peças da semana e as agenda com `"aprovado": true`. A tarefa diária não precisa de fazer nada.
- **Aprovação: automática** (decisão do Dr. Miguel de 11 dez. 2026: «faz assim, depois vamos vendo»). A tarefa agenda logo com `"aprovado": true` e avisa numa linha. Se ele pedir para voltar a aprovar, mudar para «pede o sim»: aí agenda com `"aprovado": false`, envia-lhe as peças e só passa a `true` quando ele responder «ok».
- `python3 publicar/variedade.py` mostra no fim se a semana tem as três peças e verifica as legendas EN/FR.

## Temas
Os de sempre, escolhidos pelo que interessa a quem está fora ou é estrangeiro, sempre ligados a uma notícia ou a um momento real (capa com a notícia, como nos carrosséis em português):
- **Inglês:** heranças e testamentos de quem vive em Portugal (Regulamento (UE) 650/2012), compra e arrendamento de casa, divórcio e filhos em casais de nacionalidades diferentes, acidentes de trabalho e de viação, contratos de trabalho e despedimento, direitos de quem é constituído arguido, entre outros.
- **Francês:** heranças e partilhas de casas em Portugal, imposto do selo e prazos nas Finanças, procurações, pensões de alimentos entre países, divórcio, acidentes nas férias em Portugal, entre outros. Em agosto e dezembro, ângulo `sazonal` (regresso dos emigrantes).
- Não usar temas de imigração, vistos ou autorizações de residência (não são áreas do escritório).

## Regras (todas as do `agenda/README.md` continuam a valer)
- **Estatuto da OA na língua da peça:** nunca «specialist/expert», «spécialiste/expert», «call us», «contact us», «book», «appelez», «contactez», «prenez rendez-vous», promessas, «free/gratuit», «consultation» (no bloco de contactos usa-se «Contact»). O `variedade.py` avisa.
- **Língua do escritório:** o Dr. Miguel atende em **português e inglês** e tem **boa compreensão de francês, oral e escrita**. Nunca escrever que atende ou faz reuniões em francês.
- **Artigos:** confirmar no texto oficial (PGDL, Diário da República, Portal das Finanças, EUR-Lex) e citar o nome do diploma traduzido com o número português: «Code de l'impôt du timbre, art. 26.º», «Regulation (EU) No 650/2012, art. 21». Na dúvida, não citar.
- **Tradução natural**, nunca literal nem de máquina: inglês britânico simples; francês de França. Termos portugueses que a pessoa vai encontrar ficam em português com explicação curta (ex.: «aux Finanças, le fisc portugais»).
- **Hashtags:** máximo 5 — #Portugal #DefendaOsSeusDireitos + 3 do tema na língua da peça (ex.: #inheritance #expats #estateplanning; #succession #héritage #émigration). Sem localidades nem países.
- **Imagens:** como sempre (fotografias novas, senhoras atraentes, nunca o mesmo modelo, coerentes com o texto). Último diapositivo com a fotografia oficial do Dr. Miguel (`fotos/miguel-oficial-*.jpg`). Selo dourado «IN ENGLISH» / «EN FRANÇAIS» no canto (o gerador põe-no).
- **Primeiro comentário** escrito pelo Claude, na língua da peça, diferente da pergunta da legenda.
- **Histórias** com nomes fictícios da língua da peça (Sandrine, Emma…) e «Cas illustratif, prénom fictif.» / «Illustrative case, fictitious name.».

## Blocos fixos da legenda
Inglês:
```
Miguel Costa Gomes · Lawyer in Portugal (Advogado) · C.P. 11209P
20+ years of experience as a lawyer
miguelcostagomes-11209P@adv.oa.pt
Phone/WhatsApp +351 960 225 890
Contact in person or by video call (WhatsApp)
Portuguese and English

General information. It does not replace a lawyer's analysis of your specific case.
```
Francês:
```
Miguel Costa Gomes · Avocat au Portugal (Advogado) · C.P. 11209P
Plus de 20 ans d'expérience comme avocat
miguelcostagomes-11209P@adv.oa.pt
Téléphone/WhatsApp +351 960 225 890
Contact en personne ou par visioconférence (WhatsApp)
Portugais et anglais · bonne compréhension du français, à l'oral et à l'écrit

Contenu informatif. Il ne remplace pas l'analyse de votre situation par un avocat.
```
Reel bilingue (`pt-en`): legenda em português como sempre (com o bloco de contactos português) e, antes do bloco, um parágrafo «In English:» com 2 ou 3 frases.
Fecho: «Reply in the comments. / Save and share.» e «Répondez dans les commentaires. / Enregistrez et partagez.».

## Como fazer
- **Desde 28 dez. 2026 (estilo MCG):** usar `modelos/linguas/estilo.py` (instruções no topo do ficheiro; exemplos em `pecas/2026-12-29`, `2026-12-31` e `2027-01-02`), com 6 ou 7 diapositivos, etiqueta do guia na capa e um só pedido no fim. Dizer sempre que o guia é em português. O `gen.py` da linha seguinte é o modelo antigo.
- **Carrossel EN/FR:** escrever `modelos/linguas/pecas/AAAA-MM-DD-<en|fr>-<slug>.py` (ver os de 12 e 15 dez.) e correr `python3 modelos/linguas/gen.py <ficheiro>` (gera `AAAA-MM-DD/1600-carrossel-1..6.jpg`). Ver a folha antes de agendar. Fotografias pelo `fetch/` como sempre.
- **Reel bilingue:** `modelos/reel-auto/LEIA-ME.md`, com `"traducao"` (até 2 linhas, ~70 caracteres) e `"lingua": "en"` na peça; saída `reels/auto/AAAA-MM-DD-1600-<slug>.mp4`.
- **Agenda:** ficheiro `agenda/AAAA-MM-DD-1600-<lingua>-<tipo>-<slug>.json` com `"lingua"`, `"formato"`, `"angulo"`, `"comentario"` e `"aprovado": true`. Correr `python3 publicar/variedade.py` e corrigir os avisos.
- **Vídeos com avatar (HeyGen):** quando houver vídeos com a voz do Dr. Miguel em português, a versão para estrangeiros leva legendas em inglês ou francês queimadas no vídeo (não se clona a voz noutra língua sem ele pedir).
