"""
Enunciado:
    Problema 3. Trabajo con conjuntos
    Escribe una función que reciba dos listas de enteros y devuelva un diccionario
    con la siguiente información (ES OBLIGATORIO USAR CONJUNTOS PARA
    CALCULARLOS)
    1. La intersección de ambos conjuntos (elementos comunes).
    2. La unión de ambos conjuntos (todos los elementos sin duplicados).
    3. La diferencia simétrica (elementos que están en uno u otro conjunto,
    pero no en ambos).

Autor: Daniel Martínez Ramos
Fecha 20/10/2026
"""


primera_lista = [3,5,7,9,10,11,12,13]
segunda_lista = [2,4,6,8,10,12,14]

def calcular_conjuntos(primera_lista:list, segunda_lista:list):

    resultado = {}
    
    primer_conjunto = set(primera_lista)
    segundo_conjunto = set(segunda_lista)

    resultado['intersección'] = primer_conjunto.intersection(segundo_conjunto)
    resultado['union'] = primer_conjunto.union(segundo_conjunto)
    resultado['diferencia'] = primer_conjunto.symmetric_difference(segundo_conjunto)
    
    return resultado

print(calcular_conjuntos(primera_lista, segunda_lista))


