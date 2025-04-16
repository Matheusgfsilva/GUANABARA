def leiaDinheiro(p):
    while True: 
        preco = str(input(p)).replace(",",".")
        if preco.isalpha():
            print(f"\"{preco}\" eh um preco invalido")
        else:
            preco= float(preco)
            return(preco)
            break

