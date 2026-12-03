# ESCENARIO 3: Sensor de Nivel Ultrasonico Microsonic
# Nombre: Jonathan Garzón Galindo
# Curso: Lenguajes Interpretados

monitoreo = True
nivel = 10
muestreo = 0

while monitoreo and muestreo < 10:
    muestreo += 1
    print("Nivel de agua:", nivel, "%")
    if nivel == 0 or nivel == 100:
        print("ERROR: Falla de lectura del sensor")
        monitoreo = False
    elif nivel < 15:
        print("Control: Bomba encendida - Nivel bajo")
        nivel += 5
    elif nivel >= 15 and nivel <= 85:
        print("Control: Operación hidráulica normal")
        nivel += 2
    else:
        print("Control: Bomba apagada - Tanque lleno")
        monitoreo = False