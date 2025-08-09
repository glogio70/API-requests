# Abrir um arquivo de texto
#automaticamente fecha o aquivo após o fim da operações ou operações
# with open("meuarquivo.txt", encoding="UTF-8") as arquivo:
#     conteudo_arquivo = arquivo.read()
#     print(conteudo_arquivo)

# with open("meuarquivo.txt", encoding="UTF-8", mode="a") as arquivo:
#     arquivo.write("Escrevi nesse arquivo com o PITÃO")

planetas_novo = {"terra": "Tem muita água",
               "marte": "O planeta vermelho",
               "jupiter": "O maior gasoso do sistema solar",
               }

# with open("planetas.txt", mode="a", encoding="UTF-8") as arquivo:
#     for nome, desc in planetas.items():
#         arquivo.write(f"{nome}: {desc},\n")



# texto = "marte:Planeta vermelho"
# planeta, desc = texto.split(":")
# print(planeta, desc)

# planetas = {}
# with open("planetas.txt", mode="r", encoding="UTF-8") as file:
#     conteudo = file.readlines()
#     print(conteudo)
#     for linha in conteudo:
#         linha = linha.strip().replace(",", "") #remove o \n em todas as linhas.
#         print(f"Conteúdo da linha: {linha}")
#         chave, valor = linha.split(":", 1) #too many values to unpack
#         print(f"{chave} | {valor}")
#         planetas[chave] = valor

# print(planetas)

import json
#GRAVAÇÃO de JSON(DUMP)
with open("planetas.json", mode="w", encoding="UTF-8") as file:
    json.dump(planetas_novo, file, ensure_ascii=False, indent=4)

#Leitura de JSON, automaticamente um dicionário
with open("planetas.json", mode="r", encoding="UTF-8") as file:
    planetas_do_json = json.load(file)
    print(planetas_do_json)
    print(planetas_do_json["terra"])
