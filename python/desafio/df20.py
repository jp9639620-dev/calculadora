# O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alunos.
# Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada 

import random 

nomes = ['João Pedro', 'Ana Clara', 'Gabriel Henrique', 'Mariana Oliveira', 'Lucas Gabriel', 'Beatriz Santos',
'Pedro Augusto', 'Júlia Martins', 'Rafael Costa', 'Camila Rodrigues', 'Matheus Almeida', 'Isabela Ferreira',
'Felipe Carvalho', 'Larissa Souza', 'Gustavo Mendes', 'Vitória Ribeiro', 'Bruno Fernandes', 'Manuela Lima',
'Thiago Moreira', 'Letícia Barbosa']

prof = random.sample(nomes, 4)

print(prof)