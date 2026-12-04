# os módulos são bibliotecas de comandos que não vem de padrão

import sys

# importar apenas uma coisa e não a biblioteca toda:

from math import sqrt, pow # from (Módulo) import (Comando, Outro comando se quiser)

# apelidando

from emoji import emojize as emoji # from (Módulo) import (Comando) as (apelido).
import random as sorteio # Dá para fazer com imports também

# Exemplos
print(sqrt(9) - pow(1, 0) + sorteio.randrange(-100, 100), emoji(':sunglasses:'))
sys.exit()

