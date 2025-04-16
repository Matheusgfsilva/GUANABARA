vel = float(input("Qual eh a velocidade do seu carro: "))
if vel <= 80:
    print("Voce esata dentro do limite de velocidade!")
elif vel > 80:
    multa = (vel - 80) * 7
    print(f"Voce ultrapassous o limite de velocidade, e deve pagar uma multa de {multa:.2f}R$")