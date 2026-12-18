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
