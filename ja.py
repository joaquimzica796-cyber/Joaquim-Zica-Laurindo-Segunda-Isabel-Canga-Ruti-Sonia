x = float(input("Digite a coordenada x:"))
y = float(input("Digite a coordenada y:"))
eps = float(input("Digite a tolerancia (ex:0.001):"))
if abs(x) <= eps and abs (y) <= eps:
    print("Origem")
elif abs(x) <= eps:
    print("Eixo y")
elif abs(y) <= eps:
    print("Eixo x")
elif x > 0 and y > 0:
    print(" 1 Quadrante")
elif x < 0 and y > 0:
    print("2 quadrante")
elif x <0 and y > 0:
    print("3 Quadrante")
else:
    Print("4 Quadrante")
