from math import hypot as hipotenusa

Co = float(input('Insira o comprimento do cateto oposto.'))
Ca = float(input('Insira o comprimento do cateto adjacente.'))

HipotenusaResult = hipotenusa(Co, Ca)

print(f'A Hipotenusa do triângulo retângulo é: {HipotenusaResult:.2f}')

# ou

'''
Co1 = float(input('Insira o comprimento do cateto oposto.'))
Ca1 = float(input('Insira o comprimento do cateto adjacente.'))

SomaCateto = (Co1**2) + (Ca1**2)
HipotenusaResult1 =  SomaCateto**(1/2)

print(f'A Hipotenusa do triângulo reetângulo é: {HipotenusaResult1:.2f}')
'''