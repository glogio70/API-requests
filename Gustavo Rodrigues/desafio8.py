#Criptografia de César
# Deslocacar as letras de uma mensagem em "N" casas, ex: a => b, se o deslocamento for = 1, a => C, se o deslocamento for 2...
#1 função para CRIPTOGRAFAR
#2 função para DESCRIPTOGRAFAR
#3 O programa precisa solicitar uma mensagem para ser criptografada ou descriptografado.
from string import ascii_lowercase

alfabeto = list(ascii_lowercase)
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

#teste para detectar maíusculos
# mensagem = "Olá!"
# for caractere in mensagem:
#      if caractere.isupper():
#           print("é maiúsculo")
#       else:
#           print("é minúsculo")

#Como descolar as letras?
def criptografar(mensagem, deslocamento):
    nova_mensagem = []
    for letra in mensagem:
        if letra not in alfabeto: # verificar se a letra é de fato uma letra, se não for, mantém a mesma letra na mensagem(espaços, pontuação, números)
            nova_mensagem.append(letra)
        else: #Aqui temos certeza que temos uma letra do alfabeto!
            indice_letra = alfabeto.index(letra)  #Fechamos o indice no tamanho do ALFABETO
            nova_mensagem.append(alfabeto[(indice_letra+deslocamento) % len(alfabeto)])

    
    #fora do loop
    nova_mensagem = "".join(nova_mensagem)
    print(f"Sua mensagem criptogradada é {nova_mensagem}")


criptografar("lua", 2)
criptografar("sol", 1)
criptografar("tiburcio", -1)

 

desloc = int(input("Deslocar quantas letras? (somente números)").strip())
mensagem_digitada = input("Qual sua mensagem: ").lower().strip()
criptografar(mensagem_digitada, desloc)

