def saudacao(nome):
   print(f'olá, {nome}')



usuario = saudacao(input('Informe seu nome: '))



print("""poderia informa a sua data de nacimento ?
obs: Digite somente sim ou não""")
datan = (input()).lower().strip()

if datan in ['sim', 's', 'SIM', 'Sim']:
   print('obrigado, pela resposta')
   
elif datan in ['não', 'n', 'NÃO', 'Não', 'Nao', 'NAO']:
    print('OK')



def data(data):
   if user_data < 1/1/2000:
      print(f'você ainda está novo: {data}')
   else:
      print(f'você já está velho  ')



user_data = data(input('Informe sua data de nacimento: '))


