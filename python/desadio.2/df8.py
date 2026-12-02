# Desenvolva uma lógica que leia o peso e a altura de uma pessoa 
# calcule seu IMC e mostre seu status, de acordo com a tabela abaixo:

# Abaixo de 18,5: Abaixo do Peso
# Entre 18.5 e 25: Peso ideal
# 25 até 30: Sobrepeso
# 30 até 40: Obesidade
# Acima de 40:
# Obesidade mórbida

peso = float(input('Informe o seu Peso(kg):\n'))
altura = float(input('Informe a sua altura(m):\n'))

imc = peso / (altura * altura)

if imc < 18.5:
    print('Abaixo do Peso')
elif 18.5 <= imc < 25: 
    print('Peso ideal')
elif 25 <= imc and imc < 30:
    print('Sobrepeso')
elif 30 <= imc and imc < 40:
    print('Obesidade')
else:
    print('obesidade mórbida')