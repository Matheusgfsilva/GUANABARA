
while True:
    n = int(input("Digite o numero que voce quer ver a tabuada: "))
    print("=-"*10)
    if n < 0:
        break
    tb = 0
    while tb != 10:
        tb += 1
        print(f"{n} X {tb} = {n*tb}")
    print("=-"*10)
print("FIM")

'''
n = int(input("Digite o numero que voce quer ver a tabuada: "))
while n > 0:
    tb = 0
    while tb != 10:
        tb += 1
        print(f"{n} X {tb} = {n*tb}")
    print("")
    n = int(input("Digite o numero que voce quer ver a tabuada: "))
print("\nFIM")
'''