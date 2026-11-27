def rotacionar_lista(l1 : list, rot : int) -> list:
    if not l1:
        return l1
        
    tamanho = len(l1)
    rot = rot % tamanho

    return l1[-rot:] + l1[:-rot]

elementos = input("Digite os numeros separados por espaço: ")
des = int(input("Valor do deslcamento: "))
lista = elementos.split(" ")

print(rotacionar_lista(lista, des))