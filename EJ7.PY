# RAYMUNDO VALENTINO SOLORZANO LARIOS

import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("Raymundo")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
print(Fore.GREEN)

class Persona():
    def __init__(self, nom, ape):
        self.nombre = nom
        self.apellido = ape

    def nombre_completo(self):
        print(self.nombre + " " + self.apellido)

class Estudiante(Persona):
    def __init__(self, nom, ape, carr):
        super().__init__(nom, ape) 
        self.carrera = carr

    def mostrar_carrera(self):
        print(self.carrera)

estudiante_ejemplo = Estudiante("Raymundo", "Solorzano", "ingenieria")
estudiante_ejemplo.nombre_completo()
estudiante_ejemplo.mostrar_carrera()