mantener = True
intentos = 0
edad = 0
abierto = True
opcion = 0
entrada_comprada = False
dinero_acumulado = 0
gratis = 0
descuento = 7
normal = 10
compradores = 0

while abierto == True:
    print("nueva persona en la fila")
    intentos = 0
    mantener = True
    entrada_comprada = False

    while mantener == True and intentos < 3:
    
        try:
            edad = int(input(" ¿Cual es tu edad? "))
        
        except ValueError:
            print("Por favor, ingresa un número válido para la edad.")
            continue

        if edad < 0 or edad >= 120:
            intentos += 1
            if intentos < 3:
                print (f" edad no valida, te quedan {3 - intentos} intentos")

        elif edad <= 13 or edad >= 65:
            print (" entras gratis")
            mantener = False
            entrada_comprada = True
            compradores += 1
            dinero_acumulado += gratis

        elif edad >= 14 and edad <= 17:
            print (" entras con descuento")
            mantener = False
            entrada_comprada = True
            compradores += 1
            dinero_acumulado += descuento

        elif edad >= 18 and edad < 65:
            print (" entras con precio normal")
            mantener = False
            entrada_comprada = True
            compradores += 1
            dinero_acumulado += normal
    


    if entrada_comprada == True:
            print(" gracias por venir, disfruta la pelicula")

    elif intentos == 3:
            print(" tan dificil es decir tu edad real? adios")
 
    opcion = input("quieres atender a alguien mas? (si/salir)").lower()
    
    if opcion == "salir":
        abierto = False
        print("cerrando el cine, hasta luego")

if dinero_acumulado == 0:
    print(" hoy no atendimos a nadie, que triste")

else:
    print(f" hoy atendimos a {compradores} personas y recaudamos {dinero_acumulado} dola dola")
