def leiaint(n):
    num = input(n)
    while True:
        try:
            if num.isnumeric():
                print(num)
                break
        except:
            print("ERROR, digite um numero inteiro valido")
        
leiaint("Digite um numero: ")
print("Matheus")
print("Ferreira")