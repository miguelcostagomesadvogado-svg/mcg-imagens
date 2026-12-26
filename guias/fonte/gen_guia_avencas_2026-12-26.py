#!/usr/bin/env python3
"""Guia «Avenças: como funcionam e como escolher» (palavra AVENÇA), 26 dez. 2026, a pedido do Dr. Miguel.
Conteúdo tirado de https://mcgadvogado.pt/avencas.html (valores em vigor em dezembro de 2026). Se os pacotes
ou os preços mudarem no site, corrigir aqui e gerar de novo. Mesmo molde de gen_guias_2026-12-21.py.
Uso: python3 gen_guia_avencas_2026-12-26.py <pasta de saída>"""
import importlib.util, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("molde", os.path.join(AQUI, "gen_guias_2026-12-21.py"))
molde = importlib.util.module_from_spec(spec); spec.loader.exec_module(molde)

SLUG = "avencas"
G = dict(
  t1="Avenças:", t2="como funcionam e como escolher", mini="AVENÇAS · COMO FUNCIONAM E COMO ESCOLHER", corte=5,
  intro="Nove pontos, em linguagem simples, para perceber o que é uma avença, o que inclui cada um dos oito pacotes, quanto custa e qual serve a sua situação. Valores finais, em vigor em dezembro de 2026.",
  pts=[
   ("Fale com um advogado logo que possível", "Muitos problemas resolvem‑se com uma pergunta feita antes de assinar ou de responder a uma carta. É para isso que serve uma avença. Se já tem um prazo a correr, esse assunto trata‑se primeiro, à parte."),
   ("O que é uma avença", "É um contrato anual com um advogado que passa a conhecer a sua situação. Quando surge uma dúvida, uma carta ou uma notificação, não tem de contar tudo de novo."),
   ("Para dúvidas e documentos", "<b>Essential, 240&nbsp;€ por ano:</b> 12 consultas escritas. <b>Essential Plus Videoconferência, 480&nbsp;€ por ano:</b> junta 12 análises de documentos, com parecer escrito, e videoconferência se ainda ficar alguma dúvida. Abrangem o titular, o cônjuge e os filhos que vivem consigo."),
   ("Para traduções certificadas", "<b>Certified Translations, 600&nbsp;€ por ano:</b> três documentos por trimestre, até 10 páginas cada, entre português e inglês, revistos e certificados pelo advogado."),
   ("Para ter um advogado pessoal", "<b>Personal Lawyer Premium, 1.200&nbsp;€ por ano</b> ou 12 prestações de 130&nbsp;€ (1.560&nbsp;€): cerca de duas horas por mês, chamadas agendadas, uma carta ou requerimento por mês, quatro revisões de contratos por ano e agenda de prazos. Abrange só o titular."),
   ("Para ter ações em tribunal incluídas", "<b>Personal Lawyer Super Premium, 5.000&nbsp;€ por ano:</b> até quatro horas por mês, contacto direto nos dias úteis e quatro ações por ano para o agregado familiar, uma por trimestre, a partir do 4.º mês. Ficam de fora as cobranças de dívidas e a parte dos honorários que dependa do resultado."),
   ("Vive no estrangeiro?", "O Premium e o Super Premium têm versão <b>Emigrantes</b>, pelo mesmo valor, com representação fiscal em Portugal. O Super Premium Emigrantes junta a representação global e as deslocações em sua representação."),
   ("Nenhum lhe serve?", "O <b>Tailor‑Made</b> é uma proposta à medida do que precisa, sem valor mínimo."),
   ("O que deve saber antes de assinar", "O contrato é anual e renova‑se sozinho, com atualização pela inflação. Para não renovar, basta uma carta registada até 60 dias antes do fim do período. Se for celebrado à distância, tem 14 dias para desistir. Os pacotes dão ainda uma redução de 10 a 40&nbsp;% nos honorários fixos de outras ações, a partir do 4.º mês e só em assuntos novos."),
  ],
  cx=["Tenho dúvidas várias vezes por ano?", "Recebo cartas ou contratos para analisar?", "Preciso de traduções com regularidade?", "Prevejo ter de ir a tribunal?",
      "É só para mim ou para a família?", "Vivo em Portugal ou no estrangeiro?", "Tenho assuntos nas Finanças?", "Prefiro pagar por ano ou por mês?"])

if __name__ == "__main__":
    h = molde.html(G)
    h = h.replace("O que convém guardar", "Para escolher, responda a estas perguntas")
    h = h.replace("</style>", "body{font-size:11.4pt}.it{margin-bottom:6.2mm}h2{font-size:14.5pt}.it b{color:#0F1F3D}</style>", 1)
    ref = open(os.path.join(AQUI, "despedimento.html"), encoding="utf-8").read()
    redes = ref[ref.index('<div class="redes">'):ref.rindex('<div class="pe">')]
    i = h.rindex('<div class="pe">')
    with open(os.path.join(sys.argv[1], SLUG + ".html"), "w", encoding="utf-8") as f:
        f.write(h[:i] + redes + h[i:])
    print(SLUG)
