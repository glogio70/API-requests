# # frutas = ["maçã", "morango", "laranja"]

# # print("================")
# # # FOR = PARA
# # for fruta in frutas:
# #     print(fruta)

# # #Para Cada Item do Grupo Faça Tal Coisa...
# # texto_lista = ["ford", "hOnda", "Fiat", "chevroleTT"]
# # for palavra in texto_lista:
# #     print(palavra.capitalize())
# # print("===========================================")
# # #IRONBERG CT
# # #ROSCA DIRETA - 12 vezes
# # for repeticao in range(12):
# #     print(f"Estou fazendo a ROSCA nº {repeticao+1}")

# # #Usamos o range quando sabemos o número d vezes que queremos executar o loop.

# from random import randint #módulo do puthon para aleatoriedade.
# #slot machine / tigrinho


# # tentativas = int(input("Você vai jogar quantas vezes (cada jogada R$ 2)"))
# # custo = tentativas * 2


# # for aposta in range(tentativas):
# #     digito1 = randint(1,9)
# #     digito2 = randint(1,9)
# #     digito3 = randint(1,9)
# #     if digito1 == 7 and digito2 == 7 and digito3 == 7:
# #         print(f"🎉 PARABÉNS VOCÊ TIROU O JACKPOT! 🎉")
# #     else:
# #         print(f"Você tirou: {digito1} {digito2} {digito3} 💸")

# # ===================================================== #
# # WHILE ENQUANTO
# # escolha = ""
# # #ENQUANTO ESCOLHA FOR DIFERENTE DE SAIR...
# # while escolha != "SAIR":
# #     #FAÇA ESSA AÇÃO
# #     escolha = input("Digite SAIR para sair do sistema... ").upper().strip()

# jackpot = False #Não saiu o jackpot
# tentativas = 0
# while jackpot != True:
#         tentativas += 1
#         digito1 = randint(1,9)
#         digito2 = randint(1,9)
#         digito3 = randint(1,9)
#         if digito1 == 7 and digito2 == 7 and digito3 == 7:
#             print(f"🎉 PARABÉNS VOCÊ TIROU O JACKPOT EM {tentativas} tentativas! 🎉")
#             jackpot = True
#         else:
#             print(f"Você tirou: {digito1} {digito2} {digito3} 💸")


# 1.Faça um loop que irá somar todos os números de 1 até 100m no final dê um print na soma.
# Dica1. Faça uma variável chamada sima e inicie com 0
# Dica2: Faça um loop FOR com range (101)
# Dica3: Faça a soma dentro do loop FOR

# soma = 0
# for numero in range(101):
#     # Realizar soma
#     soma += numero
# # print da soma
#     print(soma)

#2. Considere a seguinte lista [1,5,7,55,10,30]
# Faça um loopque irá resgatar o MAIOR número dessa lista.

# lista = [1, 5, 7, 55, 10, 30, 9]
# maior_num = 0
# for num_atual in lista:
#     # if... para verificar se o num_atual é maior do que o maior_num, se for, guardar o num_atual como o maior_num.
#     if num_atual >= maior_num:
#         maior_num = num_atual
# print(maior_num)

#3
# Conseidere a seguine lista [10, 15, 20, 33, 50, 99, 1022]
#Pecorrer {fazer um loop} a lista e contar quantos números são pares e quantos são impares
# O número é impar quando: 10 % 2 = 0 (quanto o resto da divisão por 2 for igual a 0)
# O número é impar quando: 9 % 2 = 1 (quando o resto fs dividão por 2 não for igual a 0)
# Dica1: Criar duas variáveis cont_par, cont_impar, as duas começam com valor 0
# Dica2: Faça um IF dentro do loop para descobrir se o num atual é para ou ímpar, acrescenta os contadores confrome o resultado

# lista = [10, 15, 20, 33, 50, 99, 1022]
# cont_par = 0
# cont_impar = 0
# for num_atual in lista:
#     if (num_atual % 2) == 0:
#         print(f"{num_atual} é par!")
#         cont_par += 1
#     else:
#         print(f"{num_atual} é impar!")
#         cont_impar += 1
# print(f"Há {cont_par} números pares e {cont_impar} números ímpares")

#4
#Considere a seguinte lista de notas [3,4,10,5,7,9,5,4,3]
#Contar número de aprovados e reprovados
#Critérios notas >= 7, aprovado
# Caso contrário, reprovado, abraços!
# if nota_atual >= 7 então aprovados += 1, reprocados += 1

lista = [3,4,10,5,7,9,5,4,3]
num_aprovados = 0
num_reprovados = 0
for num_atual in lista:
    if num_atual >= 7:
        print(f"Número {num_atual} Aprovado, parabéns!")
        num_aprovados += 1
    else:
        print(f"Número {num_atual} reprovado, vai ficar de DP")
        num_reprovados += 1
print(f"{num_aprovados} foram aprovados e {num_reprovados} foram reprovados")
