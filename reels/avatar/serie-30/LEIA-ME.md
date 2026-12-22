# Série de 30 Reels com avatar (pedido do Dr. Miguel, 22 dez. 2026)

O Reel «Foi despedido? O prazo já está a contar» (22 dez., `agenda/publicado/2026-12-22-1800-reel-avatar-despedimento-prazo.json`)
teve muito sucesso. Pedido: 30 Reels iguais no molde, cada um com **tema, fato e fundo diferentes**.

- `plano.json`: os 30 Reels (guião exato para a voz, ganchos, guia, fato, fundo, legenda e primeiro comentário). Gera-se com `gerar_plano.py`.
- Molde: ~10 s, pergunta + consequência, montagem com `reels/avatar/reel.py` (legendas palavra a palavra, gancho, «COM GUIA», fecho do guia, botão Seguir).
- Render no HeyGen: voz «Miguel Costa Gomes - Advogado», motor HeyGen Voice, velocidade 1,1x, «Gestos e tom: Sem estilo · Sutil», 9:16, limpo (sem legendas, ícones ou grafismos do HeyGen).
- Cada Reel leva um visual (look) novo do avatar, criado no HeyGen com o `fato` e o `fundo` do plano. Não repetir visuais nem usar os 8 antigos.
- Depois de gerado e montado, atualizar `estado` no plano (`gerado`, `agendado`) e agendar um por dia às 18h00.
