print('-'*50)
print(f'{"Listagem de Preços":^50}')
print('-'*50)

tupla = (
    ('Lápis', 1.75),
    ('Borracha', 2),
    ('Caderno', 15.9),
    ('Estojo', 25),
    ('Transferidor', 4.2),
    ('Compasso', 9.99),
    ('Mochila', 120.32),
    ('Canetas', 22.3),
    ('Livro', 34.9),
)

for obj, price in tupla:
    print(f'{obj:.<30}R${price:>7.2f}')

print('-'*50)