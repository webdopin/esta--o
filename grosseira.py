def estacao_simples(mes: int) -> str:
    if mes in [3, 4, 5]:
        return "Outono"
    elif mes in [6, 7, 8]:
        return "Inverno"
    elif mes in [9, 10, 11]:
        return "Primavera"
    elif mes in [12, 1, 2]:
        return "Verão"
    else:
        return "Mês inválido!"


# Programa principal
mes = int(input("Digite o mês (1-12): "))
print("A estação é:", estacao_simples(mes))