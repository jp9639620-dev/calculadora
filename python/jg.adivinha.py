print('=' * 30)
print('JOGO DE ADIVINHAÇÃO')
print('Opções:' 'Banana,','Maçã,','Pera,','Abacate,','Pêsseco')
print('=' * 30)

participante = input('Escolha uma das opções acima: ')

import random
opcoes = ['Banana', 'Maçã', 'Pera', 'Abacate', 'Pêsseco']
sorteada =(random.choice(opcoes))


print('A fruta sorteada foi', sorteada)

if participante == sorteada:
    print('Parabéns, você acertou')
else:
    print('Você errou!')
    



