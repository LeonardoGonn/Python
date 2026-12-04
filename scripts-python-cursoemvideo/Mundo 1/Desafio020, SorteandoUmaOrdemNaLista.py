from random import shuffle as embaralhe

Coisa1 = input('Insira algo para definir a sequência. (1/5)')
Coisa2 = input('Insira novamente algo para definir a sequência. (2/5)')
Coisa3 = input('Insira mais uma vez algo para definir a sequência. (3/5)')
Coisa4 = input('Insira pela penúltima vez algo para definir a sequência. (4/5)')
Coisa5 = input('Insira pela última vez algo para definir a sequência. (5/5)')

Lista = [Coisa1, Coisa2, Coisa3, Coisa4, Coisa5]
embaralhe(Lista) # O Shuffle muda a variável em si, você usa ele isolado, e na próxima vez que usar a variável, já vai estar embaralhado, atenção com isso!!!

print(f'A Ordem será: {Lista}.')
