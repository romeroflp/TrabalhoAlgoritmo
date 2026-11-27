def intercalar_listas(l1 : list, l2 : list) -> list:
    new_list = []

    for i in range(len(l1)):
        new_list.append(l1[i])
        new_list.append(l2[i])

    return new_list

lista_um = []
lista_dois = []

for i in range(1,5):
    n1 = int(input(f"Digite o {i}º numero da primeira lista: "))
    n2 = int(input(f"Digite o {i}º numero da segunda lista: "))

    lista_um.append(n1)
    lista_dois.append(n2)

print(intercalar_listas(lista_um, lista_dois))

    
