
#verificação de aprovação de emprestimo se renda for maior que 2000
# e parcela não for superior a 30 % da renda

renda = float(input("Digite o valor da sua renda mensal: "))
parcela = float(input("Digite o valor da parcela desejada: "))

if renda > 2000 and parcela <= 0.3 * renda:
    print("Empréstimo aprovado!")
elif renda <= 2000:
    print("Empréstimo negado: renda insuficiente.")
else:
    print("Empréstimo negado: parcela acima de 30% da renda.")





numero =(int(input("digite um número"))) 

if numero % 2 == 0:
    print('número é par')
else: 
    print('número é ímpar')
    
    
media_alunos = (float(input('Digite a nota média')))

if media_alunos >= 7:
    print ('aprovado')
elif 5 <= media_alunos < 7:
    print ('recuperação')
else:
    print ('reprovado')

peso= (float(input('digite seu peso')))
altura= (float(input('digite sua altura')))
imc = peso/ (altura**2)
print (f'seu IMC é:{imc}')

if imc <= 18.5:
    print ('abaixo do peso')

elif 18.5 <= imc < 25 :
    print('peso normal')
else:
    print ('acima do peso')    
    
distancia_percorrida = (float(input('Digite a distância percorrida')))

if distancia_percorrida <= 100:
    print('o valor do pedágio é 10')
elif 100 < distancia_percorrida <= 200:
    print('o valor do pedágio é 20')
else:
    print('o valor do pedágio é 30')