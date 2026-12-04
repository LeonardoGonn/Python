from color import tint
from sys import exit as stop

aluno = str(input(tint['branco']+ 'Nome do Aluno:'))
etapa1 = float(input(tint['branco']+ 'Nota na primeira etapa:'))
etapa2 = float(input('Nota na segunda etapa:'))
etapa3 = float(input('Nota na terceira etapa:'))

medialuno = (etapa1 + etapa2 + etapa3) / 3

if etapa1 < 0 or etapa2 < 0 or etapa3 < 0 or etapa1 > 10 or etapa2 > 10 or etapa3 > 10:
    print(f"{tint["roxo']}Por favor, insira um número positivo menor que 10.')
    stop()

if medialuno < 5:
    print(f"{tint["vermelho']}{aluno} foi reprovado e não passou de ano com uma média de {medialuno:.1f}!')
elif  5 <= medialuno <= 6.9:
    print(f"{tint["amarelo']}{aluno} ficou de recuperação com uma média de {medialuno:.1f}!')
elif medialuno >= 7:
    print(f"{tint["verde']}{aluno} foi aprovado e passou de ano com uma média de {medialuno:.1f}!')
