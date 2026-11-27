def busca_binaria(l1:list, alvo:int) -> int:
    i = 0
    f = len(l1) - 1

    while i <= f:
        m = (i + f) // 2

        if(l1[m] == alvo):
            return m
        elif(l1[m] < alvo):
            i = m + 1
        else:
            f = m - 1

    return -1
        
print(busca_binaria([1,2,3,4,5,6], 5))