"""
Enunciado:
    Problema 2. Frecuencia de palabras en un texto.
    Escribe una función que reciba por parámetro una lista de palabras y la ruta a
    un fichero de texto y devuelva un diccionario que muestre cuantas veces
    aparecen las distintas palabras de la lista en el fichero de texto. Haz un pequeño
    programa que la ponga a prueba.
    Requisitos: 
        1. Eliminar signos de puntuación y convertir todo a minúsculas.
        2. Usar un diccionario donde la clave sea la palabra y el valor su frecuencia.
        3. Mostrar las palabras y sus frecuencias de forma ordenada por la palabra. 

Autor: Daniel Martínez Ramos
Fecha 17/10/2026
"""

import re
import string
from pathlib import Path

lista_palabras = ["podo","parra","podas","podador","poda"]
ruta = Path(__file__).resolve().parent / "pruebas.txt"

def leer_fichero(ruta_fichero:str):

    with open(ruta_fichero,"r", encoding="utf-8") as file:
        texto = file.read()

    return texto

def limpiar_texto(texto:str):
    # Conventir texto a minúscula
    texto = texto.lower()
    # Eliminar signos de puntuación
    caracteres_a_borrar = string.punctuation + '¡¿'
    tabla_caracteres_borrar = str.maketrans('','',caracteres_a_borrar)
    texto = texto.translate(tabla_caracteres_borrar)    

    return texto

def buscador_palabras(palabras:list,ruta_fichero:str):
    
    palabras.sort()

    texto = leer_fichero(ruta_fichero)
    texto = limpiar_texto(texto)
    resultado_palabras = {}    

    for palabra in palabras:
        patron = r"\b" + palabra + r"\b"
        resultado_palabras[palabra] = len(re.findall(patron,texto))
    
    return resultado_palabras

print(buscador_palabras(lista_palabras,ruta))

