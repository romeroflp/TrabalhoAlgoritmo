def soma_cumulativa(l1 : list) -> list:
    cumulativa = []
    for i in range(len(l1)):
        cumulativa.append(sum(l1[:i + 1]))
    return cumulativa

print(soma_cumulativa([1,2,3,4,5]))