import unittest
from asistente import responder


class TestAsistente(unittest.TestCase):
    def test_consulta(self):
        self.assertEqual(responder("Token")["estado"], "ok")

    def test_termino_desconocido(self):
        self.assertEqual(responder("inexistente")["estado"], "sin_resultado")

    def test_error_herramienta(self):
        def fallo(_):
            raise RuntimeError("error interno")
        resultado = responder("token", fallo)
        self.assertEqual(resultado["estado"], "error_herramienta")
        self.assertNotIn("interno", resultado["respuesta"])


if __name__ == "__main__":
    unittest.main()
