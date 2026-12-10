
from docx import Document
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


class AgenteWord:

    def pintar_celda(self, celda, color):

        propiedades = celda._tc.get_or_add_tcPr()
        sombreado = OxmlElement("w:shd")
        sombreado.set(qn("w:fill"), color)
        propiedades.append(sombreado)

    def escribir_cuadricula(self, documento, cuadricula, solucion):

        tabla = documento.add_table(
            rows=len(cuadricula),
            cols=len(cuadricula[0])
        )

        tabla.alignment = WD_TABLE_ALIGNMENT.CENTER
        tabla.autofit = False

        for fila in range(len(cuadricula)):

            for columna in range(len(cuadricula[0])):

                celda = tabla.cell(fila, columna)
                celda.width = Cm(0.55)
                celda.height = Cm(0.55)

                celda.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

                letra = cuadricula[fila][columna]

                if letra == "#":

                    self.pintar_celda(celda, "000000")
                    continue

                self.pintar_celda(celda, "FFFFFF")

                if solucion:

                    parrafo = celda.paragraphs[0]
                    parrafo.alignment = WD_ALIGN_PARAGRAPH.CENTER

                    texto = parrafo.add_run(letra)
                    texto.bold = True
                    texto.font.size = Pt(8)

    def escribir_pistas(self, documento, pistas):

        documento.add_heading("Pistas horizontales", level=2)

        for pista in pistas["horizontales"]:

            documento.add_paragraph(
                f'{pista["numero"]}. {pista["definicion"]}'
            )

        documento.add_heading("Pistas verticales", level=2)

        for pista in pistas["verticales"]:

            documento.add_paragraph(
                f'{pista["numero"]}. {pista["definicion"]}'
            )

    def generar_documento(self, resultado, ruta):

        documento = Document()

        titulo = documento.add_heading(
            "CrucigramIA", level=1
        )
        titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER

        subtitulo = documento.add_paragraph(
            "Crucigrama - Página de actividad"
        )
        subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER

        documento.add_paragraph("Nombre: __________________________")
        documento.add_paragraph("Fecha: ___________________________")

        self.escribir_cuadricula(
            documento,
            resultado["cuadricula"],
            False
        )

        self.escribir_pistas(
            documento,
            resultado["pistas"]
        )

        documento.add_page_break()

        titulo = documento.add_heading(
            "Crucigrama resuelto", level=1
        )
        titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER

        self.escribir_cuadricula(
            documento,
            resultado["cuadricula"],
            True
        )

        documento.save(ruta)

        print("Documento Word generado correctamente.")
