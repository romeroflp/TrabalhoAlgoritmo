def calcular_produto(lista : list) -> int:
    mult = 1

    for i in lista:
        mult *= i

    return mult


print(calcular_produto([1,2,3,4]))