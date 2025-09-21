# suma.py
def suma_lista(lista):
    """Suma los elementos de una lista de enteros usando recursión."""
    if not lista:  # caso base: lista vacía
        return 0
    return lista[0] + suma_lista(lista[1:])
