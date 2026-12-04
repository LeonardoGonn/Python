# Imports
from color import tint
from time import sleep as wait

# Estética
frase = 'Seja bem vindo(a) a: Anime Adventures DPS Calculator, AADCalc.'

print(tint['roxo'] + '=-='*100)
print(tint['amarelo'] + f'{frase:^300}')
print(tint['roxo'] + '=-='*100 + '\n')

# Warning
print(f'{tint["vermelho"]}POR FAVOR, INSIRA AS INFORMAÇÕES NOS UPGRADES DESEJADO E NÃO SE ESQUEÇA DE PADRONIZAR EM TODAS AS RESPOSTAS COM BASE NO MESMO UPGRADE!!!')
print(f'{tint["vermelho"]}POR FAVOR, NÃO USE VÍRGULAS OU PONTOS PARA SEPARAR A PARTE INTEIRA DO NÚMERO, E A DECIMAL USE PONTO(.)!!!\n')

# Inputs
boneco = str(input(f'{tint["branco"]}Insira o nome do boneco: ')).split()
boneco = ' '.join(boneco)
dmg = float(input('Insira o dano do boneco no level e upgrades analisado: '))
cd = float(input('Insira o cooldown do boneco no upgrade analisado: '))
unitcount = int(input('Insira quantos desse bonecos podem ser colocados em campo(Placement) (Também poderá usar isso para analisar uma quantia específica de units): '))

# Cálculo de DPS
dps = dmg/cd

print(f'{tint["azul"]}Atualmente o DPS de {boneco} está em {dps:.2f}.')

print('')
# Tem relic?
hasrelic = ''

while hasrelic != 'Sim' and hasrelic != 'Não':

    hasrelic = str(input(f'{tint["branco"]}O seu {boneco} usa alguma relic que aumente o dano elemental? (Sim ou Não) '))
    hasrelic = ''.join(hasrelic.split())
    hasrelic = hasrelic.replace('a', 'ã').title()

    if hasrelic == 'Sim':
        relic = float(input('Quantos % a relíquia dá de buff? (coloque em % e com "." no lugar de ","): '))
        dps *= (relic / 100) + 1

        print(f'{tint["azul"]}Com a relíquia, o DPS de {boneco} foi buffado em {relic}%, indo para {dps:.2f}.')
    elif hasrelic == 'Não':
        print('')

    else:
        print(f'{tint["vermelho"]}Opção Invalida, por favor, tente novamente.')

print('')
# Tem efeito?
haseffect = ''
effect = 0 # Para sempre ser definido.

while haseffect != 'Sim' and haseffect != 'Não':

    haseffect = str(input(f'{tint["branco"]}O seu {boneco} aplica algum efeito em seu ataque? (ex:Burn, Blood) (Sim ou Não) '))
    haseffect = ''.join(haseffect.split())
    haseffect = haseffect.replace('a', 'ã').title()

    if haseffect == 'Sim':
        ticks = int(input(f'O efeito de {boneco} possui quantos ticks? (quantidade ou hits que o efeito bate por ataque) '))
        tickdmg = float(input(f'O efeito de {boneco} dá quanto de dano por cada tick? '))
        effect = (tickdmg*ticks)/cd
        dps += effect
        print(f'{tint["azul"]}Com o efeito, o DPS de {boneco} teve uma adição de {effect:.2f}, indo para {dps:.2f}.')
    elif haseffect == 'Não':
        print('')
    else:
        print(f'{tint["vermelho"]}Opção Invalida, por favor, tente novamente.')

print('')
# Tem Buff?
hasbuff = ''

while hasbuff != 'Sim' and hasbuff != 'Não':

    hasbuff = str(input(f'{tint["branco"]}O seu {boneco} terá algum buff influenciando seu dano? (Sim ou Não) '))
    hasbuff = ''.join(hasbuff.split())
    hasbuff = hasbuff.replace('a', 'ã').title()

    if hasbuff == 'Sim':
        answer = ''

        # Tipos de Buff
        while answer != 'Bloodcry' and answer != '200%' and answer != '240%' and answer != '400%' and answer != '480%' and answer != 'All':

            print(f'{tint["branco"]}Escolha o tipo de buff que deseja aplicar (Digite oque está entre parenteses para selecionar):\n'
                  f'\n[0] (Idol), 120% de Buff, apenas o buff fornecido pela Idol.\n'
                  f'[1] (Bloodcry), Bloodcry 5x Bleed {tint["vermelho"]}Cuidado: Só funciona em units que infligem o efeito blood!!!{tint["branco"]}\n'
                  f'[2] (200%), Somente um tipo de buff que dobra o dano, como Erwin, Griffith, Magic Buffs\n'
                  f'[3] (240%), Idol + Um buff que dobra\n'
                  f'[4] (400%), Dois buffs que dobram\n'
                  f'[5] (480%), Idol + Dois Buffs que dobram\n'
                  f'[6] (All), Todos os Buffs, totalizando 480% + 5x Bleed\n')

            answer = str(input('Deseja qual tipo de buff? '))
            answer = answer.title()
            answer = ''.join(answer.split())

            if answer == 'Idol':
                dps *= 1.2
                print(f'{tint["azul"]}Com o buff de 1.2x de dano da Idol, o DPS de {boneco} teve uma adição de {(dps-(dps/1.2)):.2f}, indo para {dps:.2f}.')
            elif answer == 'Bloodcry':
                dps -= effect
                effect *= 5
                dps += effect
                print(f'{tint["azul"]}Com o buff de 5x Bleed da Bloodcry, o DPS de {boneco} teve uma adição de {effect:.2f}, indo para {dps:.2f}.')
            elif answer == '200%':
                dps *= 2
                print(f'{tint["azul"]}Com o buff de 2x de dano, o DPS de {boneco} teve uma adição de {(dps/2):.2f}, indo para {dps:.2f}.')
            elif answer == '240%':
                dps *= 2.4
                print(f'{tint["azul"]}Com o buff de 2,4x de dano, o DPS de {boneco} teve uma adição de {(dps-(dps/2.4)):.2f}, indo para {dps:.2f}.')
            elif answer == '400%':
                dps *= 4
                print(f'{tint["azul"]}Com o buff de 4x de dano, o DPS de {boneco} teve uma adição de {(dps-(dps/4)):.2f}, indo para {dps:.2f}.')
            elif answer == '480%':
                dps *= 4.8
                print(f'{tint["azul"]}Com o buff de 4,8x de dano, o DPS de {boneco} teve uma adição de {(dps-(dps/4.8)):.2f}, indo para {dps:.2f}.')
            elif answer == 'All':
                dps -= effect
                effect *= 24
                dps = dps*4.8
                dps += effect
                print(f'{tint["azul"]}Com o buff de 4,8x de dano e 5x de Bleed, o DPS de {boneco} teve uma adição de {(effect+(dps-(dps/4.8))):.2f}, indo para {dps:.2f}.')
            else:
                print(f'{tint["vermelho"]}Opção Invalida, por favor, tente novamente.')

    elif hasbuff == 'Não':
        print('')
    else:
        print(f'{tint["vermelho"]}Opção Invalida, por favor, tente novamente.')

print('')
# Estética
print(f'{tint["amarelo"]}Estamos quase lá!')

print('')
# Single / Multi Units
units = ''

while units != '1' and units != '2':

    print(f'{tint["branco"]}Você irá analisar uma unidades ou o máximo de placements informado?\n'
          f'[1] Uma Unidade\n'
          f'[2] Máximo de Placements')

    units = str(input('Qual opção? (1 ou 2) '))
    units = units.title()
    units = ''.join(units.split())

    if units == '1':
        print(f'{tint["verde"]}O DPS final de 1 placement de {boneco} que pode ser colocada até {unitcount} vezes foi de {dps:.2f}!')
    elif units == '2':
        print(f'{tint["verde"]}O DPS final de {unitcount} placements de {boneco} foi de {(dps*unitcount):.2f}, sendo que se for colocado somente uma vez seu DPS final será de {dps:.2f}.')
    else:
        print(f'{tint["vermelho"]}Opção Invalida, por favor, tente novamente.')

print()
# Finalização
exitfrase = 'ENCERRANDO PROGRAMA...'
print(tint['amarelo'] + f'{exitfrase:^300}')
wait(3)
exitfrase2 = 'PROGRAMA FINALIZADO, OBRIGADO PELA PRESENÇA!'
print(tint['amarelo'] + f'{exitfrase2:^300}')
print(tint['roxo'] + '=-='*100)