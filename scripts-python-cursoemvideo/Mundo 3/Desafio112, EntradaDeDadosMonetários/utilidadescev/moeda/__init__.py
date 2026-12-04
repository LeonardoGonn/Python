def aumentar(n, add, formato=False):
    """
    -> Aumenta a quantia informada na porcentagem inserida.
    :param n: número no qual será feito a operação;
    :param add:
    :param formato: valor booleano para formatar ou não a quantia com moeda();
    :return: retorna o resultado da operação formatado ou não.
    """
    res = n*((add/100)+1)
    return res if formato is False else moeda(res)


def diminuir(n, sub, formato=False):
    """
    -> Diminui a quantia informada na porcentagem inserida.
    :param n: número no qual será feito a operação;
    :param sub:
    :param formato: valor booleano para formatar ou não a quantia com moeda();
    :return: retorna o resultado da operação formatado ou não.
    """
    res = -1*n*((sub/100)-1)
    return res if formato is False else moeda(res)


def dobro(n, formato=False):
    """
    -> Duplica a quantia informada.
    :param n: número no qual será feito a operação;
    :param formato: valor booleano para formatar ou não a quantia com moeda();
    :return: retorna o resultado da operação formatado ou não.
    """
    res = n*2
    return res if formato is False else moeda(res)


def metade(n, formato=False):
    """
    -> Divide a quantia informada pela metade.
    :param n: número no qual será feito a operação;
    :param formato: valor booleano para formatar ou não a quantia com moeda();
    :return: retorna o resultado da operação formatado ou não.
    """
    res = n/2
    return res if formato is False else moeda(res)


def moeda(value, coin="R$"):
    """
    -> Formata uma quantia monetária para '(moeda/coin) (valor com 2 números decimais)
    :param value: valor a ser formatado;
    :param coin: moeda em que o será formatado;
    :return: retorna o resultado da operação formatado ou não.
    """
    res = f'{coin} {value:.2f}'.replace('.', ',')
    return res


def resumo(value, padd, psub):
    from PersonalModules.lines import minus_line as line
    from PersonalModules.color import paint

    line(30, "cinza")
    print(paint("bold", "amarelo"), 'RESUMO DO VALOR'.center(30))
    line(30, "cinza")
    print(f'{paint("underline", "branco")}Preço analisado{paint()}: \t{paint("bold", "verde")}{moeda(value)}')
    print(f'{paint("underline", "branco")}Dobro do preço{paint()}: \t{paint("bold", "verde")}{dobro(value, True)}')
    print(f'{paint("underline", "branco")}Metade do preço{paint()}: \t{paint("bold", "verde")}{metade(value, True)}')
    print(f'{paint("underline", "branco")}{padd}% de aumento{paint()}: \t{paint("bold", "verde")}{aumentar(value, padd, True)}')
    print(f'{paint("underline", "branco")}{psub}% de redução{paint()}: \t{paint("bold", "verde")}{diminuir(value, psub, True)}')
    line(30, "cinza")
