tupla = (
    'APRENDER',
    'PROGRAMAR',
    'LINGUAGEM',
    'PYTHON',
    'CURSO',
    'GRATIS',
    'ESTUDAR',
    'PRATICAR',
    'TRABALHAR',
    'MERCADO',
    'PROGRAMADOR',
    'FUTURO'
)

for word in tupla:
    print(f'\nNa palavra {word} temos:', end=" ")
    for letra in word:
        if letra in 'AEIOU':
            print(letra.lower(), end=" ")
