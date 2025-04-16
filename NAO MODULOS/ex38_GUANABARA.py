nas = int(input("Informe o ano do seu nascimento: "))
if (2025 - nas < 18 and nas <= 2025):
    tmp = (18 -(2025 - nas))
    print(f"Ainda nao eh hora de voce se alistar, faltam {tmp} anos")

elif (2025 - nas == 18):
    print("Voce esta na hora de se alistar!")

elif (2025 - nas > 18  and nas > 0):
    tmp = (2007 - nas) 
    print(f"Ja passou a hora de voce se alistar, voce esta {tmp} anos atrasado!")

elif (nas > 2025):
    print("Digite um ano valido")

else:
    print("ERROR")