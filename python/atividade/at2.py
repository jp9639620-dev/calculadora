
from random import choice

#cores
cores = {'limpa':'\033[m',
'amarelo':'\033[33m',
'azul':'\033[34m',
'roxo':'\033[35m',
'vermelho':'\033[31m'
,}


usuario = input('Qual linguagem de programação esta estudando:\n').lower()
linguagem = [f'{cores["azul"]} Python {cores['limpa']}{cores["amarelo"]} Javascript {cores["limpa"]}{cores["roxo"]}PHP{cores['limpa']}{cores['vermelho']} Java{cores['limpa']}']

programa = choice(linguagem).lower()

if usuario not in linguagem:
    print('Linguagem não encontrada!!') 
elif usuario == linguagem:
    print('Linguagem encontrada')

    





