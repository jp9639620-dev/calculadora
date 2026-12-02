#print('\033[0;30;41m olá mundo \033[m\n')
#print('\033[4;33;44m olá mundo\n')
#print('\033[1;35;43m olá mundo\n')
#print('\033[30;42m olá mundo\n')
#print('\033[m olá mundo\n')
#print('\033[7;30m olá mundo\n')
# print("""""")


nome = 'João Pedro'
cores = {'limpa':'\033[m',
'azul':'\033[34;44m',
'amarelo':'\033[33;43m',
'pretoebranco':'\033[7:m'}

print('Olá, {}{}{} muito prazer em te conhecer.' .format(cores['pretoebranco'], nome, cores['limpa']))
