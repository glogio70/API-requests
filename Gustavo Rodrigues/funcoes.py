# Definição: Bloco de código reutilizável.
#Tipicamente possui nome e PRECISA ser "chamada" para ser executada.

def saudacao():
    print("Olá, pessoa!")
    return True

#Função com "Default" que é um valor padrão caso NADA seja informado.
def saudacao2(pessoa = "pessoa"):
    print(f"Olá, {pessoa}")

saudacao()
saudacao()
saudacao2("Tibúcio")
saudacao2("Pyetro")
saudacao2() # Aqui teremos erro!


def soma(n1, n2):
    return n1 + n2
    n1 + n2 #tudo após o return não é executado!!


print(soma(10,10))

#🎱 Bola 8
# O cidadão faz uma pergunta e o bola 8 responde a pegunta.
from random import choice
def perguntar():
    respostas_possiveis = ["Não conte com isso", "Talvez... pergunte depois", "Provavelmente sim", "Provavelmente não", "Os sinais dizem que sim", "Os sinais dizem... não", "Não sei."]
    resposta = choice(respostas_possiveis)
    
    return f"A bola 🎱 responde... {resposta}"

# pergunta = input(f"Digite sua pergunta para a bola 🎱\n")
# print(perguntar(pergunta))

print("Bem-vindo ao ORÁCULO bola 🎱")
executando = True #sinalizar se o app está rodando True = Está rodando
while executando:
    print("Escolha a opção desejada: ")
    print("1 - Perguntar ao bola 🎱")
    print("2 - Consultar outra bola...")
    print("3 - Sair")
    escolha = input("Digite a opção: ")
    opcoes_validas = ["1", "2", "3"]
    # LOOP para validar escolha
    while escolha not in opcoes_validas:
        print("Escolheu inválido... ")
        escolha = input("Digite novamente: ")
    #Possiveis escolhas
    if escolha == "1":
        import os
        os.system("cls") # limpar console para responder a pergunta
        pergunta_usuário = input("Qual é sua pergunta?")
        print(perguntar())
    elif escolha == "2":
        print("Outras bolas não estão diponíveis..")
    elif escolha == "3":
        print("Rolando a bola 8...(sair)")
        quit()

