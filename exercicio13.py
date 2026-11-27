def soma_recursiva(l1: list) -> int:
    if(len(l1) == 0):
        return 0

    return l1[0] + soma_recursiva(l1[1:])

salarios = []

for i in range(1,6):
    sal_func = float(input("Digite o salário do ", i, "º funcionário."))
    salarios.append(sal_func)

folha_pagamento = soma_recursiva(salarios)

print("Folha de pagamento total da empresa: ", folha_pagamento)