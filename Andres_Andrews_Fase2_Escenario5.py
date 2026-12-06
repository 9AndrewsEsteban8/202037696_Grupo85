"""Fase 2 - Escenario 5: Gestión de voltaje en banco de baterías.

Autor: Andrés Esteban Andrews Castillo
Dispositivo: Sensor INA219
"""

VOLTAJE_MINIMO = 21.0
VOLTAJE_NORMAL_MAX = 25.0
VOLTAJE_SOBRETENSION = 26.0


def gestionar_bateria(voltios):
    """Evalúa el voltaje medido por el INA219 y determina la protección."""
    if voltios > VOLTAJE_SOBRETENSION:
        print(
            "PELIGRO: Sobretensión. El voltaje supera "
            "el límite del INA219."
        )
    elif voltios < VOLTAJE_MINIMO:
        print("Protección: Desconexión de carga por descarga")
    elif VOLTAJE_MINIMO <= voltios <= VOLTAJE_NORMAL_MAX:
        print("Protección: Sistema operativo en rango seguro")
    else:
        print("Protección: Voltaje alto. Revisar banco de baterías.")


def probar_codigo():
    """Ejecuta pruebas de voltaje sobre el sensor INA219."""
    valores = [20, 22, 24, 25.5, 27]

    for voltios in valores:
        print(f"\nProbando voltaje: {voltios} V")
        gestionar_bateria(voltios)


if __name__ == "__main__":
    probar_codigo()
