from PersonalModules.color import paint
from utilidadescev.dado import leiaDinheiro
from utilidadescev.moeda import resumo

value = leiaDinheiro('Digite o preço: R$ ', paint("bold", 'verde'))
resumo(value, 35, 22)