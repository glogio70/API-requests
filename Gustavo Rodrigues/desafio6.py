from string import ascii_lowercase, digits, punctuation
from random import randint, choice, shuffle

#Gerador de senhas simples
# Iniciar-mos com 3 perguntas sobre a senha
# 1 - Quantas Letras na senha?
# 2 - Quantos números na senha?
# 3- Quantos Símbolos na senha?
# Gerar aleatoriamente uma senha com o números de caracteres escolhodos e informar para o usuário!

todos_numeros = list(digits) #Todos os números
todos_simbolos = list(punctuation) #Todos os caracteres especiais
todas_letras = list(ascii_lowercase) #Todas as letras

print(todas_letras)
print(todos_numeros)
print(todos_simbolos)

# Faça as 3 perguntas e armazene como número INT a escolha do usuário.
qtd_letras = int(input(f"Quantas letras na sua senha? \n"))
qtd_numeros = int(input(f"Quantas numeros na sua senha? \n"))
qtd_simbolos = int(input(f"Quantas caracteres especiais na sua senha? \n"))

# Crie uma lista vazia chamada senha, e sorteie a quantidade de letras escolhida pelo usuário, ex: Usuário escolheu 4 letras, a lista deve conter ["a", "t", "k", "b"]
# Dica1: Sorteio = random.choice(todas_letras), não esquecer do import random.
# Dica2: Use um loop FOR com Range para sortear o número escolhido de letras.
senha = [] # 6 digitos


for num in range(qtd_letras):
    letra_sorteada = choice(todas_letras)
    senha.append(letra_sorteada)
for num in range(qtd_numeros):
    num_sorteado = choice(todos_numeros)
    senha.append(num_sorteado)
for num in range(qtd_simbolos):
    sim_sorteado = choice(todos_simbolos)
    senha.append(sim_sorteado)

shuffle(senha) #Embalhar os itens na lista
senha = "".join(senha) #junta todos os itens INDIVIDUAIS da lista em um ÚNICO TEXTO 
print(senha)


