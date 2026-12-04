from color import tint

variavel = input('Insira algo.')

print(f'{tint['preto']}O tipo primitivo desse valor é: {type(variavel)}')
print(f'{tint['azul']}É um número? {variavel.isnumeric()}')
print(f'{tint['vermelho']}Está em alfabético? {variavel.isalpha()}')
print(f'{tint['verde']}Está em alfanumérico? {variavel.isalnum()}')
print(f'{tint['azulclaro']}Está em letras maiúsculas? {variavel.isupper()}')
print(f'{tint['amarelo']}Está em letras minúsculas? {variavel.islower()}')
print(f'{tint['branco']}Está capitalizada? {variavel.istitle()}')
print(f'Só tem espaços? {variavel.isspace()}')
print(f'\033[7mEstá na tabela de caracteres ascii? {variavel.isascii()}')
print(f'{tint['roxo']}É Decimal? {variavel.isdecimal()}')
