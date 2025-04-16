def monetizar(dinheiro=0, moeda="R$"):
    """
    dinheiro = valor o qual voce quer padronizar no formato 0000,00
    moeda(padrao = "R$") = moeda a qual voce desaja usar como parametro
    """    
    return(f"{moeda}{dinheiro:.2f}".replace(".",","))

def dobrar(n, form = False):
    """
    n = numero o qual voce deseja multiplicar por 2, ou seja, torna-lo seu dobro.
    """
    dobro = n*2
    if not form:
        return(dobro)
    else:
        return(monetizar(dobro))

def meiar(n, form = False):
    """
    n = numero o qual voce deseja dividir por 2, ou seja, torna-lo sua metade.
    """    
    metade = n/2
    if form:
        return(monetizar(metade))
    else:
        return(metade)

def aumentar(n, prc, form = False):
    """
    n = numero o qual voce aumentar
    prc = o percentual de quanto voce quer que o numero seja aumentado
    """    
    aumentado = n * (prc/100 + 1)
    if not form:
        return(aumentado)
    else:
        return(monetizar(aumentado))

def diminuir(n, prc, form = False):
    """
    n = numero o qual voce diminuir
    prc = o percentual de quanto voce quer que o numero seja diminuido
    """    
    diminuido = n * (1 - prc/100)
    if not form:
        return(diminuido)
    else:
        return(monetizar(diminuido))

def linhas(msg):
    print("-" * 30)
    print(f"{msg:^30}")
    print("-" * 30)

def resumir(n, au, red):
    linhas("RESUMO DO VALOR")
    print(f"Preco analizado:{monetizar(n):>13}")
    print(f"Dobro do preco:{monetizar(dobrar(n)):>14}")
    print(f"Metade do preco:{monetizar(meiar(n)):>13}")
    print(f"{au}% de aumento:{monetizar(aumentar(n, au)):>14}")
    print(f"{red}% de reducao:{monetizar(diminuir(n, red)):>14}")
