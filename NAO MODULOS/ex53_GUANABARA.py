'''
pal = str(input("Digite uma frase ou palavra para verificarmos se ela eh um palindromo: ")).strip()
fim = (len(pal)) 
if (pal.find(pal[0])) == (pal.rfind(pal[fim])):
    print("isso eh um palindromo")
'''
'''
pal = str(input("Digite uma frase ou palavra para verificarmos se ela eh um palindromo: ")).strip().lower()
fim = (len(pal)) 
if ((pal.rfind(pal[0])) + 1) == fim:
    print("Eh um palindromo")
'''

frase = str(input("Digite uma frase ou palavra para verificarmos se ela eh um palindromo: ")).strip().upper()
palavras = frase.split()
junto = "".join(palavras)
inverso = ""
for letra in range(len(junto) - 1, -1, -1):
    inverso +=  junto[letra] 
print(junto, inverso)
if junto == inverso:
    print("Isso eh um PALINDROMO")
else:
    print("Isso nao eh um PALINDROMO")

'''
palavra = str(input("BEM VINDO AO INVERSOR DE PALAVRAS\nDigite uma palavra: ")).strip().upper()
inverso = ""
for l in range(len(palavra) - 1, -1, -1):
    inverso += palavra[l]
print(inverso)'
'''