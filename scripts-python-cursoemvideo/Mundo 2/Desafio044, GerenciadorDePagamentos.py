from color import tint
from sys import exit as stop

# Estética
frase = 'LOJAS GUANABARA'
print(tint['amarelo']+'=-='*20)
print(f"{tint["roxo']}{frase:^60}')
print(tint['amarelo']+'=-='*20)

# Definindo Variáveis
rs = float(input(tint['branco']+'Preço a ser pago: R$'))
opcao = int(input(f'FORMAS DE PAGAMENTO\n'
                  f'[ 1 ] à vista dinheiro/cheque\n'
                  f'[ 2 ] à vista cartão\n'
                  f'[ 3 ] 2x no cartão\n'
                  f'[ 4 ] 3x ou mais no cartão\n'
                  f'Deseja pagar por qual forma de pagamento? (selecione uma opção entre 1-4)'))

# Verificando se a opção é válida
if opcao != 1 and opcao != 2 and opcao != 3 and opcao != 4:
    print(tint['vermelho']+ 'A Opção escolhida não existe, por favor, selecione uma opção entre 1 e 4.')
    stop()

# Calculando o preço conforme as opções
if opcao == 1:
    vtotal = rs * 0.90
    print(tint['verde']+ 'OPÇÃO SELECIONADA: À VISTA DINHEIRO/CHEQUE')
    print(f"{tint["azul']}Parabens! você ganhou um desconto de{tint['branco']} 10%{tint['azul']} ao selecionar essa forma de pagamento! sendo assim o valor total a se pagar que antes era de {tint['branco']}R${rs:.2f}{tint['azul']}, agora será de {tint['branco']}R${vtotal:.2f}')
elif opcao == 2:
    vtotal = rs * 0.95
    print(tint['verde']+ 'OPCÃO SELECIONADA: À VISTA CARTÃO')
    print(f"{tint["azul']}Parabens! você ganhou um dessconto de{tint['branco']} 5%{tint['azul']} ao selecionar essa forma de pagamento! sendo assim o valor total a se pagar que antes era de {tint['branco']}R${rs:.2f}{tint['azul']}, agora será de {tint['branco']}R${vtotal:.2f}')
elif opcao == 3:
    parcela = rs / 2
    print(tint['verde']+ 'OPÇÃO SELECIONADA: 2X NO CARTÃO')
    print(f"{tint["azul']}Ao selecionar essa forma de pagamento o valor a total a se pagar que antes era de {tint['branco']}R${rs:.2f}{tint['azul']}, agora será de {tint['branco']}2 parcelas de R${parcela:.2f}')
elif opcao == 4:
    print(tint['verde']+ 'OPÇÃO SELECIONADA: 3X OU MAIS NO CARTÃO')
    qparcela = int(input(f"{tint["branco']}Insira a quantia de parcelas desejada. (em até 48 meses)'))
    if qparcela > 48:
        print(f"{tint["vermelho']}A Quantia de parcelas excede o máximo de 48 meses.')
        stop()
    parcela = (rs * 1.20) / qparcela
    print(f"{tint["azul']}Ao selecionar essa forma de pagamento, você sofrerá um juros de {tint['branco']}20%{tint['azul']}. O Valor total a se pagar que antes era de {tint['branco']}R${rs:.2f}{tint['azul']}, agora será de {tint['branco']}{qparcela} parcelas de R${parcela:.2f}')