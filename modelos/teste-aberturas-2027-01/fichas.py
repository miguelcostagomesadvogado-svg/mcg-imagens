# ATENÇÃO: fichas aprovadas a 2 jan. 2027; correr de novo repõe "aprovado": false.
# Cria as fichas da agenda (aprovado: false) e o PDF de revisão.
import json,os,html
from dados import *
R=os.path.abspath('../..');CASO={'ACIDENTE','VIAÇÃO','DESPEDIMENTO','EMIGRANTE','CONSULTA'}
B='''Miguel Costa Gomes · Advogado · C.P. 11209P
+20 anos de experiência como Advogado
E-mail: miguelcostagomes-11209P@adv.oa.pt
Telefone / WhatsApp: +351 960 225 890
Contacto presencial ou por videoconferência (WhatsApp)

Conteúdo informativo. Não dispensa a análise do caso concreto por um advogado.'''
for a,_ in P:
    dia,slug,ab,area,pal,_,_,_,_,fo,an,ht,leg,com=a
    L=leg.strip().replace('\n@\n',f'\n📄 Esta publicação tem guia: comente {pal} e envio-lho por mensagem privada.\n\n')
    L+=f'\n\nComente {pal} e envio-lhe o guia «{G[pal]}». Basta a palavra, sem contar o seu caso.\nGuarde e partilhe.\n\n{B}\n\n#Portugal #DefendaOsSeusDireitos {ht}'
    assert len(L)<=2200,(slug,len(L));assert '@' not in leg.replace('\n@\n','')
    f=dict(quando=f'{dia}T12:30',redes=['instagram','facebook'],tipo='carrossel',imagens=[f'{dia}/1230-carrossel-{i}.jpg' for i in range(1,7)],legenda=L,comentario=com,formato=fo,angulo=an,teste_abertura=ab,aprovado=False,nota='Teste de aberturas (11 jan. a 1 fev. 2027). Espera o ok do Dr. Miguel: não passar a aprovado nem ocupar este horário sem ele.')
    json.dump(f,open(f'{R}/agenda/{dia}-1230-carrossel-{slug}.json','w'),ensure_ascii=False,indent=2)
    print(dia,len(L))
