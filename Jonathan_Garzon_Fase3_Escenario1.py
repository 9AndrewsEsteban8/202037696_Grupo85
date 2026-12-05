# ESCENARIO 1: Sensor de Calidad de Aire Industrial BME680
# Estudiante: Jonathan Garzón Galindo
# Curso: Lenguajes Interpretados

mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

intentos = 0
max_intentos = 3
encontrado = False

print("--- CONSULTA DE MEMORIA SENSOR BME680 ---")

while intentos < max_intentos and not encontrado:
    intentos += 1
    print(f"\nIntento {intentos} de {max_intentos}")
    direccion = input(
        "Ingrese la direccion hexadecimal del registro (ej: 0x60): "
    ).strip()

    registro = mapa_bme680.get(direccion)

    if registro is not None:
        print("\n¡Registro encontrado con exito!")
        print(f"Direccion: {direccion}")
        print(f"Estado (status): {registro.get('status')}")
        print(f"Calibracion (calib_val): {registro.get('calib_val')}")
        print(f"Limite (limit): {registro.get('limit')}")
        encontrado = True
    else:
        print(f"Error: La direccion '{direccion}' no se encuentra registrada.")

if not encontrado:
    print(
        "\nHa superado el limite de intentos permitidos. "
        "Proceso finalizado."
    )
