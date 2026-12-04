# Imports
from color import tint

# Acumuladores
end = num = ''
nlist = []

# Loop
while not end == 'N':
    #Inputs
    num = int(input(tint['branco']+ 'Digite um número: '))
    end = str(input('Quer continuar? [S/N] ')).split()

    #Corrigindo erros de digitação
    end = ''.join(end).title()
    if end == 'No' or end == 'Não' or end == 'Nao':
        end = 'N'
    elif end == 'Y' or end == 'Yes' or end == 'Sim':
        end = 'S'

    #Atualizando os números na lista
    nlist.insert(1, num)

# Output
ncount = len(nlist)
nlist.sort()

print(f"{tint["roxo']}Você digitou {tint['amarelo']}{ncount}{tint['roxo']} números e a média foi {tint['amarelo']}{sum(nlist)/ncount}{tint['roxo']}')
print(f"{tint["roxo']}O maior valor digitado foi {tint['amarelo']}{nlist[-1]} {tint['roxo']}e o menor foi {tint['amarelo']}{nlist[0]}{tint['roxo']}.')
