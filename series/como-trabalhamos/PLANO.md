> **ESTILO MCG (Dr. Miguel, 26 dez. 2026):** «A partir de agora os nossos posts e carrosséis e reels são assim.» O desenho segue `modelos/estilo-mcg/LEIA-ME.md` e os exemplos dessa pasta, e não os geradores antigos nem as regras visuais mais abaixo que o contrariem (texto justificado, tudo em azul, vários pedidos no último diapositivo). Textos, valores, calendário, fotografias e regras da Ordem mantêm-se.

# Série «Como trabalhamos» — MCG Advogado

Pedido do Dr. Miguel a 1 dez. 2026: conteúdo DIÁRIO sobre como o escritório trabalha, em que áreas, a consulta jurídica e cada uma das avenças, bem explicada.

- **Feed (carrossel ou imagem única):** uma peça por dia às **10h00** (ao sábado às **11h00**, porque às 10h00 saía o MCG Semanal; desde 1 jan. 2027 não há peças jurídicas ao sábado nem ao domingo, ver o topo de `agenda/README.md`; decisão do Dr. Miguel de 5 dez. 2026, para apanhar o pico do Facebook às 10h; até 5 dez. saía às 09h00), Instagram e Facebook, publicada automaticamente pela tarefa «Série Como trabalhamos» (lê este ficheiro, faz a peça do dia, agenda-a em `agenda/` com `"aprovado": true`).
- **Reels:** um de 2 em 2 dias (dias ímpares), feitos com `modelos/reels-pesquisa/gen.py` a partir de `reels.json` desta pasta; enviados ao Dr. Miguel às 19h13 com legenda e primeiro comentário; é ele que junta a música e publica à mão (decisão de 20 nov. 2026).
- Estado de cada peça: `[ ]` por fazer · `[x] AAAA-MM-DD agenda/<ficheiro>` feita. A tarefa marca-as.
- Quando faltarem 5 peças, a tarefa acrescenta mais 14 no fim, com o mesmo equilíbrio (avenças, consulta, áreas, forma de trabalhar), ângulos novos e sem repetir nenhuma ideia desta lista.

## Fontes (confirmar antes de cada peça; prevalecem sobre este plano se mudarem)
- Avenças: https://mcgadvogado.pt/avencas.html (8 pacotes; ids #essential, #essential-plus, #certified-translations, #premium, #premium-emigrantes, #super-premium, #super-premium-emigrantes, #tailor-made). Se o valor ou uma condição no site for diferente do que está aqui, usa o do site e corrige este ficheiro.
- Consulta jurídica: projeto «Secretaria MCG», `claude/Fluxo da consulta jurídica.md` (1 dez. 2026) e https://mcgadvogado.pt/#honorarios. Valor da consulta jurídica: **100 €** (confirmado pelo Dr. Miguel a 2 dez. 2026).
- Áreas: páginas de área e de situação de mcgadvogado.pt.

## Regras desta série (somam-se às da tarefa diária)
1. **Valores:** nesta série, e só nela, podem aparecer os valores e as formas de pagamento tal como estão publicados no site (art. 94.º do EOA não os proíbe; a regra 2.5 da tarefa diária continua a valer para as outras peças). Sempre como informação: «240 € por ano». Nunca «+ IVA», «isento de IVA», «barato», «desconto», «promoção», «oferta», «só», «apenas X €».
2. **Informação objetiva, não persuasão** (EOA, art. 94.º, n.º 4: sem conteúdos persuasivos, de autoengrandecimento ou de comparação): descreve o que o pacote ou o serviço inclui e como funciona. Nada de «o melhor», «exclusivo», «não perca», «garanta já», comparações com colegas, urgência artificial.
3. **Sem convite ao contacto:** nada de «peça adesão», «marque», «ligue», «envie mensagem». Permitido: «Condições completas em mcgadvogado.pt/avencas.html» e o bloco de contactos como identificação.
4. **Sem promessas de prazo nem de resultado:** não escrever «24 horas», «resposta rápida», «resolvemos». Nos pacotes: nunca «todas», «ilimitado», «sem limite» (exceto «sem limite de valor» das ações do Super Premium, tal como está no site); no Super Premium, nunca falar de recursos.
5. **Nomes dos pacotes sempre em inglês**, como no site. «Emigrantes» com «e» (portugueses que vivem fora).
6. Nunca: morada, «Barcelos», «SumUp», parcerias, «especialista», nomes de clientes, casos reais. «Contacto», nunca «Consultas» no bloco de identificação (o serviço chama-se «consulta jurídica»).
7. Áreas: explicar como o escritório trabalha nessa área e o que a pessoa deve reunir; regras jurídicas só em termos gerais. Número de artigo só se confirmado no texto oficial no próprio dia; na dúvida, não citar.
   **Decisão do Dr. Miguel (4 dez. 2026):** nas peças de áreas, sempre que o texto tiver uma regra com base legal (prazo, direito, dever), a tarefa confirma o artigo no texto oficial antes de agendar e junta a referência à legenda, na frase da regra: «(artigo 179.º, n.º 1, da Lei n.º 98/2009)». Como confirmar sem pedir autorização: WebSearch com allowed_domains ["pgdlisboa.pt","diariodarepublica.pt"] para obter a ligação do diploma e depois WebFetch da ligação do artigo devolvida ou derivada dela (padrão PGDL: lei_mostra_articulado.php?artigo_id=<nid>A<0NNN>&nid=<nid>&tabela=leis&pagina=1&ficha=1&nversao=). Se não for possível confirmar, a regra fica em termos gerais e sem número.
8. Texto humanizado (secção 9 da tarefa diária), justificado sem hifenização, frases curtas, «você». Máx. ~40 palavras por diapositivo; legenda até ~120 palavras + contactos + nota + hashtags.
9. Legenda termina com o bloco de contactos habitual e:
   - peças de avenças: «Informação geral. As condições completas constam do contrato e de mcgadvogado.pt/avencas.html»
   - restantes: «Conteúdo informativo. Não dispensa a análise do caso concreto por um advogado.»
10. Hashtags: exatamente 5 — #Portugal #DefendaOsSeusDireitos + as 3 indicadas. Primeiro comentário: o indicado (máx. 1 emoji); se já tiver sido usado noutra peça, escreve outro.
11. **Heranças fora dos pacotes (decisão do Dr. Miguel, 3 dez. 2026):** nenhum pacote inclui heranças. No Super Premium Emigrantes nunca escrever «heranças simples», «habilitação de herdeiros», «partilha por acordo» nem «inventário».
12. **Linha das peças de avenças (decisão do Dr. Miguel, 23 dez. 2026: «Sem dúvida, as próximas peças devem seguir esta linha»):** segue-se o carrossel do Personal Lawyer Super Premium de 23 dez. (modelos/como-trabalhamos-2026-12-23/gen.py, 7 diapositivos; prevalece sobre os geradores de avenças anteriores).
   - **Pouco texto e nada técnico:** em cada diapositivo, um título curto e, no máximo, três linhas; linguagem do dia a dia. Primeiro o que o pacote dá à pessoa, só depois os números.
   - **Ideias a pôr em destaque**, com as palavras dele: um advogado que já conhece a família, os negócios e os investimentos e está ao lado da pessoa no dia a dia; advocacia preventiva (ver onde podem nascer os problemas e indicar o caminho, para que nem cheguem a existir); soluções que protegem a família e fazem evoluir o trabalho, o negócio e os investimentos; tranquilidade para viver melhor e trabalhar com mais segurança jurídica e de forma mais fácil; acesso simples, fácil e direto ao advogado; uma parceria na vida pessoal e nos negócios.
   - **A avença como investimento:** a ideia fica só sugerida pelos factos («Prevenir custa menos do que remediar», as ações em tribunal já incluídas). Nunca escrever que «se paga a si própria», «muito vantajosa», «barata» nem comparar valores (regras 1 e 2).
   - **Condições e limites** (a partir de quando, o que não inclui, reduções): num só diapositivo «Às claras · O que convém saber», antes do fecho, e na legenda. Nunca se omitem.
   - Sem promessas: «antecipar», «prevenir» e «acompanhar» descrevem a forma de trabalhar, não garantem resultados (regra 4).

## Visual
- Fundo navy (#0F1F3D → #172D5E), dourado #e3c167, nunca preto. Selo fixo no topo esquerdo: «COMO TRABALHAMOS» (dourado, Archivo Black), e por baixo a etiqueta da linha: «CONSULTA JURÍDICA», «AVENÇAS · n/8», «ÁREAS DE PRÁTICA» ou «O ESCRITÓRIO».
- Capa (e, nos carrosséis, o fecho) com fotografia real do Unsplash com forte ligação ao tema: senhora atraente e cuidada a usar o telemóvel ou o portátil, a ler um documento, numa videochamada, em casa ou num escritório; nas peças sobre emigrantes, regra própria mais abaixo. Nunca repetir foto nem modelo (fotos/USADAS.md e fetch/*.txt). O fecho pode usar fotos/miguel-cover.jpg.
- **Peças sobre emigrantes (Dr. Miguel, 26 dez. 2026):** a capa mostra um sítio reconhecível no estrangeiro (monumento, avenida, cidade), a variar de país para país: Paris já saiu a 26 dez. (ver fotos/USADAS.md). Substitui a regra antiga de «sem país identificável». Modelo aprovado por ele: modelos/como-trabalhamos-2026-12-26/gen.py, com duas fotografias verdadeiras lado a lado (o sítio e as pessoas), separadas por filete dourado, ou uma fotografia verdadeira de pessoas nesse sítio. Nunca montar pessoas num cenário onde não estiveram. Continuam sem bandeiras nem matrículas, e sem nomes de países nas hashtags nem no texto, para falar a todos os emigrantes.
- **Sem datas festivas (Dr. Miguel, 23 dez. 2026):** nada que aluda ao Natal, à Páscoa, à passagem de ano ou a outras datas festivas, nem na fotografia (árvores, enfeites, luzes, presentes) nem no texto, na legenda, nas hashtags ou no primeiro comentário («Natal», «consoada», «2027»), porque a publicação fica datada.
- **Fotografias de família (Dr. Miguel, 23 dez. 2026):** quando a peça pedir uma família (por exemplo, os pacotes que abrangem o agregado), a foto mostra a família portuguesa típica como ele a descreveu: pai, mãe e dois filhos, rapaz e rapariga, caucasianos, de classe média alta, a sorrir, tranquilos, no sofá de casa.
- **Quando a fotografia representa o advogado (Dr. Miguel, 1 jan. 2027):** nas peças que falam do advogado ou em que a pessoa da fotografia seria lida como o advogado (a ouvir um cliente, a estudar o caso, em tribunal), usa-se sempre a fotografia verdadeira dele (fotos/miguel-oficial-*.jpg, fotos/miguel-cover.jpg), nunca uma modelo: «eu sou homem e na foto está uma mulher a ouvir a cliente». As modelos ficam para as peças em que a fotografia mostra o cliente ou o problema. Variar a fotografia e a composição de um dia para o outro.
- Diapositivos interiores: lista numerada grande com círculos dourados (como os passos dos Reels), ou cartão do pacote com o nome em inglês a dourado e o valor em destaque sóbrio (Playfair Display). Linha «Avenças»: estética premium da linha «Património» (filetes dourados finos, muito espaço, serifa), sem néon nem balões.
- Rodapé «MIGUEL COSTA GOMES · ADVOGADO» / «@MCG.ADVOGADO». 4:5 (1080x1350), JPEG 92, verificação de fundo navy por amostra de píxeis e folha de miniaturas antes de agendar.

---

## Calendário do feed (10h00; sábado 11h00)

### 1. [x] 2026-12-02 agenda/2026-12-02-0900-como-trabalhamos-consulta-passo-a-passo.json · qua 2 dez · CARROSSEL · CONSULTA JURÍDICA — «Como funciona a consulta, passo a passo»
- S1 (foto: senhora ao telemóvel, ar decidido): «Precisa de um advogado. **O que acontece depois do primeiro contacto?**» · DESLIZE
- S2: 1. Contacto — WhatsApp, telefone, e-mail ou formulário. Diga em poucas palavras o que se passa e se recebeu alguma carta com prazo.
- S3: 2. Atendimento — confirmamos se o assunto é da nossa área e indicamos os documentos a enviar. 3. Pagamento da consulta — 100 €, por cartão, MB WAY, transferência ou numerário.
- S4: 4. Envio da situação e dos documentos, por e-mail ou WhatsApp. 5. Análise prévia — se faltar alguma coisa, pedimos.
- S5: 6. Parecer escrito — a posição, as opções e o passo seguinte. 7. Esclarecimento de dúvidas, se precisar: videochamada, WhatsApp ou presencialmente (cerca de 30 minutos).
- S6 (fecho): «Se decidir avançar, os honorários são acordados antes de começar. **Os 100 € da consulta são descontados.**» + contactos.
- Legenda (gancho): «Muita gente adia falar com um advogado por não saber como funciona. Fica aqui o percurso, do primeiro contacto ao parecer escrito.» + os 7 passos resumidos.
- Hashtags: #consultajurídica #advogado #direitos · Comentário: «Já alguma vez pediu um parecer escrito a um advogado? Sim ou não?»

### 2. [x] 2026-12-03 agenda/2026-12-03-0900-como-trabalhamos-o-que-e-avenca.json · qui 3 dez · CARROSSEL (11) · AVENÇAS — «O que é uma avença com um advogado?» (a pedido do Dr. Miguel a 3 dez.: passou de imagem a carrossel com capa Portugal/Paris, índice, 1 diapositivo por pacote com foto e valor, e fecho com as condições comuns; aprovado por ele a 3 dez. («O carrossel está pronto.»); gerador modelos/como-trabalhamos-2026-12-03/gen_carrossel.py)
- Título: «Uma avença é ter um advogado que já conhece o seu caso.» Texto: «Paga um valor por ano e conta com acompanhamento jurídico continuado: questões por escrito, análise de documentos, revisão de contratos, e redução nos honorários das ações. Há 8 pacotes, para necessidades diferentes.»
- Legenda: explicar a ideia (não ter de contar tudo de novo a cada problema), listar os 8 nomes e o valor anual de cada um (Essential 240 €; Essential Plus Videoconferência 480 €; Certified Translations 600 €; Personal Lawyer Premium 1.200 € ou 12 × 130 €; Premium Emigrantes 1.200 € ou 12 × 130 €; Super Premium 5.000 €; Super Premium Emigrantes 5.000 €; Tailor-Made sob proposta). «Nos próximos dias, explicamos cada um.»
- Hashtags: #avença #advogado #apoiojurídico · Comentário: «Sabia que era possível ter um advogado por avença? Sim ou não?»

### 3. [x] 2026-12-04 agenda/2026-12-04-0900-como-trabalhamos-acidentes-de-trabalho.json · sex 4 dez · CARROSSEL · ÁREAS — Acidentes de trabalho
- S1 (foto: trabalhadora com braço ao peito ou em fisioterapia, ar sério): «Acidente de trabalho. **Como acompanhamos o seu caso.**»
- S2: Os acidentes de trabalho correm no Tribunal do Trabalho, com regras próprias. A seguradora não decide sozinha o que lhe é devido.
- S3: O que reunir: participação do acidente, relatórios e boletins de alta, recibos de vencimento, despesas de deslocação e de saúde.
- S4: A alta da seguradora não fecha o assunto. Se ficou com sequelas, a incapacidade é avaliada no tribunal, por junta médica.
- S5: Atenção ao tempo: o direito à reparação tem prazo — em regra, um ano a contar da alta formalmente comunicada. Guarde a carta da alta.
- S6 (fecho): «Acompanhamos o processo da participação à junta médica, também por videochamada.» + contactos.
- Hashtags: #acidentedetrabalho #seguradora #trabalhadores · Comentário: «Já teve um acidente de trabalho? Responda só com sim ou não.»

### 4. [x] 2026-12-05 agenda/2026-12-05-0900-como-trabalhamos-esteja-onde-estiver.json · sáb 5 dez · IMAGEM · O ESCRITÓRIO — «Esteja onde estiver, estamos ao seu lado.»
- Foto: senhora numa videochamada no portátil, em casa. Texto: «Contacto por videochamada, WhatsApp ou e-mail, em todo o país e no estrangeiro. Presencialmente, se preferir. O que conta é a proximidade e a prontidão com que estamos ao seu lado.» (sem «rápido»).
- Legenda: o processo pode ser tratado sem deslocações; documentos por e-mail ou WhatsApp; assinaturas e procurações tratadas à distância quando a lei o permite.
- Hashtags: #videochamada #advogado #emigrantes · Comentário: «De onde nos está a ler? 🌍»

### 5. [x] 2026-12-12 agenda/2026-12-12-1900-como-trabalhamos-essential.json · dom 6 dez (recuperada a 12 dez., às 19h00 porque ao sábado as 16h00 são da peça em francês) · CARROSSEL · AVENÇAS 1/8 — Essential
- S1 (foto: senhora a escrever no telemóvel no sofá): «**Essential.** Uma questão por mês, respondida por escrito.»
- S2: 12 consultas escritas por ano, uma por mês. As que não usar acumulam até três.
- S3: Uma questão por consulta, sem anexos, enviada pelo formulário do site. A resposta vem por escrito. Um pedido de esclarecimento conta como nova consulta.
- S4: Abrange o titular, o cônjuge e os filhos que vivem consigo. Redução de 10 % nos honorários fixos de ações.
- S5: 240 € por ano. Contrato anual, renovado automaticamente. A redução aplica-se a partir do 4.º mês, a assuntos surgidos depois da adesão.
- S6 (fecho): «Para quem quer tirar dúvidas jurídicas do dia a dia antes de decidir.» + «Condições completas em mcgadvogado.pt/avencas.html» + contactos.
- Hashtags: #avença #consultajurídica #família · Comentário: «Quantas dúvidas jurídicas teve este ano? Responda com um número.»

### 6. [x] 2026-12-13 agenda/2026-12-13-1600-como-trabalhamos-consulta-100-euros.json · seg 7 dez (recuperada a 13 dez., às 16h00) · IMAGEM · CONSULTA JURÍDICA — «Os 100 € da consulta não se perdem.»
- Foto: senhora a assinar ou a ler um documento à mesa. Texto: «A consulta jurídica custa 100 € e inclui a análise prévia, o parecer escrito e o esclarecimento de dúvidas. Se decidir avançar com o assunto, o valor é descontado nos honorários.»
- Legenda: honorários acordados antes de começar; fatura-recibo depois do pagamento; formas de pagamento.
- Hashtags: #consultajurídica #honorários #advogado · Comentário: «Antes de avançar, prefere ter a opinião de um advogado por escrito? Sim ou não?»

### 7. [x] 2026-12-14 agenda/2026-12-14-1600-como-trabalhamos-familia-e-menores.json · ter 8 dez (recuperada a 14 dez., às 16h00) · CARROSSEL · ÁREAS — Família e menores
- S1 (foto: mãe com filho pequeno, ambiente sereno): «Família e menores. **Como trabalhamos.**»
- S2: Divórcio, responsabilidades parentais, pensão de alimentos, autorização para viajar com os filhos, atualização de pensões.
- S3: Primeiro, ouvimos. Depois explicamos as opções: acordo, mediação ou tribunal. A decisão é sua.
- S4: O que reunir: certidões de casamento e de nascimento, acordo ou sentença anterior, despesas dos filhos, mensagens importantes.
- S5: Os filhos vêm primeiro. Sempre que é possível um acordo que os proteja, é por aí que começamos.
- S6 (fecho): «Explicação clara, decisão sua.» + contactos.
- Hashtags: #direitodafamília #divórcio #pensãodealimentos · Comentário: «Acha que os acordos de família devem ser revistos de tempos a tempos? Sim ou não?»

### 8. [x] 2026-12-15 agenda/2026-12-15-1900-como-trabalhamos-essential-plus-videoconferencia.json · qua 9 dez (recuperada a 15 dez., às 19h00 porque à terça as 16h00 são da peça em inglês) · CARROSSEL · AVENÇAS 2/8 — Essential Plus Videoconferência
- S1 (foto: senhora numa videochamada com documentos na mesa): «**Essential Plus Videoconferência.** Questões por escrito, documentos analisados e conversa por vídeo.»
- S2: Inclui tudo o que o Essential inclui: 12 consultas escritas por ano.
- S3: Mais 12 análises de documentos por ano: um PDF até 10 páginas, com parecer escrito. As não usadas acumulam até três.
- S4: Se restar alguma dúvida, videoconferência até 30 minutos, em horário proposto pelo escritório.
- S5: Titular, cônjuge e filhos que vivem consigo. Redução de 20 % nos honorários fixos de ações. 480 € por ano.
- S6 (fecho): «Para quem recebe cartas, contratos e notificações e quer saber o que significam.» + site + contactos.
- Hashtags: #avença #videochamada #documentos · Comentário: «Qual é o documento que mais dúvidas lhe dá? Contrato, carta das Finanças ou outro?»

### 9. [x] 2026-12-16 agenda/2026-12-16-1600-como-trabalhamos-parecer-escrito.json · qui 10 dez (recuperada a 16 dez., às 16h00) · IMAGEM · CONSULTA JURÍDICA — «O que recebe: um parecer escrito.»
- Foto: senhora a ler um documento impresso com atenção. Texto: «No fim da consulta jurídica fica com um parecer escrito: a nossa posição sobre o seu caso, as opções que tem e o passo seguinte. Pode lê-lo com calma e guardá-lo.» (frase mudada a pedido do Dr. Miguel a 16 dez.: não quer «mostrá-lo a quem quiser» nem «para o futuro»)
- Hashtags: #parecerjurídico #consultajurídica #direitos · Comentário: «Prefere explicações por escrito ou de viva voz?»

### 10. [x] 2026-12-11 agenda/2026-12-11-1100-como-trabalhamos-partilhas-e-herancas.json · sex 11 dez · CARROSSEL · ÁREAS — Partilhas e heranças
- S1 (foto: família à mesa numa casa antiga, ou senhora com fotografias de família): «Partilhas e heranças. **Como trabalhamos.**»
- S2: Habilitação de herdeiros, partilha por acordo, inventário quando os herdeiros não se entendem, heranças com imóveis e contas no estrangeiro.
- S3: O que reunir: certidão de óbito, testamento (se houver), cadernetas prediais, certidões do registo predial, extratos bancários.
- S4: Muitas vezes, o primeiro passo é pôr todos a falar com a mesma informação. Quando não há acordo, o inventário avança.
- S5: Vive fora? Grande parte do processo trata-se à distância, por videochamada e procuração.
- S6 (fecho): contactos.
- Hashtags: #herança #partilhas #herdeiros · Comentário: «Há alguma herança por partilhar na sua família? Sim ou não?»

### 11. [x] 2026-12-12 agenda/2026-12-12-1100-como-trabalhamos-horario-e-linguas.json · sáb 12 dez · IMAGEM · O ESCRITÓRIO — Horário e línguas
- Foto: senhora a trabalhar ao fim do dia em casa, luz quente. Texto: «Por marcação, de segunda a sexta, das 8h às 21h. Ao sábado de manhã, só em casos muito específicos. Atendimento em português e inglês, com boa compreensão de francês.»
- Legenda: o horário alargado pensa em quem trabalha durante o dia e em quem vive noutro fuso horário.
- Hashtags: #advogado #emigrantes #horário · Comentário: «A que horas lhe dá mais jeito tratar de assuntos pessoais? Manhã, hora de almoço ou noite?»

### 12. [x] 2026-12-13 agenda/2026-12-13-1000-como-trabalhamos-certified-translations.json · dom 13 dez · CARROSSEL · AVENÇAS 3/8 — Certified Translations
- S1 (foto: senhora com documentos e passaporte/pasta, ar profissional, sem bandeiras): «**Certified Translations.** Traduções português ↔ inglês, revistas e certificadas por advogado.»
- S2: 3 documentos por trimestre. Os não usados não passam para o trimestre seguinte.
- S3: Até 10 páginas por documento. Cada bloco adicional de 10 páginas conta como um documento.
- S4: Cada tradução é revista e certificada pelo advogado. Só português ↔ inglês, e só no âmbito deste pacote.
- S5: 600 € por ano. Redução de 10 % nos honorários fixos de ações.
- S6 (fecho): «Para quem trata regularmente de documentos entre Portugal e países de língua inglesa.» + site + contactos.
- Hashtags: #traduçãocertificada #documentos #emigrantes · Comentário: «Já precisou de traduzir um documento oficial? Sim ou não?»

### 13. [x] 2026-12-17 agenda/2026-12-17-1900-como-trabalhamos-carta-com-prazo.json · seg 14 dez (recuperada a 17 dez., às 19h00 porque à quinta as 16h00 são do Reel bilingue) · IMAGEM · CONSULTA JURÍDICA — «Recebeu uma carta com prazo? Diga-o logo.»
- Foto: senhora a abrir um envelope, preocupada. Texto: «No primeiro contacto, indique se recebeu alguma carta, notificação ou citação e em que data. Há prazos que não esperam. Guarde o envelope: a data conta.»
- Hashtags: #prazos #notificação #direitos · Comentário: «Costuma guardar os envelopes das cartas oficiais? Sim ou não?»

### 14. [x] 2026-12-15 agenda/2026-12-15-1000-como-trabalhamos-direito-do-trabalho.json · ter 15 dez · CARROSSEL · ÁREAS — Direito do trabalho
- S1 (foto: trabalhadora num armazém ou escritório, ar sério): «Direito do trabalho. **Como trabalhamos.**»
- S2: Despedimento, salários em atraso, falsos recibos verdes, horas extra, férias e as contas finais quando o contrato acaba.
- S3: O que reunir: contrato, recibos de vencimento, cartas da empresa, registos de horário, mensagens e e-mails de trabalho. Fotografias legíveis servem.
- S4: Num despedimento comunicado por escrito, o prazo para se opor em tribunal é, em regra, de 60 dias (Código do Trabalho, artigo 387.º, n.º 2). Antes de assinar o que quer que seja, perceba o que está a assinar.
- S5: Fazemos as contas consigo, parcela a parcela: o que lhe pagaram e o que a lei manda pagar.
- S6 (fecho): contactos.
- Hashtags: #direitodotrabalho #despedimento #trabalhadores · Comentário: «Já recebeu um recibo de vencimento que não percebeu? Sim ou não?»

### 15. [x] 2026-12-16 agenda/2026-12-16-1000-como-trabalhamos-personal-lawyer-premium.json · qua 16 dez · CARROSSEL · AVENÇAS 4/8 — Personal Lawyer Premium
- S1 (foto: empresária ao telemóvel num escritório elegante): «**Personal Lawyer Premium.** Um advogado pessoal, cerca de 2 horas por mês.»
- S2: Cerca de 2 horas por mês, em blocos de 15 minutos que não acumulam. Reuniões e videochamadas contam nessas horas.
- S3: As questões seguem primeiro por escrito. WhatsApp respondido às terças e sextas, das 17h às 19h. Até 4 chamadas agendadas por mês.
- S4: Uma carta, requerimento ou resposta a notificação por mês (até 2 páginas). 4 revisões de contratos por ano, uma por trimestre, até 10 páginas cada. Até 2 assuntos novos por mês.
- S5: Agenda de prazos com avisos e uma reunião anual, fora das 2 horas. Redução de 30 % nos honorários fixos de ações. 1.200 € por ano, ou 12 prestações de 130 €.
- S6 (fecho): «Abrange o titular.» + site + contactos.
- Hashtags: #advogadopessoal #avença #empresários · Comentário: «Quantos contratos assinou este ano? Responda com um número.»

### 16. [x] 2026-12-17 agenda/2026-12-17-1000-como-trabalhamos-formas-de-pagamento.json · qui 17 dez · IMAGEM · O ESCRITÓRIO — Formas de pagamento
- Foto: mãos de senhora com cartão e telemóvel (sem marcas visíveis). Texto: «Numerário, MB WAY, transferência bancária, cartão bancário, Stripe ou Revolut. Também em prestações, com cartão Visa ou Mastercard, ou por pagamento faseado bancário. Fatura-recibo depois do pagamento.»
- Hashtags: #honorários #advogado #pagamentos · Comentário: «Qual é a forma de pagamento que mais usa no dia a dia?»

### 17. [x] 2026-12-18 agenda/2026-12-18-1600-como-trabalhamos-acidentes-de-viacao.json · sex 18 dez · CARROSSEL · ÁREAS — Acidentes de viação
- S1 (foto: senhora com colar cervical ou junto a carro acidentado, sem matrícula): «Acidente de viação. **Como trabalhamos.**»
- S2: Condutores sem culpa, passageiros, peões e ciclistas feridos. A indemnização pede-se à seguradora do veículo que causou o acidente.
- S3: O que reunir: declaração amigável ou auto da polícia, fotografias, relatórios médicos, recibos de despesas, prova de rendimentos.
- S4: Cada despesa conta: tratamentos, deslocações, dias sem trabalhar. Guarde os recibos desde o primeiro dia.
- S5: Apresentamos a reclamação à seguradora e discutimos a proposta consigo. Se não houver acordo, o caso segue para tribunal.
- S6 (fecho): contactos.
- Hashtags: #acidentedeviação #seguradora #indemnização · Comentário: «Depois de um acidente, guardou todos os recibos? Sim ou não?»

### 18. [x] 2026-12-19 agenda/2026-12-19-1100-como-trabalhamos-qual-pacote-para-quem.json · sáb 19 dez · IMAGEM · AVENÇAS — «Qual pacote para quem?»
- Fundo navy com lista sóbria: «Dúvidas do dia a dia → Essential · Documentos para analisar → Essential Plus Videoconferência · Traduções regulares PT ↔ EN → Certified Translations · Assuntos todos os meses → Personal Lawyer Premium · Vive fora de Portugal → Personal Lawyer Premium Emigrantes · Família e ações em tribunal → Personal Lawyer Super Premium · Vive fora, com património em Portugal → Personal Lawyer Super Premium Emigrantes · Outra necessidade → Tailor-Made.» (sem foto ou com foto pequena; é informação objetiva, sem «o melhor»).
- Hashtags: #avença #advogado #apoiojurídico · Comentário: «Qual destes se parece mais com a sua situação?»

### 19. [x] 2026-12-20 agenda/2026-12-20-1000-como-trabalhamos-personal-lawyer-premium-emigrantes.json · dom 20 dez · CARROSSEL · AVENÇAS 5/8 — Personal Lawyer Premium Emigrantes
- S1 (foto: senhora num apartamento estrangeiro, videochamada ao fim do dia, sem país identificável): «**Personal Lawyer Premium Emigrantes.** Um advogado em Portugal, onde quer que viva.»
- S2: Inclui tudo o que o Personal Lawyer Premium inclui: cerca de 2 horas por mês, questões por escrito, chamadas agendadas, uma carta por mês e revisões de contratos.
- S3: Representação fiscal em Portugal e tratamento das notificações das Finanças.
- S4: Contacto por WhatsApp, e-mail e videochamada, onde quer que esteja. Redução de 30 % nos honorários fixos de ações. Não inclui representação global em Portugal nem ações judiciais.
- S5: 1.200 € por ano, ou 12 prestações de 130 €. Abrange o titular.
- S6 (fecho): site + contactos.
- Hashtags: #emigrantes #portuguesesnoestrangeiro #representaçãofiscal · Comentário: «Há quantos anos vive fora de Portugal? Responda com um número.»

### 20. [x] 2026-12-21 agenda/2026-12-21-1000-como-trabalhamos-que-documentos-enviar.json · seg 21 dez · IMAGEM · CONSULTA JURÍDICA — «Que documentos enviar?» (nota de 20 dez.: o ficheiro agenda/2026-12-21-1600-como-trabalhamos-familia-e-menores.json é uma republicação da entrada 7, só no Instagram; não é a peça do dia nem a substitui)
- Foto: senhora a fotografar documentos com o telemóvel. Texto: «Tudo o que tiver por escrito sobre o assunto: cartas, notificações, contratos, recibos, mensagens. Fotografias legíveis servem, por e-mail ou WhatsApp. Se alguma carta trouxer prazo, diga-o logo. O que faltar, pedimos na análise prévia.»
- Hashtags: #documentos #consultajurídica #direitos · Comentário: «Guarda os documentos em papel ou no telemóvel?»

### 21. [x] 2026-12-22 agenda/2026-12-22-1000-como-trabalhamos-portugueses-no-estrangeiro.json · ter 22 dez · CARROSSEL · ÁREAS — Portugueses no estrangeiro (guia ESTRANGEIRO; S5 leva também o horário da entrada 11)
- S1 (foto: senhora com mala de viagem à porta de casa de família, Natal discreto): «Vive fora? **Os seus assuntos em Portugal tratados à distância.**»
- S2: Heranças e partilhas, compra e venda de casa, Finanças, divórcio e filhos, acidentes nas férias, outros.
- S3: Representação global em Portugal, incluindo a representação forense e a representação fiscal, de forma englobada.
- S4: Não precisa de vir a Portugal para começar: reunião por videochamada, documentos por e-mail ou WhatsApp, procuração para o advogado o representar.
- S5: Atendimento em português e inglês, com boa compreensão de francês.
- S6 (fecho): «Esteja onde estiver, estamos ao seu lado.» + contactos.
- Hashtags: #emigrantes #portuguesesnoestrangeiro #herança · Comentário: «Vem a Portugal neste Natal? Sim ou não? 🎄»

### 22. [x] 2026-12-23 agenda/2026-12-23-1000-como-trabalhamos-personal-lawyer-super-premium.json · qua 23 dez · CARROSSEL · AVENÇAS 6/8 — Personal Lawyer Super Premium (guia CONSULTA, por não haver guia de avenças; valores confirmados no site a 23 dez.; refeita várias vezes a pedido do Dr. Miguel a 23 dez.; capa com a fotografia que ele escolheu entre 20 (n.º 15 de modelos/como-trabalhamos-2026-12-23/escolha-fotos.md: pai, mãe e duas filhas a correr num jardim), sem elementos festivos, 7 diapositivos com pouco texto e ênfase na advocacia preventiva: «Um advogado ao seu lado, todos os dias», que já conhece a família, os negócios e os investimentos; «Antecipar os problemas, antes de existirem»; «Viver melhor. Trabalhar com mais segurança jurídica»; «Um investimento: prevenir custa menos do que remediar», com 4 ações em tribunal por ano já incluídas; os S2 a S6 abaixo são o guião anterior)
- S1 (foto: empresária elegante num interior de bom gosto): «**Personal Lawyer Super Premium.** Acompanhamento jurídico próximo, com ações em tribunal incluídas.»
- S2: Utilização razoável até 4 horas por mês. Contacto direto em todos os dias úteis, das 17h às 19h; as questões começam por escrito.
- S3: Urgências reais atendidas de segunda a sexta, dentro do horário do escritório. 8 revisões de contratos por ano, duas por trimestre.
- S4: 4 ações em tribunal por ano, uma por trimestre, que não acumulam: família, cível, trabalho e penal, sem limite de valor, divórcio incluído. A primeira a partir do 4.º mês.
- S5: Contacto com o titular; ações para todo o agregado familiar. Ficam de fora a cobrança de dívidas e a parte dos honorários que dependa do resultado. Redução de 40 % nas ações não incluídas.
- S6 (fecho): «5.000 € por ano.» + site + contactos.
- Hashtags: #advogadopessoal #família #empresários · Comentário: «Para si, o que pesa mais num advogado: estar contactável ou conhecer o seu caso?»

### 23. [x] 2026-12-24 agenda/2026-12-24-1000-como-trabalhamos-cada-cliente-pelo-nome.json · qui 24 dez · IMAGEM · O ESCRITÓRIO — «Cada cliente, pelo nome.» (era «Véspera de Natal»; mudada a 23 dez. 2026 pela regra do Dr. Miguel de não haver alusões a datas festivas)
- Foto: senhora em casa, ambiente sereno, sem decoração de Natal. Texto: «Cada cliente, pelo nome. Cada processo, ao pormenor. Esteja onde estiver, estamos ao seu lado.» (sem horário especial nem promessas).
- Hashtags: #advogado #atendimento #família · Comentário: «Prefere tratar dos seus assuntos por telefone, por mensagem ou em pessoa?»

### 24. [x] 2026-12-25 agenda/2026-12-25-1000-como-trabalhamos-explicacao-clara-decisao-sua.json · sex 25 dez · IMAGEM · O ESCRITÓRIO — «Explicação clara, decisão sua.» (guia CONSULTA; Unsplash em baixo, usada fotografia já descarregada e nunca publicada)
- Foto: senhora a conversar ao telefone junto à janela, luz de inverno. Texto: «Explicamos o seu caso em linguagem simples: as opções que tem e os riscos de cada uma. Depois, quem decide é sempre você.»
- Hashtags: #direitos #advogado #família · Comentário: «Já assinou algum documento sem o perceber bem? Sim ou não?»

### 25. [x] 2026-12-26 agenda/2026-12-26-1100-como-trabalhamos-personal-lawyer-super-premium-emigrantes.json · sáb 26 dez · CARROSSEL · AVENÇAS 7/8 — Personal Lawyer Super Premium Emigrantes (guia AVENÇA; valores confirmados no site a 26 dez.; reescrita a 23 dez. 2026 na linha da regra 12)
- S1 (foto: família portuguesa a viver fora, como na regra das fotografias de família, tranquila, em casa ou num jardim; ambiente fora de Portugal mas sem país identificável; sem elementos festivos): «**Personal Lawyer Super Premium Emigrantes.** O seu advogado em Portugal já conhece a sua família e o que cá tem.»
- S2 (O QUE É): «Um advogado em Portugal, ao seu lado todos os dias.» Já conhece a sua família, a casa, os negócios e os investimentos que cá tem.
- S3 (ADVOCACIA PREVENTIVA): «Antecipar os problemas, antes de existirem.» Quem vive fora costuma saber dos problemas tarde. Aqui, há quem os veja a tempo e lhe indique o caminho.
- S4 (TRANQUILIDADE): «Representado em Portugal, esteja onde estiver.» Representação global e representação fiscal em Portugal (sem a declaração de IRS). As deslocações em sua representação estão sempre incluídas. Fala diretamente com o advogado nos dias úteis; até 4 horas por mês; 8 contratos revistos por ano.
- S5 (UM INVESTIMENTO): «Prevenir custa menos do que remediar.» 4 ações em tribunal por ano, já incluídas: família, cível, trabalho e penal, para todo o agregado familiar. (Sem heranças: ver regra 11.)
- S6 (ÀS CLARAS · O que convém saber): Uma ação por trimestre, a primeira a partir do 4.º mês, sem limite de valor. O que não inclui, tal como estiver no site no dia. Oposição à renovação também por e-mail, com recibo de leitura.
- S7 (fecho): «5.000 € por ano.» + site + contactos.
- Hashtags: #emigrantes #portuguesesnoestrangeiro #representaçãofiscal · Comentário: «Tem casa ou terreno em Portugal enquanto vive fora? Sim ou não?»

### 26. [x] 2026-12-27 agenda/2026-12-27-1100-como-trabalhamos-defesa-criminal.json · dom 27 dez (às 11h00) · CARROSSEL · ÁREAS — Defesa criminal
- S1 (foto: senhora sentada, em silêncio, ambiente noturno; nunca associar etnia ao crime): «Defesa criminal. **Como trabalhamos.**»
- S2: Constituição de arguido, interrogatórios, acusações, julgamentos. E também quem foi vítima de um crime.
- S3: Antes de falar, saiba os seus direitos. O arguido tem direito a ser assistido por um defensor em todos os atos em que participe e a não responder a perguntas sobre os factos que lhe são imputados.
- S4: O que reunir: a notificação recebida, o termo de identidade e residência, e tudo o que tiver sobre os factos.
- S5: Cada palavra conta. Preparamos consigo cada diligência.
- S6 (fecho): contactos.
- Hashtags: #arguido #direitopenal #defesa · Comentário: «Sabia que o arguido pode ficar em silêncio? Sim ou não?» (S3 confirmado a 20 dez. 2026 no Código de Processo Penal, artigo 61.º, n.º 1, alíneas d) e f): https://pgdlisboa.pt/leis/lei_print_articulado.php?artigo_id=&nid=199&nversao=&tabela=leis&tabela=leis; juntar a referência à legenda, na frase da regra)

### 27. [x] 2026-12-28 agenda/2026-12-28-1000-como-trabalhamos-tailor-made.json · seg 28 dez · IMAGEM · AVENÇAS 8/8 — Tailor-Made (guia AVENÇA; a 28 dez. o site não esteve acessível à tarefa: texto conforme o guia AVENÇA de 26 dez. e o carrossel aprovado de 3 dez.; reescrita a 23 dez. 2026 na linha da regra 12)
- Foto: senhora numa reunião discreta com papéis, ambiente tranquilo, sem elementos festivos. Texto: «**Tailor-Made.** À medida da sua vida e dos seus negócios. Quando nenhum dos pacotes serve, fazemos uma proposta só para si.» Na legenda, não na imagem: «Sem valor mínimo, por um valor substancialmente inferior à soma dos serviços contratados à parte.» O âmbito, os limites e as condições constam da proposta.
- Desenho (ESTILO MCG): uma folha de proposta, «Exemplo ilustrativo», com linhas por preencher: questões, contratos, reuniões, outros. Guia AVENÇA.
- Hashtags: #avença #advogado #empresas · Comentário: «Um pacote à medida faz-lhe mais sentido do que um pacote fixo? Sim ou não?»

### 28. [x] 2026-12-29 agenda/2026-12-29-1000-como-trabalhamos-arrendamento.json · ter 29 dez · CARROSSEL · ÁREAS — Arrendamento (guia SENHORIO; regras em termos gerais, sem artigos, por não ter sido possível abrir o texto oficial nem o site a 29 dez.)
- S1 (foto: senhora à porta de um apartamento com chaves e uma carta na mão, ar preocupado): «Arrendamento. **Antes da carta, a conta e a data.**»
- S2: Senhorio ou inquilino, começamos pelo mesmo: o contrato. Quando começou, quando acaba e o que ficou combinado. (documento com a data de fim assinalada)
- S3: Depois, as rendas: o que se pagou, quando e como. (talão com os meses, um por pagar)
- S4: Uma carta bem feita, enviada a tempo, evita muitos processos. A forma e o prazo contam. (carta registada com aviso de receção, os dois pontos assinalados)
- S5: Quando não há acordo, há dois caminhos: o procedimento especial de despejo ou o tribunal. Explicamos qual serve. (dois caminhos lado a lado)
- S6 (fecho): retrato do Dr. Miguel e um só pedido: comente SENHORIO. Contactos só na legenda. Na legenda: o que reunir (contrato, recibos de renda, cartas trocadas, fotografias da casa, outros).
- Hashtags: #arrendamento #senhorio #inquilino · Comentário: «É senhorio ou inquilino?»

### 29. [x] 2026-12-30 agenda/2026-12-30-1000-como-trabalhamos-avencas-condicoes-comuns.json · qua 30 dez · CARROSSEL · AVENÇAS — Condições comuns (guia AVENÇA; a 30 dez. o site não esteve acessível à tarefa: condições e valores conforme o guia AVENÇA de 26 dez.; sem a frase dos 14 dias; capa com fotos/ct-sp-f4-11.jpg; reescrita a 23 dez. 2026 na linha da regra 12: pouco texto, uma ideia por diapositivo)
- S1 (foto: casal ou família tranquila no sofá de casa, a ler um documento; sem elementos festivos): «Avenças. **Tudo às claras, desde o primeiro dia.**»
- S2 (COMO COMEÇA): «Simples, fácil e direto.» Escolhe o pacote no site. Recebe por WhatsApp o contrato e a ligação de pagamento. Feito o pagamento, o acompanhamento começa. (três passos)
- S3 (UM ANO DE CADA VEZ): Contrato anual, renovado automaticamente. Na renovação, o valor é atualizado pelo índice de preços no consumidor. Para não renovar, carta registada até 60 dias antes do fim. (calendário de 12 meses com os últimos dois assinalados)
- S4 (NAS AÇÕES EM TRIBUNAL): A redução nos honorários fixos aplica-se a partir do 4.º mês, a assuntos surgidos depois da adesão. (linha do tempo com o 4.º mês a dourado)
- S5 (PAGAMENTO): Anual, de uma vez, ou em prestações no cartão de crédito. O Personal Lawyer Premium e o Personal Lawyer Premium Emigrantes também podem pagar-se por mês, com compromisso de 12 meses. Todos os valores são finais. (dois talões lado a lado). A frase dos 14 dias para resolver a adesão à distância só entra se for confirmada no dia no contrato ou no guia AVENÇA: a 27 dez. não apareceu na página das avenças.
- S6 (fecho): «Um advogado que já conhece a sua família e os seus negócios, o ano inteiro.» Um só pedido: comente AVENÇA. Site e contactos só na legenda.
- Hashtags: #avença #contratos #advogado · Comentário: «Lê sempre os contratos até ao fim antes de assinar? Seja sincero 🙂»

### 30. [x] 2026-12-31 agenda/2026-12-31-1000-como-trabalhamos-o-escudo-e-a-espada.json · qui 31 dez · IMAGEM · O ESCRITÓRIO — «O escudo e a espada» (guia CONSULTA; a 31 dez. o site não esteve acessível à tarefa e «contencioso» não pôde ser confirmado: na imagem ficou «Mais de 20 anos de experiência», como no bloco de contactos; era «Fim de ano»; mudada a 23 dez. 2026 pela regra do Dr. Miguel de não haver alusões a datas festivas)
- Foto: fotos/miguel-oficial-secretaria.jpg (fotografia oficial), sem retoque do rosto. Texto: «O Advogado é o escudo e a espada do seu Cliente.» + «Mais de 20 anos de contencioso.»
- Guia CONSULTA na etiqueta. Na legenda, uma ideia de cada lado, sem adjetivos: o escudo é ler antes de assinar, responder a tempo, prevenir; a espada é ir a tribunal quando não há outro caminho.
- Hashtags: #advogado #direitos #contencioso · Comentário: «O que mais valoriza num advogado? Numa palavra.»

> Entradas 31 a 44 acrescentadas a 26 dez. 2026. Cada uma indica o guia (regra do `agenda/README.md`): etiqueta na capa, 2.ª linha da legenda, apelo final e primeiro comentário. A pergunta de «Comentário» serve se o guia não estiver ativo no dia. As regras jurídicas estão em termos gerais: número de artigo só depois de confirmado no dia (regra 7).

### 31. [x] 2027-01-01 agenda/2027-01-01-1000-como-trabalhamos-o-mesmo-advogado.json · sex 1 jan · IMAGEM · O ESCRITÓRIO — «O mesmo advogado, do princípio ao fim.» (guia CONSULTA)
- Foto: fotos/miguel-oficial-retrato.jpg (o Dr. Miguel recusou a 1 jan. 2027 a senhora a conversar numa secretária: parecia uma advogada a ouvir a cliente, e o advogado é ele. Nas peças em que a fotografia representa o advogado, usa-se a fotografia verdadeira dele, nunca uma modelo). Texto: «Quem o ouve no primeiro contacto é quem estuda o seu caso, escreve as peças e vai consigo a tribunal.» Na legenda: «Não precisa de contar tudo de novo a cada passo.»
- Desenho (ESTILO MCG): linha com quatro pontos, o mesmo traço dourado do princípio ao fim: primeiro contacto, estudo, peças, tribunal.
- Hashtags: #advogado #atendimento #direitos · Comentário: «Já teve de explicar o mesmo problema a várias pessoas? Sim ou não?»

### 32. [ ] sáb 2 jan · CARROSSEL · AVENÇAS — «Um ano com um advogado ao lado» (guia AVENÇA; linha da regra 12; sem casos reais: situações do dia a dia, ditas como exemplos)
- S1 (foto: senhora em casa, ao portátil, tranquila): «Um ano com um advogado ao lado. **O que muda no dia a dia.**»
- S2 (ANTES DE ASSINAR): Chega um contrato. Antes de assinar, há quem o leia consigo. (contrato com uma cláusula assinalada)
- S3 (QUANDO CHEGA UMA CARTA): Finanças, seguradora, senhorio, outros. Percebe o que diz e o que tem de fazer. (envelope aberto com a data a vermelho)
- S4 (ANTES DE DECIDIR): Um negócio, uma casa, uma mudança de emprego. Pergunta primeiro, decide depois. (dois caminhos a partir do mesmo ponto)
- S5 (ÀS CLARAS · O que convém saber): Cada pacote tem o seu número de questões, horas ou documentos. Contrato anual, com renovação automática. Nenhum pacote inclui heranças. (ficha simples com três linhas)
- S6 (fecho): retrato do Dr. Miguel e um só pedido: comente AVENÇA. Site e contactos só na legenda.
- Hashtags: #avença #apoiojurídico #contratos · Comentário: «Qual foi o último contrato que assinou? Telefone, casa, trabalho ou outro?»

### 33. [ ] dom 3 jan · CARROSSEL · ÁREAS — Divórcio (guia DIVÓRCIO)
- S1 (foto: senhora pensativa à janela, sem rir): «Divórcio. **Por onde se começa.**»
- S2: Há dois caminhos: por acordo, na conservatória ou no tribunal, ou sem acordo, no tribunal. O primeiro passo é perceber em qual está. (caminho que se divide em dois)
- S3: O que é preciso decidir: filhos, casa, pensão de alimentos, bens e dívidas, outros. (planta de uma casa com um assunto em cada divisão)
- S4: O que reunir: certidão de casamento, certidões de nascimento dos filhos, documentos da casa, créditos e contas, outros. (pasta aberta)
- S5: Escrevemos o acordo consigo, ponto por ponto, para que se perceba bem o que se vai assinar. (acordo com os pontos numerados, «Exemplo ilustrativo»)
- S6 (fecho): retrato do Dr. Miguel e um só pedido: comente DIVÓRCIO, com «Basta a palavra, sem contar o seu caso.» Contactos só na legenda.
- Hashtags: #divórcio #direitodafamília #separação · Comentário: «Num divórcio, o que custa mais a decidir: a casa, as contas ou os horários dos filhos?»

### 34. [ ] seg 4 jan · CARROSSEL · CONSULTA JURÍDICA — «O que vem escrito no parecer» (guia CONSULTA; destaque ao parecer prévio escrito, como pediu o Dr. Miguel a 25 dez.)
- S1 (foto: senhora a ler um documento à mesa, com calma): «A sua consulta começa por escrito. **O que encontra no parecer.**»
- S2: 1. Os factos, como os percebemos. Se algo não estiver certo, corrige-se logo.
- S3: 2. A resposta à sua pergunta, em linguagem simples.
- S4: 3. Os caminhos possíveis, com os riscos e os custos de cada um.
- S5: 4. O passo seguinte e os prazos a respeitar. Só então, e se achar necessário, falamos.
- S6 (fecho): «100 €. Se decidir avançar, são descontados nos honorários.» + contactos.
- Hashtags: #parecerjurídico #consultajurídica #direitos · Comentário: «Já saiu de uma conversa sem saber ao certo o que fazer a seguir? Sim ou não?»

### 35. [ ] ter 5 jan · CARROSSEL · ÁREAS — A alta da seguradora (acidentes de trabalho, ângulo novo face à entrada 3; guia ACIDENTE)
- S1 (foto: trabalhadora com dores no ombro ou nas costas, ar sério): «Teve alta e continua com dores. **Como trabalhamos consigo.**»
- S2: Lemos o boletim de alta: a data, as lesões e a incapacidade que a seguradora indicou.
- S3: Vemos o que falta provar: exames, relatórios do seu médico, tratamentos que fez.
- S4: Explicamos a fase no tribunal do trabalho: o exame médico, a tentativa de conciliação e, se não concordar com o resultado, a junta médica.
- S5: Fazemos as contas consigo: retribuição, incapacidade e despesas. Não assine sem perceber o que está a aceitar.
- S6 (fecho): contactos.
- Hashtags: #acidentedetrabalho #juntamédica #incapacidade · Comentário: «Guardou o boletim de alta da seguradora? Sim ou não?» (respeitar o regime: tribunal do trabalho, sem negociação livre com a seguradora)

### 36. [ ] qua 6 jan · IMAGEM · AVENÇAS — «E se eu não usar tudo?» (guia AVENÇA)
- Foto: senhora ao telemóvel no sofá, a sorrir. Texto: «No Essential e no Essential Plus Videoconferência, as consultas escritas que não usar acumulam até três. Nos pacotes por horas, as horas não passam para o mês seguinte.» (confirmar no site, no dia)
- Hashtags: #avença #consultajurídica #advogado · Comentário: «Costuma deixar as dúvidas para depois ou trata logo delas?»

### 37. [ ] qui 7 jan · CARROSSEL · ÁREAS — Pensão de alimentos (guia PENSÃO)
- S1 (foto: mãe a fazer contas à mesa, com caderno, ar concentrado): «Pensão de alimentos em falta. **Como trabalhamos.**»
- S2: Começamos pelo que está escrito: o acordo ou a sentença, o valor, o dia do pagamento e a atualização anual.
- S3: Fazemos o mapa: mês a mês, o que foi pago, o que falta e o que nunca foi atualizado.
- S4: O que reunir: acordo ou sentença, extratos bancários, despesas de saúde e de escola com recibo.
- S5: Explicamos os caminhos: pedir o cumprimento no tribunal, cobrar os valores em falta ou alterar o valor, se a vida mudou.
- S6 (fecho): contactos.
- Hashtags: #pensãodealimentos #filhos #direitodafamília · Comentário: «As despesas de escola devem ser sempre divididas ao meio? Sim ou não?»

### 38. [ ] sex 8 jan · IMAGEM · O ESCRITÓRIO — «O que nos conta fica connosco.» (sigilo profissional; guia CONSULTA)
- Foto: senhora em conversa reservada, luz suave. Texto: «O sigilo profissional começa no primeiro contacto, mesmo que não venha a ser nosso cliente. Pode falar à vontade: é assim que se percebe um caso.»
- Hashtags: #sigiloprofissional #advogado #confiança · Comentário: «Sabia que o sigilo começa logo na primeira conversa? Sim ou não?»

### 39. [ ] sáb 9 jan · CARROSSEL · AVENÇAS — Para quem tem um negócio (guia AVENÇA; linha da regra 12)
- S1 (foto: empresária na sua loja ou atelier, sem marcas): «Tem um negócio. **E um advogado que o conhece?**»
- S2 (CONTRATOS): Fornecedores, clientes, arrendamento da loja. Lidos antes de assinar.
- S3 (PESSOAS): Contratar, mudar horários, terminar um contrato. Primeiro percebe as regras, depois decide.
- S4 (PREVENIR): Ver onde podem nascer os problemas e indicar o caminho, para que nem cheguem a existir.
- S5 (ÀS CLARAS · O que convém saber): Personal Lawyer Premium, 1.200 € por ano ou 12 prestações de 130 €; Personal Lawyer Super Premium, 5.000 € por ano, sem cobrança de dívidas; Tailor-Made, sob proposta.
- S6 (fecho): site + contactos.
- Hashtags: #empresários #avença #contratos · Comentário: «Qual é o contrato que mais dores de cabeça dá num negócio?»

### 40. [ ] dom 10 jan · CARROSSEL · ÁREAS — Representação fiscal e Finanças para quem vive fora (guia ESTRANGEIRO)
- S1 (foto: senhora a abrir correio, ao lado de um sítio reconhecível no estrangeiro que não seja Paris; ver a regra das peças sobre emigrantes): «Vive fora e as Finanças escrevem para Portugal. **Como trabalhamos.**»
- S2: Primeiro vemos a sua situação: a morada que consta nas Finanças, os bens que tem cá e se precisa de representante fiscal.
- S3: O que reunir: documento de identificação, comprovativo da morada no estrangeiro, cadernetas prediais, cartas das Finanças.
- S4: Tratamos das notificações: o que dizem, que prazo dão e o que se pode responder.
- S5: Tudo à distância: videochamada, documentos por e-mail ou WhatsApp e procuração.
- S6 (fecho): contactos. (não incluímos a declaração de IRS; no dia, confirmar em termos gerais quando é obrigatório ter representante fiscal, e na dúvida não o afirmar)
- Hashtags: #representaçãofiscal #emigrantes #finanças · Comentário: «A morada que tem nas Finanças é a atual? Sim ou não?»

### 41. [ ] seg 11 jan · CARROSSEL · CONSULTA JURÍDICA — «Como contar o seu caso em cinco linhas» (guia CONSULTA)
- S1 (foto: senhora a escrever no telemóvel, concentrada): «Como contar o seu caso. **Cinco linhas chegam.**»
- S2: 1. Quem: as pessoas ou empresas envolvidas. 2. O quê: o que aconteceu, sem rodeios.
- S3: 3. Quando: as datas que contam, mesmo aproximadas.
- S4: 4. Papéis: o que tem por escrito e o que assinou.
- S5: 5. O que quer saber: uma pergunta clara ajuda a dar uma resposta clara.
- S6 (fecho): «Se recebeu uma carta com prazo, comece por aí.» + contactos.
- Hashtags: #consultajurídica #direitos #advogado · Comentário: «O que é mais difícil: explicar o problema ou encontrar os papéis?»

### 42. [ ] ter 12 jan · CARROSSEL · ÁREAS — Vítima de crime (ângulo novo face à entrada 26; guia: ver se já há um próprio, senão CONSULTA)
- S1 (foto: senhora séria, em casa, luz de fim de tarde; sem violência nem etnia associada): «Foi vítima de um crime. **Como trabalhamos consigo.**»
- S2: Ouvimos com calma e no seu ritmo. A segurança vem primeiro: em perigo imediato, 112.
- S3: Explicamos a queixa: onde se apresenta, o que deve dizer e o prazo que pode existir.
- S4: O que guardar: mensagens, fotografias, relatórios médicos, nomes de testemunhas.
- S5: Pode ter um papel ativo no processo e pedir uma indemnização. Explicamos como e quando.
- S6 (fecho): contactos.
- Hashtags: #vítimas #queixacrime #direitopenal · Comentário: «Sabe a diferença entre queixa e denúncia? Sim ou não?»

### 43. [ ] qua 13 jan · IMAGEM · O ESCRITÓRIO — «Honorários combinados antes de começar.» (guia CONSULTA)
- Foto: senhora a ler uma proposta à mesa, descontraída. Texto: «Antes de qualquer trabalho, fica a saber o que vamos fazer e quanto custa. Dependem da complexidade e da fase do processo. Nada avança sem o seu acordo.»
- Hashtags: #honorários #transparência #advogado · Comentário: «Costuma perguntar o preço logo no início ou só no fim?»

### 44. [ ] qui 14 jan · CARROSSEL · AVENÇAS — «Avença ou consulta: qual a diferença?» (guia AVENÇA; informação objetiva, sem comparar valores nem dizer qual compensa)
- S1 (foto: senhora a pensar, com caderno): «Avença ou consulta? **São duas formas de trabalhar.**»
- S2 (CONSULTA JURÍDICA): Um assunto concreto. Análise dos documentos e parecer escrito. 100 €.
- S3 (AVENÇA): Acompanhamento ao longo do ano, com um advogado que já o conhece. 8 pacotes.
- S4 (QUANDO UMA, QUANDO OUTRA): Um problema que surgiu agora pede uma consulta. Dúvidas, contratos e papéis durante o ano são o terreno da avença.
- S5 (ÀS CLARAS · O que convém saber): A avença é um contrato anual, com renovação automática. A redução nos honorários das ações vale a partir do 4.º mês, para assuntos surgidos depois da adesão.
- S6 (fecho): site + contactos.
- Hashtags: #avença #consultajurídica #apoiojurídico · Comentário: «Quantas vezes por ano precisa de perguntar alguma coisa a um advogado? Um número.»
