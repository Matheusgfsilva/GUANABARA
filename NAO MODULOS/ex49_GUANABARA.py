tb = int(input("De que numero voce quer ver a tabuada: "))
nm = int(input("Ate que numero voce quer a tabuada: "))
for n in range(1, nm+1):
    print(f"{tb} X {n} = {tb*n}")