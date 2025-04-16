'''
lmatriz = [[int(input("Digite um valor para [0, 0]: "))], [int(input("Digite um valor para [0, 1]: "))], [int(input("Digite um valor para [0, 2]: "))], 
[int(input("Digite um valor para [1, 0]: "))],
[int(input("Digite um valor para [1, 1]: "))],
[int(input("Digite um valor para [1, 2]: "))],
[int(input("Digite um valor para [2, 0]: "))],
[int(input("Digite um valor para [2, 1]: "))],
[int(input("Digite um valor para [2, 2]: "))]]

for pos, c in enumerate(lmatriz):
        if (pos+1) % 3 == 0:
            print(f"{str(c):^3}", end=" ")
            print("")
        else:
            print(f"{str(c):^3}", end= " ")
'''
matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for l in range(0, 3):
    for c in range(0, 3):
        pos = int(input(f"Digite um valor para [{l}, {c}]: "))
        matriz[l][c] = pos
        print()
for l in range(0, 3):
    for c in range(0, 3):    
        print(f"[{matriz[l][c]:^5}]", end=" ")
    print("")
