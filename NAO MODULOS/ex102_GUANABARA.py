def fatorial(n, show=True):
    """
    Calcula o fatorial de um numero
    n = numero que vooce quer calcular o fatorial
    show(opcional) = mostrar ou nao a conta
    return f = retornar o valor do fatorial do n
    """
    f=1
    for c in range(n, 0, -1):
        if show:
            if c > 1:
                print(f"{c} x ", end="")
            else:
                print(f"{c} = ", end="")    
        f *= c
    return(f)



num = int(input("De qual numero voce deseja calcular o fatorial: "))
print(fatorial(num))
help(fatorial)