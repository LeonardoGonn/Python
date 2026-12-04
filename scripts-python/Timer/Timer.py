# Imports
from PersonalModules.color import paint
from time import sleep
from PersonalModules.lines import minequal_head
from PersonalModules.type_inputs import get_int
from os import system, name
from playsound3 import playsound

# Functions
def timer(alarm_times):
    """
    Faz um temporizador.
    :param alarm_times: Quantas toques o alarme tocará.
    :return: N/A.
    """
    # Head
    minequal_head("CONFIGURAÇÃO DO TIMER", 50, "cinza", "amarelo", "none", "bold")

    # Inputs
    hours = get_int(f'{paint(text="cinza")}Horas: ', naturalcheck=True)
    minutes = get_int(f'{paint(text="cinza")}Minutos: ', naturalcheck=True)
    seconds = get_int(f'{paint(text="cinza")}Segundos: ', naturalcheck=True)

    # Converter
    total_seconds = (hours*3600) + (minutes*60) + seconds

    # Variables
    initial_seconds = total_seconds

    # Checks
    if total_seconds == 0:
        print(f'{paint("bold", "vermelho")}Erro! O tempo total não pode ser zero! tente novamente, por favor. (erro: TotalTimeZeroError)')
        return
    if minutes >= 60 or seconds >= 60:
        print(f'{paint("bold", "vermelho")}Erro! O nem horas nem segundos podem ser superiores ou iguais a 60. Por favor, tente novamente ajustando as casas. (erro:PlacesNotAjustedError)')
        return

    # Output & Operation
    while total_seconds != -1:
        # Clear
        system("cls" if name == "nt" else "clear")

        # Inverted Converter
        minutes_left, seconds_left = divmod(total_seconds, 60)
        hours_left, minutes_left = divmod(minutes_left, 60)

        # Progress Bar
        progress = int((total_seconds / initial_seconds) * 40)
        progress_bar = ' ' * 5 + f'{paint("bold", "roxo")}█' * progress + f'{paint(text="cinza")}█' * (40-progress)

        # Timer Output
        minequal_head("\n"+f'{hours_left:02d}:{minutes_left:02d}:{seconds_left:02d}\n'.center(50)+f'\n{progress_bar}\n', 50, "cinza", "roxo", "none", "bold")


        # Time subtract
        sleep(1)
        total_seconds -= 1

    # Time out
    print(f'{paint("bold", "vermelho")}\nTEMPO ESGOTADO!'.center(50))
    try:
        for i in range(1, alarm_times+1):
            playsound('timer_sound.mp3')
    except Exception as erro:
        print(f'{paint("bold", "vermelho")}Erro inesperado. (erro:{erro.__class__}, {erro})')


# Run
try:
    timer(3)
except KeyboardInterrupt:
    print(f'{paint("bold", "vermelho")}\nTimer encerrado.')
except Exception as error:
    print(f'{paint("bold", "vermelho")}Ocorreu um erro inesperado. (erro:{error.__class__}, {error})')