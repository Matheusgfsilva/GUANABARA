def notas(*nt, situacao=True):
    infos = {}
    c=0
    media = 0
    for n in nt:
        if c == 0:
            infos['maior'] = n
            infos['menor'] = n
            c+=1
            media+=n
        else:
            if n>infos['maior']:
                infos['maior'] = n
            elif n<infos['menor']:
                infos['menor'] = n
            media+=n
            c+=1
    infos['media'] = (f"{(media/c):.2f}")
    infos['qnt'] = c
    if situacao:
        if media >= 7:
            infos['situacao'] = "BOA"
        elif media < 7 and media >= 5:
            infos['situacao'] = "RAZOAVEL"
        elif media < 5:
            infos['situacao'] = "ruim"


    return(infos)
print(notas(9, 6.5, 7, 9, 10, 3))
