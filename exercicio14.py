def inverter_recursivo(l1 : list) -> list:
    if(len(l1) <= 1):
        return l1

    newList = inverter_recursivo(l1[1:]) + [l1[0]]

    return newList


print(inverter_recursivo([1,2,3,4]))