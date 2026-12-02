# crie um progrma que leia duas notas de um aluno e calcule sua média,
# mostrando uma mensagem no final, de acordo com a média atingida:

# média abaixo de 5.0:
# REPROVADO

# média entre 5.0 e 6.9:
# RECUPERAÇÃO

# média 7.0 ou superior:
# APROVADO



print('=' * 5, 'NOTA DO ALUNO', '=' * 5)
print("APROVAÇÃO 7.0")
print("RECUPERAÇÃO 4.9")
print("REPROVAÇÃO 5.0")

nota1 = float(input('Digite sua 1° nota: '))
nota2 = float(input('Digite sua 2° nota: '))

resultado = nota1 + nota2
media = resultado / 2
if media <5.0:
    print('REPROVADO!')
elif media >= 7.0:
    print('APROVADO!')
else:
    print('RECUPERAÇÃO!')

print('=' * 28)