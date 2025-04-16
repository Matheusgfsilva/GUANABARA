matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
par = 0
terccol = 0
mai = 0 
for l in range(0, 3):
    for c in range(0, 3):
        pos = int(input(f"Digite um valor para [{l}, {c}]: "))
        if pos % 2 == 0:
            par += pos
        if c == 2:
            terccol += pos
        if l == 1:
            if c == 0:
                pos = mai
            else:
                if pos > mai:
                    mai = pos
        matriz[l][c] = pos
for l in range(0, 3):
    for c in range(0, 3):    
        print(f"[{matriz[l][c]:^5}]", end=" ")
    print("")

print("")
print(f"Soma dos pares: {par}")
print(f"Soma da terceira coluna:{terccol}")
print(f"Maior valor da segunda linha: {mai}")