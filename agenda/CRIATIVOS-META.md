# Criativos ao gosto do algoritmo da Meta (Dr. Miguel, 8 dez. 2026)

Adaptação do guia da Meta «Os anúncios bem-sucedidos contam…» (Práticas recomendadas + Inspiração para conteúdos criativos), que o Dr. Miguel enviou a 8 dez. 2026 para o algoritmo perceber e gostar dos nossos conteúdos. A ideia central da Meta: **o sistema precisa de formatos diferentes e o público precisa de motivos diferentes para se interessar**. Repetir sempre o mesmo formato e o mesmo ângulo limita a quem a Meta consegue mostrar as peças.

Aplica-se a todas as peças da agenda (MCG) e ao Estúdio semanal. Não substitui nenhuma regra do `agenda/README.md` (OA, imagens, hashtags, primeiro comentário, apelo aos comentários): junta-se a elas.

## 1. Ângulo (motivação) — campo `"angulo"` em cada peça
Cada peça escolhe UM ângulo. No mesmo dia, nunca duas peças com o mesmo ângulo; numa semana, aparecem os seis.

| `angulo` | O que a Meta chama | Como fica na MCG (sempre dentro do Estatuto da OA) |
|---|---|---|
| `funcional` | Vantagem funcional | O que a pessoa recebe ou recupera ao conhecer o direito (indemnização, pensão, parte da herança). |
| `emocional` | Vantagem emocional | Tranquilidade, proteger os filhos, não ficar sozinho perante a seguradora ou o tribunal. |
| `prazo` | Urgência | Só prazos legais reais e confirmados no texto da lei (ex.: prazo para reagir a um despedimento). Nunca urgência artificial nem «últimas vagas». |
| `duvida-frequente` | Prova social | «A pergunta que mais ouvimos sobre…». Sem testemunhos, sem números de clientes, sem casos reais, sem resultados. |
| `problema-solucao` | Problema/solução | O problema concreto do dia a dia e o caminho que a lei dá. |
| `sazonal` | Momento sazonal | Natal, subsídios, IRS, férias, regresso dos emigrantes (agosto e dezembro), início do ano escolar. |

## 2. Formato — campo `"formato"` em cada peça
Os carrosséis mantêm a regra de 18 nov. (cerca de 3 histórias por cada 2 informativos). Os **informativos** deixam de ser sempre iguais e rodam por esta ordem, continuando a partir do último publicado (o `publicar/variedade.py` diz qual é o próximo):

1. `lista` — «4 coisas que…» / «3 erros que…» (Meta: Lista). Um ponto por diapositivo, número grande.
2. `perguntas-respostas` — 4 perguntas curtas, cada uma com a resposta no diapositivo seguinte (Meta: Perguntas e respostas).
3. `antes-depois` — «O que muita gente pensa» → «O que diz a lei» (Meta: Antes e depois). Nunca antes/depois de um cliente nem de um resultado.
4. `passo-a-passo` — o que fazer, por ordem, nos primeiros dias (Meta: Tutorial/Demonstração).
5. `tipos-de` — «Os 3 tipos de…» (ex.: incapacidades, testamentos, despedimentos) (Meta: Tipos de).
6. `pov` — «Quando a seguradora lhe dá alta e ainda tem dores…» contado na 2.ª pessoa (Meta: Ponto de vista). Sem perguntas sobre atributos pessoais (regras de anúncios da Meta).

Outros valores já em uso: `historia` (carrossel-história), `pode-nao-pode` (imagem das 10h30), `como-trabalhamos`, `mito-ou-lei` (Reel), `reel-curto`, `reel` (outros Reels), `story`, `mcg-semanal`.

## 3. Regras técnicas que a Meta valoriza (já cumpridas pelos geradores; não deixar cair)
- **Proporções:** feed 4:5 (1080x1350); Reels e Stories 9:16 (1080x1920). Nada de 1:1.
- **Primeiros 3 segundos / 1.º diapositivo:** o gancho tem de estar todo legível até 1,5 s e a marca visível desde o início (botão «Seguir @mcg.advogado» nos Reels; «MIGUEL COSTA GOMES · ADVOGADO» e «@MCG.ADVOGADO» na capa dos carrosséis). Nunca começar com fundo vazio, logótipo sozinho ou «Bom dia».
- **Texto sobreposto:** a mensagem tem de se perceber sem som (gancho + 1 ideia por plano). Fora das zonas tapadas pela interface: texto entre y 220 e y 1400 nos 9:16.
- **Pessoas:** cada peça mostra pessoas reais em situação ligada ao tema (Meta: pessoas + produto). Regras de imagens do projeto mantêm-se (senhoras, sem repetir modelo nem foto, género do texto, penal sem associar etnia).
- **Ritmo:** cortes secos entre planos (Meta: transição com cortes de salto), sem pausas.
- **Duração dos Reels:** a Meta recomenda 6 a 10 s. Os `reel-curto` ficam entre 7 e 10 s; os outros nunca passam de 18 s (regra do Dr. Miguel). O balanço de 13 dez. compara os curtos de 7 s com os de 17 s: depois dele, ajustar esta linha.
- **Som:** a Meta recomenda som. Os Reels automáticos levam música (regras de `modelos/reel-auto/LEIA-ME.md`). Os Reels de teste «Mito ou lei?» continuam sem música por decisão do Dr. Miguel (5 dez. 2026): não mudar sem ele pedir.
- **Chamada à ação forte, adaptada à OA:** a Meta pede um CTA forte; o Estatuto proíbe o convite ao contacto. O nosso CTA é sempre um destes, claro e no fim: «Guarde e partilhe», «Comente: …» (pergunta fácil), «Siga @mcg.advogado». Nunca «ligue», «marque», «envie mensagem», «fale connosco».

## 4. Anúncios
- A Meta escolhe o melhor criativo para cada pessoa quando o mesmo anúncio tem **variedade**. Em vez de criar campanhas novas ou duplicadas (proibido desde 7 dez. 2026), quando o Dr. Miguel aprovar mexer num anúncio, propor-lhe **2 a 4 criativos de ângulos diferentes dentro do mesmo conjunto de anúncios** (ex.: consulta jurídica com `funcional`, `emocional` e `duvida-frequente`; emigrantes com `problema-solucao` e `sazonal`), em 4:5 e 9:16.
- As peças orgânicas com melhores guardados e partilhas de cada ângulo são as candidatas a criativo.
- Continuam a valer as notas de `meta-ads-gestor-notas` (desligar os extras de IA da Meta, português europeu, sem «vários anunciantes»). Nada se cria, altera ou paga sem o «sim» do Dr. Miguel.

## 5. Verificação antes de agendar
`python3 publicar/variedade.py` lista as peças dos últimos 14 dias e dos próximos dias com formato e ângulo, avisa repetições (mesmo ângulo no mesmo dia, mesmo formato informativo seguido, peças sem os campos) e diz o próximo formato informativo. Corrigir os avisos antes do push.
