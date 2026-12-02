#CONDIÇÕES ALINHADAS
nome = str(input('Qual é o seu nome? \n'))
if nome == 'Luis':
    print('Que nome bonito:')
elif nome == 'Pedro' or nome == 'Gustavo' or nome == 'Miguel':
    print('Seu nome é bem popolar no Brasil.')
elif nome in 'ana Ana Maria maria bianca Bianca jessica adriana':
    print('Seu nome é bem comum no brasil.')
else:
    print('Seu nome é bem normal.')
print('Tenha um bom dia, ()' .format(nome))