# Imports
from rich.console import Group
from rich.text import Text
from rich.traceback import install
install()


# Format
def formated(text):
    line = Text.from_markup(text)
    return line


# Lines
def minus_line(length, color='none'):
    return formated(f'[{color}]{"-" * length}[/]')


def minequal_line(length, color='none'):
    return formated(f'[{color}]{"-=" * (length // 2)}[/]')


def til_line(length, color='none'):
    return formated(f'[{color}]{"~" * length}[/]')

# Heads
def minus_head(text, length, color="none", text_color="none"):
    line = minus_line(length, color)
    text = formated(f'[{text_color}]{text}[/]')
    text.justify = "center"

    return Group(line, text, line)


def minequal_head(text, length, color="none", text_color="none"):
    line = minequal_line(length, color)
    text = formated(f'[{text_color}]{text}[/]')
    text.justify = "center"

    return Group(line, text, line)

# Menu
def menu(title, length, head_color, menu_color, options_color, end_line_color, *options):
    head = minequal_head(title, length, head_color, menu_color)
    options_print = formated(f'[bright_white]Opções[/]')
    options_print.justify = "center"
    optionlist = list(options)
    option_return = [f'[bright_white]{index+1}[/] [bold white]-[/] [{options_color}]{item}[/]' for index, item in enumerate(optionlist)]
    space = ''
    final_line = minus_line(length, end_line_color)

    return Group(head, space, options_print, space, Group(*option_return), space, final_line)

