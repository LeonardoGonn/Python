from random import choice as choose

Coisa1 = input('Insira algo para sortear. (1/5)')
Coisa2 = input('Insira novamente algo para sortear. (2/5)')
Coisa3 = input('Insira outra coisa para sortear. (3/5)')
Coisa4 = input('Insira mais uma coisa para ser sorteada. (4/5)')
Coisa5 = input('Insira a última coisa a ser sorteada. (5/5)')

Lista = [Coisa1, Coisa2, Coisa3, Coisa4, Coisa5]

Chosen = choose(Lista)
Chance = 100 / len(Lista)

print(f'A Coisa escolhida/sorteada foi: {Chosen}, com {Chance:.1f}% de chances.')
