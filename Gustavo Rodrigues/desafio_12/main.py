import artwork
from time import sleep

receitas = {
    "espada": {
        "ingredientes": {
            "ferro": 3,
            "madeira": 1,
        },
        "custo": 10,
        "arte": artwork.espada
    },
    "escudo": {
        "ingredientes": {
            "ferro": 2,
            "madeira": 3,
        },
        "custo": 8,
        "arte": artwork.escudo
    },
    "arco": {
        "ingredientes": {
            "madeira": 4,
            "corda": 2,
        },
        "custo": 7,
        "arte": artwork.arco
    },
}

recursos = {
    "ferro": 10,
    "madeira": 10,
    "corda": 5,
}

ouro = 0

moedas = {
    "Moeda de Ouro": 1,
    "Moeda de Prata": 0.5,
    "Moeda de Cobre": 0.1,
}

forja_ligada = True
itens_forja = ""
for item in receitas.keys():
    itens_forja += f"{item.capitalize()} "
#    print(items_forja)

def imprimir_recursos():
    print("=" * 20)
    for material, quantidade in recursos.items():
        print(f"{material.capitalize()} : {quantidade}")
    print("=" * 20)
    #não estamos contabilizado o ouro AINDA.


def entregar_item(item):
    print("Clank Clank Clank!")
    sleep(1) # não esquecer de importar o módulo 'time'.
    print(receitas[item]["arte"])
    sleep(1)
    print(f"Faça bom uso do(a) {item}")

def atualizar_estoque(ingredientes):
    #Valor do parâmetro ingredientes {'ferro': 3, 'madeira': 1}
    for material, quantidade in ingredientes.items():
        recursos[material] -= quantidade
        print(f"O recurso {material} foi reduzido em {quantidade} unidades")


def fabricar_item(nome_item):
    #resgata todas as informações de um item especifico.
    #print(receitas[nome_item])
    #isolar os ingredientes do item
    # item possui, ingredientes, arte e custo
    ingredientes = receitas[nome_item]["ingredientes"]
    print(ingredientes)
    for material, quantidade in ingredientes.items():
        #Verifica se os custos de ingredientes são menores do que o total de ingredientes
        if quantidade > recursos[material]:
            print(f"Não temos recursos para fabricar {nome_item}")
            break
    print(f"O custo para fabricar o {nome_item} é {receitas[nome_item]['custo']} ouro.")
    entregar_item(nome_item)
    atualizar_estoque(ingredientes)

#mostra o desenho da forja.
print(artwork.splash)
print("Bem vindo à forja medieval!")
while forja_ligada:
    print(f"Digite o nome do intem que você quer fabricar {itens_forja} ou 'sair' para encerrar...")
    escolha = input("Opção desejada: ").lower().strip()
    if escolha == "sair":
        print("Saindo...")
        forja_ligada = False
        quit()
        #Verifica SE a escolha digitada é uma CHAVE do dicionário receitas
    elif escolha in receitas:
        fabricar_item(escolha)

    elif escolha == "inv":
        imprimir_recursos()




