"""
Enunciado:
Problema 1. Procesamiento de una lista de enteros.
    Crea una función que reciba una lista de enteros por parámetro y devuelva otra
    lista, de acuerdo a las siguientes acciones:
        1. Eliminar los números negativos de la lista.
        2. Eliminar los valores que están repetidos, quedándonos con uno de ellos.
        3. Ordenar los números resultantes de menor a mayor.
    Por ejemplo, si le pasara [4, -1, 2, 4, 3, -5, 2], debería retornar [2,3,4].  

Autor: Daniel Martínez Ramos
Fecha 17/10/2026
"""


lista_prueba = [1,5,-213,-213,403,314,34,-1,-2,10,20,20,20,3,4,5,23,199,100]

def procesar_lista(lista:list):
    lista = eliminar_negativos(lista)
    lista = list(set(lista))
    lista.sort()
    return lista

def eliminar_negativos(lista:list):
    return list(filter(es_positivo,lista))

def es_positivo(numero:int):  
    return numero >= 0
    
print(procesar_lista(lista_prueba))