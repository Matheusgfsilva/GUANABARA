def leiaint(n):
    num = input(n)
    while True:
        if num.isnumeric():
            print(num)
            break
        else:
            num = input("ERRO! Digite um numero valido: ")
leiaint("Digite um numero: ")