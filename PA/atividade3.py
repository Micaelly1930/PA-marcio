#Solicite ao usuário um número inteiro e exiba sua tabuada
#de 1 até 10.


numero = int (input("digite um numero de 1 a 10: "))

for i in range (11):
  print (f"{numero} x {i} = {numero * i}")