print("""Escreva um programa que faça o computador "pensar" em um número inteiro entre
0 e 5 e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador.

o programa deverá escrever na tela se o usuário venceu ou perdeu
""")

import random

adivinha = random.randint(0, 5)
usuario = int(input('Tente descobrir o n°, que o computador escolheu de 0 a 5:\n'))

if usuario == adivinha:
    print('Parabéns você venceu')
else:
    print('Lamento você perdeu')
print('Número escolhido pelo computador é {}' .format(adivinha))