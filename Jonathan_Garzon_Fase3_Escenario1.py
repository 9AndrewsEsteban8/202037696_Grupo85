"""Escenario 1: Sensor de Calidad de Aire Industrial BME680.

Estudiante: Jonathan Garzón Galindo
Curso: Lenguajes Interpretados
"""

MAPA_BME680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100,
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}

MAX_INTENTOS = 3


def consultar_memoria_bme680():
    """Consulta registros hexadecimales en el mapa del sensor BME680."""
    intentos = 0
    encontrado = False

    print("--- CONSULTA DE MEMORIA SENSOR BME680 ---")

    while intentos < MAX_INTENTOS and not encontrado:
        intentos += 1
        print(f"\nIntento {intentos} de {MAX_INTENTOS}")
        direccion = input(
            "Ingrese la dirección hexadecimal del registro (ej: 0x60): "
        ).strip().lower()

        registro = MAPA_BME680.get(direccion)

        if registro is not None:
            print("\n¡Registro encontrado con éxito!")
            print(f"Dirección: {direccion}")
            print(f"Estado (status): {registro.get('status')}")
            print(f"Calibración (calib_val): {registro.get('calib_val')}")
            print(f"Límite (limit): {registro.get('limit')}")
            encontrado = True
        else:
            print(
                f"Error: La dirección '{direccion}' "
                "no se encuentra registrada."
            )

    if not encontrado:
        print(
            "\nHa superado el límite de intentos permitidos. "
            "Proceso finalizado."
        )


if __name__ == "__main__":
    consultar_memoria_bme680()
