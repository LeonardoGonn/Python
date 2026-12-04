Base = float(input('Quanto metros a parede mede de comprimento?'))
H = float(input('Quantos metros a parede mede de altura?'))

A = Base * H

Tinta = A / 2 # Considerando que cada litro de tinta pinta 2m²

print(f'A Sua parede de {Base}x{H} possui {A:.2f}m².')
print(f'Serão necessários {Tinta:.2f} litros de tinta para que a parede seja completamente tingida.')
