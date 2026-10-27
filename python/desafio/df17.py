# faça um programa que leia o comprimento do cateto oposto e do cateto 
# adjacente de um triângulo retângulo, calcule e mostre o comprimento da hipotenusa


oposto = int(input('Digite o n° do cateto oposto: '))
adjacente = int(input('Digite o n° do cateto adjacente: '))

from math import pow
op = pow(oposto, 2)

ad = pow(adjacente, 2)

soma = op + ad


from math import sqrt
hipotenusa = sqrt(soma)

print(f'O comprimento da hipotenusa é {hipotenusa:.2f}')