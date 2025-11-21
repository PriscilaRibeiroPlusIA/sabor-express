projetos = ["website", "jogo", "análise de dados", None, "aplicativo móvel"]
for projeto in projetos:
    if projeto is None:
        print('Projeto ausente')
    else:
        print (projeto) 


valores = [10, 20, 30, 40, 50]

soma = 0
for valor in valores:
    soma += valor
print(f'A soma total das receitas é:{soma}')
    
    
clientes = ["João", "Maria", "Carlos", "Ana", "Beatriz"]

for cliente in clientes :
    print(cliente)
    
contador = 0

#while contador < 10:
#   print("Processando dados...") #gera loop infinito
#    contador +=1 #atualiza contador para evitar loop infinito
    
mensagem = ('Bem-vindo ao Buscante!')
for i in range(5):
    print (mensagem)


livros = ["1984", "Dom Casmurro", "O Pequeno Príncipe", "O Hobbit", "Orgulho e Preconceito"]

for livro in livros:
    if livro == "O Hobbit":
        print(f'Livro encontrado: {livro}')
        break
    

estoque = 5

while estoque > 0:
    print (f'Venda realizada! Estoque restante:{estoque}')
    estoque -= 1
print("Estoque esgotado")

#exibe mensagem personalizada para numeros pares e ímpares em contagem regressiva de 10 até 1
for segundos in range(10, 0, -1):  
    if segundos % 2 == 0: 
        print(f"Faltam apenas {segundos} segundos - Não perca essa oportunidade!")
    else: 
        print(f"A contagem continua: {segundos} segundos restantes.")

print("Aproveite a promoção agora!")

#percorrer uma lista de livros e exibir o nome de cada livro disponível em estoque.
# No entanto, se o livro estiver esgotado, ele deve ser ignorado durante a iteração.


livros = [
    {"nome": "1984", "estoque": 5},
    {"nome": "Dom Casmurro", "estoque": 0},
    {"nome": "O Pequeno Príncipe", "estoque": 3},
    {"nome": "O Hobbit", "estoque": 0},
    {"nome": "Orgulho e Preconceito", "estoque": 2}
]

for livro in livros:
    if livro ["estoque"] == 0:
        continue
    print(f"Livro disponível:{livro['nome']}")
    
#sistema de login 


while True:
    nome_usuario = input("Digite seu nome de usuário: ")
    senha = input("Digite sua senha: ")

    if len(nome_usuario) < 5:
        print("O nome de usuário deve ter pelo menos 5 caracteres.")
        continue

    if len(senha) < 8:
        print("A senha deve ter pelo menos 8 caracteres.")
        continue

    print("Cadastro realizado com sucesso!")
    break

