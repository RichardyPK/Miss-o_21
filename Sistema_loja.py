print("1 → Pix (5% de desconto)")
print("2 → Crédito (sem desconto)")
print("3 → Débito (3% de desconto)")

valor = float(input("Informe o valor da compra: R$ "))
forma = input("Escolha a forma de pagamento: ")

if forma == "1":
    desconto = valor * 0.05
    valor_final = valor - desconto
    print("Pagamento via Pix")
else:
    if forma == "2":
        valor_final = valor
        print("Pagamento no Crédito")
    else:
        if forma == "3":
            desconto = valor * 0.03
            valor_final = valor - desconto
            print("Pagamento no Débito")
        else:
            print("Forma de pagamento inválida")
            valor_final = None

if valor_final != None:
    print("Valor final: R$", round(valor_final, 2))