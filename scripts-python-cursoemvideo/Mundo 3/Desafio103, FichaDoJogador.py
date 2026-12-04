# FUNCTION
def ficha(nome="<desconhecido>", gols=0):
    """
    -> Recebe o nome de um jogador e a quantia de gols marcados e printa.
    :param nome: Nome do jogador (padrão: <desconhecido>);
    :param gols: gols marcados (padrão: 0);
    :return: N/A.
    """
    from color import tint
    name = str(input(f'Nome do jogador: '))
    goals = str(input(f'Número de gols: '))
    if len(name) > 0:
        nome = name
    if len(goals) > 0:
        gols = goals

    print(f'{tint["cinza"]}O jogador {tint["amarelo"]}{nome} {tint["cinza"]}fez {tint["amarelo"]}{gols} {tint["cinza"]}gol(s) no campenato.')


# MAIN PROGRAM
ficha()