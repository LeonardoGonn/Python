from os import name
import subprocess

class Clear: # Limpa o terminal
    def __init__(self): # Constructor Method
        subprocess.run(["cls" if name == "nt" else "clear"], shell=True)