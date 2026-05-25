inicio = "S"
SueldoT = 0
Trabajadores = 0

print("\033c")

def Suldo(Suelo,Porcentaje):
    Suelo = Suelo + (Suelo * Porcentaje)
    print ("Tu Sueldo es de ", Suelo)
    return Suelo

while inicio == "S":
    Nombre = input("ingresar Nombre: ")
    Horas = int(input("ingresar Horas: "))
    Sueldo = float(input("Ingresar Sueldo: "))

    Sueldo = Sueldo*Horas

    if Horas == 10 :
        Sue = Suldo(Sueldo, 0.2)
    elif Horas == 15 :
        Suldo(Sueldo, 0.3)
    elif Horas == 20 :
        Suldo(Sueldo, 0.15)
    elif Horas > 25 :
        Suldo(Sueldo, 0.08)
    else:
        print("no sueldo")

    SueldoT = SueldoT + Sue
    Trabajadores+=1
    inicio = input("ingresar otro? S/N: ")

print(f"Trabajadores ingresados: {Trabajadores}\nSueldo Total a pagar: {SueldoT}")