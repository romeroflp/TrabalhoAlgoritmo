def contar_frequencias(l1 : list) -> list:
    newList = []
    freq = []

    for i in l1:
        if(i in newList):
            ind = newList.index(i)
            freq[ind] += 1
        else:
            newList.append(i)
            freq.append(1)

    return newList, freq

print(contar_frequencias([1,1,2,3,4,4,4,4]))