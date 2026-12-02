# Desenvolva um programa que pergunte a distancia de uma viagem 
# em km. calcule o preço da passagem, cobrando R$0,50 por km
# para viagens de até 20km a R$0,45 para viagens mais longas.

distancia = float(input('Informe sua distância percorrida em km:\n'))


if distancia <= 20:  
    passagem = distancia * 0.50
    print(f" Tarifa por passagem é de R$:\n {passagem:.2f}")
elif distancia > 20:
    passagem = distancia * 0.45
    print(f'Tarifa por passagem é de R$:\n {passagem:.2f}')

