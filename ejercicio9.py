lista_alumnos=["juan","maria","pedro","lucia","carlos"]
ingreso = "si"

while ingreso == "si":
    entrada = input ("ingrese un nombre para bsucar en la lista: ")
    
    if entrada in lista_alumnos:
       print ("Alumno Encontrado")
    else:
        print("el alumno no se encuentra registrado")   


    ingreso = input("¿Desea buscar a otro alumno en la lista? (si/no): ")    

