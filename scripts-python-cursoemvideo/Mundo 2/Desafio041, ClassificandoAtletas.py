from color import tint
from datetime import date
from sys import exit as stop

name = str(input(tint['branco']+ 'Nome do atleta:')).title()
nasc = int(input('Data de nascimento do atleta:'))
idade = date.today().year - nasc

if idade < 0:
    print(f"{tint["vermelho']}Por favor, insira uma idade verdadeira. (menor que o próximo ano)')
    stop()
elif idade <= 9:
    print(f"{tint["verde']}O(a) Atleta {name} possui {idade} anos. \nCLASSIFICAÇÃO: MIRIM')
elif idade <= 14:
    print(f"{tint["azulclaro']}O(a) Atleta {name} possui {idade} anos. \nCLASSIFICAÇÃO: INFANTIL')
elif idade <= 19:
    print(f"{tint["roxo']}O(a) Atleta {name} possui {idade} anos. \nCLASSIFICAÇÃO: JUNIOR')
elif idade <= 25:
    print(f"{tint["azul']}O(a) Atleta {name} possui {idade} anos. \nCLASSIFICAÇÃO: SÊNIOR')
else:
    print(f"{tint["amarelo']}O(a) Atleta {name} possui {idade} anos. \nCLASSIFICAÇÃO: MASTER')