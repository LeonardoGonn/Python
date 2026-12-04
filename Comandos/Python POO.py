# Pilares - Abstração, Encapsulamento, Herança e Polimorfismo

# COMERNada
# - Confiável - O isolamento das partes proporciona uma segurança de que se mecher em uma parte não afetará a outra
# - Oportuno - Você consegue dividir em partes a produção, terceirizando tarefas e só juntando elas no final, fazendo com que cada uma possa ser desenvolvida em pararelo
# - Manutenível - Você consegue atualizar mais facilmente uma parte, uma pequena atualização beneficia várias outras
# - Extensível - É mais fácil de adicionar mais funcionalides, um sistema não deve ser estático. Tudo deve mudar e crescer para permanecer útil
# - Reutilizável - Objetos que foram criados para um sistema podem ser reaproveitados em outros projetos
# - Natural - Mais fácil de entender. Foca mais na funcionalidade do código do que faz ele funcionar e os detalhes da implementação


# Classe - Forminha para fazer os biscoitos idênticos, modelo, a planta baixa de uma casa é uma classe, ou seja, produzem coisas idênticas

# --------------
# NomeClasse
# --------------
# Características que tenho - atributos
# --------------
# Coisas que eu posso fazer - métodos


# Instanciar (o processo de criar um objeto por meio de uma classe)
# Seguir o padrão que foi definido pela classe para criar um objeto (como fazer um biscoito com a forma, esse momento é chamando de instanciamento, já o biscoito produzido pela classe por meio do instanciamento, é o objeto).
# Objetos instanciados pela mesma classe tem as mesmas características(atributos) e os mesmos métodos.
# "um objeto é a Instância de uma classe."
# objetos vem de classes e classes são projetadas e modeladas para fazer objetos padronizados.
# Objeto é: " Coisa material ou abstrata que é feita a partir de um modelo(classe) e pode ser descrita por meio das suas características(atributos), comportamentos(métodos) e estado atual."
# estado de um objeto é o conjunto do valores dos atributos deles ao passar do tempo
# Objeto abstratos: consulta médica(atributos: horário, local/métodos: agendar, cancelar/estado: ativo), um processo de venda(atributos:cliente, valor, produto/métodos:cancelar, dar desconto/estado:paga, a pagar, em andamento)

"""
Segue a resolução dos desafios da aula 03:


C, A, B, D

Classe (Concreta): Caneta
 -------------------------------------------
 Atributos - Estados
cor - azul
espessura - 0,7mm
comprimento - 5cm
preço - R$ 1,50
possui - False
 -------------------------------------------
 Métodos:
escrever()
colar_parede()
vender()
comprar()


Classe (Abstrata): Usuário
 -------------------------------------------
 Atributos - Estados
nome - Manoel Gomes
senha - lanele
user_id - 13040
idade - 56
vivo - True
 -------------------------------------------
 Métodos:
excluir_sistema()
tornar_admin()
retirar_admin()
alterar_dados()
"""