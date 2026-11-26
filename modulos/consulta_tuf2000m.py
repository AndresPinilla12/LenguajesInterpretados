"""Mapa didáctico de registros de la Tarea 3; sin conexión Modbus."""

MODBUS_TUF = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}
NOMBRES = {
    "caudal instantáneo": "0x01",
    "velocidad del fluido": "0x03",
    "totalizador positivo": "0x09",
}
MAX_CONSULTAS = 3


def consultar_registro(entrada):
    """Busca una dirección hexadecimal o el nombre de una variable."""
    clave = entrada.strip().casefold()
    direccion = NOMBRES.get(clave, clave)
    registro = MODBUS_TUF.get(direccion)
    return direccion, registro.copy() if registro is not None else None


def ejecutar_consultas():
    """Permite hasta tres consultas y vuelve al menú principal."""
    print("TUF-2000M: modelo didáctico; no es una conexión física.")
    print("Direcciones: 0x01, 0x03, 0x09. También puede usar el nombre.")
    for numero in range(1, MAX_CONSULTAS + 1):
        entrada = input(f"Consulta {numero}/{MAX_CONSULTAS} (o salir): ")
        if entrada.strip().casefold() == "salir":
            print("Consulta finalizada por el usuario.")
            break
        direccion, registro = consultar_registro(entrada)
        if registro is None:
            print(f"Registro no encontrado: {entrada.strip()}")
            continue
        print(f"Registro: {direccion}")
        print(f"Unidad: {registro['unit']}")
        print(f"Multiplicador: {registro['multiplier']}")
        print(f"Tipo Modbus: {registro['modbus_type']}")
    else:
        print("Límite de tres consultas alcanzado.")
