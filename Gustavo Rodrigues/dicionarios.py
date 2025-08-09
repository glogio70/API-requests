#Dicionário é uma estrutura de dados em python, organizada em CHAVES (KEYS) e VALORES(VALUES).
# {} 
brasil = {
    "nome": "Brasil",
    "capital": "Brasilia",
    "tamanho": 8.52, #Em milhões de km^2
    "idioma": ["português", "libras"],
    "curiosidade": "Maior floresta tropical do MUNDO",
    "bandeira": "brasil.png",
}
print(brasil["nome"])
print(brasil["idioma"][0])

# FOR em listas... percorria a lista inteira
for coisa in brasil:
    print(brasil[coisa])

#Modo GOSSEIRO
for coisa in brasil:
    print(f"{coisa}: {brasil [coisa]}")

for chave, valor in brasil.items():
    print(f"{chave}: {valor}")
    
print(brasil.get("presidente", "Tibúrcio"))

#add no dicionário
brasil["presidente"] = "Getúlio Vargas"

#modificar
#Várias de uma vez só
brasil.update({"presidente": "Tibúrcio II"})

#um por vez
brasil["presidente"] = "Tiburcio III"

#Remover valores
del brasil["presidente"]



#Loops em dicinários por valores OU chaves
for chave in brasil.keys():
    print(chave)

for valor in brasil.values():
    print(valor)

print(brasil)
print("=====Caracteríscas do Brasil======")
for chave, valor in brasil.items():
    print(f"{chave}: {valor}")
    
