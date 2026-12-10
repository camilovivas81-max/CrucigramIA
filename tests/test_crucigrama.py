
import unittest
from unittest.mock import patch

from agentes.agente_conceptos import AgenteConceptos
from agentes.agente_transcriptor import AgenteTranscriptor
from generador.generador_crucigramas import GeneradorCrucigramas


class TestCrucigramaIntegracionModulos(unittest.TestCase):

    def setUp(self):
        self.agente = AgenteConceptos()
        self.generador = GeneradorCrucigramas()

    # PRUEBAS DEL AGENTE DE CONCEPTOS

    def test_seleccionar_conceptos(self):
        texto = "Python permite desarrollar sistemas informaticos"
        resultado = self.agente.seleccionar_conceptos(texto)

        self.assertGreater(len(resultado), 0)
        self.assertIn("palabra", resultado[0])
        self.assertIn("definicion", resultado[0])

    def test_texto_vacio(self):
        resultado = self.agente.seleccionar_conceptos("")

        self.assertEqual(resultado, [])

    def test_texto_con_espacios(self):
        resultado = self.agente.seleccionar_conceptos("   ")

        self.assertEqual(resultado, [])

    def test_niveles_dificultad(self):
        texto = "Python sistemas redes protocolos algoritmos bases datos"

        facil = self.agente.seleccionar_conceptos(texto, dificultad=1)
        dificil = self.agente.seleccionar_conceptos(texto, dificultad=2)

        self.assertEqual(len(facil), 2)
        self.assertEqual(len(dificil), 4)

    # PRUEBAS DEL GENERADOR DE CRUCIGRAMAS

    def test_generar_crucigrama_vacio(self):
        resultado = self.generador.generar([])

        self.assertEqual(resultado["palabras"], [])
        self.assertEqual(resultado["pistas"]["horizontales"], [])
        self.assertEqual(resultado["pistas"]["verticales"], [])

    def test_crucigrama_sin_intersecciones(self):
        conceptos = [
            {
                "palabra": "CASA",
                "definicion": "Lugar donde vivimos."
            },
            {
                "palabra": "PERRO",
                "definicion": "Animal domestico."
            }
        ]

        resultado = self.generador.generar(conceptos)

        palabras = [
            elemento["palabra"]
            for elemento in resultado["palabras"]
        ]

        self.assertIn("CASA", palabras)
        self.assertNotIn("PERRO", palabras)

    def test_generar_crucigrama_con_interseccion(self):
        conceptos = [
            {
                "palabra": "CASA",
                "definicion": "Lugar donde vivimos."
            },
            {
                "palabra": "SACO",
                "definicion": "Bolsa para guardar objetos."
            }
        ]

        resultado = self.generador.generar(conceptos)

        self.assertGreaterEqual(len(resultado["palabras"]), 2)

    def test_generar_pistas(self):
        conceptos = [
            {
                "palabra": "CASA",
                "definicion": "Lugar donde vivimos."
            }
        ]

        resultado = self.generador.generar(conceptos)

        self.assertEqual(
            len(resultado["pistas"]["horizontales"]), 1
        )

    # PRUEBA DEL AGENTE TRANSCRIPTOR

    def test_transcriptor_mockeado(self):
        with patch.object(
            AgenteTranscriptor,
            "transcribir_audio",
            return_value="Conceptos de redes y protocolos TCP/IP."
        ) as mock_fn:

            transcriptor = AgenteTranscriptor()

            resultado = transcriptor.transcribir_audio(
                "archivos/audio_prueba.mp3"
            )

            self.assertIn("TCP/IP", resultado)

            mock_fn.assert_called_once_with(
                "archivos/audio_prueba.mp3"
            )


if __name__ == "__main__":
    unittest.main()
