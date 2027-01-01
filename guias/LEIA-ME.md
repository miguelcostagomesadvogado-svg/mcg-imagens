# Guias por palavra-chave (decisão do Dr. Miguel de 1 e 2 dez. 2026)

Quem comenta a palavra-chave de um guia numa publicação da MCG (Instagram ou Facebook) recebe o guia sozinho.

## Como funciona
- `guias.json`: um registo por guia (`palavra`, `aceita`, `titulo`, `ficheiro`, `link`, `ativo`).
- O publicador (`publicar/publicar.py`, `guia_pedido` e `enviar_guia`) lê os comentários de 10 em 10 minutos. Num comentário curto (até 6 palavras) com a palavra-chave de um guia **ativo**:
  envia o guia por **mensagem privada** (Direct/Messenger) e responde em público «Enviei-lhe o guia por mensagem privada…». Regista em `comentarios/guias-enviados/`.
- **REGRA DO DR. MIGUEL (2 dez. 2026): o guia só segue por Direct, como fazem as outras contas. Nunca por resposta pública com o endereço, e nada de soluções de recurso.** Enquanto a chave da Meta não tiver `pages_messaging` e `instagram_manage_messages` (a 2 dez. 2026 não tinha), **nenhum guia fica ativo**, o PDF não se publica no site e as publicações e os Reels não falam em guias nem em palavras-chave: usam a pergunta habitual. Só se liga tudo depois de um envio por Direct testado.
- **Só fica ativo depois de o Dr. Miguel aprovar o guia** e de o PDF estar publicado em `mcgadvogado.pt/guias/` (repositório mcg-advogado-site). Só então `"ativo": true`.

## Nas publicações
- Reel: campo `"guia": "PALAVRA"` na peça (em vez de `"pergunta"`): o fecho passa a «Escreva «PALAVRA» e receba o guia / Escreva nos comentários». O gerador recusa guias que não estejam ativos.
- Legenda e primeiro comentário das peças desse tema: «Comente PALAVRA e envio-lhe o guia.» (é oferta de informação pedida pela pessoa; nunca convite ao contacto).

## Guias
| Palavra | Guia | Estado |
|---|---|---|
| ACIDENTE | Acidente de trabalho: o que a lei lhe garante (`acidente-de-trabalho.pdf`, fonte em `fonte/`) | aprovado pelo Dr. Miguel a 2 dez. 2026; **DESLIGADO** até o envio por Direct estar pronto e testado |

Regras dos guias: 2 páginas A4, visual MCG (navy, creme, dourado), linguagem simples, artigos confirmados no texto da lei (na dúvida, não citar), sem convite ao contacto, sem promessas, sem «especialista», sem morada; contactos só como identificação; nota «Informação geral. Não dispensa a análise do caso concreto por um advogado.»

## 14 dez. 2026 — LIGADO por ordem do Dr. Miguel
- Quatro guias ativos em `guias.json`: VIAÇÃO, EMIGRANTE, CONSULTA e ACIDENTE (por esta ordem, para «acidente de viação» não cair no guia de trabalho). PDF em `guias/`, fonte em `guias/fonte/`, link público em raw.githubusercontent.com (o site mcgadvogado.pt/guias/ ainda não os tem).
- Os de viação, herança/emigrantes e consulta foram repaginados a partir dos PDF de 1 e 6 dez. da pasta do Drive «Guias MCG - palavras-chave»; ponto 1 «Fale com um advogado logo que possível» (regra de 11 dez.) nos de viação e herança.
- O envio por Direct ainda NÃO foi testado: se a chave da Meta não tiver `pages_messaging` e `instagram_manage_messages`, os pedidos caem em `comentarios/pendentes/` para envio à mão (nunca resposta pública com o link).
- 14 dez. 2026, 09h01: envio por Direct TESTADO no Instagram (comentário «Acidente» do Dr. Miguel: Direct enviado e resposta pública publicada). A chave META_TOKEN foi trocada nesse dia e passou a ter `pages_messaging`, `instagram_manage_messages` e `pages_manage_metadata` (a app MCG Publicador ganhou o caso de utilização Messenger). Falta testar um pedido feito no Facebook.
- 14 dez. 2026, 09h10: os 4 PDF passaram a estar em https://mcgadvogado.pt/guias/ (repositório mcg-advogado-site) e os links de `guias.json` apontam para lá.
- 14 dez. 2026, 09h12: envio por Messenger TESTADO também no Facebook (comentário «Acidente» do perfil pessoal do Dr. Miguel). Os guias estão ligados e testados nas duas redes.
- REGRA (Dr. Miguel, 11 e 14 dez. 2026): todos os guias começam pelo ponto 1 «Fale com um advogado logo que possível». O de acidente de trabalho foi corrigido a 14 dez. (passou a nove pontos).
- 16 dez. 2026: o domínio mcgadvogado.pt deixou de responder (o registo A da raiz aponta para 139.99.107.243, servidor de reencaminhamento da dominios.pt/host-redirect.com, que dá «connection timeout»). Enquanto não se corrigir o DNS, os links dos guias apontam para cdn.jsdelivr.net (mesmos PDF do repositório do site, abrem no telemóvel). Voltar a pôr https://mcgadvogado.pt/guias/ quando o site abrir.
- 16 dez. 2026: a recolha passou a ler até 100 publicações do Instagram e 50 do Facebook, incluindo as antigas promovidas (antes só as dos últimos 7 dias e as 20 mais recentes, por isso muitos pedidos ficavam sem guia); reconhece plurais («Acidentes»). Os comentários continuam limitados aos últimos 7 dias (limite da Meta para a mensagem privada).
- 16 dez. 2026, 09h55: a dominios.pt voltou (esteve em baixo de manhã, incluindo os seus servidores de nomes) e o mcgadvogado.pt abre outra vez; os links dos guias voltaram a https://mcgadvogado.pt/guias/. Está a ser feita a passagem do DNS para a Cloudflare (zona já criada; falta trocar os servidores de nomes na dominios.pt para etienne/rosalyn.ns.cloudflare.com).

## 18 dez. 2026 — guia PENSÃO
- Novo guia «Pensão de alimentos: o que fazer, passo a passo» (palavra PENSÃO), aprovado pelo Dr. Miguel a 18 dez. 2026, com o ponto 2 «Ainda não há pensão fixada» a pedido dele. Normas confirmadas: CC arts. 310.º al. f), 1905.º n.º 2, 2006.º e 2012.º. PDF em guias/ e em https://mcgadvogado.pt/guias/pensao-de-alimentos.pdf; fonte em guias/fonte/.

## 21 dez. 2026 — guia em todas as peças, mensagem nova e 7 guias novos
- REGRA (Dr. Miguel, 21 dez. 2026): todas as peças novas levam um guia e dizem-no logo no início (regra completa no topo de `agenda/README.md`). Só para a frente; o que já saiu não se mexe.
- A mensagem privada passou a pedir, a seguir ao link, gosto, guardar, partilhar e seguir a página (`enviar_guia` em `publicar/publicar.py`).
- 7 guias novos, com os textos que o Dr. Miguel viu a 11 dez. 2026 (sem números de artigos), gerados por `fonte/gen_guias_2026-12-21.py`:

| Palavra | Guia | Temas a que serve |
|---|---|---|
| ACIDENTE | Acidente de trabalho: o que a lei lhe garante | acidentes de trabalho, seguradora, incapacidades |
| SEGURANÇA | Acidente de trabalho por falta de segurança | culpa da empresa, regras de segurança |
| VIAÇÃO | Acidente de viação: o que fazer, passo a passo | acidentes de viação, seguro automóvel, código da estrada |
| DESPEDIMENTO | Despedimento: o que fazer, passo a passo | despedimento, cessação do contrato, contas finais, créditos laborais |
| DIVÓRCIO | Divórcio: os primeiros passos | divórcio, separação, casa de morada de família |
| GUARDA | Pais separados: responsabilidades parentais | guarda, convívios, viagens dos filhos |
| PENSÃO | Pensão de alimentos: o que fazer, passo a passo | pensão de alimentos, atualização, incumprimento |
| EMIGRANTE | Herdou em Portugal e vive no estrangeiro? | heranças e partilhas, emigrantes herdeiros |
| ESTRANGEIRO | Vive no estrangeiro? Os seus assuntos em Portugal | emigrantes (imóveis, procurações, Finanças, prazos) |
| ARGUIDO | Foi constituído arguido: o que fazer | penal |
| SENHORIO | Senhorios: o inquilino deixou de pagar | arrendamento do lado do senhorio |
| FRAUDE | Fraude bancária: o que fazer, passo a passo | fraude e burlas bancárias, movimentos não autorizados, cartões, MB WAY, homebanking (24 dez. 2026) |
| SEGURO | Como reclamar de uma seguradora em Portugal | recusas, propostas baixas ou falta de resposta de seguradoras, subida do prémio (1 jan. 2027) |
| CONSULTA | A sua consulta jurídica, passo a passo | consulta, avenças, como trabalhamos (geral); último recurso |

## Guia novo (quando nenhum serve o tema da peça)
Temas ainda sem guia próprio a 21 dez. 2026: direito do trabalho no dia a dia (faltas, férias, horários, salários), consumidor e compras, inquilinos, heranças para quem vive em Portugal, código da estrada sem acidente. Fazer o guia antes de agendar a peça:
- 2 páginas A4 no molde de `fonte/` (copiar `gen_guias_2026-12-21.py`), 7 a 9 pontos, ponto 1 sempre «Fale com um advogado logo que possível», caixa «O que convém guardar», linguagem simples, sem convite ao contacto, sem promessas, sem «especialista», sem morada.
- Cada afirmação jurídica confirmada no texto oficial da lei; na dúvida, não se escreve. Sem guia sobre dívidas e penhoras (recusado pelo Dr. Miguel a 11 dez. 2026).
- PDF em `guias/` e em mcgadvogado.pt/guias/ (repositório mcg-advogado-site); confirmar que o link abre; só depois `"ativo": true` em `guias.json`, com uma palavra-chave que não se confunda com as outras (testar `guia_pedido`).
- Mostrar o guia novo ao Dr. Miguel no pacote do dia, com o link.
- 21 dez. 2026 (pedido do Dr. Miguel): todos os 12 guias levam, por cima do rodapé da página 2, o site e as redes (mcgadvogado.pt, instagram.com/mcg.advogado, facebook.com/advogados.portugal.mcg.miguelcostagomes), com ligação clicável (classe `.redes` nos HTML de `fonte/`). Os guias novos têm de a levar também.
- 21 dez. 2026 (Dr. Miguel: «é isso mesmo que quero»): o link da mensagem passou a abrir a PÁGINA do guia no site (`https://mcgadvogado.pt/guias/<slug>.html`), para gerar visitas que se medem; o PDF fica em `"pdf"` no `guias.json`. As páginas são geradas por `fonte/gen_paginas.py <pasta do site>` a partir dos HTML de `fonte/` e têm, logo no topo e bem visível, o botão «Descarregar o guia em PDF» (exigência dele: ninguém se pode sentir enganado). Guia novo: juntar o slug a `AREA` e `ORDEM` em `gen_paginas.py`, gerar, acrescentar ao `sitemap.xml` do site, confirmar que a página e o PDF abrem e só depois ativar.

## 24 dez. 2026 — guia FRAUDE e regra «quando não houver guia, cria-se»
- REGRA (Dr. Miguel, 24 dez. 2026): «Quando não tiveres um guia cria», «idêntico a todos os outros, com as mesmas regras, publicado nos mesmos sítios». Tema sem guia próprio: faz-se o guia novo na hora (mesmo molde e mesmas regras), publica-se no site, ativa-se e mostra-se-lhe depois com o link. Já não se recorre ao guia CONSULTA por falta de guia do tema.
- Guia novo «Fraude bancária: o que fazer, passo a passo» (palavra FRAUDE; aceita «fraude bancária» e «guia fraude»), nove pontos, sem números de artigos. Regras confirmadas nesse dia no texto do regime dos serviços de pagamento (Decreto-Lei n.º 91/2018, arts. 110.º a 115.º, publicação do Banco de Portugal): aviso sem atraso injustificado e prova do aviso, 13 meses a contar do débito, prova a cargo do banco, devolução até ao fim do dia útil seguinte salvo suspeita de fraude comunicada por escrito às autoridades judiciárias, juros de mora agravados, 50 euros, negligência grosseira. Fonte em `fonte/fraude-bancaria.html` (gerador `fonte/gen_guia_fraude_2026-12-24.py`), PDF em `guias/` e em https://mcgadvogado.pt/guias/fraude-bancaria.pdf, página em https://mcgadvogado.pt/guias/fraude-bancaria.html. Serve os temas: fraude e burlas bancárias, movimentos não autorizados, cartões, MB WAY, homebanking.
- ATENÇÃO ao publicar a página de um guia novo no site: `fonte/gen_paginas.py` gera TODAS as páginas de novo e apaga o que o site lhes acrescentou depois (migalhas, «Nesta página», percursos, «Leia também»). Gerar, guardar só a página nova, repor as outras (`git checkout -- guias`), correr `python3 _tools/percursos/gerar.py` na raiz do site e ficar só com a página nova (repor as restantes páginas que a ferramenta alterar e deixar no `pesquisa.json` só a entrada nova), e juntar à mão a ligação do guia novo às listas «Outros guias», a `guias/index.html` e ao `sitemap.xml`.

## 24 dez. 2026 — seguimento dos guias (LIGADO; arranca a 26 dez. 2026)
- 24 dez. 2026, 18h30: o Dr. Miguel viu e aprovou os textos («Ok tudo aprovado»): a pergunta na mensagem do guia e as três respostas públicas. `"ativo": true` desde essa hora; por causa de `inicio`, nada sai antes de 26 dez. Dos 10 envios de 24 dez., só 2 eram guias (ACIDENTE); os outros 8 eram FERRAMENTAS e BOM NATAL, que ficam de fora.
- DECISÃO (Dr. Miguel, 24 dez. 2026): quem recebeu um guia tem um segundo contacto dois dias depois. Começa a 26 dez. 2026 e apanha também os guias enviados a 24 e 25 dez. Nada sai antes de ele ver e aprovar os textos; a 24 dez. não se envia nada.
- LIMITE DA META (confirmado na documentação a 24 dez. 2026): por cada comentário só se pode enviar UMA mensagem privada, que é a do guia. Uma segunda só é possível se a pessoa responder, e nas 24 horas seguintes. Uma segunda mensagem privada automática a quem não respondeu não é possível.
- Por isso o seguimento tem duas partes, ambas em `guias/seguimento.json` e em `publicar/publicar.py`:
  1. `pergunta`: frase acrescentada à mensagem privada do guia, logo a seguir ao link (`enviar_guia`). Vale para os guias enviados a partir de `inicio`.
  2. `respostas_publicas`: `dias` depois do envio, UMA resposta pública curta no comentário de quem pediu o guia (`seguimento_guias`), só se ninguém voltou a escrever nesse fio, entre as 9h00 e as 21h00, no máximo 5 por ciclo. Três textos em rotação, para não sair sempre a mesma frase. Vale para os guias enviados a partir de `desde`. Fica registado no campo `seguimento` do ficheiro em `comentarios/guias-enviados/`.
- Não se aplica aos guias com texto próprio (FERRAMENTAS, BOM NATAL).
- LIGAR: só depois do «ok» do Dr. Miguel aos textos, passar `"ativo": true` em `guias/seguimento.json`. Para ver o que sairia sem publicar nada: correr a ação «Publicar nas redes» com o modo `seguimento`.
- Testado a 24 dez. 2026 com dados fictícios (sem tocar na Meta): desligado não envia; antes de 26 dez. não envia; não repete; dispensa quem voltou a escrever; a mensagem do guia fica igual à de hoje enquanto estiver desligado. Falta a prova real na Meta, a fazer no primeiro envio.

## 26 dez. 2026 — guia AVENÇA, SIMULADOR e publicações antigas (pedido do Dr. Miguel)
- Guia novo «Avenças: como funcionam e como escolher» (palavra AVENÇA; `avencas.pdf`, gerador `fonte/gen_guia_avencas_2026-12-26.py`). Os preços vêm de mcgadvogado.pt/avencas.html: se mudarem lá, corrigir aqui e no site.
- Publicações antigas escolhidas por ele: `comentarios/publicacoes-antigas.json` (lidas mesmo fora das 100/50 mais recentes). A `etiqueta` é fixa e serve de `so_em`, por isso editar a legenda não estraga nada.
- Carrossel «Magoou-se no trabalho?» (5 nov.): GUIA ou ACIDENTE envia o guia; SIMULADOR envia o simulador de acidentes de trabalho; quem pede os dois recebe os dois na mesma mensagem. Carrossel da consulta (2 dez.): GUIA ou CONSULTA. Carrossel das avenças (3 dez.): GUIA ou AVENÇA.
- `exceto` em `guias.json`: expressões que anulam o pedido (ex.: «obrigado pelo guia»).
