def soma (a,b):
    return a+b
def subtração (a,b):
    return a-b
def divisão (a,b):
    if b==0:
        return "Erro. Não é possível dividir por zero"
    return a/b
def multiplicação (a,b):
    return a*b
while True:
    print("---Calculadora---")
    print("Aperte 1 para somar")
    print("Aperte 2 para subtrair")
    print("aperte 3 para multiplicar")
    print("aperte 4 para dividir")
    print("aperte 5 para sair")
    
    escolha=input("escolha uma opção (1 a 5): ")
    if not escolha.isdigit():
        print("Escolha apenas um número entre 1 e 5")
        continue
    escolha=int(escolha)
    if escolha<1 or escolha>5:
        print("escolha apenas números entre 1 e 5")
        continue

    
    if escolha==5:
        print("Saindo da calculadora. Até mais")
        break

   
    try:
        numero_a=float(input("escolha o primeiro número que quer realizar a operação"))
        numero_b=float(input("escolha o segundo número que quer realizar a operação"))
    except ValueError:
        print("Erro! Digite apenas números válidos")
        continue
    if escolha==1:
        print("Resultado: ", soma(numero_a,numero_b))
    elif escolha==2:
        print("Resultado: ", subtração(numero_a,numero_b))
    elif escolha==3:
        print("Resultado: ", multiplicação(numero_a,numero_b))
    elif escolha==4:
        print("resultado: ", divisão(numero_a,numero_b))

