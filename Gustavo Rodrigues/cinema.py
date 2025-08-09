idade = int(input("Qual é a sua idade? "))

if idade >= 65:
    print("Idosos não paga ingresso")
elif idade < 18:
    print("Menor de idade não paga ingresso.")
else:
    print("O/a sr./sra. paga ingresso.")
