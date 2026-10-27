# Faça um algoritmo que leia o preço de um produto e mostre seu novo
# preço, com 5% de desconto

p = float(input('informe o valor do Produto desejado: '))

d = p * (5 / 100)
n = p - d

print('O Produto com 5%, de desconto é de {}' .format(n))

