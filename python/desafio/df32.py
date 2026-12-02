#faça um programa que leia um ano qualquer e mostre se ele é BISSEXTO

ano = int(input('Informe um ano:\n'))

if ano % 4 == 0:
    print('BISSEXTO')
else:
    print('NÃO BISSEXTO')