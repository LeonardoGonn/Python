from PersonalModules.color import paint
from PersonalModules.lines import minus_line as line

def leiaDinheiro(msg, tint=paint()):
    """
    -> Pede um valor para o usuário e trata ele para ele virar float, caso o valor seja inválido pede para inserir novamente.
    :param msg: A pergunta(mensagem) a respeito do valor que o código fará para o usuário;
    :param tint: usa o módulo paint() para colorir sua mensagem (padrão: sem cor);
    :return: retorna o valor pronto e formatado
    """
    while True:
        num = str(input(tint+ msg)).split()
        num = ''.join(num)
        num = num.replace(',', '.')
        if num.replace('.', '').isdigit():
            break
        else:
            print(f'{paint("bold", "vermelho")}ERRO: "{num}" é um preço inválido! Tente novamente.')
    return float(num)


def leiaInt(text):
    """
    -> Solicita um valor 'number' e reinicia devolvendo erro caso a resposta não seja um número inteiro e o armazena caso seja.
    :param text: Frase do input;
    :return: o número inteiro inserido.
    """
    while True:
        line(45, "cinza")
        num = input(f'{paint(text="branco")}{text}')
        if num.isnumeric():
            print(f'{paint(text="verde")}VALOR INTEIRO ARMAZENADO COM SUCESSO.')
            line(45, "cinza")
            break
        else:
            print(f'{paint(text="vermelho")}ERRO: Digite um número inteiro válido.')
    return num