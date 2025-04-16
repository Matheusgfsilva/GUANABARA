lnum = []
for n in range(0, 5):
    num = int(input("Digite um numero: "))
    if n == 0 or n > (len(lnum) - 1):
        lnum.append(num)
    else:
        pos = 0
        while pos < len(lnum):
            if num <= lnum[pos]:
                lnum.insert(pos, num)
                break
            pos += 1

print(lnum)