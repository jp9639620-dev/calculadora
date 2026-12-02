# Crie um programa que leia quanto dinheiro uma pessoa
# tem na carteira e mostre quantos Dólores ela pode comprar

# considere US$ 1.00 = R$ 3.27

d = float(input('Informe quanto de dinheiro você tem na carteira, para converção em Dólares: '))
cores = {'limpa': '\033[m',
'sublinhado.branco': '\033[4:30m'}



c = 3.27
comprado = d / c
print('Com o dinheiro total da sua carteira, você pode comprar o total de US${}{}{} Dólores' .format(cores['sublinhado.branco'], comprado, cores['limpa']))

