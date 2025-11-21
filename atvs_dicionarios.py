#1 - Crie um dicionário representando informações sobre uma pessoa, como nome, idade e cidade.

informacoes_pessoa = {'nome': "Maria", 'idade': 10,'cidade': 'Franca'}
print(informacoes_pessoa)
print()

#Modifique o valor de um dos itens no dicionário (por exemplo, atualize a idade da pessoa);
informacoes_pessoa['idade'] = 31
print(informacoes_pessoa)
print()

#altera cidade
informacoes_pessoa['cidade'] = 'Jaú'
print(informacoes_pessoa)
print()
#Adicione um campo de profissão para essa pessoa;
informacoes_pessoa ['profissão'] = 'estudante'
print(informacoes_pessoa)
print()
#Remova um item do dicionário.
del informacoes_pessoa ['cidade']
print(informacoes_pessoa)
print()

# Crie um dicionário que relacione os números de 1 a 5 aos seus respectivos quadrados.

numeros_quadrados = {x: x**2 for x in range(1, 6)}
print(numeros_quadrados)

#Para verificar a existência de uma chave no dicionário:

pessoa = {'nome': 'Amanda', 'idade': 19, 'cidade': 'São Luís'}
if 'nome' in pessoa:
    print("A chave 'nome' existe no dicionário.")
else:
    print("A chave 'nome' não existe no dicionário.")
    
#Para contar a frequência de cada palavra em uma frase, você pode utilizar o seguinte código:

frase = "Python se tornou uma das linguagens de programação mais populares do mundo nos últimos anos."
contagem_palavras = {}
palavras = frase.split()
for palavra in palavras:
    contagem_palavras[palavra] = contagem_palavras.get(palavra, 0) + 1
print(contagem_palavras)