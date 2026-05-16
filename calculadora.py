print("Digite um número")
numero1=int (input())
print("Digite outro número")
numero2 = int(input())
print ("Digite uma operação (+,-,* ou /")
op= input()
while op != "+" and op != "-" and op != "/" and op != "*":
 print ("Operação inválida")
 print ("Digite uma operação (+,-,* ou /")
 op= input()
if op == "+":
 print(numero1 + numero2)
elif op == "-" :
 print(numero1 - numero2)
elif op == "/":
 print(numero1 / numero2)
elif op == "*":
 print (numero1 * numero2)

