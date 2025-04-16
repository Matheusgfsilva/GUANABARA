from random import shuffle 
nome1 = str(input("Escreva o nome do seu primeiro aluno: "))
nome2 = str(input("Escreva o nome do seu segundo aluno: "))
nome3 = str(input("Escreva o nome do seu terceiro aluno: "))
nome4 = str(input("Escreva o nome do seu quarto aluno: "))
lista = [nome1, nome2, nome3, nome4]
shuffle(lista)
print(lista)