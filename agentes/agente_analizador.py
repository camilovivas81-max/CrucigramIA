
from pypdf import PdfReader


class AgenteAnalizador:

    def extraer_texto_pdf(self, ruta_pdf):

        try:
            lector = PdfReader(ruta_pdf)

            texto_completo = ""

            for pagina in lector.pages:
                texto = pagina.extract_text()

                if texto:
                    texto_completo += texto + "\n"

            if not texto_completo.strip():
                raise ValueError("El PDF no contiene texto legible.")

            return texto_completo

        except Exception as error:
            print("Error al leer el PDF:", error)
            return None
