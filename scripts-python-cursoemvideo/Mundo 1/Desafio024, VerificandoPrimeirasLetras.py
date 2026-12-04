Cidade = input('Digite o nome da sua cidade.')

SplitCidade = Cidade.split()
Cidade = ''.join(Cidade)
Cidade = Cidade.title()

Find = 'Santo' in Cidade

if Find:
    print(f'{Cidade} tem santo no nome.')
else: print(f'{Cidade} não tem santo no nome')