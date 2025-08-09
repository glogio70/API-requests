idade = 17

if idade >= 18:
    print("Maior de idade, tome aqui sua 🍺")
else:
    print("Menor de idade, tome aqui seu 🥤")
# OPERADORES CONTDICIONAIS
# > Maior que
# < Menor que
# >= Maior ou igual à
# <= Menor ou igual à
# == Igual à
# != Diferente de

idade = int(input("Qual é a sua idade? "))

if idade >= 65:
    print("Idosos não paga ingresso")
elif idade < 18:
    print("Menor de idade não paga ingresso.")
else:
    print("O/a sr./sra. paga ingresso.")
