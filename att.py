# número é par ou ímpar 

def numero_par_ou_impar():
    numero = int(input('Digite um número'))
    
    if numero % 2 == 0 : 
        print ('Numero é par')
    else: 
        print ('Número é ímpar')
        
    
numero_par_ou_impar()

# perguntar a idade ao usuário e classificar em criança, adolescente, adulto:

def classificar_idade ():
    
    idade = int(input('Digite sua idade'))
    
    if 0 < idade <= 12:
        print ('Criança')
    elif 12 <idade < 18:
        print ('Adolescente')
    else:
        print ('Adulto')        
        
classificar_idade()

#solicitar usuario e senha e fazer a correspondência

def solicitar_usuario_senha ():
    usuario = input('Digite o usuário')
    
    if usuario != 'priscila':
        print ('Usuário incorreto')
    else:
        senha = input ('Digite sua senha')
        if senha != "123":
            print ('Senha incorreta')
        else:
            print('Login realizado com sucesso')

#solicitar_usuario_senha ()
# outra forma
#usuario_correto = "alura"
#senha_correta = "alura123"

#usuario = input("Digite o nome de usuário: ")
#senha = input("Digite a senha: ")

#if usuario == usuario_correto and senha == senha_correta:
#    print("Login bem sucedido!")
#else:
#    print("Credenciais inválidas. Tente novamente.")
    
    
#Solicite ao usuário as coordenadas (x, y) de um ponto qualquer e 
# utilize uma estrutura if elif else para determinar em qual quadrante 
# do plano cartesiano o ponto se encontra de acordo com  as seguintes condições:

def determinar_quadrante ():
    x = float (input('Digite a coordenada x'))
    y = float (input ('Digite a coordenada y'))
    
    if x > 0 < y:
        print ('Primeiro quadrante')
    elif x < 0 < y:
        print ('Segundo quadrante')
    elif x < 0 and y < 0:
        print ('Terceiro quadrante')
    elif x > 0 > y:
        print ("Quarto quadrante")
    else:
        print ('Origem')
    
determinar_quadrante()   
    
    





















        
        