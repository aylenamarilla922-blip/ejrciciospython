usuario_correcto = "admind"
contraseña_correcta = 1234
intentos = 0 
max_intentos = 3

while intentos < max_intentos:
    usuario_ingresado = input("ingrese su usuario")
    contraseña_ingresada = int(input("ingrese su contraseña"))
    if usuario_ingresado == usuario_correcto and contraseña_ingresada == contraseña_correcta:
        print("inicio de sesión correcto")
        break
    else:
        print("usuario o contraseña incorrecta") 
        intentos +=1
        if intentos== max_intentos:
            print("usuario bloqueado")

            
