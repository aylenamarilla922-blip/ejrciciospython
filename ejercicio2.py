clave_correcta = 9876
intentos = 0
max_intentos = 3

while intentos< max_intentos:
    clave_ingresada = int(input("ingrese su clave"))
    if clave_ingresada== clave_correcta:
        print ("caja fuerte abierta")
        break
    else:
        print("clave incorrecta")
        intentos +=1
        if intentos== max_intentos:
          print ("caja fuerte bloqueada")

