"""Validación iterativa de frecuencia en inversores solares."""

FRECUENCIA_MIN = 59.5
FRECUENCIA_MAX = 60.5
HISTORIAL_FRECUENCIAS = [60.1, 59.9, 60.0, 59.6, 60.4] * 800


def validar_frecuencia_red(frecuencias_nodo):
    """Conserva las alertas y el retorno de la solución de Tarea 4."""
    for frecuencia_actual in frecuencias_nodo:
        if not FRECUENCIA_MIN <= frecuencia_actual <= FRECUENCIA_MAX:
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
    return True
