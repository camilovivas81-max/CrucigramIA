import unittest
from pathlib import Path
from agentes.agente_conceptos import AgenteConceptos
from generador.generador_crucigramas import GeneradorCrucigramas
from agentes.agente_word import AgenteWord


class TestCrucigramIA(unittest.TestCase):
    def setUp(self):
        self.agente_conceptos = AgenteConceptos()
        self.generador = GeneradorCrucigramas()
        self.agente_word = AgenteWord()

    def test_seleccion_conceptos_por_dificultad(self):
        texto = "Un sistema de inteligencia artificial procesa datos y algoritmos con software."
        facil = self.agente_conceptos.seleccionar_conceptos(texto, dificultad=1)
        dificil = self.agente_conceptos.seleccionar_conceptos(texto, dificultad=3)
        self.assertGreaterEqual(len(dificil), len(facil))
        self.assertGreater(len(dificil), 0)

    def test_genera_cuadricula_y_pistas(self):
        conceptos = [
            {"palabra": "DATOS", "definicion": "Información que puede ser procesada."},
            {"palabra": "ALGORITMO", "definicion": "Secuencia ordenada de pasos para resolver un problema."},
            {"palabra": "SISTEMA", "definicion": "Conjunto ordenado de elementos que interactúan."},
        ]
        resultado = self.generador.generar(conceptos)
        self.assertIn("cuadricula", resultado)
        self.assertIn("pistas", resultado)
        self.assertGreater(len(resultado["cuadricula"]), 0)

    def test_genera_documento_docx(self):
        salida = Path("tests/salida_prueba.docx")
        if salida.exists():
            salida.unlink()

        conceptos = [{"palabra": "DATOS", "definicion": "Información que puede ser procesada."}]
        resultado = self.generador.generar(conceptos)
        self.agente_word.generar_documento(resultado, str(salida))

        self.assertTrue(salida.exists())
        self.assertGreater(salida.stat().st_size, 0)
        salida.unlink()


if __name__ == "__main__":
    unittest.main()