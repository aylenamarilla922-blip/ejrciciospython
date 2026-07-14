#practica 4- control de acceso
#si poseee inivitacion si/no 

edad = 18
invitacion = "si"
continuar = "si"

continuar = "si"
while continuar == "si":
    edad_ingresada = int(input("ingrese su edad:  "))
    invitacion_ingresada = input("¡posee invitacio? (si/no):  ")

    if edad_ingresada >=18 and invitacion_ingresada == "si":
        print("acceso permitido")
    else:
        print("acceso denegado")

    continuar = input ("¡desea verificar a otra persona? (si/no):  ")


print ( "programa finalizado" )            


