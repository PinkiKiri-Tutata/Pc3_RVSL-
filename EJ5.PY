# RAYMUNDO VALENTINO SOLORZANO LARIOS

import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("Raymundo")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
print(Fore.GREEN)

class Estudiante(): # Define la clase llamada Estudiante
    def __init__(self, nombre, nota): # Método constructor que inicializa los atributos del estudiante
        self.nombre = nombre # Asigna el parámetro nombre al atributo de la instancia
        self.nota = nota # Asigna el parámetro nota al atributo de la instancia

    def imprimir(self): # Método para mostrar los datos del estudiante por pantalla
        print(f"Nombre: {self.nombre} \tNota: {self.nota}") # Imprime el nombre y la nota usando tabulación

    def resultados(self): # Método para evaluar si el estudiante aprobó o reprobó
        if self.nota >= 60: # Modificación: Condición cambia de 7 a 60 puntos para aprobar
            print("Has APROBADO!") # Mensaje si la nota es igual o mayor a 60
        else: # Si no se cumple la condición anterior
            print("Has REPROBADO!") # Mensaje si la nota es menor a 60

# Instancia 1: Se cambia "Pedro" por el primer nombre (Ejemplo: "Carlos")
estudiante1 = Estudiante("Raymundo", 5) # Crea el objeto estudiante1 con nota 5
estudiante1.imprimir() # Llama al método para imprimir los datos de estudiante1
estudiante1.resultados() # Llama al método para evaluar el resultado de estudiante1

# Instancia 2: Se cambia "Elizabeth" por el apellido (Ejemplo: "Gómez")
estudiante2 = Estudiante("Solorzano", 60) # Crea el objeto estudiante2 con nota 60
estudiante2.imprimir() # Llama al método para imprimir los datos de estudiante2
estudiante2.resultados() # Llama al método para evaluar el resultado de estudiante2