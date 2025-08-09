#IMC
# Peso / altura ** 2
# Peso / altura * altura

peso = float(input("Qual seu peso? ").replace(",","."))
altura = float(input("Qual sua altura? ").replace(",","."))

imc = peso / altura ** 2
print(f"O seu IMC é de: {imc:.2f}.")
