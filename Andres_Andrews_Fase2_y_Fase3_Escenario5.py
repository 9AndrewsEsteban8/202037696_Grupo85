"""Escenario 5 (Fases 2 y 3): Baterías INA219 y Controlador Phocos MPPT.

Autor: Andrés Esteban Andrews Castillo
"""

VOLTAJE_MINIMO = 21.0
VOLTAJE_NORMAL_MAX = 25.0
VOLTAJE_SOBRETENSION = 26.0
MAX_INTENTOS = 5

MPPT_PHOCOS = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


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
    """Ejecuta una batería de pruebas de voltaje sobre el sensor INA219."""
    valores = [20, 22, 24, 25.5, 27]

    for voltios in valores:
        print(f"\nProbando voltaje: {voltios} V")
        gestionar_bateria(voltios)


def consultar_mppt():
    """Consulta registros del controlador solar Phocos MPPT."""
    intento = 0

    while intento < MAX_INTENTOS:
        consulta = input(
            "\nEscribe la dirección (0x10) o el nombre del registro "
            "(PV_ARRAY). Escribe 'salir' para terminar: "
        ).strip()

        if consulta.casefold() == "salir":
            print("Consulta finalizada.")
            break

        intento += 1
        direccion = consulta.lower()
        parametros = MPPT_PHOCOS.get(direccion)

        if parametros is None:
            for direccion_actual, datos in MPPT_PHOCOS.items():
                nombre = datos.get("hardware_source", "")
                if nombre.casefold() == consulta.casefold():
                    direccion = direccion_actual
                    parametros = datos
                    break

        if parametros is None:
            print(
                f"No se encontró el registro. "
                f"Intento {intento} de {MAX_INTENTOS}. "
                "Intenta nuevamente."
            )
            continue

        print(f"\n¡Registro encontrado: {direccion}!")
        print(f"  Origen: {parametros.get('hardware_source')}")
        print(f"  Límite seguro: {parametros.get('max_safe_value')}")
        print(f"  Bandera del sistema: {parametros.get('system_flag')}")
        break
    else:
        print(f"\nSe alcanzó el máximo de {MAX_INTENTOS} intentos.")


if __name__ == "__main__":
    probar_codigo()
    consultar_mppt()
