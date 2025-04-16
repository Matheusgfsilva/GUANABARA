num = tuple(int(input("Digite um numero: ")) for i in range(4))

if (num.count("9")) == 1:
    print(f"O numero 9 apareceu {num.count("9")} vez")
elif (num.count("9")) > 1:
    print(f"O numero 9 apareceu {num.count("9")} vezes")
else:
    print("Nao tem nenhum numero 9")

if "3" in num:
    print(f"A primeira vez que o numero 3 apareceu foi na posicao {num.index("3") + 1}")

par = ""
for n in num:
    if (n % 2 == 0):
        par += (f"{n} ")
print(f"Os numeros pares digitados foram: {par}")