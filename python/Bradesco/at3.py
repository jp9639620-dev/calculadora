A= input('informe um valor para a váriavel A: ')
B = input('informe um valor para a váriavel B: ')

if(A > B):
 aux= A;
 A = B;
 B =aux;

print('O valor da váriavel A agora é: ', A);
print('O valor da váriavel B agora é: ', B);