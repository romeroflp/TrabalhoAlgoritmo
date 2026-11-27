def encontrar_sublistas(l1 : list, alvo : int):
    sequencias = []
    sublista = []
    
    for i in range(len(l1)):
        sublista.clear()
        for j in range(i, len(l1)):
            if(sum(l1[i : j]) == alvo and len(l1[i : j]) > 1):
                sublista = l1[i : j]
                sequencias.append(sublista.copy())

      
    print(sequencias)

encontrar_sublistas([1,2,3,4,5,6,10], 6)