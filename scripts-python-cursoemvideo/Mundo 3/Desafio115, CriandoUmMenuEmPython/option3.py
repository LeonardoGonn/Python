# Imports
from time import sleep as wait

from PersonalModules.lines import minequal_head


# Function
def exit_option(time):
    minequal_head('Encerrando o Programa...', 100, "cinza", "amarelo", "bold", "bold")
    wait(time)
    exit()
