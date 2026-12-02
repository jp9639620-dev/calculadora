# Desenvolva um programa que leia o comprimento de três
# retas e diga ao usuário se eelas podem ao não
# formar um triângulo.

print("=" * 30)
print("Informe o número das três retas")
print("=" * 30)
a = float(input('Informe o número da primeira reta:\n'))
b = float(input('Informe o número da segunda reta:\n'))
c = float(input('Informe o número da terceira reta:\n'))

if (a + b > c) and (a + c > b) and (b + c > a):
    print('Você pode forma um triângulo')
else:
    print('Você não pode forma um triângulo')