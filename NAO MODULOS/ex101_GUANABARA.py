
def voto(n):
    import datetime
    if (datetime.date.today().year - nac) < 16 and (datetime.date.today().year - nac) >= 0:
        print("Voto NEGADO!")
    elif (datetime.date.today().year - nac) >= 18 and (datetime.date.today().year - nac) < 70:
        print("Voto OBRIGATORIO!")    
    elif (datetime.date.today().year - nac) >= 16 and (datetime.date.today().year - nac) < 18 or (datetime.date.today().year - nac) > 70:
        print("Voto OPCIONAL!")

nac = int(input("Ano de nascimento: "))
voto(nac)