from arts import logo, vs
from random import choice
import json

#Carregar o json camados dados.json e atribuir seu conteudo a uma variável chamada dados_jogo

with open("desafio_10/dados.json", mode="r", encoding="UTF-8") as arquivo:
    dados_jogo = json.load(arquivo)
print(dados_jogo)

def formatar_dados(lista):
    termo = lista["termo"]
    desc = lista["descricao"]
    return f"o termo {termo}, {desc}"

#TODO comparação das escolhas
print(logo)
pontos = 0
executando = True
while executando:
    termo_a = choice(dados_jogo)
    
    termo_b = choice(dados_jogo)
    #garantir que não o termo B é diferente do A
    while termo_a == termo_b:
        termo_b = choice(dados_jogo)

    #Exibição dos termos
    print(f"Sua pontuação: {pontos}")
    print(formatar_dados(termo_a))
    print(vs)
    print(formatar_dados(termo_b))

    #Coleta escolha do usuário e comparar qual é o maior 
    escolha = ""
    while escolha not in ["a","b"]:
        escolha = input("Qual termo é o mais pesquisado?? ").lower().strip()
        if termo_a["pesquisas"] > termo_b["pesquisas"] and escolha == "a":
            print("Acertou!!")
            pontos += 1
        elif termo_b["pesquisas"] > termo_a["pesquisas"] and escolha == "b":
            print("Acertou!!")
            pontos += 1
        else:
            print(f"Infelizmente você perdeu, sua pontuação final é {pontos}.")
            quit()

            


    
    #sortear o termo A e o termo B
    #não permitir que os dois termos sejam iguis.
    #dica: random.choice(0,len(dados_jogo))

