def paint(style='none', text='none', background='none'):
    sty = {'none': 0,
           'bold': 1,
           'underline': 4,
           'negativa': 7
           }

    txt = {'none': 0,
           'preto': 30,
           'vermelho': 31,
           'verde': 32,
           'amarelo': 33,
           'azul': 34,
           'roxo': 35,
           'azulclaro': 36,
           'cinza': 37,
           'branco': 97
           }

    bg = {'none': '',
          'preto': ';40',
          'vermelho': ';41',
          'verde': ';42',
          'amarelo': ';43',
          'azul': ';44',
          'roxo': ';45',
          'azulclaro': ';46',
          'cinza': ';47',
          'branco': ';107'
          }


    colorchange = f"\033[{sty[f'{style}']};{txt[f'{text}']}{bg[f'{background}']}m"
    return colorchange


tint = {'preto': '\033[30m',
          'vermelho': '\033[31m',
          'verde': '\033[32m',
          'amarelo': '\033[33m',
          'azul': '\033[34m',
          'roxo': '\033[35m',
          'azulclaro': '\033[36m',
          'cinza': '\033[37m',
          'branco': '\033[97m',
          'none': '\033[m'
          }
