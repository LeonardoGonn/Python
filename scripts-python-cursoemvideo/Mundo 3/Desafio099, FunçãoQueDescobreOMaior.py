# IMPORTS
from color import tint
from time import sleep as wait
from lines import minequal_line as line

# ACCUMULATORS
occ = 1

# AESTHETIC
line(50, "cinza")

# FUNCTIONS
def maior(*value):
    global occ

    frase = f"OCORRÊNCIA {occ}"
    print(f'{tint["vermelho"]}{frase:^50}')
    print(f'{tint["cinza"]}Analisando os valores passados...')
    for num in value:
        wait(0.3)
        print(tint["roxo"], num, end=" ")
    print(f'\n{tint["cinza"]}Foram informados ao todo, {tint["roxo"]}{len(value)} valores.')
    # Verificação de 0
    great = sorted(value)[-1] if not len(value) == 0 else 0
    print(f'{tint["roxo"]}O Maior valor foi {great}')
    line(50, "cinza")

    occ += 1
    return


# OUTPUT
maior(2, 9, 4, 5, 7, 1)
maior(4, 7, 0)
maior(1, 2)
maior(6)
maior()

print()
print(f"{f'{tint["vermelho"]}PROGRAMA ENCERRADO!':^50}")
