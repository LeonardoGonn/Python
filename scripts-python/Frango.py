temcomida = True
frangos = 100

while temcomida:
    frangos -= 1
    if frangos == 0:
        print('acabou a comida')
        temcomida = False
    elif frangos != 0 and frangos != 1:
        print(f'Tem comida, restam {frangos} frangos.')
    else:
        print(f'Tem comida, resta {frangos} frango.')
