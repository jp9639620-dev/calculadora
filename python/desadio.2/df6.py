# A configuração Nacional de natação precisa de um programa que leia 
# o ano de nacimento de um atleta e mostre sua categoria, de acordo com 
# a idade:

# Até 9 anos: MIRIM
# Até 14 anos: INFANTIL
# Até 19 anos: JUNIOR 
# Até 20 anos: MASTER

usuario = int(input('Informe o ano do seu nacimento:\n'))
ano_atual = int(input("Informe o ano atual:\n"))

idade = ano_atual- usuario 



if idade <= 9:
    print('Categoria MIRIM')
elif idade <= 14:
    print('Categoria INFANTIL')
elif idade <=19:
    print('Categoria JUNIOR')
elif idade ==20:
    print('Categoria MASTER')