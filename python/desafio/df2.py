#--------------------------------------------------------
# DESAFIO 2
print('Que dia você nasceu? ')
dia = input()
print('Qual Mês você nasceu? ')
mes = input()
print('Qual Ano você nasceu? ') 
ano = input()

print('Poderia me informar o anos que estamos nesse momento? ')
ano_atual = input()

idade = int(ano_atual) - int(ano)

print('Você nasceu em', dia, 'do', mes, 'de', ano, 'e tem', idade, 'anos!')
