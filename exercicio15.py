def decimal_para_binario(valor:int) -> str:
    
    if(valor == 0):
        return ""

    quociente = valor // 2
    resto = valor % 2

    return decimal_para_binario(quociente) + str(resto)
    
while True:

    num = int(input("Digite o número pra conversão: "))

    if(num < 0):
        print("Encerrando sistema...")
        break

print(decimal_para_binario(42))