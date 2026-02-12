print("1 → Segunda")
print("2 → Terça")
print("3 → Quarta")
print("4 → Quinta")
print("5 → Sexta")
print("6 ou 7 → Fim de semana")

opcao = int(input("Escolha uma opção: "))

if opcao == 1:
    print("Segunda")
else:
    if opcao == 2:
        print("Terça")
    else:
        if opcao == 3:
            print("Quarta")
        else:
            if opcao == 4:
                print("Quinta")
            else:
                if opcao == 5:
                    print("Sexta")
                else:
                    if opcao == 6:
                        print("Fim de semana")
                    else:
                        if opcao == 7:
                            print("Fim de semana")
                        else:
                            print("Dia inválido")