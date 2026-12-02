# crie um programa que faça o computador 
# jogar Jakenpô com você

from random import choice

#cores
cores = {'limpa':'\033[m',
'verde':'\033[32m',  
'vermelho':'\033[31m',}   

usuario = input('Escolha (pedra , papel ou tesoura)\n -> ').lower()
jogo = ['pedra', 'papel', 'tesoura']

computador = choice(jogo)

print('\n=====JOKENPÔ=====')
print(f'Você escolheu: {usuario}')
print(f'Computador escolheu: {computador}')

if usuario not in jogo:
    print('Ecolha inválida!!')
elif usuario  == computador:
    print('Empate')
elif usuario == 'pedra' and computador == 'tesoura':
    print(f'{cores['verde']}Você venceu!!{cores['limpa']}')
elif usuario == 'tesoura' and computador == 'papel':
    print(f'{cores['verde']}Você venceu!!{cores['limpa']}')
elif usuario == 'papel' and computador == 'pedra':
    print(f'{cores["verde"]}Você venceu!{cores["limpa"]}')
else:
    print(f'{cores['vermelho']}Você perdeu!!{cores["limpa"]}')



