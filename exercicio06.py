def buscar_ultima_ocorrencia(l1 : list, alvo : int) -> int:
    ind =  -1
    for i in range(len(l1)):
        if(l1[i] == alvo):
            ind = i
    return ind

lista = []

while True:
    num = input("Digite um número('FIM' para sair): ").lower()

    if(num == "fim"):
        break

    lista.append(int(num))

num_alvo = int(input("Digite o número alvo: "))

print(buscar_ultima_ocorrencia(lista, num_alvo))