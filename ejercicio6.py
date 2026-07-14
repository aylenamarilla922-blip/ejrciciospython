pin_correcto = 4321
intentos = 0
max_intentos = 3
opcion = ""

while intentos < max_intentos:

    pin_ingresado = int(input("ingrese su pin"))

    if pin_ingresado == pin_correcto:

        while opcion !="3":
            print("\n---MENÚ--\n") 
            print("\n acceso concedido \n")
            print("1.consultar saldo")
            print("2.depositar dinero")
            print("3.salir")

            opcion = input("eliga una opcion:  ")
            if opcion == "1":
                print("su saldo es de $50.000")
            elif opcion == "2":
                deposito = int(input("ingrese el monto a depositar:  "))
                print("operacion realizada con exito")
            elif opcion == "3":
                print("programa finalizado")
                break
    else:
        print("pin incorrecto")  
        intentos +=1
if intentos == max_intentos:
    print("se agotaron los intentos")

            



     