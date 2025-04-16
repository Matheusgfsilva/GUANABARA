print("Vamos fazer um triangulo! Preciso que voce digite o comprimento de 3 lados")
l1 = float(input("Digite o comprimento do primeiro lado: "))
l2 = float(input("Digite o comprimento do segundo lado: "))
l3 = float(input("Digite o comprimento do terceiro lado: "))
if (l1 + l2 > l3) and (l1 + l3 > l2) and (l2 + l3 > l1):
    print("Eh possivel formar esse triangulo!")
    if (l1 == l2 != l3) or (l1 == l3 != l2) or (l2 == l3 != l1):
        print("E esse triangulo eh isoceles!")
    elif (l1 == l2 == l3):
        print("E esse triangulo eh equilatero!")
    else:
        print("E esse triangulo eh escaleno!")
else:
    print("Nao eh possivel formar esse triangulo")