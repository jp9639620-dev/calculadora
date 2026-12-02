# Faça um algoritmo que leia o preço de um produto e mostre seu novo
# preço, com 5% de desconto

p = float(input('informe o valor do Produto desejado: '))
cores = {'limpa':'\033[m',
'sublinhado.branco':'\033[4:30m'}


d = p * (5 / 100)
n = p - d

print('O Produto com 5%, de desconto é de {}{}{}' .format(cores['sublinhado.branco'], n, cores['limpa']))

