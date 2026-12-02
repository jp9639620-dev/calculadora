# Escreva um programa que pergunte o salário e calcule
# o valor do seu aumento.

# Para salários superiores a R$1.250,00, calcule um aumento
# de 10%

# Para os inferiores ou iguais, o aumento é 
# de 15%


salario = float(input('Informe o seu salário:\n'))

if salario > 1250:
    aumento = salario * (10/100)
    novo_salrio = aumento + salario
    print(f'Seu sálario com 10% de aumento é de \n {novo_salrio}')
else:
    salario <= 1250
    aumento = salario * (15/100)
    novo_salario = aumento + salario
    print(f'Seu salário com 15% de aumento é de \n {novo_salario}')

