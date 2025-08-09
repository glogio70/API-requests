#Atributos de um objeto
#Métodos de um objeto
#Definição de um objeto.
#Blueprint/ Modelo/Esquema/Planta

# nome, idade, raça, tutor

#PascalCase
#camelCase

class Cachorro:
    def __init__(self, nome, idade, raca, tutor):
        self.nome = nome
        self.idade = idade
        self.raca = raca
        self.tutor = tutor
        self.rg = None
    #comportamento = métodos = função
    def latir(self):
        print(f"{self.nome} 'diz' Au Au au!")
    def descrever(self):
        print(f"{self.nome} é um cachorro de {self.idade} anos de idade da raça {self.raca}.")  
    

cachorro = Cachorro("Tíburcio", 10, "Poodle", "Reginaldo")
cachorro2 = Cachorro("Frederico", 2, "SRD", "Victória")
print(cachorro.raca)
print(cachorro2.nome)
cachorro.descrever()
cachorro2.descrever()
cachorro.latir()
cachorro2.latir()
alcateia = [cachorro, cachorro2]

