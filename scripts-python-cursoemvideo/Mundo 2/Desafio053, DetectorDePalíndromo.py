# Imports
from color import tint

# Inputs
text = str(input(tint['branco']+ 'Insira a palavra para análise:')).lower()

# Acumuladores
invertido = ''

# Loop
for i in range(1, len(text)+1):
    invertido += text[-i]

# Condicionais
if text == invertido:
    print(f"{tint["roxo']}O Inverso da palavra {tint['amarelo']}"{text}" {tint['roxo']}é: {tint['amarelo']}"{invertido}", {tint['roxo']}e ela {tint['verde']}é um palíndromo!"')
elif text != invertido:
    print(f"{tint["roxo']}O Inverso da palavra {tint['amarelo']}"{text}" {tint['roxo']}é: {tint['amarelo']}"{invertido}", {tint['roxo']}e ela {tint['vermelho']}não é um palídromo')