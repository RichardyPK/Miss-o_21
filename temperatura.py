temperatura = float(input("Informe a temperatura atual: "))

if temperatura < 15:
    print("Frio")
else:
    if temperatura <= 25:
        print("Agradável")
    else:
        print("Quente")