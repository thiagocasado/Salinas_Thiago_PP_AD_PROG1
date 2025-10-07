
# Lista de productos
productos = ["Arroz", "Fideos", "Aceite", "Azúcar"]
# Matriz de precios por tienda (cada fila corresponde a un producto)
precios = [
    [120, 115, 130],  # Arroz
    [80, 85, 78],     # Fideos
    [200, 210, 190],  # Aceite
    [95, 100, 90]     # Azúcar
]

def listado_de_productos_y_precios(lista1:list, lista2:list):
    """
    Esta funcion solicita al usuario una tienda (1 a 3) y muestra los productos disponibles con sus precios
    correspondientes en esa tienda.
    Parametros:
    - lista1: lista de nombres de productos
    - lista2: matriz de precios (cada fila representa un producto, cada columna una tienda)
    """
    #Pide tienda al usuario
    opcion = 0
    while opcion !=1 and opcion !=2 and opcion !=3:
        entrada= (input("Ingrese la tienda que desea ver (1-3): "))
        if entrada == "1" or entrada == "2" or entrada == "3":
            opcion = int(entrada)
        else:
            print("Error, Ingrese una tienda correcta")
    opcion_indice = opcion - 1
    print(f"\n🏪 Tienda {entrada}\n🛒Productos")
    print("-"*40)

    for i in range(len(lista1)):
            print(lista1[i], end=": ")
            print(f"${lista2[i][opcion_indice]} c/u")

def mostrar_producto_caro_barato(lista1:list,lista2:list):
    """
    Esta funcion recorre toda la lista2 y determina cual es el producto mas caro y el mas barato
    considerando todas las tiendas. Muestra el nombre del producto, su precio y la tienda correspondiente.
    Parametros:
    - lista1: lista de nombres de productos
    - lista2: matriz de precios (cada fila representa un producto, cada columna una tienda)
    """
    precio_alto = lista2[0][0]
    precio_bajo = lista2[0][0]
    producto_caro = lista1 [0]
    producto_barato = lista1 [0]
    tienda_max = 0
    tienda_min = 0
    for i in range(len(lista2)):
        for j in range(len(lista2[i])):
            if lista2[i][j] > precio_alto:
                precio_alto = lista2[i][j]
                producto_caro = lista1[i]
                tienda_max = j + 1
            elif lista2[i][j] < precio_bajo:
                precio_bajo = lista2[i][j]
                producto_barato = lista1[i]
                tienda_min = j + 1
    print("-"*40)
    print(f"🛒 Producto mas caro -> {producto_caro} : ${precio_alto} en la tienda {tienda_max} ")
    print(f"🛒 Producto mas barato -> {producto_barato} : ${precio_bajo} en la tienda {tienda_min}  ")

def ordenamiento_de_productos(lista1:list,lista2:list):
    """
    Esta funcion calcula el precio promedio de cada producto en base a sus precios en distintas tiendas.
    Luego ordena los productos de menor a mayor segun ese promedio y los muestra en pantalla.
    Parametros:
    - lista1: lista de nombres de productos
    - lista2: matriz de precios (cada fila representa un producto, cada columna una tienda)
    """
    promedios = []
    #Calcular promedio
    for i in range(len(lista2)):
        suma_precios = 0
        for j in range(len(lista2[i])):
            suma_precios += lista2[i][j]
        calcular_promedio = suma_precios / len(lista2[i])
        promedios.append([lista1[i],calcular_promedio])
    #Ordenamiento de menor a mayor
    for i in range(len(promedios)-1):
        for j in range(i+1,len(promedios)):
            if promedios[i][1] > promedios [j][1]:
                aux_promedios = promedios[i]
                promedios [i] = promedios [j]
                promedios [j] = aux_promedios
    #Mostrar ordenado 
    print("-"*40)
    for i in range (len(promedios)):
        print(f"🛒 Producto:{promedios[i][0]} -> Promedio: {promedios[i][1]}")
