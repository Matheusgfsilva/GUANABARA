alt = float(input("Digite sua altura: "))
if alt > 0:
    peso = float(input("Digite seu peso: "))
    if peso > 0:
        imc = peso / alt**2
        if (imc < 18.5 and imc > 0):
            print(f"Seu imc deu {imc:.2f}. Voce esta abaixo do peso!")
        elif (imc > 18.5 and imc <= 25):
            print(f"Seu imc deu {imc:.2f}. Voce esta no peso ideal!")
        elif (imc > 25 and imc <= 30):
            print(f"Seu imc deu {imc:.2f}. Voce esta com sobrepeso!")
        elif (imc > 30 and imc <= 40):
            print(f"Seu imc deu {imc:.2f}. Voce esta com obesidade!")
        elif (imc > 40):
            print(f"Seu imc deu {imc:.2f}. Voce esta com obesidade morbida!")
    else:
        print("Digite um peso valido")
else:
    print("Digite uma altura valida")