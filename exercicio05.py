def esta_ordenada_crescente(l1 : list) -> bool:

    for i in range(1, len(l1)):
        if(l1[i - 1] > l1[i]):
            return False

    return True

print(esta_ordenada_crescente([1,2,3,4]))
