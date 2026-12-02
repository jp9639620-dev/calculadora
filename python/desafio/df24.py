
print('=' * 50)
print(""" crie um programa que leia o nome de uma cidade e 
diga se ela começa com o nome "santo". """)
print('=' * 50)

cidade = str(input('Informe o nome da sua cidade: '))


if cidade.startswith('Santo') or cidade.startswith('santo'):
 print("A cidade informada começa com Santo")
else :
 print("A cidade informada não começa com Santo")
