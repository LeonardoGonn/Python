from pygame import mixer, init
from sys import exit as stop
from color import tint
from time import sleep as wait
from random import choice as escolha

# inicia o pygame que vai tocar as músicas
init()

# Estética
title = 'GAME: PEDRA PAPEL E TESOURA (COM GON FREECS)'
print(f'{tint["roxo"]}=-=' * 30)
print(f'{tint["amarelo"]}{title:^90}')
print(f'{tint["roxo"]}=-=' * 30)

print(f'{tint["verde"]}Gon — Olá! me chamo Gon Freecs, e hoje irei jogar Pedra, Papel e Tesoura com você! ')

# Pede para o usuário escolher entre pedra papel e tesoura
choice = str(input(f'{tint["branco"]}Você escolhe Pedra, Papel ou Tesoura?')).split()
choice = ''.join(choice).title()

# Verifica se a escolha é válida
if choice != 'Pedra' and choice != 'Tesoura' and choice != 'Papel':
    print(f'{tint["vermelho"]}Por favor, insira uma opção válida.')
    stop()

# Pede para a máquina escolher entre as opções na lista
opcoes = ['Pedra', 'Papel', 'Tesoura']
think = escolha(opcoes)

# Estética e Sons
print(f'{tint["verde"]}Gon — Então vamos lá!')
wait(1)

mixer.music.load('Jokengu.mp3')
mixer.music.play()

print(f'{tint["verde"]}Gon — JOOOO')
wait(1)
print(f'{tint["verde"]}Gon — KENNN')
wait(1)
print(f'{tint["verde"]}Gon — GUUUUU!')

wait(5)

# Definindo o resultado

# Gon jogou Pedra
if think == 'Pedra':
    if choice == think:
        print(f'{tint["branco"]}Gon colocou {think}.')
        print(f'{tint["verde"]}Gon — Deu empate! Eu e você colocamos {think}, vamos novamente!')

    elif choice == 'Papel':
        mixer.music.load('WinSong.mp3')
        mixer.music.play()
        print(f'{tint["branco"]}Gon colocou {think}.')
        wait(6)
        print(f'{tint["verde"]}Gon — Parabéns! Você me venceu! Eu coloquei {think} e você {choice}, mas na próxima pode ter certeza que irei ganhar!')

    elif choice == 'Tesoura':
        mixer.music.load('LoseSong.mp3')
        mixer.music.play()
        print(f'{tint["branco"]}Gon colocou {think}.')
        wait(6)
        print(f'{tint["verde"]}Gon — Isso! Eu venci! Você colocou {choice} e eu coloquei {think}! Eu nunca perco nesse jogo!')


# Gon jogou Papel
if think == 'Papel':
    if choice == think:
        print(f'{tint["branco"]}Gon colocou {think}.')
        print(f'{tint["verde"]}Gon — Deu empate! Eu e você colocamos {think}, vamos novamente!')

    elif choice == 'Tesoura':
        mixer.music.load('WinSong.mp3')
        mixer.music.play()
        print(f'{tint["branco"]}Gon colocou {think}.')
        wait(6)
        print(f'{tint["verde"]}Gon — Parabéns! Você me venceu! Eu coloquei {think} e você {choice}, mas na próxima pode ter certeza que irei ganhar!')

    elif choice == 'Pedra':
        mixer.music.load('LoseSong.mp3')
        mixer.music.play()
        print(f'{tint["branco"]}Gon colocou {think}.')
        wait(6)
        print(
        f'{tint["verde"]}Gon — Isso! Eu venci! Você colocou {choice} e eu coloquei {think}! Eu nunca perco nesse jogo!')

# Gon jogou Tesoura
if think == 'Tesoura':
    if choice == think:
        print(f'{tint["branco"]}Gon colocou {think}.')
        print(f'{tint["verde"]}Gon — Deu empate! Eu e você colocamos {think}, vamos novamente!')

    elif choice == 'Pedra':
        mixer.music.load('WinSong.mp3')
        mixer.music.play()
        print(f'{tint["branco"]}Gon colocou {think}.')
        wait(6)
        print(f'{tint["verde"]}Gon — Parabéns! Você me venceu! Eu coloquei {think} e você {choice}, mas na próxima pode ter certeza que irei ganhar!')

    elif choice == 'Papel':
        mixer.music.load('LoseSong.mp3')
        mixer.music.play()
        print(f'{tint["branco"]}Gon colocou {think}.')
        wait(6)
        print(f'{tint["verde"]}Gon — Isso! Eu Venci! Você colocou {choice} e eu coloquei {think}! Eu nunca perco nesse jogo')


# Encerrando
wait(3)
deco = '=-='
frase = tint['amarelo']+'  FIM DE JOGO! OBRIGADO POR JOGAR!  '+tint['roxo']
impri = f'{tint["roxo"]}{deco * 9}{frase}{deco * 9}'
print(f'{impri:^90}')
