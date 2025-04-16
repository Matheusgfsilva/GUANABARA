'''
from time import sleep
for x in range (1, 11):
    print(x)
    sleep(1)
print("BOOM")
''' 
''' 
for n in range(2, 51 , 2):
    print(n)
''' 
''' 
total = 0
for n in range(3, 501, 6):
    total = (total + n)
print(total)
''' 
''' 
n = int(input("Escolha um numero para ver a tabuada : "))
rep = int(input("Quantas vezes voce quer que esse numero seja multiplicado: "))
for x in range(1, rep+1):
    print(f"{n} X {x} = {n*x}")
''' 
'''
total = 0
qnt = 0
for x in range(1,7):
    n = int(input(f"Digite o {x} numero : "))
    if (n % 2 == 0):
        total += n
        qnt += 1
print(total)
print(f"foram somandos {qnt} numeros")
'''
'''
term1 = int(input("Qual e o primeiro termo da sau PA: "))
rz = int(input("Qual e a razao da sua PA: "))
for x in range (1, 11):
    pa = (term1 + rz * x)
    print(pa)
'''
'''
#so eh divisivel por 1 e ele mesmo
nmpri = int(input("Digite um numero e descobriremos se ele e primo: "))
tot = 0
print("Esse numero eh divisivel por: ")
for x in range(1,nmpri + 1):
    if (nmpri % x == 0):
        print(x) 
        tot += 1

if tot == 2:
    print("esse numero e primo, pois so eh divisivel por 1 e ele mesmo")
else:
    print("esse numero nao eh primo, foi ele eh dividivel por mais de 2 numeros")
'''
'''
from time import sleep
tmp = int(input("De quantos segundos voce quer seu timer?"))
for s in range(1, tmp + 1):
    print(s)
    sleep(1)
'''
'''

n = int(input("Digite um numero inteiro: "))
print(f"O antecessor desse numero eh {n-1} e o sucessor desse numero eh {n+1}")
'''
'''
n = float(input("Digite um numero: "))
print(f"O triplo desse numero eh {n*3}\n O dobro desse numero eh {n*2}\n E a raiz quadrada desse numero eh {(n**0.5):.2f}")
'''
'''
m = float(input("Escreva uma metragem: "))
print(f"Esse valor em centimetros eh {m *100}cm e esse valor em milimetros eh de {m*1000}mm") 
'''
'''
rs = float(input("Quantos reais voce tem? "))
print(f"Voce pode comprar {rs/3.50} dolares")
'''
'''
lg = float(input("Qual eh a largura da sua parede: "))
alt = float(input("Qual eh a altura da sua parede: "))
m2 =(alt * lg)
tinta = (m2/2)
print(f"\n A sua parede tem {m2}m2 de area. Precisando, portanto, de {tinta}L para cobri-la por completo")
'''
'''
preco = float(input("Qual eh o preco do seu produto: "))
print(f"O preco do seu produto apos o desconto de 5% ficou {preco * 0.95} reais")
'''
'''
salario = float(input("Qual eh o preco do seu salario: "))
print(f"O preco do seu produto apos o aumento de 15% ficou {salario * 1.15} reais")
'''
