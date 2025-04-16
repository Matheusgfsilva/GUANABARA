#VERSAO MATHEUS 1
'''
import random
maior = 0
menor = 0
a = random.randint(1,101)
maior = a
menor = a
b = random.randint(1,101)
if b > a:
    maior = b
elif b < a:
    menor = b
c = random.randint(1,101)
if c > b:
    maior = c
elif c < b:
    menor = c
d = random.randint(1,101)
if d > c:
    maior = d
elif d < c:
    menor = d
e = random.randint(1,101)
if e > d:
    maior = e
elif e < d:
    menor = e
tupla = (a, b, c, d, e)
print(tupla)
print(f"O maior numero foi {maior}")
print(f"O menor numero foi {menor}")
'''
#VERSAO MATHEUS 2
'''
import random
maior = 0
menor = 0
num = (random.randint(1,101), random.randint(1,101), random.randint(1,101), random.randint(1,101), random.randint(1,101))
maior = num[1]
menor = num[1]
for n in num:
    print(f"{n} ", end= "")
for n in num:
    if n > maior:
        maior = n
    if n < menor:
        menor = n
print("")
print(f"O maior numero sorteado foi {maior}")
print(f"O menor numero sorteado foi {menor}")
'''
#VERSAO GUANABARA
'''
import random
num =  tuple(random.sample(range(101), 5))
for n in num:
    print(f"{n} ", end= "")
print(f"\nO maior valor foi: {max(num)}")
print(f"O menor valor foi: {min(num)}")
'''
'''
#VERSAO COMENTARIO
from random import randint
num =  tuple(randint(1, 10) for i in range(5))
for n in num:
    print(f"{n} ", end= "")
print(f"\nO maior valor foi: {max(num)}")
print(f"O menor valor foi: {min(num)}")'
'''
#RANDOM SAMPLE
'''
from random import sample
a = tuple(sample(range(11), 3))
print(a)'
'''