#Um caixa eletrônico possui notas de:

#R$ 100
#R$ 50
#R$ 20
#R$ 10
#R$ 5
#R$ 2
#R$ 1

#Solicite ao usuário o valor do saque e informe a menor
#quantidade possível de notas para realizar o pagamento

valor_saque = int(input("Digite o valor do saque: "))

notas = (
    100,
    50,
    20,
    10,
    5,
    2,
    1,
)

for nota in notas:
    quantidade_notas = valor_saque // nota
    if quantidade_notas > 0:
        print(f"{quantidade_notas} nota(s) de R${nota}")
    valor_saque %= nota

