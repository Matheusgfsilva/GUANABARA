from time import sleep

def linhas():
    print()
    print("-=" * 20)

def contador(i, f, p):
    if p < 0:
        f = f-1
        print(f"Contagem de {i} ate {f + 1}, contando de {-p} em {-p}")
        for n in range(i, f, p):
            print(f"{n} ", end="", flush=True)
            #sleep(0.3)
        linhas()

    elif p > 0 and f < i:
        p = -p
        f = f-1
        print(f"Contagem de {i} ate {f + 1}, contando de {-p} em {-p}")
        for n in range(i, f, p):
            print(f"{n} ", end="", flush=True)
            #sleep(0.3)
        linhas()

    elif p == 0:
        if f > i:
            p = 1
            f = f+1
            print(f"Contagem de {i} ate {f-1}, contando de {p} em {p}")
            for n in range(i, f, p):
                print(f"{n} ", end="", flush=True)
                sleep(0.3)
            linhas()
        elif f < i:
            p = 1
            f = f-1
            print(f"Contagem de {i} ate {f + 1}, contando de {p} em {p}")
            for n in range(i, f, p):
                print(f"{n} ", end="", flush=True)
                sleep(0.3)
            linhas()

    else:
        f = f+1
        print(f"Contagem de {i} ate {f-1}, contando de {p} em {p}")
        for n in range(i, f, p):
            print(f"{n} ", end="", flush=True)
            sleep(0.3)
        linhas()

contador(1, 11, 1)
contador(10, -1, -2)

inicio = int(input("Inicio da contagem: "))
fim = int(input("Fim da contagem: "))
pulo = int(input("Pulo da contagem: "))
contador(inicio, fim, pulo)