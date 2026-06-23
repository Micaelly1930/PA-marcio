#Solicite ao usuário um número inteiro positivo e calcule
#seu fatorial utilizando um laço de repetição.

while True:
    try:
        numero = int(input("Digite um número inteiro positivo: "))
        if numero < 0:
            print("Por favor, digite um número positivo.")
        else:
            break
    except ValueError:
        print("Entrada inválida. Por favor, digite um número inteiro.")

fatorial = 1
if numero == 0:
    print(f"O fatorial de {numero} é 1")
elif numero > 0:
    for i in range(1, numero + 1):
        fatorial *= i
    print(f"O fatorial de {numero} é {fatorial}")
