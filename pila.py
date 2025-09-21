# pila.py
class Pila:
    """Implementación de una pila con métodos básicos y eliminar elemento medio."""

    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.esta_vacia():
            return self.items.pop()
        return None

    def esta_vacia(self):
        return len(self.items) == 0

    def mostrar(self):
        return self.items

    def eliminar_medio(self):
        """Elimina el elemento en la posición media de la pila."""
        if self.esta_vacia():
            return None
        medio = len(self.items) // 2
        return self.items.pop(medio)
