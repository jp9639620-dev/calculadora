print('=' * 50)
print(""" Crie um programa que leia o nome de uma pessoa e 
diga se ela tem 'Silva no nome. """)
print('=' * 50)

print("")

nome = input('Digite seu nome: ')
procura = 'silva'

if procura in nome.lower():
 print(f'O nome {nome} tem a palvra silva')
else:
 print(f'O nome {nome}, não tema a plavra silva.')