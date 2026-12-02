# Faça um programa que leia um número inteiro qualquer e
# mostre na tela a sua tabuada

n = int(input('Digite um número ? '))
cores = {'sublinhado.branco': '\033[4:30m',
'limpa': '\033[m'}

t = n * 1
print ('A multiplicação de (t = n * 1) é {}{}{}' .format(cores['sublinhado.branco'], t, cores['limpa']))
t = n * 2
print ('A multiplicação de (t = n * 2) é {}{}{} ' .format(cores['sublinhado.branco'], t, cores['limpa']))
t = n * 3
print ('A multiplicação de (t = n * 3) é {}{}{} ' .format(cores['sublinhado.branco'], t, cores['limpa']))
t = n * 4
print ('A multiplicação de (t = n * 4) é {}{}{} ' .format(cores['sublinhado.branco'], t, cores['limpa']))
t = n * 5
print ('A multiplicação de (t = n * 5) é {}{}{} ' .format(cores['sublinhado.branco'], t, cores['limpa']))
t = n * 6
print ('A multiplicação de (t = n * 6) é {}{}{} ' .format(cores['sublinhado.branco'], t, cores['limpa']))
t = n * 7
print ('A multiplicação de (t = n * 7) é {}{}{}' .format(cores['sublinhado.branco'], t, cores['limpa']))
t = n * 8
print ('A multiplicação de (t = n * 8) é {}{}{} ' .format(cores['sublinhado.branco'], t, cores['limpa']))
t = n  * 9
print ('A multiplicação de (t = n * 9) é {}{}{} ' .format(cores['sublinhado.branco'], t, cores['limpa']))
