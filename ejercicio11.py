registro_alumnos = {}
dni = ""



while dni != 'fin':
    dni = input ("Ingrese el DNI o escriba 'fin' para finalizar: ")

    if dni != 'fin':
        nombre = input ("ingresá el nombre del alumno: ")
        registro_alumnos[dni] = nombre
    else:
        print ( "Finalizó el registro de alumnos. ")    

    
buscar = input (""" ingrese el DNI que desea buscar""")

if buscar in registro_alumnos:
    print("El alumno es: ", registro_alumnos [buscar])

else:
    print ("No exite un alumno registrado con ese DNI.")

print ("""Gracias por utilizar el sistema""")
print("Programa Finalizado")    