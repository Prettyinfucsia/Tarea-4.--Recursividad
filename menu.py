# menu.py

from suma import suma_lista
from contar import contar_digitos
from pila import Pila
from palindromo import es_palindromo

def menu():
    while True:
        print("\n=== MENÚ DE EJERCICIOS ===")
        print("1. Sumar lista de enteros")
        print("2. Contar dígitos de un número")
        print("3. Eliminar elemento medio de una pila")
        print("4. Verificar palíndromo")
        print("5. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            nums = list(map(int, input("Ingresa números separados por espacio: ").split()))
            print("Suma:", suma_lista(nums))

        elif opcion == "2":
            n = int(input("Ingresa un número entero positivo: "))
            print("Cantidad de dígitos:", contar_digitos(n))

        elif opcion == "3":
            pila = Pila()
            elementos = list(map(int, input("Ingresa elementos de la pila separados por espacio: ").split()))
            for e in elementos:
                pila.push(e)
            print("Pila antes:", pila.mostrar())
            eliminado = pila.eliminar_medio()
            print("Elemento eliminado:", eliminado)
            print("Pila después:", pila.mostrar())

        elif opcion == "4":
            cadena = input("Ingresa la cadena: ")
            if es_palindromo(cadena):
                print("Es un palíndromo ✅")
            else:
                print("No es un palíndromo ❌")

        elif opcion == "5":
            print("¡Hasta luego!")
            break

        else:
            print("Opción inválida, intenta de nuevo.")

if __name__ == "__main__":
    menu()
