def multiplicacao_russa(a: int, b: int) -> int:

    if a == 0:
        return a

    if(a % 2 == 1):
        return multiplicacao_russa(a // 2, b * 2) + b
    
    return multiplicacao_russa(a // 2, b * 2) + 0

print(multiplicacao_russa(19, 26))


