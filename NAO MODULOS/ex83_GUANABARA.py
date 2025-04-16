#DA ERRO SE ESCREVER )(
'''
lcont = 0
qntabre = 0
qntfecha = 0
cont = str(input("Digite uma expressao matematica:"))
for n in cont:

    if n == "(":
        qntabre += 1
    elif n == ")":
        qntfecha += 1
if qntfecha == qntabre:
    print("Sua expressao esta CORRETA!")
else:
    print("Sua expressao esta ERRADA!")
'''
lcont = []
cont = str(input("Digite uma expressao matematica: "))
for n in cont:
    if n == "(":
        lcont.append("(")
    elif n == ")":
        if len(lcont) > 0:
            lcont.pop()
        else:
            lcont.append(")")        
if len(lcont) != 0:
    print("Sua expressao esta ERRADA!")
else:
    print("Sua expressao esta CORRETA!")
