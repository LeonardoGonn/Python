# Fatiamento (frase[4:9])
# o "Range" não pega o slot da letra até que chega, por exemplo, não pega o 9, mas pega a que começa
# 4:9:2, pula de dois em dois, ou seja, um sim, outro não
# Quando omite o início começa do 0 (frase[:5] = frase[0:5])
# Quando omite o final, começa do slot indicado até o final (frase[5:])
# Nessa mesma linha de raciocício frase[5::2] seria de 5 em diante até o final pulando de 2 em dias, um sim um não


# Análise de String
"""len()""" # lê o comprimento da frase, ou seja, quantos slots ela tem, também lê quantos itens tem em uma lista
"""frase.count('x,0,9')""" # conta quantos x tem em  "frase", o segundo número é onde início e o segundo onde termina, não sendo incluído no range
"""frase.find('Mun')""" # Indica onde que começa as strings 'Mun'. se devolve o valor  '-1' é que a string não existe, ATENTE-SE AS LETRAS MAIÚSCULAS
"""'Mundo' in frase""" # retorna com true ou false se dentro de 'frase" existe a string 'Mundo'
#Em Tuplas
"""tupla.index('Palavra')""""" # retorna a posição de "Palavra" na tupla (começando do 0)
"""sorted(tupla)""" # organiza a tupla, inclusive, por ordem alfabética
"""max(tupla)""" # retorna o maior valor da tupla
"""min(tupla)""" # retorna o menor valor da tupla

# Transformação
"""frase.replace('Mundo', 'Terra')""" # Troca/Reescreve todas as strings 'Mundo' para/como 'Terra', lembre de redeclarar a variável.
"""frase.upper()""" # É um method que mantém todas as letras maísculas e transforma as que eram minúsculas em maísculas
"""frase.lower()""" # É um method que mantém todas as letras minúsculas e transforma as que eram maiusculas em minúsculas
"""frase.capitalize()""" # É um method que coloca todos os caracteres em minúsculos e apenas o primeiro caractere da string ele deixa em maísculo
"""frase.title()""" # É parecido e confundível com capitalize, ele analisa quantas palavras tem na string pelos espaços e faz um capitalize para cada palavra
"""frase.strip()""" # É muito comum existir espaços que os usuários colocam no início das strings, inútilmente, para isso, utilizamos esse method para retirar esses espaços inúteis no fim e no começo
"""frase.rstrip()""" # Parecido com o strip, utiliza o r que é muito comum em várias funções para se referir a right(direita), assim, tirando os espaços apenas da direita, ou seja, do fim, mantendo os espaços inúteis do começo
"""frase.lstrip()""" # Parecido com o strip, utiliza o l que é muito comum em várias funções para se referir a left(esquerda), assim, tirando os espaços apenas da esquerda, ou seja, do início, mantendo os espaços inúteis do fim

# Divisão e Junção
"""frase.split()""" # Faz um divisão em cada espaço da string, fazendo cada palavra virar uma string diferente, cada uma começando de 0, e faz uma lista com todas essas palavras, guardando os números dos conjuntos das palavras começando de 0
"""'-'.join(frase)""" # Une novamente os conjuntos de palavras de forma análoga ao split, mas usa o caractere entre aspas antes do . do join para colocar caracteres onde a palavra foi dividida, para não ficarem colodas
# OBSERVAÇÃO IMPORTANTE: Muita atenção nessa parte, o join não modifica a variável, ela é imutável, você irá ter que redeclarar ela ou colocar uma dentro da outra(''.join(frase.split()), tira o espaçamento), a variável só muda naquela instância,
# naquela linha, mas, não salva para operações futuras