# Print()
# Fará o sistema dizer algo que está dentro dos parenteses, seja uma variável, ou qualquer tipo primitivo.


# F-String
# É um jeito de organizar melhor seu print, os espaços e sua estética, consiste em colocar f antes dos '', fazendo com que o que estiver dentro de {}, seja excluido do parenteses, podendo inserir variáveis dentro


# Inserir espaços em um print
# Aqui dá para formatar e centralizar o seu texto, seja a esquerda, direita, ou no meio, podendo inserir caracteres nos espaços que ficarem vazios, e o número inserido é a limitação de espaços, incluindo o nome, não quanto cada espaço vai ter para cada lado
# Formatação: {Variavel:ax0}
# a = qualquer caractere para repetir (opcional, se for vazio, o que irá se repetir são espaços vazios)
# x = >, < ou ^
# 0 é a quantia de caracteres que vai ser limitada
# Algumas vezes ainda antes podemos querer limitar caracteres depois do ponto, e para isso, usamos esse mesmo sistema, mas, usando ".", para indicar pós casas decimais e logo após, quantas casas, e, ainda depois, podemos colocar o tipo, se é string, int, float por exemplo. Preferência para float
# Formatação: {Variavel:.3f}
# f = float, mas pode ser também, int ou str por exemplo
# 3 é a quantia de casas decimais que o número vai ter (números após o 0)


# Quebrar Linhas e Interroper Quebras
# Em alguns momentos, podemos querer quebrar a linha num mesmo print, ou até querer juntar com a de um print uma linha acima, para isso, usamos:
# n/ para quebrar a linha e ir para a próxima
# end='' para juntar com a linha de baixo, sendo o que vier entre aspas a frase entre as duas linhas, que agora estão na mesma linha
# Observações: o End='' Não pode ser colocado dentro de F-Strings, use ","
# Observações: o n/ não precisa ser separado da string, coloque-o dentro das aspas


#Exemplos


#Exemplo1 (Imprimindo strings/frases)
print(input('Escreva algo.'))                             # Imprimirá o que o usuário inserir
# Resultado esperado: Será impresso o que o usuário falar


#Exemplo2 (Imprimindo variáveis com f string)
print('')
print('Exemplo 2 (Imprimindo variáveis com f string)')
print('')

Username = input('Insira seu nome.')             # Salva o nome do usuário inserido em uma variáve

print(f'Seja bem vindo, {Username}!')            # Imprimirá a frase e o nome
# Resultado esperado: Guardará o nome inserido e imprimirá a frase e o nome


#Exemplo3 (Inserindo espaços antes de um nome)
print('')
print('Exemplo 3 (Inserindo espaços antes de um nome)')
print('')

print(f'Não vou pedir para inserir duas vezes seu nome, então, seu nome é {Username:-^20}.') # nome, : para começar a formatação, pode ser inserido < (centralizado a esquerda), ^(meio) e >(direita), é a limitação de espaço, e o primeiro após o : é o caractere para preencher os espaços vázios (opcional)
print(f'Não vou pedir para inserir duas vezes seu nome, então, seu nome é {Username:^20}')                                                                     # Agora sem caracteres para preencher
print(f'Não vou pedir para inserir duas vezes seu nome, então, seu nome é {Username:<20}')                                                                     # Centralizado a esquerda, com 20 caracteres a direita.
print(f'Não vou pedir para inserir duas vezes seu nome, então, seu nome é {Username:>20}')                                                                    # Centralizado a direita, com 20 caracteres a esquerda


#Exemplo4 (Limitando caracteres)
print('')
print('Exemplo 4 (Limitando Caracteres)')
print('')

print (f'10 dividido por 3 é: {10/3:.3f}...') # Aqui, a divisão de 10 por 3, por exemplo, dá uma dízima periódica, que se repete infinitamente nas casas decimais, o sistema dá um jeito de parar o número, mas para ficar mais bonito, podemos reduzi-lo a três casas decimais apenas


#Exemplo5 (Quebrando e Juntando Linhas)
print('')
print('Exemplo 5 (Quebrando e Juntando Linhas)')
print('')

print(f'Batman', end=" >>> ")                # Printa Batman, quebra a linha e coloca após a quebra o que está dentro do "", e assim, imprime Robin
print(f'Robin')

print(f'Quem iniciou esse código foi: \n {Username:^15} \n     ÎÎÎÎÎ') # Imprime a primeira frase, quebra a linha, imprime o nome centralizado em 15 espaços, quebra a linha novamente e coloca setas manualmente centralizadas