# Refaça o Desafio 035 dos trinângulos,acrecentando o 
# recurso de mostrar que tipo de triângulo será formado:

# Equilátero: todos os lados iguais 
# Isósceles: dois lados iguais
# Escaleno: Todos os lados diferentes

print('=' * 30)
print('Informe o número das três retas')
print('=' * 30)

a = float(input('Informe o número da primeira reta:\n'))
b = float(input('informe o número da segunda reta:\n'))
c = float(input('Infome o número da terceira reta:\n'))

if  a == b == c:
    print(' PARABÉNS VOCÊ FORMOU UM EQUILÁTERO')
elif a == b or a == c or b == c:
    print('PARABÉNS VOCÊ FORMOU UM ISÓSCELES')
elif (a + b == c) and (a + c == b) or (b + c == a):
    print('PAREBÉNS VOCÊ FORMOU UM EQUILÁTERO')
else:
    print('Não é possível forma um triângulo')