lista_de_numeros = [1,2,3,4,5,6,7,8,9,10]
lista_de_nomes = ['emy','gui','lais','mari']
lista_de_anos = [1999,2023]

#Para percorrer todos os itens de uma lista com o loop for, você pode usar essa estrutura:

lista_de_numeros = [1,2,3,4,5,6,7,8,9,10]
for numero in lista_de_numeros:
    print(f'Percorrendo numeros {numero}')
    
#Para fazer calcular a soma dos números impares de 1 a 10,
# você pode utilizar o seguinte código:

soma_impares = 0
for i in range (1,11,2):
    soma_impares += i
print(f' A soma dos impares é:{soma_impares}')


#O segundo argumento de da função range é exclusivo, então range(1, 11) 
# inclui números de 1 a 10) com um passo de 2 (o terceiro argumento de range). 
# Isso garante que apenas números ímpares sejam considerados.


#imprimir os números de 1 a 10 de forma decrescente

for i in range(10, 0, -1):
    print(f'Numeros de 10 a 1: {i}')
    
#Para fazer uma tabuada interativa

numero_tabuada = int(input("Digite um número para a tabuada: "))
for i in range(1, 11):
    resultado = numero_tabuada * i
    print(f"{numero_tabuada} x {i} = {resultado}")

# Uma possível resolução para fazer a soma dos elementos de uma lista com for e 
# usar try except para validar, está no código a seguir:

lista_numeros = [10, 5, 8, 3, 7]
soma = 0

try:
    for numero in lista_numeros:
        soma += numero
    print(f"Soma dos elementos: {soma}")
except Exception as e:
    print(f"Ocorreu um erro: {e}")
    
#Construa um código que calcule a média dos valores em uma lista. 
# Utilize um bloco try-except para lidar com a divisão por zero, caso a lista esteja vazia.

lista_valores = [15, 20, 25, 30]
soma_valores = 0

try:
    for valor in lista_valores:
        soma_valores += valor
    media = soma_valores / len(lista_valores)
    print(f"Média dos valores: {media}")
except ZeroDivisionError:
    print("A lista está vazia, não é possível calcular a média.")
except Exception as e:
    print(f"Ocorreu um erro: {e}")