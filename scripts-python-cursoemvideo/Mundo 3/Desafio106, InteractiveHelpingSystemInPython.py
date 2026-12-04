# IMPORTS
from color import paint
from lines import til_line as line
from time import sleep as wait

# FUNCTION
def interactive_help(comando):
    print(help(comando))

# MAIN PROGRAM
while True:
    line(50, "branco", background='verde', end=False)
    print(paint('bold', 'branco', 'verde'), "Sistema de Ajuda PyHELP".center(50))
    line(50, "branco", background='verde', end=False)

    command = str(input(f'{paint(text="cinza")}Função ou Biblioteca ("end" para encerrar){paint("bold","branco")}->'))

    if command.upper() == 'END':
        break

    line(50, "branco", background="azul", end=False)
    print(paint('bold', 'branco', 'azul'), f'Acessando manual do comando "{command}"'.center(50))
    line(50, "branco", background="azul", end=False)
    wait(3)

    print(end=f'{paint(text="preto", background="branco")}')
    interactive_help(command)

line(30, "branco", "bold", "vermelho", False)
print(paint("bold", "branco", "vermelho"), "PROGRAMA ENCERRADO".center(30))
line(30, "branco", "bold", "vermelho", False)