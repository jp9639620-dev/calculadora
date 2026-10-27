# Faça um programa que leia um âgulo qualquer e mostre na tela 
# o valor do seno, cosseno e tangente desse ângulo 

import math
n = float(input('Digite um ângulo: '))

radiano = math.radians(n)

sen = math.sin(radiano)
cos = math.cos(radiano)
tg = math.tan(radiano)

print(f'O valor do ângulo do seno é {sen:.2f}')
print(f'O valor do ângulo do cosseno é {cos:.2f}')
print(f'O valor do ângulo da tangente é {tg:.2f}')