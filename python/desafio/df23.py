print("""Faça um programa que leia um número de 0 a 9999
e mostre na tela cada um dos digitos sepados.

ex: Digite um número:1834
unidade:4
dezena:3
centena:8
milhar:1
""")

num = int(input('Digite um número de 0 a 9.999: '))

numero = num
unidade = numero // 1 % 10
dezena = numero // 10 % 10
centena = numero // 100 % 10
milhar = numero // 1000 % 10


print(f"uniada: {unidade}")
print(f"dezena: {dezena}")
print(f"centena: {centena}")
print(f"milhar: {milhar}")