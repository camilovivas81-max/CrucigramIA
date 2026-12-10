
import re
from collections import Counter

class AgenteAnalisis:

    PALABRAS_VACIAS = {
        "para", "como", "donde", "cuando", "porque", "pero",
        "entre", "sobre", "desde", "hasta", "este", "esta",
        "estos", "estas", "tiene", "puede", "pueden",
        "tambien", "también", "todos", "todas", "cada",
        "los", "las", "del", "que", "una", "uno", "con",
        "por", "sin", "sus", "son", "ser", "hay", "mas",
        "más", "muy", "fue", "han", "al", "el", "la",
        "de", "en", "y", "a", "un", "es", "se", "no",
        "lo", "me", "mi", "tu", "te", "yo", "nos",
        "ellos", "ellas", "usted", "ustedes", "les",
        "estar", "está", "están", "hacer", "hace",
        "hacen", "tener", "tengo", "tiene", "tienen",
        "será", "serán", "fueron", "sido", "siendo",
        "mismo", "misma", "mucho", "mucha", "poco",
        "poca", "aqui", "aquí", "alli", "allí"
    }

    def limpiar_texto(self, texto):

        texto = texto.lower()
        texto = re.sub(r'[^a-záéíóúüñ\s]', ' ', texto)
        texto = re.sub(r'\s+', ' ', texto)

        return texto.strip()

    def generar_resumen(self, texto):

        oraciones = re.split(r'[.!?]+', texto)

        oraciones = [
            oracion.strip()
            for oracion in oraciones
            if len(oracion.split()) > 5
        ]

        return " ".join(oraciones[:3])

    def extraer_conceptos(self, texto):

        palabras = self.limpiar_texto(texto).split()

        palabras_validas = [
            palabra for palabra in palabras
            if len(palabra) >= 5
            and palabra not in self.PALABRAS_VACIAS
        ]

        frecuencias = Counter(palabras_validas)

        return [
            palabra
            for palabra, cantidad in frecuencias.most_common(20)
        ]

    def analizar(self, texto):

        texto_limpio = self.limpiar_texto(texto)

        return {
            "texto_limpio": texto_limpio,
            "resumen": self.generar_resumen(texto),
            "conceptos": self.extraer_conceptos(texto)
        }