edad = int(input("ingrese su edad: "))
ingreso = int(input("Ingrese cuanto gana mensual: "))
empleo = input("Ingrese tipo de empleo (Empleado fijo), (Independiente), (Pensionado): ")
monto = int(input("Ingrese el monto que desea pedir: "))

if edad >= 18: 
    print("Es mayor de edad")
    
    if empleo == "Empleado fijo":
        if ingreso >= 1500000:
            print("Puede pedir hasta 10 veces su ingreso")
        else:
            print("No apto para el prestamo")
    elif empleo == "Independiente":
        if ingreso >= 2000000:
            print("Puede pedir hasta 6 veces su ingreso")
        else:
            print("No apto para el prestamo")
    elif empleo == "Pensionado":
        if ingreso >= 1200000:
            print("Puede pedir hasta 4 veces su ingreso")
        else:
            print("No apto para el prestamo")
else: 
    print("Es menor de edad no apto para el prestamo")