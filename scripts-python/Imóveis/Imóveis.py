# Imports
from PersonalModules.color import paint
from PersonalModules.lines import minus_line
from config import filename
from functions import create_catalog
from property_register import Property
from show_properties import search_property

# Introduction
minus_line(80, "amarelo", "bold")
print(f'{paint("bold", "branco")}\n{"IMÓVEIS ONLINE".center(80)}\n')
minus_line(80, "amarelo", "bold")

# Catalog Check & Create
create_catalog(filename)
property_obj = Property("LE1303", "R$", 600000, "Brasil", "Minas Gerais", "Belo Horizonte", "Venda Nova", "Santa Cruz", 137, 4, 3, 1, 2)
property_obj.catalogin()
search_property('CA4204')
# Property Register
