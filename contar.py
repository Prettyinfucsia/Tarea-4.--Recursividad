# contar.py
def contar_digitos(n):
    """Cuenta los dígitos de un número entero positivo usando recursión."""
    if n < 10:  # caso base
        return 1
    return 1 + contar_digitos(n // 10)
