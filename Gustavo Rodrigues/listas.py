# # lista de deuses gregos
# deuses = ["Zeus", "Promeyheus", "Hades", "Ares"]
# print(deuses) # imprime TODA a sua lista.
# print(deuses[0])
# print(deuses[2])
# # print(deuses[4]) #erro IndexError => Acessou elementos que não existem na lista

# # Métodos ou funções para manipular(add, remover, substituir, tamanho) as listas

# deuses.append("Poseidon") #Adicionamos um novo deus na lista deuses
# print(deuses)
# deuses.remove("Hades") # Remoção de valores
# print(deuses)
# deuses[1] = "Hermes" #substituição
# print(deuses)

# # Descobrir o índice
# idx = deuses.index("Zeus")
# deuses[idx] = "Deméter"

# #descobrir se algo está na lista
# pesquisa = input("Digite o nome de um deus grego: ")
# if pesquisa in deuses:
#     print(f"{pesquisa} está na lista!")
# else:
#     print(f"{pesquisa} não está na lista!")

# deuses.insert(0, "Cronos")
# print(deuses)


# # Stack Overfkow
# # Yahoo resposta
# # Reinventar a roda é "ruim"
from random import randint, choice

# dado tem 6 lados
# sortear um número entre 1 e 6
# dado = randint(1,6)
# print(f"O dado foi lançado...")
# print(f"Você tirou um d{dado}")


#cara ou cora
# sortear um número entre 1 e 2
# cara_ou_coroa = randint(1,2)
# if cara_ou_coroa == 1:
#     print("Deu cara")
# else:
#     print("Deu coroa")
# ladosMoeda = ["Cara", "coroa"]

# num = randint(0,1)
# print(f"Print de {ladosMoeda[num]}")

#JOKENPO
#sortear um número entre 1 e 3
movimentos = ["Pedra", "Papel", "Tesoura"]
escolha_jogador = int(input("Escolha o seu movimento, 0 - Pedra, 1 - Papel, 2 - Tesoura "))
print(movimentos[escolha_jogador]) #Informa a escolha do jogador

escolha_cpu = randint(0,2)#Sorteio do movimento do CPU
#escolha_cpu = 2 #choice(movimentos)
print(movimentos[escolha_cpu])#informa a escolha do CPU
#print(escolha_cpu)

if (escolha_jogador == 0 and escolha_cpu == 2) or (escolha_jogador == 1 and escolha_cpu == 0) or (escolha_jogador == 2 and escolha_cpu == 1):
    print("Jogador venceu!")
elif escolha_jogador == escolha_cpu:
    print("Deu empate!")
else:
    print("CPU venceu, que pena...")
