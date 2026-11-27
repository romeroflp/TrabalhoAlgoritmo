def filtrar_positivos(l1 : list) -> list:
    new_list = []
    for i in l1:
        if(i > 0):
            new_list.append(i)
    return new_list

print(filtrar_positivos([-1,2,0,4,6,-5]))
