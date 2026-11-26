"""Simulación académica del control de caudal de la Tarea 2."""

import math


MAX_CICLOS = 50


def evaluar_caudal(caudal):
    """Devuelve la acción y el siguiente valor simulado en L/min."""
    if not math.isfinite(caudal) or caudal < 0:
        raise ValueError("El caudal debe ser finito y no negativo.")
    if caudal > 25:
        return "Lote descartado por turbulencia", caudal
    if caudal < 12:
        return "Abriendo electroválvula de entrada", caudal + 1.5
    if caudal <= 18:
        return "Caudal en zona óptima", caudal + 0.1
    return "Cerrando compuerta por exceso de flujo", caudal - 2.0


def simular_caudal(caudal=10.0):
    """Genera hasta 50 lecturas; termina al superar 25 L/min."""
    historial = []
    for ciclo in range(1, MAX_CICLOS + 1):
        accion, siguiente_caudal = evaluar_caudal(caudal)
        historial.append((ciclo, caudal, accion))
        if caudal > 25:
            break
        caudal = siguiente_caudal
    return historial
