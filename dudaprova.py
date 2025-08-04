# está coletando dados do usuario, e os armazenando em variaveis com diferentes tipos de dados.

nome = input('digite seu nome:')

peso = int(input('digite seu peso:'))

altura = float(input('digite sua altura:'))

# está complementando o código anterior(onde o nome, peso e altura foram coletados). Ele agora calcula o índice de massa corporal (IMC) e, com base nesse valor,
#informa ao usuário sua situaçao de peso.

imc=peso/(altura*altura)

if imc <18.5:
    print(nome,'voce esta abaixo do peso')

elif imc <=19:
    print(nome,'voce esta no peso normal')

elif imc <=25:
    print(nome,'voce esta acima do peso')

else: 
    print(nome,'voce esta obeso')