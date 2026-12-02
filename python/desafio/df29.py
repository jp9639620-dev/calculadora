print("""
ESCREVA UM PROGRAMA QUE LEIA A VELOCIDADE DE UM CARRO.

se ele ultrapassar 80km/h. mostre uma mensagem dizendo que ele foi multado.

A multa vai  custar R$7,00 por cada km acima do limite.
""")

velocidade = float(input('Infome a velocidade do seu carro:\n'))

excesso = velocidade - 80
multa = excesso * 7

if velocidade > 80:
    print('você foi multado, por velocidade acima do permitido')
    print(f'MULTA:R${multa:.2f} ')




