nota = float(input("Informe a nota (0 a 10): "))

if nota >= 8:
    print("Ótimo")
else:
    if nota >= 6:
        print("Bom")
    else:
        if nota >= 4:
            print("Regular")
        else:
            print("Insuficiente")