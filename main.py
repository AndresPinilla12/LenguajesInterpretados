"""Menú principal del proyecto de Lenguajes Interpretados."""

import math

from modulos.consulta_tuf2000m import ejecutar_consultas
from modulos.control_caudal import simular_caudal
from modulos.control_frecuencia import (
    HISTORIAL_FRECUENCIAS,
    validar_frecuencia_red,
)


def mostrar_caudal():
    """Presenta una simulación con valor inicial configurable."""
    try:
        entrada = input("Caudal inicial en L/min [10]: ").strip()
        caudal = float(entrada.replace(",", ".")) if entrada else 10.0
        historial = simular_caudal(caudal)
    except ValueError:
        print("Ingrese un caudal numérico, finito y no negativo.")
        return
    for ciclo, lectura, accion in historial:
        print(f"Ciclo {ciclo:02d} | {lectura:.1f} L/min | {accion}")
    print(f"Lecturas procesadas: {len(historial)}")


def mostrar_frecuencia():
    """Permite validar el historial o una frecuencia ingresada."""
    entrada = input("Frecuencia en Hz [Enter: historial de 4000]: ").strip()
    try:
        if entrada:
            frecuencia = float(entrada.replace(",", "."))
            if not math.isfinite(frecuencia):
                raise ValueError
            lecturas = [frecuencia]
        else:
            lecturas = HISTORIAL_FRECUENCIAS
    except ValueError:
        print("Ingrese una frecuencia numérica y finita.")
        return
    validar_frecuencia_red(lecturas)
    print(f"Lecturas procesadas: {len(lecturas)}")
    print("Validación finalizada. Las anomalías se informan arriba.")


def main():
    """Ejecuta la aplicación hasta seleccionar la opción de salida."""
    while True:
        print("\nSISTEMA MODULAR DE MONITOREO INDUSTRIAL")
        print("1. Simular control de caudal (L/min)")
        print("2. Consultar registros TUF-2000M")
        print("3. Validar frecuencia de red (Hz)")
        print("0. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            mostrar_caudal()
        elif opcion == "2":
            ejecutar_consultas()
        elif opcion == "3":
            mostrar_frecuencia()
        elif opcion == "0":
            print("Aplicación finalizada.")
            break
        else:
            print("Opción inválida. Seleccione 0, 1, 2 o 3.")


if __name__ == "__main__":
    main()
