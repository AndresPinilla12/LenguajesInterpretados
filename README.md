# Sistema modular de monitoreo y control industrial

Andrés Gerardo Pinilla Salazar | Grupo 88 | Lenguajes Interpretados (202037696)

Proyecto académico individual, sujeto al aval del tutor Geovanny Alberto Catamuscay Medina.

## Funciones

- Simulación de caudal en una destiladora de bioetanol (Tarea 2): máximo 50 ciclos, ajustes de +1.5, +0.1 o -2.0 L/min y descarte del lote si supera 25 L/min, conforme al script entregado anteriormente.
- Consulta de registros TUF-2000M (Tarea 3): direcciones 0x01, 0x03 y 0x09, consulta por nombre o dirección, hasta tres consultas por sesión.
- Validación iterativa de frecuencia (Tarea 4): alerta fuera del intervalo inclusivo 59.5–60.5 Hz.

Los tres módulos son independientes y se integran a través del menú. No se conectan sensores, actuadores ni equipos reales; los registros y límites son didácticos, no especificaciones certificadas de seguridad. El módulo de frecuencia devuelve `True` al completar el recorrido, incluso si hay alertas, tal como el algoritmo de referencia; no indica ausencia de anomalías.

## Ejecución

Requiere Python 3.12 o superior. No requiere paquetes externos.

```bash
python main.py
python -m unittest discover -s pruebas -v
```

Para revisar el estilo (opcional, requiere instalar pycodestyle):

```bash
python -m pip install pycodestyle
python -m pycodestyle --max-line-length=79 main.py modulos pruebas
```

## Rendimiento

Resultados previos de Google Colab (Tarea 4, 4000 lecturas, tres repeticiones de `time.perf_counter()`): original 1.375435 ms; optimizado 0.200467 ms; reducción 85.43 %; aceleración 6.86 veces. Son tiempos transcurridos de aquella ejecución, no mediciones nuevas ni tiempos exclusivos de CPU. El cuaderno incluido reproduce el procedimiento, sin salidas precargadas. El límite de recursión se elevó temporalmente para medir el algoritmo original. No se requiere para la versión iterativa.

## Documentación

- `documentacion/articulo_borrador.md`: borrador del artículo técnico y limitaciones.
- `optimizacion/medicion_rendimiento.ipynb`: cuaderno de la práctica anterior.
- `pruebas/`: pruebas funcionales automatizadas.

Para uso académico. No utilizar esta simulación como controlador físico de planta.
