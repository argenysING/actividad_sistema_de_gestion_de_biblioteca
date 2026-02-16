from models.libro import Libro

def promedio_paginas(libros: list[Libro]):
    """Calcula el promedio de páginas de todos los libros"""
    if not libros: return 0
    total_paginas = 0

    for libro in libros:
        total_paginas += libro["paginas"]

    return total_paginas / len(libros)

def contar_libros(libros: list[Libro]):
    """Retorna la cantidad total de libros"""
    return len(libros)

# Funciones que debes implementar
def mostrar_disponibles(lista_libros: list[Libro]):
    """Muestra solo los libros que están disponibles"""
    print ("\n--- libros Disponiles---")
    for libro in lista_libros: 
        if libro.get ("disponible")  is True:
            print(f"-{libro['titulo']}({libro["autor"]})")
    # Implementan la lógica aquí
    pass

def buscar_por_paginas(lista_libros: list[Libro], max_paginas: int):
    """Muestra libros con menos páginas que max_paginas"""
    
    for libro in lista_libros:
            if libro ["disponible"]:
             print (f"{libro['titulo']}: {libro['paginas']}paginas")

    # Implementan la lógica aquí
    pass

def agregar_categoria(set_categorias: set[str], nueva_categoria: str):
    """Agrega una nueva categoría al set"""
    # Implementan la lógica aquí
    set_categorias.add(nueva_categoria)
    pass

