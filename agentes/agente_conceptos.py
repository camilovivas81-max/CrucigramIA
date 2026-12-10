
class AgenteConceptos:

    def __init__(self):

        self.definiciones = {
            "sistemas": "Conjunto de elementos que trabajan relacionados.",
            "inteligencia": "Capacidad de aprender y resolver problemas.",
            "artificial": "Creado mediante procesos realizados por máquinas.",
            "algoritmos": "Conjunto de pasos para resolver un problema.",
            "datos": "Información que puede ser procesada.",
            "informacion": "Conjunto de datos organizados.",
            "programacion": "Proceso de crear instrucciones para un computador.",
            "computador": "Máquina electrónica que procesa información.",
            "software": "Conjunto de programas de un computador.",
            "hardware": "Componentes físicos de un computador."
        }

    def seleccionar_conceptos(self, palabras, dificultad):

        cantidades = {
            "facil": 5,
            "medio": 10,
            "dificil": 15
        }

        cantidad = cantidades.get(dificultad.lower(), 5)

        conceptos = []

        for palabra in palabras:

            palabra = palabra.lower()

            if palabra in self.definiciones:

                conceptos.append({
                    "palabra": palabra,
                    "definicion": self.definiciones[palabra],
                    "dificultad": dificultad.lower()
                })

            if len(conceptos) == cantidad:
                break

        return conceptos
