
# Elabore um programa que calcule o valor a ser pago por um produto,
# considerando o preço normal e a condição de pagamento.

# À vista dinheiro/cheque: 10% de desconto
# À vista no cartão: 5% de desconto
# Em até 2x no cartão: preço normal
# 3x ou mais no cartão: 20% de juros

produto = float(input('Informe o preço do produto:\n'))

print("=== MENU DE PAGAMENTO ===")
print('1 - À vista Dinheiro / cheque (10% de desconto)')
print('2 - Débito (5% de desconto)')
print('3 - Em até 2x no cartão')
print('4 - Dividido no cartão (3x ou mais)')

opcao = input('\nEscolha a opção (1 a 4):\n')

if opcao == '1':
    resultado = produto * 0.90
    print(f'Preço com desconto: R${resultado}')

elif opcao == '2':
    resultado = produto * 0.95
    print(f'Preço com desconto: R${resultado}')

elif opcao == '3':
    resultado = produto
    valor_parcela = resultado / 2
    print(f'Compra parcelada em 2x.')
    print(f'Valor de cada parcela: R${valor_parcela:.2f}')
    print(f'Preço total: R${resultado:.2f}')

elif opcao == '4':
    parcelas = int(input('Em quantas vezes deseja dividir?\n'))

    if parcelas >= 3:
        preco_final = produto * 1.20
        valor_parcela = preco_final / parcelas

        print(f'Compra parcelada em {parcelas}x.')
        print(f'Valor de cada parcela: R${valor_parcela:.2f}')
        print(f'Preço total: R${preco_final:.2f}')

    else:
        print('Número inválido! Essa opção aceita somente 3x ou mais.')

else:
    print('Opção inválida! Escolha um número de 1 a 4.')
