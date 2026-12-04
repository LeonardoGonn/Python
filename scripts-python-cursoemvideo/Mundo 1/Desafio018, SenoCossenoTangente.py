from math import cos, tan, sin, radians

AnguloG = float(input('Insira o ângulo desejado:'))

Angulo = radians(AnguloG) # Transforma a medida de graus para radianos que é a medida usada no Sin(), Cos() e Tan()

Seno = sin(Angulo)
Cosseno = cos(Angulo)
Tangente = tan(Angulo)

print(f'O Seno do ângulo de {AnguloG} é: {Seno:.2f} \nO Cosseno do ângulo de {AnguloG} é {Cosseno:.2f} \nA Tangente do ângulo de {AnguloG} é {Tangente:.2f}')