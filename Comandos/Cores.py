# \033[m retorna ao original, pode ser usado no final para fazer com que o background para de ser colorido em um determinado trecho ou até comece em outro na mesma linha ou em outra
# Ao colocar só um número e o m no final, como \033[33m, irá pegar só a dezena, por exemplo se for da cada style (0,1,4,7), irá mudar só o estilo da letra, se for só a cor do texto (30-37), só a cor do texto e assim em diante


#Style
s0 = '\033[m None'
s1 = '\033[1m Bold'
s4 = '\033[4m Underline'
s7 = '\033[7m Negativa \033[m'

#Text
t30 = '\033[30m Preto'
t31 = '\033[31m Vermelho'
t32 = '\033[32m Verde'
t33 = '\033[33m Amarelo'
t34 = '\033[34m Azul'
t35 = '\033[35m Roxo'
t36 = '\033[36m Azul Claro'
t37 = '\033[37m Cinza'
t97 = '\033[97m Branco'

#Background
b40 = '\033[40m Preto \033[m'
b41 = '\033[41m Vermelho \033[m'
b42 = '\033[42m Verde \033[m'
b43 = '\033[43m Amarelo \033[m'
b44 = '\033[44m Azul \033[m'
b45 = '\033[45m Roxo \033[m'
b46 = '\033[46m Azul Claro \033[m'
b47 = '\033[47m Cinza \033[m'
b107 = '\033[107m Branco \033[m'

print(f'\033[1;35;40m Style \033[m\n{s0} \n{s1} \n{s4} \n{s7}\033[m\n \n\033[1;35;40m Text \033[m\n{t30} \n{t31} \n{t32} \n{t33} \n{t34} \n{t35} \n{t36} \n{t37} \n{t97}\033[m\n \n\033[1;35;40m Background \033[m\n{b40} \n{b41} \n{b42} \n{b43} \n{b44} \n{b45} \n{b46} \n{b47} \n{b107}')
