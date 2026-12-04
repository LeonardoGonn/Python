# Imports
from color import tint

# Estética
frase = 'Seja bem vindo, esse programa irá lhe mostrar a Sequência de Fibonacci até a quantia de termos desejada.'
print(tint['roxo']+ '-=-'*100+ tint['amarelo'])
print(f'{frase:^300}')
print(tint['roxo']+ '-=-'*100+ tint['branco'])

# Inputs
frase1 = 'Deseja que quantos números da sequência de Fibonacci sejam exibidos?'
qnum = int(input(f'{frase1:^300}'))

# Acumuladores
n0 = 1
n1 = 0
rep = qnum
res = 0

# Loop
while not rep == 1:
    #Print
    print(tint['amarelo'], res, tint['roxo'], ' → ', end="")

    #PrintSeForASegundaOperação
    if rep == qnum - 1:
        print(tint['amarelo'], res, tint['roxo'], ' → ', end='')

    #Cálculo Da Resposta
    res = n1 + n0
    n1 = n0
    n0 = res

    #DiminuiçãoNoNúmeroQueFaltaParaAcabar
    rep -= 1

# Fim do Loop
print(tint['vermelho'], 'FIM')
