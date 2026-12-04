name = str(input('Insira seu nome completo.')).title()
name = name.split()

first = name[0]
last = name[-1]

name = ' '.join(name)

print(f'Muito prazer em te conhecer, {name}!\nSeu nome começa com {first} e termina com {last}!')