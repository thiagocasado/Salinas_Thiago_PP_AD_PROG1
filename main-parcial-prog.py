from BibliotecaParcial import *

def menu():
    """
    Esta funcion muestra el menú principal del programa y solicita al usuario una opción valida (1 a 4).
    Segun la opción elegida, llama a la función correspondiente:
    - Opcion 1: Mostrar productos y precios de una tienda específica
    - Opcion 2: Mostrar el producto más caro y el más barato entre todas las tiendas
    - Opcion 3: Mostrar los productos ordenados por su precio promedio de menor a mayor
    - Opcion 4: Terminar el programa 
    """
    seguir = True
    while seguir:
        print("-"*40)
        print(" "*15 + "Opciones")
        print("-"*40)
        opcion = (input(
        "1: Ver productos disponibles en la tienda elegida \n"
        "2: Ver producto más caro y más económico de todas las tiendas \n"
        "3: Ver promedio de precios de los productos (menor a mayor) \n"
        "4: Salir del programa \n"
        "Ingrese la opción que desea ver: "))
        while opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4": 
            print("Selecione una opcion valida (1-4)")
            opcion = (input(
        "1: Ver productos disponibles en la tienda elegida \n"
        "2: Ver producto mas caro y más economico de todas las tiendas \n"
        "3: Ver promedio de precios de los productos (menor a mayor) \n"
        "4: Salir del programa \n"
        "Ingrese la opcion que desea ver: "))
        
        if opcion == "1":
            listado_de_productos_y_precios(productos,precios)
        elif opcion == "2":
            mostrar_producto_caro_barato(productos,precios)
        elif opcion == "3":
            ordenamiento_de_productos(productos,precios)
        else:
            print("Programa terminado")
            seguir = False
menu()
