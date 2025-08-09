import json

# TODO 1: Criar um dicionário inicial com 3 deuses e suas descrições
# Exemplo: Zeus, Hades, Atena

#Gerar o JSON!
# deuses_nordicos = {"odin": "Pai de todos os Deuses", "loki": "deus da mentira", "tor": "deus do trovão, portador de Njolnir"}
with open("dados/dnordicos.json", mode="r", encoding="UTF-8") as file:
    deuses_nordicos = json.load(file)

# TODO 2: Criar um loop while que será o menu principal do programa
# O menu deve exibir as opções:
# 1. Consultar um deus
# 2. Adicionar um novo deus
# 3. Atualizar um deus existente
# 4. Listar todos os deuses
# 5. Sair
### Exemplo de um loop while: ###
### executando = True ###
### while executando: ###
print("Bem-vindos ao dicionário de deuses Nórdicos")
executando = True
while executando:
    print("1. Consultar um deus")
    print("2. Adicionar um novo deus")
    print("3. Atualizar um deus existente")
    print("4. Listar todos os deuses")
    print("5 - Sair")
    opcao = input(f"Digite a opção desejada:\n").strip()
    


# TODO 3: Criar a lógica para a opção 1 - Consultar um deus
# - Pedir ao usuário o nome do deus
# - Verificar se está no dicionário
# - Mostrar a descrição ou avisar que não existe
    if opcao == "1":
        pesquisa = input("Qual deus você quer consultar").lower().strip()
        if pesquisa in deuses_nordicos:
            print
            print(deuses_nordicos[pesquisa].capitalize())
        else:
            print("O deus não está na lista...")
        #deuses_nordicos.get(pesquisa, "Não existe esse deus")

# TODO 4: Criar a lógica para a opção 2 - Adicionar um novo deus
# - Pedir o nome e a descrição
# - Verificar se o nome já existe
# - Se não existir, adicionar ao dicionário
    elif opcao == "2":
        deus_add = input("Qual deus você quer adicionar?").lower().strip()
        if deus_add in deuses_nordicos:
            print("O deus já está na lista... 🫷")
        else:
            deus_add_desc = input("Qual é a descrição do deus?").lower().strip()
            deuses_nordicos[deus_add] = deus_add_desc


# TODO 5: Criar a lógica para a opção 3 - Atualizar um deus existente
# - Pedir o nome do deus
# - Se existir, pedir a nova descrição e atualizar
    elif opcao== "3":
        deus_atualizar = input(f"Qual deus você deseja atualizar? \n").lower().strip
        if deus_atualizar in deuses_nordicos:
            nova_descricao = input("Digite a nova descrição: ")
            deuses_nordicos[deus_atualizar] = nova_descricao
        else:
            print("Não encontramos esse deus.")



# TODO 6: Criar a lógica para a opção 4 - Listar todos os deuses
# - Usar um loop para mostrar o nome e descrição de cada deus
    if opcao == "4":
        print("============== // ==============")
        for nome_deus, desc_deus in deuses_nordicos.items():
            print(f"{nome_deus.capitalize()}: {desc_deus.capitalize()}")
        print("============== // ==============")


# TODO 7: Criar a lógica para a opção 5 - Encerrar o programa
# - Sair do loop principal
    elif opcao == "5":
        print("Saindo do sistema...")
        #Estamos salvando as alterações feitas no sistema no JSON
        with open("dados/dnordicos.json", mode="w", encoding="UTF-8") as file:
            json.dump(deuses_nordicos, file, ensure_ascii=False)

        quit()
    else:
        print("Opção inválida")


# TODO 8: Tratar entradas inválidas no menu
# - Se o usuário digitar uma opção fora do menu, exibir mensagem de erro
