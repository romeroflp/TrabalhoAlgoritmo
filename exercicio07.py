def diferenca_simetrica(l1 : list, l2 : list) -> list:

    lista_maior = []
    lista_menor = []
    lista_simetrica = []

    if(len(l1) >= len(l2)):
        lista_maior = l1
        lista_menor = l2
    else:
        lista_maior = l2
        lista_menor = l1

    for i in range(len(lista_maior)):
        if( lista_maior[i] not in lista_menor):
            lista_simetrica.append(lista_maior[i])

        if(len(lista_menor) > i):
            if(lista_menor[i] not in lista_maior):
                lista_simetrica.append(lista_menor[i])
       
    return lista_simetrica


print(diferenca_simetrica([1,2,3,4], [7,4,8]))