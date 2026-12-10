import unicodedata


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
            "hardware": "Componentes físicos de un computador.",
            "chatbot": "Programa diseñado para simular conversaciones humanas.",
            "agente": "Sistema autónomo que percibe su entorno, decide y actúa.",
            "orquestacion": "Coordinación de múltiples agentes o tareas hacia un objetivo.",
            "automatizacion": "Ejecución de procesos con mínima intervención humana.",
            "modelo": "Estructura entrenada para generar respuestas o predicciones.",
            "contexto": "Información relevante suministrada para orientar una respuesta.",
            "memoria": "Capacidad de retener datos o historial entre interacciones."
        }

    def _normalizar(self, texto):
        texto = texto.strip().lower()
        texto = unicodedata.normalize("NFD", texto)
        return "".join(c for c in texto if unicodedata.category(c) != "Mn")

    def _resolver_cantidad(self, dificultad):
        valor = self._normalizar(str(dificultad))
        mapa_niveles = {
            "1": "facil",
            "facil": "facil",
            "2": "medio",
            "medio": "medio",
            "3": "dificil",
            "dificil": "dificil",
        }
        nivel = mapa_niveles.get(valor, "facil")
        cantidades = {
            "facil": 5,
            "medio": 10,
            "dificil": 15,
        }
        return nivel, cantidades[nivel]

    def seleccionar_conceptos(self, palabras, dificultad):
        nivel, cantidad = self._resolver_cantidad(dificultad)
        conceptos = []
        vistos = set()

        for palabra in palabras:
            clave = self._normalizar(palabra)

            if clave in self.definiciones and clave not in vistos:
                vistos.add(clave)
                conceptos.append({
                    "palabra": clave,
                    "definicion": self.definiciones[clave],
                    "dificultad": nivel
                })

            if len(conceptos) == cantidad:
                break

        return conceptos