"""Pruebas de los límites y salidas de los módulos integrados."""

import io
import unittest
from contextlib import redirect_stdout

from modulos.consulta_tuf2000m import consultar_registro
from modulos.control_caudal import evaluar_caudal, simular_caudal
from modulos.control_frecuencia import validar_frecuencia_red


class TestSistema(unittest.TestCase):
    def test_caudal_bajo(self):
        self.assertEqual(evaluar_caudal(10)[1], 11.5)

    def test_caudal_limites(self):
        for lectura in (12, 18):
            self.assertIn("zona óptima", evaluar_caudal(lectura)[0])
        self.assertEqual(evaluar_caudal(25)[1], 23)

    def test_caudal_alto(self):
        self.assertEqual(evaluar_caudal(20)[1], 18)

    def test_caudal_critico(self):
        historial = simular_caudal(26)
        self.assertEqual(len(historial), 1)
        self.assertIn("descartado", historial[0][2])

    def test_caudal_maximo_ciclos(self):
        self.assertEqual(len(simular_caudal()), 50)

    def test_caudal_invalido(self):
        for lectura in (-1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                simular_caudal(lectura)

    def test_registro_direccion(self):
        direccion, registro = consultar_registro("0X03")
        self.assertEqual(direccion, "0x03")
        self.assertEqual(registro["multiplier"], 0.01)

    def test_registro_nombre(self):
        direccion, registro = consultar_registro(" Caudal instantáneo ")
        self.assertEqual(direccion, "0x01")
        self.assertEqual(registro["unit"], "m3/h")

    def test_registro_inexistente(self):
        self.assertIsNone(consultar_registro("0xFF")[1])

    def test_frecuencia_limites(self):
        salida = io.StringIO()
        with redirect_stdout(salida):
            resultado = validar_frecuencia_red([59.5, 60.0, 60.5])
        self.assertTrue(resultado)
        self.assertEqual(salida.getvalue(), "")

    def test_frecuencia_alertas(self):
        salida = io.StringIO()
        with redirect_stdout(salida):
            validar_frecuencia_red([60.0, 61.2, 59.8, 58.9])
        self.assertEqual(salida.getvalue().count("DESFASE DETECTADO"), 2)


if __name__ == "__main__":
    unittest.main()
