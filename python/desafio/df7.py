# Desenvolva um programa que leia as duas notas de um aluno, calcule
# e mostre a sua média 
aluno = str(input('Informe o nome do aluno:'))
matematica = float(input('Informe a nota de Matemática:'))
portugues = float(input('informe a nota de Português:' ))
cores = {'negrito.branco':'\033[1:30m',
'sublinhado.branco':'\033[4:30m',
'limpa':'\033[m',
}
soma = matematica + portugues 
total = soma / 2


print('A Média de {}' .format(aluno))
print('Matemática {}{}{}' .format(cores['sublinhado.branco'], matematica, cores['limpa']))
print('Português {}{}{}' . format(cores['sublinhado.branco'],portugues, cores['limpa']))




