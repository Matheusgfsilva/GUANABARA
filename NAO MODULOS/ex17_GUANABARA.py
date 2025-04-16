#cateto_op + cateto_ad = hip
import math
cateto_op = float(input("Digite o valor do seu cateto oposto: "))
cateto_ad = float(input("Digite o valor do seu cateto adjacente: "))
print(f"A hipotenusa do seu triangulo foi: {(math.hypot(cateto_ad, cateto_op))}")