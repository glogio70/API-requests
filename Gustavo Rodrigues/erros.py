# Tratamentos de erros
# Por quê?
# Para impedir que o python encerre PREMATURAMENTE.

# with open("arquivoinexistente.txt", mode="r") as file:
#     dados = file.read() #ler os dados do txt

#Blocos Try/Except/Else/Finally

# try:
#     with open("arquivoinexistente.txt", mode="r") as file:
#         dados = file.read() #ler os dados do txt
# except:
#     print("Erro na abertura do arquivo!")
#     with open("arquivoinexistente.txt", mode="w") as file:
#         file.write("Conteúdo fictício!")
#         print("Criado um arquivo padrão n pasta raiz")

# print("Oi!")

try:
    with open("arquivoinexistente.txt", mode="w") as file:
        file.write("abc")
# não "existir" o arquivo
# não ter permissão de gravação
except FileNotFoundError:
    print("Não foi possível ler o arquivo, pois não foi encontrado")
except PermissionError:
    print("Você não tem permissão para abrir o arquivo.")

lista = ["pikachu", "raichu", "pichu"]
try:
    lista[3]
except IndexError:
    print("Não existe esse pokemon na lista...")
    