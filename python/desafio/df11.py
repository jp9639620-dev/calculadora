# faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade
# de tinta necessária para pintá-la, sabendo que cada litro de tinta, pinta uma área de 2m2
cores ={'limpa': '\033[m',
'sublinhado.branco': '\033[4:30m'}
largura = float(input('Informe a Length(largura) da parede: '))
altura = float(input('informw a Width(altura) da parede: '))

largura = largura * 1
altura = altura * 1
area = largura * altura 


L = area / 2

print('A quantidade de tinta para pintar a parede é {}{}{} litros' . format(cores['sublinhado.branco'], L, cores['limpa']))

