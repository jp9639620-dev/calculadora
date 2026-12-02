print('=' * 30)
print("""Crie um programa que leia o nome completo de uma pessoa e mostre:""")
print('=' * 30)

print('')

print('o nome com todas as letras maiúscula')
print('João Pedro de Jesus Silva')
frase = 'João Pedro de Jesus Silva'
maiuscula = sum(1 for letra in frase if letra.isupper())
print(maiuscula)

print('')

print('O nome com todas minúscula')
print('João Pedro de Jesus Silva')
frase = 'João Pedro de Jesus Silva'
minuscula = sum(1 for letra in frase if letra.islower)
print(minuscula)

print('')

print('Quantas letras ao todo (sem considerar espaços)')
print('João Pedro de Jesus Silva')
frase = 'João Pedro de Jesus Silva'
quan_letra = sum(1 for letra in frase if letra.isalpha())
print(quan_letra)

print('')

print('Qunatas letras tem o primeiro nome')
print('João Pedro de Jesus Silva')
frase = 'João Pedro de Jesus Silva'
pri_nome = frase.split()[0]
pri_letra = sum(1 for letra in pri_nome if letra.split())
print(pri_letra)

print('')