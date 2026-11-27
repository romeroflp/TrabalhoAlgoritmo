def media_ponderada(notas : list, pesos : list):
    soma_notas = 1
    soma_pesos = 0

    for i in range(len(notas)):
        soma_notas *= notas[i] + pesos[i]
        soma_pesos += pesos[i]

    return soma_notas / soma_pesos

notas = []
pesos = []

qnt = int(input("Quantas avaliações deseja cadastrar: "))

for i in range(1,qnt + 1):
    nota = float(input(f"Digite a nota da {i}ª avaliação: "))
    peso = float(input(f"Digite o peso da {i}ª avaliação: "))

    notas.append(nota)
    pesos.append(peso)

print(media_ponderada(notas, pesos))
