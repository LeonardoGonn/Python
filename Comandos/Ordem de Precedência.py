# 1
# ()

# 2
# **{Potência}


# 3
# *{multiplicação}, /{Divisão}, //{Divisão Inteira}, %{Resto da Divisão}


# 4
# +, -


#Exemplos


#Exemplo1 (Parenteses resolvendo primeiro o que está dentro dele e depois dividindo o resultado dos dois)
print('')
print('Exemplo 1 (Parenteses resolvendo primeiro o que está dentro dele e depois dividindo o resultado dos dois):')
print('')

NumS1 = float(input('Insira um número para somar.'))
NumS2 = float(input('Insira um número para somar.'))
NumS3 = float(input('Insira um número para somar.'))
NumD1 = float(input('Insira um número para subtrair (divisão).'))
NumD2 = float(input('Insira um número para subtrair (divisão).'))

print('')

Resultado = (NumS1 + NumS2 + NumS3) / (NumD1 - NumD2)     # Resolve as duas contas separadamente e depois divido os resultados
print(Resultado)                                          # Imprime a resposta

#Exemplo2 (Elevado a Décima Sexta Potência)
print('')
print('Exemplo 2 (Elevado a Décima Sexta Potência):')
print('')

Elv = float(input('Insira um número para elevar'))
Pot = float(input('Elevado a'))

print('')

print(Elv**Pot)                                         # Imprime a resposta do primeiro número elevado ao segundo

#Exemplo3 (Multiplicação e os Três Tipos de Divisão de dois números inseridos)
print('')
print('Exemplo 3 (Multiplicação e os Três Tipos de Divisão de dois números inseridos):')
print('')

Num1 = float(input('Digite o primeiro número.'))
Num2 = float(input('Digite o segundo número.'))

print(f'O Produto é: {Num1 * Num2}.')                  # Imprime a resposta do primeiro número vezes o segundo
print(f'A Divisão é: {Num1 / Num2}.')                  # Imprime a resposta do segundo número dividido pelo segundo
print(f'A Divisão inteira é: {Num1 // Num2}.')         # Imprime a resposta da divisão inteira do primeiro número com o segundo
print(f'O Resto da Divisão é: {Num1 % Num2}.')         # Imprime o resto da divisão do primeiro número com o segundo
