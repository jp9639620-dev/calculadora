print('==' * 30)
print("""Faça um programa que leia o nome completo de uma pessoa, 
mostrando em seguinda o primeiro e o último nome separadamente

ex:Ana Maria de Souza
primeiro:Ana
último:Souza""")
print('==' * 30)

frase = input('Digite seu nome: ')
pri_nome = frase.split()[0]
print(pri_nome)

ult_nome = frase.split()
ultimo = ult_nome[-1]
print(ultimo)

