# um professor quer sortear um dos seus quatro alunos para apagar o quadro.
# faça um programa que ajude ele, lendo o nome deles e escrevendo o nome do escolhido 

from random import choice

nomes = ["Maria", "Pedro", "Mathues", "João"]

professor = choice(nomes)

print('O nome escolhido pelo professor foi {}' .format(professor))
