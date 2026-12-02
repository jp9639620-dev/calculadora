# Faça um programa que leia o ano de nacimento de um jovem e
# informe, de  acordo com sua idade:

# se ele ainda vai se alistar ao serviço militar
# se é a hora de se alistar
# se já passou do tempo do alistamento.

# Seu programa também deverá mostrar o tempo que falta ou
# que passou do prazo

ano_nacimento = int(input('Informe o ano do ceu nacimento:\n'))
ano_atual = int(input('Informe o ano atual:\n'))

idade = ano_atual - ano_nacimento

if  idade < 18:
    print('Você ainda vai se alistar ao serviço militar!!')
elif idade == 18:
    print('Chegou a hora de se alistar!!')
elif idade > 18:
    print('Já passou do tempo de se alistar')

if idade < 18:
    tempo = ano_nacimento + 18
    print('O ano do seu alistamento é  {}' .format(tempo))
elif idade > 18:
    tempo = ano_nacimento + 18
    passou = ano_atual - tempo
    print('Já se passaram {} anos do prazo do alistamento' .format(passou))

