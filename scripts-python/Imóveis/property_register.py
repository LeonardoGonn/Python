# Imports
from config import filename
from PersonalModules.color import paint

# Functions
class Property:
    def __init__(self, name, coin, price, country, state, city, district, street, number, rooms, bedrooms, suites, bathrooms): # Constructor Method
        """
        Grava um imóvel no catalog.
        :param name: Nome do imóvel;
        :param coin: moeda em que o preço está digitado;
        :param price: preço;
        :param country: país do imóvel;
        :param state: estado em que o imóvel se localiza;
        :param city: cidade do imóvel;
        :param district: bairro do imóvel;
        :param street: rua do imóvel;
        :param number: número do imóvel;
        :param rooms: quantia de cômodos;
        :param bedrooms: quantia de quartos (sem suíte inclusa);
        :param suites: quantia de suítes;
        :param bathrooms: quantia de banheiros (sem suíte inclusa);
        :return: False se o nome do imóvel já existe.
        """
        # Instance Atributes
        self.name = name
        self.moeda = coin
        self.preco = price
        self.pais = country
        self.estado = state
        self.cidade = city
        self.bairro = district
        self.rua = street
        self.numero = number
        self.comodos = rooms
        self.quartos = bedrooms
        self.suites = suites
        self.banheiros = bathrooms

    # Instance Methods
    def catalogin(self):
        # Verify if name already exists
        ok = True
        try:
            with open(filename, "r", encoding="utf-8") as catalog:
                for line in catalog:
                    if self.name in line:
                        print(f'{paint("bold", "vermelho")}Nome já existente.')
                        ok = False
                        return False
        except Exception as erro:
            print(f'{paint("bold", "vermelho")}Ocorre um erro inesperado. (erro:{erro.__class__}\n{erro}')

        # If no, proceeds.
        if ok:
            try:
                with open(filename, "a", encoding="utf-8") as catalog:
                    catalog.write(f"{self.name} = "+ str(self.__dict__))
            except Exception as erro:
                print(f'{paint("bold", "vermelho")}Ocorreu um erro inesperado. (erro:{erro.__class__})\n{erro}')

