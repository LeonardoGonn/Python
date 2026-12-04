frase = str(input('Digite uma frase.')).upper()

frase = frase.split()
frase = ' '.join(frase)

occurrence = frase.count('A')
first = frase.find('A') + 1
last = frase.rfind('A') + 1

print(f'A Frase {frase.title()} tem uma ocorrência da letra "A" de {occurrence}.')
print(f'A primeira letra "A" na frase {frase.title()} apareceu na posição {first}.')
print(f'A última letra "A" na frase {frase.title()} aparaceu na posição {last}.')