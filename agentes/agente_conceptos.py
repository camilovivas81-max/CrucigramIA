import re
from collections import Counter


class AgenteConceptos:

    STOPWORDS = {
        "para", "como", "pero", "porque", "desde", "hasta",
        "entre", "sobre", "hacia", "cuando", "donde",
        "este", "esta", "estos", "estas", "algo", "nada",
        "todo", "todos", "toda", "todas", "otro", "otra",
        "puede", "pueden", "con", "sin", "por", "las",
        "los", "del", "una", "uno", "tengo", "siento",
        "tiene", "tienen", "estoy", "estamos", "hacer",
        "hace", "hacen", "ser", "estar", "tambien",
        "también", "mucho", "mucha", "poco", "poca"
    }

    def seleccionar_conceptos(self, texto, dificultad=1):

        niveles = {
            "bajo": 1,
            "facil": 1,
            "fácil": 1,
            "medio": 2,
            "alto": 3,
            "dificil": 3,
            "difícil": 3
        }

        if isinstance(dificultad, str):
            nivel = dificultad.lower()
            numero = niveles.get(nivel, 1)
        else:
            numero = max(1, min(3, dificultad))
            nivel = ["bajo", "medio", "alto"][numero - 1]

        if isinstance(texto, list):
            texto = " ".join(str(item) for item in texto)

        tokens = re.findall(
            r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+",
            str(texto)
        )

        palabras = [
            token.upper()
            for token in tokens
            if len(token) >= 4
            and token.lower() not in self.STOPWORDS
        ]

        frecuencias = Counter(palabras)
        candidatos = [
            palabra
            for palabra, cantidad in frecuencias.most_common()
        ]

        cantidad = min(len(candidatos), numero * 2)

        conceptos = []

        for palabra in candidatos[:cantidad]:
            conceptos.append({
                "palabra": palabra,
                "definicion": (
                    f"Palabra clave relacionada con el contenido: "
                    f"{palabra.lower()}."
                ),
                "dificultad": nivel
            })

        return conceptos
