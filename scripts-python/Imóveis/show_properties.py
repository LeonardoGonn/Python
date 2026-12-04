# Imports
from PersonalModules.color import paint
from PersonalModules.lines import minus_line, minus_head
from config import filename


# Functions
def search_property(property_name):
    try:
        with open(filename, "r", encoding="UTF-8") as file:
            for line in file:
                if property_name in line:
                    property_info = line
                    for index, value in dict(property_info).items():
                        newdict = dict()
                        newdict[f"{index}"] = value
                    print(newdict)

    except Exception as erro:
        print(f'{paint("bold", "vermelho")}Ocorreu um erro. (erro:{erro.__class__}\n{erro}')