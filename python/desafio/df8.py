# Escreva um programa que leia um valor em metros e a exiba convertido
# em centimetros e milimetros

metros = float(input('Escreva um valor em metros ? '))
cores = {'sublinhado.branco':'\033[4:30m',
'limpa': '\033[m'}


centimetros = metros * 100
milimetros = metros * 1000

print ('O Valor de metros ({}), covertido para centimetros é {}{}{}' .format(metros, cores['sublinhado.branco'], centimetros, cores['limpa']))
print('O valor de metros ({}), convertido para milimetros é {}{}{}' .format(metros,cores['sublinhado.branco'], milimetros, cores['limpa']))