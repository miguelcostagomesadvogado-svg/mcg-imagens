# Guias por palavra-chave (decisão do Dr. Miguel de 1 e 2 dez. 2026)

Quem comenta a palavra-chave de um guia numa publicação da MCG (Instagram ou Facebook) recebe o guia sozinho.

## Como funciona
- `guias.json`: um registo por guia (`palavra`, `aceita`, `titulo`, `ficheiro`, `link`, `ativo`).
- O publicador (`publicar/publicar.py`, `guia_pedido` e `enviar_guia`) lê os comentários de 10 em 10 minutos. Num comentário curto (até 6 palavras) com a palavra-chave de um guia **ativo**:
  1. tenta enviar o guia por **mensagem privada** (Direct/Messenger) e responde em público «Enviei-lhe o guia por mensagem privada…»;
  2. se a Meta recusar a mensagem privada, responde em público ao comentário com o endereço do guia.
  Regista tudo em `comentarios/guias-enviados/`.
- **Mensagem privada:** a chave da Meta precisa de `pages_messaging` e `instagram_manage_messages`. A 2 dez. 2026 NÃO as tinha (Action «Ver permissões da Meta»). Até lá, funciona a resposta pública com o endereço.
- **Só fica ativo depois de o Dr. Miguel aprovar o guia** e de o PDF estar publicado em `mcgadvogado.pt/guias/` (repositório mcg-advogado-site). Só então `"ativo": true`.

## Nas publicações
- Reel: campo `"guia": "PALAVRA"` na peça (em vez de `"pergunta"`): o fecho passa a «Escreva «PALAVRA» nos comentários / e receba o guia por mensagem». O gerador recusa guias que não estejam ativos.
- Legenda e primeiro comentário das peças desse tema: «Comente PALAVRA e envio-lhe o guia.» (é oferta de informação pedida pela pessoa; nunca convite ao contacto).

## Guias
| Palavra | Guia | Estado |
|---|---|---|
| ACIDENTE | Acidente de trabalho: o que a lei lhe garante (`acidente-de-trabalho.pdf`, fonte em `fonte/`) | **ATIVO** desde 2 dez. 2026 (aprovado pelo Dr. Miguel; PDF em https://mcgadvogado.pt/guias/acidente-de-trabalho.pdf) |

Regras dos guias: 2 páginas A4, visual MCG (navy, creme, dourado), linguagem simples, artigos confirmados no texto da lei (na dúvida, não citar), sem convite ao contacto, sem promessas, sem «especialista», sem morada; contactos só como identificação; nota «Informação geral. Não dispensa a análise do caso concreto por um advogado.»
