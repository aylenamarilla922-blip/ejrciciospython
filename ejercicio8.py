ingreso = "si"
lista_invitados= []

while ingreso == "si":
    invitado = input( "ingrese el nombre del invitado o 'fin'si desea finalizar el programa: ")
    
    if invitado != 'fin':
        lista_invitados.append(invitado)
    else:
        ingreso = "no"

lista_invitados.sort()
print("""---LISTA DE INVITADOS---""")    

for invitado in lista_invitados:
    print (invitado)

print ("Cantidad de Invitados: ",len(lista_invitados))            
