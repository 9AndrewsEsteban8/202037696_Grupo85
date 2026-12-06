"""Escenario 3: Sensor de Nivel Ultrasónico Microsonic.

Nombre: Jonathan Garzón Galindo
Curso: Lenguajes Interpretados
"""

MAX_MUESTREO = 10
NIVEL_BAJO = 15
NIVEL_ALTO = 85
INCREMENTO_BAJO = 5
INCREMENTO_NORMAL = 2


def monitorear_nivel_agua(nivel_inicial=10):
    """Simula el control hidráulico de nivel mediante sensor ultrasónico."""
    monitoreo = True
    nivel = nivel_inicial
    muestreo = 0

    while monitoreo and muestreo < MAX_MUESTREO:
        muestreo += 1
        print(f"Nivel de agua: {nivel} %")

        if nivel in (0, 100):
            print("ERROR: Falla de lectura del sensor")
            monitoreo = False
        elif nivel < NIVEL_BAJO:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += INCREMENTO_BAJO
        elif NIVEL_BAJO <= nivel <= NIVEL_ALTO:
            print("Control: Operación hidráulica normal")
            nivel += INCREMENTO_NORMAL
        else:
            print("Control: Bomba apagada - Tanque lleno")
            monitoreo = False


if __name__ == "__main__":
    monitorear_nivel_agua()
