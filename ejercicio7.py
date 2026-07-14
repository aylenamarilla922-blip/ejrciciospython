ingreso = "si"
lista_productos=[]

while ingreso == "si":
    ingreso_producto = input(" Ingrese un producto o la palbra 'fin' para finalizar el programa: ")

    if ingreso_producto != 'fin':
        lista_productos.append(ingreso_producto)
    else:
        print("Fin del ingreso de productos,totalidad de los mismos: ",len(lista_productos))
        print("---LISTA DE PRODUCTOS---")
        for producto in lista_productos:
            print(producto)

        ingreso = "no"


 