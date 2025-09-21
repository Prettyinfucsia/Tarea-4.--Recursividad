def es_palindromo(cadena):
    cadena = cadena.lower().replace(" ", "")
    if len(cadena) <= 1:
        return True
    if cadena[0] != cadena[-1]:
        return False
    return es_palindromo(cadena[1:-1])
