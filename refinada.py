def estacao_refinada(dia: int, mes: int) -> str:
    if (mes == 3 and dia >= 20) or (mes in [4, 5]) or (mes == 6 and dia < 21):
        return "Outono"
    elif (mes == 6 and dia >= 20) or (mes in [7, 8]) or (mes == 9 and dia < 23):
        return "Inverno"
    elif (mes == 9 and dia >= 22) or (mes in [10, 11]) or (mes == 12 and dia < 22):
        return "Primavera"
    elif (mes == 12 and dia >= 21) or (mes in [1, 2]) or (mes == 3 and dia < 20):
        return "Verão"
    else:
        return "Data inválida!"


# Programa principal
dia = int(input("Digite o dia: "))
mes = int(input("Digite o mês (1-12): "))

print("A estação é:", estacao_refinada(dia, mes))