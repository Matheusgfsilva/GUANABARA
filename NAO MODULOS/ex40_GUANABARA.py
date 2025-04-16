nas = int(input("Informe sua data de nascimento para que a Confederacaop Nacional de Natacao informe a categoria adequada para sua idade: "))
idade = (2025 - nas)
if (idade > 0 and idade < 10):
    print("Voce eh da categoria MIRIM")
elif (idade > 9 and idade < 15):
    print("Voce eh da categoria INFANTIL")
elif (idade > 14 and idade < 20):
    print("Voce eh da categoria SENIOR")
elif (idade > 20):
    print("Voce eh da categoria MASTER")
else:
    print("Digite uma data de nascimento valida")