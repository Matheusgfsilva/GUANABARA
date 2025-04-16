p1 = str(input("Digite uma palavra: ")).upper()
p2 = str(input("Digite uma palavra: ")).upper()
p3 = str(input("Digite uma palavra: ")).upper()
p4 = str(input("Digite uma palavra: ")).upper()
p5 = str(input("Digite uma palavra: ")).upper()
tupla = (p1, p2, p3, p4, p5)
print(tupla)
for palavra in tupla:
    if ("A" not in palavra) and ("E" not in palavra) and ("I" not in palavra) and ("O" not in palavra) and ("U" not in palavra): #ou (if letra not in "aeiou")
        print(f"A palavra {palavra} nao tem vogais")
    else:
        print(f"A palavra {palavra} tem as vogais: ", end= "")
        for letra in palavra:
            if (letra == "A") or (letra == "E") or (letra == "I") or (letra == "O") or (letra == "U"): #ou (if letra in "AEIOU")
                print(f"\"{letra}\" ", end= "")
        print("")
            
                

