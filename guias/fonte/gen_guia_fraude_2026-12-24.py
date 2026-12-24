#!/usr/bin/env python3
"""Guia «Fraude bancária: o que fazer, passo a passo» (palavra FRAUDE), 24 dez. 2026.
Pedido do Dr. Miguel nesse dia («podemos fazer agora mesmo um. Quando não tiveres um guia cria»;
«idêntico a todos os outros, com as mesmas regras, publicado nos mesmos sítios»).
Mesmo molde de gen_guias_2026-12-21.py. Sem números de artigos.
Regras confirmadas a 24 dez. 2026 no texto do regime dos serviços de pagamento (Decreto-Lei n.º 91/2018,
de 12 de novembro, publicação do Banco de Portugal), arts. 110.º a 115.º: aviso sem atraso injustificado e
prova do aviso; 13 meses a contar do débito; prova a cargo do prestador; reembolso até ao fim do primeiro
dia útil seguinte, salvo suspeita de fraude comunicada por escrito às autoridades judiciárias; juros de mora
à taxa legal mais 10 pontos percentuais; 50 euros; negligência grosseira; depois do aviso, sem perdas.
Uso: python3 gen_guia_fraude_2026-12-24.py <pasta de saída>"""
import importlib.util, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("molde", os.path.join(AQUI, "gen_guias_2026-12-21.py"))
molde = importlib.util.module_from_spec(spec); spec.loader.exec_module(molde)

SLUG = "fraude-bancaria"
G = dict(
  t1="Fraude bancária:", t2="o que fazer, passo a passo", mini="FRAUDE BANCÁRIA · O QUE FAZER, PASSO A PASSO", corte=5,
  intro="Nove pontos, em linguagem simples, para quem encontrou na conta movimentos que não fez nem autorizou: o que fazer no próprio dia, o que o banco tem de devolver e o prazo que não pode deixar passar.",
  pts=[
   ("Fale com um advogado logo que possível", "Antes de aceitar a recusa do banco ou de assinar declarações. O que se diz e se escreve nos primeiros dias pesa em tudo o que vem depois."),
   ("Avise o banco de imediato", "Ligue para o banco, peça o bloqueio do cartão e do acesso à conta e confirme o aviso por escrito. A lei manda avisar sem atraso injustificado, e o banco tem de lhe dar forma de provar que o fez."),
   ("Depois do aviso, o risco é do banco", "Os movimentos não autorizados feitos depois de ter avisado o banco já não ficam a seu cargo, a não ser que o cliente tenha agido com fraude."),
   ("Peça a devolução por escrito", "Indique os movimentos que não autorizou, com datas e valores. O banco tem de devolver o dinheiro de imediato, o mais tardar até ao fim do dia útil seguinte àquele em que soube da operação."),
   ("O banco só pode adiar num caso", "Tem de ter motivos razoáveis para suspeitar de fraude do próprio cliente e de o comunicar por escrito às autoridades judiciárias. Fora disso, o atraso obriga‑o a pagar juros de mora agravados."),
   ("É o banco que tem de provar", "Negada a autorização, cabe ao banco provar que a operação foi autenticada e registada e que não houve avaria. O simples registo do uso do cartão ou dos códigos não chega, só por si, para provar que a autorizou ou que agiu com negligência grosseira."),
   ("Saiba o que pode ficar a seu cargo", "Com o cartão perdido ou furtado, o cliente pode ter de suportar até 50 euros. A negligência grosseira pode deixar‑lhe perdas maiores. É neste ponto que o banco e o cliente costumam discordar."),
   ("Não deixe passar tempo", "Avise o banco logo que dê pelo movimento. A lei fixa ainda um limite máximo de 13 meses a contar da data do débito, mas esperar só o prejudica. Confira os extratos com regularidade."),
   ("Foi o próprio a fazer a transferência, enganado?", "Estas regras valem para movimentos que não autorizou. Quando é o cliente a dar a ordem, convencido por um burlão, a análise é diferente e depende do que aconteceu. Em qualquer dos casos, apresente queixa às autoridades e guarde o comprovativo."),
  ],
  cx=["Extratos com os movimentos", "Data e hora do aviso ao banco", "Comprovativo ou referência do aviso", "Mensagens e e‑mails suspeitos",
      "Capturas de ecrã das mensagens", "Cópia da queixa apresentada", "Cartas e respostas do banco", "Contrato da conta e do cartão"])

if __name__ == "__main__":
    out = sys.argv[1]
    with open(os.path.join(out, SLUG + ".html"), "w", encoding="utf-8") as f:
        h = molde.html(G)
        # linha do site e das redes por cima do rodapé da página 2 (regra de 21 dez. 2026), igual à dos outros guias
        ref = open(os.path.join(AQUI, "despedimento.html"), encoding="utf-8").read()
        redes = ref[ref.index('<div class="redes">'):ref.rindex('<div class="pe">')]
        i = h.rindex('<div class="pe">')
        f.write(h[:i] + redes + h[i:])
    print(SLUG)
