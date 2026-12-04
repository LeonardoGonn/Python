from color import tint

# Definindo variáveis e calculando o IMC (peso / altura²)
user = str(input(f"{tint["branco']}Qual o nome da pessoa?')).title().strip()
peso = float(input('A Pessoa pesa quantos kg(quilogramas)?'))
high = float(input('Qual a altura em m(metros) da pessoa?'))
imc = peso / (high**2)

# Classificando e Imprime a sua classificação
if imc <= 18.5:
    print(f"{tint["vermelho']}{user} está abaixo do peso ideal, com um peso de {peso} e uma altura de {high:.2f}, registrando um IMC de {imc:.2f}.')
elif imc <= 25:
    print(f"{tint["verde']}{user} está na faixa de peso ideal, com um peso de {peso} e uma altura de {high:.2f}, registrando um IMC de {imc:.2f}.')
elif imc <= 30:
    print(f"{tint["roxo']}{user} está com sobrepeso, com um peso de {peso} e uma altura de {high:.2f}, registrando um IMC de {imc:.2f}.')
elif imc <= 40:
    print(f"{tint["amarelo']}{user} está com obesidade, sendo caracterizado como obeso, com um peso de {peso} e uma altura de {high:.2f}, registrando um IMC de {imc:.2f}.')
elif imc > 40:
    print(f"{tint["vermelho']}{user} está com obesidade mórbida, com um peso de {peso} e uma altura de {high:.2f}, registrando um IMC de {imc:.2f}. Procure um médico imediatamente!')
