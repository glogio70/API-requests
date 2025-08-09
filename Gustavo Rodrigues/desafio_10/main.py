from arts import logo, vs
from random import choice, randint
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
    print(formatar_dados(termo_a))
    print(vs)
    termo_b = choice(dados_jogo)
    if termo_b == termo_a:
        termo_b = choice(dados_jogo)
    else:
        print(formatar_dados(termo_b))
        break

escolha = ""
while escolha not in ["a", "b"]:
        escolha_usuario = input("Escolha a letra: ").lower().strip()
        if termo_a["pesquisas"] > termo_b["pesquisas"] and escolha_usuario == "a":
            pontos += 1
            print(pontos)
        elif termo_b["pesquisas"] > termo_a["pesquisas"] and escolha_usuario == "b":
            pontos += 1
            print(pontos)
        else:
            print(f"Sua pontuação: {pontos}")
            quit()

    
    #sortear o termo A e o termo B
    #não permitir que os dois termos sejam iguis.
    #dica: random.choice(0,len(dados_jogo))

