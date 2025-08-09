#  Desafio #2 -- Churrasc-o-meter!  
#  Chegou a hora de mostrar suas habilidades como Mestre do Churrasco™!
#  Você foi convocado para organizar um churrascão de respeito e, claro, precisa garantir que ninguém fique com fome (ou sede!). 
#  Sua missão é construir um planejador de churrasco que, com base em 2 perguntas, calcule tudo o que precisa ser comprado:
#  1 - Quantos adultos vão comparecer?
#  2 - Quantas crianças vão participar?
# Pra cada adulto consome em média 300g de carne, crianças são 150g
# Pra cada adulto, calculamos de 2,5 de bebidas, 1l por criança
# Pra petisco, 200g por adulto e criança
#  Com esses dados em mãos, o sistema calcula:
#  - A quantidade total de carne (300g por adulto, 150g por criança)
#  - A quantidade de acompanhamentos (200g por pessoa, independente da idade)
#  - Bebidas alcoólicas (2,5L por adulto)
#  - Refrigerantes ou sucos (1L por criança)

#  O resultado final aparece no console, no melhor estilo checklist pré-churrasco.  

adultos = int(input("Quantos adultos vão comparecer? "))
criancas = int(input("Quantas crianças vão participar? "))

carne_adutos = adultos * 300
carne_criancas = criancas * 150
bebidas_adultos = adultos * 2.5
bebidas_criancas = criancas * 1
petiscos = (adultos + criancas) * 200
total_carne = carne_adutos + carne_criancas

print("O seu chrurrasco precusa de: ")
print(f"{total_carne/1000}Kg de carne")
print(f"{petiscos/1000}Kg de entradas/peticos")
print(f"{bebidas_adultos} litros de bebidas e {bebidas_criancas} litros de refrigerante.")
