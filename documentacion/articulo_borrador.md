# Integración y optimización de un sistema modular de monitoreo industrial mediante Python y GitHub

Andrés Gerardo Pinilla Salazar — Grupo 88

## Resumen

Se integraron tres módulos de simulación industrial en una aplicación de consola: control de caudal en una destiladora de bioetanol, consulta de registros del medidor ultrasónico TUF-2000M y validación de frecuencia en inversores solares. Se separaron las funciones por responsabilidad y se adoptaron convenciones de PEP 8. La medición previa en Google Colab mostró una reducción temporal del 85.43 % en el algoritmo de frecuencia. El proyecto conserva los umbrales didácticos y permite comprobar condiciones normales y de alerta sin conectar hardware real.

Palabras clave: Python, automatización industrial, GitHub, PEP 8, rendimiento.

## Introducción

El procesamiento de variables industriales requiere estructuras de software que permitan interpretar lecturas, reconocer situaciones anómalas y mantener los componentes de forma independiente. En las actividades anteriores se abordaron problemas de control de caudal, organización de registros y eficiencia en la validación de frecuencia. La integración reúne estos ejercicios en una interfaz común, sin asumir que los tres dispositivos forman una única planta física. El propósito es facilitar la ejecución y revisión de los módulos a partir de código legible y trazable.

## Metodología

Se aplicó el Aprendizaje Basado en Retos (ABR) mediante la recuperación de los ejercicios previos, la identificación de restricciones, la separación de las funciones y la preparación de pruebas funcionales. Los módulos se organizaron en archivos independientes, accesibles desde un menú principal. El proyecto se preparó para su versionamiento en GitHub mediante commits de cada cambio; la publicación efectiva y su historial deben documentarse con evidencia real. Se aplicaron convenciones de PEP 8, incluyendo cuatro espacios de indentación, nombres descriptivos y líneas de máximo 79 caracteres. Google Colab aportó la medición previa del algoritmo recursivo e iterativo con 4.000 lecturas y tres repeticiones del mismo método de cronometraje.

## Resultados y discusión

La prueba previa de frecuencia registró 1.375435 ms en el algoritmo recursivo y 0.200467 ms en el iterativo. La reducción temporal fue de 85.43 % y la aceleración de 6.86 veces. Ambas versiones tienen complejidad temporal O(N), pero la recursiva utiliza O(N) espacio auxiliar en llamadas y la iterativa O(1). El resultado True indica que el recorrido terminó, no que todas las frecuencias sean seguras. La versión iterativa emitió dos alertas para 61.2 y 58.9 Hz, fuera del intervalo inclusivo de 59.5 a 60.5 Hz. Los tiempos representan tiempo transcurrido en Colab, no una certificación del rendimiento de un equipo industrial. El módulo de caudal conserva los incrementos y límites de la Tarea 2; la consulta TUF-2000M conserva las tres direcciones y sus parámetros didácticos. Se incluyeron pruebas de los límites, consultas inválidas y alertas. Los resultados de la ejecución local y el historial de GitHub deben quedar respaldados por capturas reales del estudiante.

## Conclusiones

Separar las funciones de control, consulta y validación facilita el mantenimiento de los ejercicios sin modificar sus reglas didácticas. La sustitución de la recursión por un recorrido iterativo reduce el uso de la pila y el tiempo observado en la práctica anterior. El sistema integrado sirve como modelo académico para evaluar la calidad del código; su aplicación a hardware real requeriría validación de registros, instrumentación, pruebas de seguridad y controles específicos de cada planta.

## Reflexión DUA

El menú numerado, los nombres descriptivos, las unidades visibles y los mensajes de error en texto facilitan el acceso a las funciones sin depender de colores o símbolos. El operario puede consultar un registro por dirección o nombre e introducir valores con punto o coma decimal. Estas alternativas apoyan diferentes formas de comprensión e interacción. No sustituyen una evaluación de accesibilidad con usuarios reales.

## Referencias para el artículo

- van Rossum, G., Warsaw, B., & Coghlan, N. (2001). *PEP 8 – Style guide for Python code*. Python Software Foundation. https://peps.python.org/pep-0008/
- Python Software Foundation. (s. f.). *Estructuras de datos*. https://docs.python.org/es/3/tutorial/datastructures.html
- Python Software Foundation. (s. f.). *time — Time access and conversions*. https://docs.python.org/3/library/time.html
- GitHub. (s. f.). *GitHub Docs*. https://docs.github.com/
- Universidad Nacional Abierta y a Distancia. (2026). *Guía de aprendizaje – Tarea 5: Proyecto en GitHub y artículo de sustentación*. Curso Lenguajes Interpretados.
