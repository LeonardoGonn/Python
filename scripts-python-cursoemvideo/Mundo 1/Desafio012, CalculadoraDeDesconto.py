Desconto = float(input('Você deseja aplicar um desconto de quantos %?'))
RS = float(input(f'Você quer aplicar um desconto de {Desconto}% em R$'))

Descontado = (Desconto / 100) * RS
Atual = RS - Descontado

print(f'O Novo valor com {Desconto}% de desconto foi de R$ {RS:.2f} para R$ {Atual:.2f}, tendo um desconto de RS {Descontado:.2f}.')