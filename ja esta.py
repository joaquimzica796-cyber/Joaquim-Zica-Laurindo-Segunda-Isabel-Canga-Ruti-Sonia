dia = int(input(" Digite o dia: "))
mes = int(input(" Digite o mês: "))
ano = int(input(" Digite o ano: "))

if ano < 1 or mes < 1 or mes > 12 or dia < 1:
    data_valida = False

else:
    if mes in (1, 3, 5, 7, 8, 10, 12):
        max_dias = 31
    elif mes in (4, 6, 9, 11):
        max_dias = 30
    else:
        if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
            max_dias = 29
        else:
            max_dias = 28

            data_valida = dia <= max_dias
    if dia <= max_dias:
            data_valida = True
    else:
            data_valida = False
            