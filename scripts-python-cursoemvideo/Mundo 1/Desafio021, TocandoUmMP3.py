from pygame import init, mixer
init()

choose = int(input('O que desejas ouvir? Griffith(1), Kratos-Forro(2) ou SFX-MadeInHeaven(3)? Insira um número.'))

if choose == 1:
    mixer.music.load('D:\Essenciais\Downloads\Imagens\Mídia\SFX e Aúdios\Griffith.mp3')
elif choose == 2:
    mixer.music.load('D:\Essenciais\Downloads\Imagens\Mídia\SFX e Aúdios\Kratos-Forró.mp3')
elif choose == 3:
    mixer.music.load('D:\Essenciais\Downloads\Imagens\Mídia\SFX e Aúdios\SFX - Made In Heaven, Time Acelleration - Animation.mp3')

mixer.music.play()
input().event.wait()