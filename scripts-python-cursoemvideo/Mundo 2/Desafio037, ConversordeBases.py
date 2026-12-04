from color import tint

num = int(input(tint['branco']+ 'O número inteiro que deseja converter é:'))
option = str(input('Você deseja converter o número para qual base? (Opções: Binária (1), Octal (2) e Hexadecimal(3))'))

option = option.split()
option = ''.join(option)
option = option.strip()
option = option.title()

if option == 'Binária' or option == '1':
    print(f"{tint["verde']}O número {num} em base binária é correspondente a {bin(num)[2:]}.')
elif option == 'Octal' or option == '2':
    print(f"{tint["amarelo']}O número {num} em base octal e correspondente a {oct(num)[2:]}.')
elif option == 'Hexadecimal' or option == '3':
    print(f"{tint["roxo']}O número {num} em base hexadecimal é correspondente a {hex(num)[2:]}.')
else:
    print(f"{tint["vermelho']}A opção {option} não é uma das opções possíveis de conversão.')