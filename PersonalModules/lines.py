from PersonalModules.color import paint
from rich import print
from rich.traceback import install
install()

# Lines
def minus_line(length, color='none', style='none', background='none', end=True):
    if end:
        print(paint(style, color, background) + '-' * length, paint())
    else:
        print(paint(style, color, background) + '-' * length)
    return


def minequal_line(length, color='none', style='none', background='none', end=True):
    if end:
        print(paint(style, color, background) + '-=' * (length // 2), paint())
    else:
        print(paint(style, color, background) + '-=' * (length // 2))


def til_line(length, color='none', style='none', background='none', end=True):
    if end:
        print(paint(style, color, background) + '~' * length, paint())
    else:
        print(paint(style, color, background) + '~' * length)

# Heads
def minus_head(text, length, color="none", text_color="none", style="none", text_style="none", background="none", text_background="none", end=True):
    minus_line(length, color, style, background, end)
    print(f'{paint(text_style, text_color, text_background)}{text}'.center(length))
    minus_line(length, color, style, background, end)


def minequal_head(text, length, color="none", text_color="none", style="none", text_style="none", background="none", text_background="none", end=True):
    minequal_line(length, color, style, background, end)
    print(f'{paint(text_style, text_color, text_background)}{text}'.center(length))
    minequal_line(length, color, style, background, end)


# Menus
def menu(*options):
    minequal_head("MENU PRINCIPAL", 100, "cinza", "amarelo", "bold", "bold")
    print(f'{paint("bold", "branco")}Opções'.center(100))
    optionlist = list(options)
    for index, item in enumerate(optionlist):
        print(f'{paint(text="branco")}{index+1} {paint("bold", "cinza")}- {paint("bold", "azul")}{item}')
    print()
    minus_line(100, "cinza")