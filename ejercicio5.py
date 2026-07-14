#ejercicio 5 - menu de calculadora
opcion1 = "1.suma"
opcion2 = "2.resta"
opcion3 = "3.salir"

while True:
    print("1. suma")
    print("2. resta")
    print("3. salir")
    opcion = input("elija una opcion: ")
    if opcion == "1":
     num1 = int(input("ingrese el primer numero: "))
     num2 = int(input("ingrese el segundo número: "))
     resultado = num1 + num2
     print("el resultado de la suma es: ",resultado)
    else:
     if opcion == "2":
        num1 = int(input("ingrese el primer numero: "))
        num2 = int(input("ingrese el segundo número: "))
        resultado = num1 - num2
        print("el resultado de la resta es: ",resultado)       
     elif opcion == "3":
      print("programa finalizado")
      break