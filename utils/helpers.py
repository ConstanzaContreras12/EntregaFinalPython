# utils/helpers.py

import os
from colorama import init, Fore, Style

# inicio colorama
init(autoreset=True)

def limpiar_pantalla():
    """Limpia la pantalla de la terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def imprimir_titulo(texto):
    print(f"\n{Fore.CYAN}{Style.BRIGHT}=== {texto.upper()} ==={Style.RESET_ALL}\n")

def imprimir_error(texto):
    print(f"{Fore.RED}{Style.BRIGHT}ERROR: {texto}{Style.RESET_ALL}")

def imprimir_exito(texto):
    print(f"{Fore.GREEN}{Style.BRIGHT}{texto}{Style.RESET_ALL}")

def validar_input_string(prompt):
    """Valida texto no vacío."""
    while True:
        dato = input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL} ").strip()
        if dato:
            return dato
        imprimir_error("El campo no puede estar vacío.")

def validar_input_float(prompt):
    """Valida números decimales >= 0."""
    while True:
        try:
            dato = float(input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL} "))
            if dato >= 0:
                return dato
            imprimir_error("El número debe ser mayor o igual a cero.")
        except ValueError:
            imprimir_error("Ingresa un número válido.")

def validar_input_int(prompt):
    """Valida números enteros >= 0."""
    while True:
        try:
            dato = int(input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL} "))
            if dato >= 0:
                return dato
            imprimir_error("Debe ser un número positivo.")
        except ValueError:
            imprimir_error("Entrada inválida. Ingresa un número entero.")

