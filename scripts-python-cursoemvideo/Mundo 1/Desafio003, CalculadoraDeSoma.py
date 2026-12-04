from color import tint

Num1 = float(input(tint['azul']+ 'Insira um número para soma Insira a nota do terceiro aluno. (no caso de números quebrados, insira "." no lugar ","")')) # Guarda a resposta (Primeiro Número)
Num2 = float(input(tint['azulclaro']+ 'Insira um segundo número para soma Insira a nota do terceiro aluno. (no caso de números quebrados, insira "." no lugar ","")')) # Guarda a resposta (Segundo Número)

Resultado = Num1 + Num2 # Soma os dois números escolhidos. É Importante estar em float para suportar também números quebrados, ao contrário de int, que é somente números de base 10 (inteiros)

print(f"{tint['none']}A Soma entre {tint['azul']}{Num1} {tint['none']}e {tint['azulclaro']}{Num2}{tint['none']} é: {tint['branco']}{Resultado}") # Imprime o resultado da soma
