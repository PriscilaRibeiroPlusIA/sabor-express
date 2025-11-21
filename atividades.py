print ('Python na Escola de Programação da Alura.')

nome = input ('Digite seu nome')
print (f'Meu nome é {nome}')
idade = input ('Digite sua idade')
print (f'Tenho {idade} anos')

#Para imprimir a palavra ‘ALURA’ com cada letra em cada linha

print('A','L','U','R','A',sep='\n')
#O separador sep é definido como \n, que representa uma quebra de linha.

print ('A\n L\n U\n R\n A\n') #assim não fica alinhado

print ("""A
L
U
R
A""") #assim dá certo


#Para imprimir o valor de pi arredondado, temos algumas possíveis abordagens:

pi = 3.14159

# Abordagem de f-string
print(f'O valor arredondado de pi é: {pi:.2f}')

# Abordagem de .format()
print('O valor arredondado de pi é: {:.2f}'.format(pi))

# Utilizando a função round()
print('O valor arredondado de pi é:', round(pi, 2))


#1 - Solicite ao usuário que insira um número e, em seguida, use uma estrutura 
# if else para determinar se o número é par ou ímpar

