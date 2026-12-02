# Escerva um programa para aprovar o empréstimo bancário para a compra de uma 
# casa. O programa vai pergunta o valor da casa, o salário do comprado e em quantos
# anos ele vai pagar.

# Calcule o valor de prestação mensal, sabendo que ela não pode exder 30% do
# salário ou então o empréstimo será negado.
#   


casa = float(input('Informe o valor da casa:\n'))
salario = float(input('Informe a faixa salarial:\n'))
anos = float(input('Em quantos anos você pretende quitar a casa ?\n'))


pretencao = casa / (anos * 12)
print(casa)

limite = salario * 0.30

if pretencao > limite:
    print('Empréstimo negado')
else:
    print('Empréstimo aprovado')
