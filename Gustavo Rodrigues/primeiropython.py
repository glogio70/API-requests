# # # #print("Hello word!")

# # # #nome_pet = "Tibúrcio"
# # # #idade_pet = 14 #em anos
# # # #tutor_pet = "Victor"
# # # # snake_case
# # # # Nãopode usar palavras especiais/reservdas(if, for, dict, list, def, tuple)

# # # #print(f"O pet {nome_pet} tem {idade_pet} anos e seu tutor é o {tutor_pet}")
# # # # F String = Mesclar texto "corrido"/estático com conteúdo dinâmico/variáveis
# # # #Template String

# # # #num1 = int(input("Digite um número: "))
# # # #num2 = int(input("Digite outro número: "))
# # # #num= num1 + num2
# # # #print(f"A soma entre {num1} + {num2} é igual a {num}")

# # # # TIPOS DE DADOS MAIS "COMUNS"  
# # # # String / str = Cadeia de texto
# # # #Integer / int = Inteiro => nãodecimais
# # # #Float / Flutuabte = Decimal => número quebrado
# # # #Boolean / bool = Lógico, "é" ou "não é", verdadeiro/falso

# # # # ====================== Operadores em Python ============#
# # # # + => SOMAR
# # # # - => SUBTRAÇÃO
# # # # * => MULT
# # # # / => Divisão com FLOAT
# # # # // => Divisão com INTEIRO
# # # # ** => Exponenciação
# # # # % => Módulo => Resto da Divisão
# # # #

# # # #IMC
# # # # Peso / altura ** 2
# # # # Peso / altura * altura

# # # #peso = float(input("Qual seu peso? "))
# # # #altura = float(input("Qual sua altura? "))

# # # #imc = peso / altura ** 2
# # # #print(f"O seu IMC é de:{imc}.")

# # # #

# # # idade = 17

# # # if idade >= 18:
# # #     print("Maior de idade, tome aqui sua 🍺")
# # # else:
# # #     print("Menor de idade, tome aqui seu 🥤")
# # # # OPERADORES CONTDICIONAIS
# # # # > Maior que
# # # # < Menor que
# # # # >= Maior ou igual à
# # # # <= Menor ou igual à
# # # # == Igual à
# # # # != Diferente de

# # saldo = 5000 #reais
# # pix = 5100 #reais
# # limiteAdicional = True #Pessia optou por usar o cheque especial
# # # SE pix for MENOR que o saldo, então faça o pix, caso contrário exiba a mensagem "Não tem salfo pra fazer o PIX"
# # # SENÃO se, o saldo for menor que o pix, mas o limiteAdicional for true, faça o pix com o alerta:"Você fez o pix usando o seu limite... cuidado!"

# # if pix < saldo:
#     # saldo -= pix #atualizar o saldo
#     # print("Pix realizado, o remetente está feliz.")
# # #elif limiteAdicional == True:
# # elif limiteAdicional:
#     # saldo -= pix
#     # print("O pix foi realizado usando seu limite... cuidado")
# # else:
#     # print("Você não tem saldo... por favor, contate um agiota")

# # # AND = e
# # # OR = ou
# # # NOT = NÃO

# # # altura > 1.75
# # # idade > 18 < 30
# # # ficha limpa

# alturaAspirante = 1.60
# idadeAspirante = 19
# fichaLimpa = True

# # Vamos descobrir se altura está ENTE 1.70 e 1.80
# if (alturaAspirante >= 1.70 and alturaAspirante <= 1.80) or (idadeAspirante >=18):
#     print("Pode fazer a prova")
# else:
#     print ("Não pode fazer a prova")


# Incrementos/Acumuladores/Variáveis de Controle.
# Simulador de pedidos em uma pizzaria com o nome: "PizaBunker"
# 3 tamanhos disponíveis = P, M, G
# P = 20, M = 30, G = 45
# Borda Recheada = 2
# Catupiry = 9

total  = 0
print(f"Bem-vindo ao PIZZA BUNKER\nVamos fazer o seu pedido...")
tamanho = input("Qual o tamanho da Pizza? (P, M, G) ").upper().strip()

if tamanho == "P":
    total += 20
elif tamanho == "M":
    total += 30
elif tamanho == "G":
    total += 45
else:
    total += 20
    # print("Opção inválida o BUNKER estorou")
    # quit()

borda = input("Você deseja borda recheada? S ou N ").upper().strip()
if borda == "S":
    total += 2

# A pergunta do catupiry
catupiry = input("Você deseja catupiry").upper().strip()
if catupiry == "S":
    total += 9
    
print(f"Seu pedido deu {total}.")


