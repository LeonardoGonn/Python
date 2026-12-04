# if

# O if é uma condição, que utiliza dos operadores de comparação como diferente que (!=), maior que (>=), menor que (<=) e == (igual a), por exemplo, para executar ações com base nisso
# se a condição for verdadeira, irá fazer o que está embaixo dos ":"


# else

# O else fará a ação após os ":" do próprio else caso a condição do if seja falsa
# Sintaxe: Abaixo do If, elif em cima dele não interferem


# elif

# É uma junção do Else e do If, ele impõe outra condição ainda dentro do if, para não ter que fazer vários dele e deixando o código eficiente, executando o que está imediatamente embaixo dele
# Ele não interfere no else


# Condições Aninhadas: também é possível inserir um if dentro do outro.


# Observação: Sempre tem que ser escrito com letra minúsculas


# Exemplos:

#Exemplo1 (Se uma variável for igual a uma palavra, nesse caso, um adjetivo)
Python = "Legal"                                      # Define a variável Python como a string "Legal"

if Python == "Legal":                                 # Verifica se a afirmação está correta, no caso, se "Python" é igual (==) a string "Legal". Se for correta vai fazer o que está embaixo do ":"
    print("Python é legal.")                          # Irá imprimir que Python é legal
else:                                                 # Se a afirmação acima não for verdade, irá fazer o que está embaixo do ":"
    print("Python não é legal")                       # Irá imprimir que Python não é legal
# Resultado esperado: o Sistema irá imprimir que Python é legal.



#Exemplo2 (Se o número inserido pelo usuário for igual, menor ou igual a zero)
Numero = int(input("Escolha um número."))             # Pede para o usuário inserir o número e salva ele como int(número inteiro ou de base 10)

if Numero > 0:                                        # Se "Numero" é maior ou igual(>=) a 0, faça o que está escrito abaixo
    print("O Número é positivo.")                     # Irá imprimir que o Número é positivo
elif Numero == 0:                                     # Se "Numero" for igual a zero, faça o que está escrito abaixo
    print("O Número é zero.")                         # Irá imprimir que o número é 0
else:                                                 # Se o if não for verdade, irá fazer o que está abaixo
    print("O Número é negativo.")                     # Irá imprimir que o número é negativo
# Resultado esperado: A Depende dar resposta do usuário



#Exemplo3 (Parando o código se uma condição armazenada em variável for diferente de verdadeira[falsa])
import sys                                           # Importa o módulo Sys (Explicação em "Módulos (Import).py"))

TudoEmOrdem = False                                  # Cria uma variável e a define como falsa

if TudoEmOrdem != True:                              # Verifica se a variável é diferente de verdadeira
    print("Tem algo de errado.")                     # Se sim, Avisa que tem algo de errado, e que não está tudo em ordem e logo após
    sys.exit()                                       # Faz o código parar de rodar
# Resultado esperado: o código irá parar de rodar e avisará que tem algo de errado

