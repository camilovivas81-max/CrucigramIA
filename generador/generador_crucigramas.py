
class GeneradorCrucigramas:

    def __init__(self):
        self.tamano = 25
        self.reiniciar()

    def reiniciar(self):
        self.cuadricula = [
            ["#" for _ in range(self.tamano)]
            for _ in range(self.tamano)
        ]
        self.palabras = []

    def puede_colocar(self, palabra, fila, columna, direccion):

        if direccion == "H":
            if columna + len(palabra) > self.tamano:
                return False

            for i, letra in enumerate(palabra):
                actual = self.cuadricula[fila][columna + i]

                if actual != "#" and actual != letra:
                    return False

        else:
            if fila + len(palabra) > self.tamano:
                return False

            for i, letra in enumerate(palabra):
                actual = self.cuadricula[fila + i][columna]

                if actual != "#" and actual != letra:
                    return False

        return True

    def colocar_palabra(self, palabra, fila, columna, direccion):

        if not self.puede_colocar(
            palabra, fila, columna, direccion
        ):
            return False

        for i, letra in enumerate(palabra):

            if direccion == "H":
                self.cuadricula[fila][columna + i] = letra
            else:
                self.cuadricula[fila + i][columna] = letra

        self.palabras.append({
            "palabra": palabra,
            "fila": fila,
            "columna": columna,
            "direccion": direccion
        })

        return True

    def generar(self, conceptos):

        self.reiniciar()

        for concepto in conceptos:

            palabra = concepto["palabra"].upper()
            palabra = palabra.replace("Á", "A")
            palabra = palabra.replace("É", "E")
            palabra = palabra.replace("Í", "I")
            palabra = palabra.replace("Ó", "O")
            palabra = palabra.replace("Ú", "U")

            colocada = False

            if not self.palabras:
                colocada = self.colocar_palabra(
                    palabra, 12, 12 - len(palabra) // 2, "H"
                )

            else:
                for anterior in self.palabras:

                    if colocada:
                        break

                    for i, letra in enumerate(palabra):

                        for j, otra_letra in enumerate(
                            anterior["palabra"]
                        ):

                            if letra != otra_letra:
                                continue

                            if anterior["direccion"] == "H":
                                fila = anterior["fila"] - i
                                columna = anterior["columna"] + j
                                direccion = "V"
                            else:
                                fila = anterior["fila"] + j
                                columna = anterior["columna"] - i
                                direccion = "H"

                            if (
                                0 <= fila < self.tamano
                                and 0 <= columna < self.tamano
                            ):
                                if self.colocar_palabra(
                                    palabra, fila, columna, direccion
                                ):
                                    colocada = True
                                    break

                        if colocada:
                            break

        return {
            "cuadricula": self.cuadricula,
            "palabras": self.palabras
        }

    def mostrar(self):

        for fila in self.cuadricula:
            print(" ".join(fila))
