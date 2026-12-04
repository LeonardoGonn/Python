name = str(input('Insira seu nome.')).title()
splitname = name.split()
joiname = 'mat'.join(name)

if 'Silva' in joiname:
    print(f'O nome {name} possui Silva.')
else:
    print(f'O nome {name} não possui Silva.')
