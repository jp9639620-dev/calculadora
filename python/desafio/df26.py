print('==' * 30)
print("""Faça um programa que leia um a frase pelo
teclado e mostre""")
print('==' * 30)

print('Quantas vezes aparece a letra "a"')
frase = input('Digite uma frase: ')
quantidade = frase.lower().count('a')

print('Em qual posição ela aparece a primeira vez')
primeira = frase.lower().find('a')

print('Em que posição ela parece a última vez.')
ultima = frase.lower().rfind('a')

print(f"A letra 'a' pareceu na frase {quantidade}")
print(f"A letra 'a' apareceu a primeira vez na frase na posição {primeira}")
print(f"A última que a letra 'a' apeceu na frase foi na posição {ultima}")



