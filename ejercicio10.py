lista_productos= ["tempera","lapiz","goma","sacapuntas","carpeta","hojas"]
ingreso = "si"


while ingreso == "si":
    entrada = input("ingrese su producto a buscar: ")
    if entrada in lista_productos:
        print("producto disponible")
    else:
        print( "producto no encontrado")

    ingreso = input("¿Desea ingresar/buscar otro producto? (si/no)")


ingreso == "no"
print("programa finalizado")               
