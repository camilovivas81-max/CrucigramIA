import logging

logger = logging.getLogger(__name__)

from pathlib import Path
from docx import Document
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


class AgenteWord:

    def pintar_celda(self, celda, color):
        propiedades = celda._tc.get_or_add_tcPr()
        for existente in propiedades.findall(qn("w:shd")):
            propiedades.remove(existente)
        sombreado = OxmlElement("w:shd")
        sombreado.set(qn("w:val"), "clear")
        sombreado.set(qn("w:color"), "auto")
        sombreado.set(qn("w:fill"), color)
        propiedades.append(sombreado)

    def aplicar_bordes_tabla(self, tabla, color="000000", tamano="4"):
        tblPr = tabla._tbl.tblPr
        for existente in tblPr.findall(qn("w:tblBorders")):
            tblPr.remove(existente)

        bordes = OxmlElement("w:tblBorders")
        for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
            borde = OxmlElement(f"w:{lado}")
            borde.set(qn("w:val"), "single")
            borde.set(qn("w:sz"), tamano)
            borde.set(qn("w:space"), "0")
            borde.set(qn("w:color"), color)
            bordes.append(borde)

        tblPr.append(bordes)

    def _mapa_numeros(self, palabras):
        numeros_por_celda = {}
        for palabra in palabras or []:
            if "numero" in palabra and "fila" in palabra and "columna" in palabra:
                pos = (palabra["fila"], palabra["columna"])
                if pos not in numeros_por_celda:
                    numeros_por_celda[pos] = palabra["numero"]
        return numeros_por_celda

    def _rango_util(self, cuadricula, palabras):
        filas = len(cuadricula)
        cols = len(cuadricula[0]) if filas else 0
        min_f, max_f = filas, -1
        min_c, max_c = cols, -1

        for f in range(filas):
            for c in range(cols):
                if cuadricula[f][c] != "#":
                    min_f = min(min_f, f)
                    max_f = max(max_f, f)
                    min_c = min(min_c, c)
                    max_c = max(max_c, c)

        for p in palabras or []:
            f = p["fila"]
            c = p["columna"]
            largo = len(p["palabra"])
            if p.get("direccion") == "H":
                min_f = min(min_f, f)
                max_f = max(max_f, f)
                min_c = min(min_c, c)
                max_c = max(max_c, c + largo - 1)
            else:
                min_f = min(min_f, f)
                max_f = max(max_f, f + largo - 1)
                min_c = min(min_c, c)
                max_c = max(max_c, c)

        if max_f == -1:
            return 0, filas - 1, 0, cols - 1

        return (
            max(0, min_f - 1),
            min(filas - 1, max_f + 1),
            max(0, min_c - 1),
            min(cols - 1, max_c + 1),
        )

    def escribir_cuadricula(self, documento, cuadricula, solucion, palabras=None):
        min_f, max_f, min_c, max_c = self._rango_util(cuadricula, palabras)
        num_filas = max_f - min_f + 1
        num_cols = max_c - min_c + 1
        numeros_celda = self._mapa_numeros(palabras)

        tam_celda = Cm(0.65)
        tabla = documento.add_table(rows=num_filas, cols=num_cols)
        tabla.alignment = WD_TABLE_ALIGNMENT.CENTER
        tabla.autofit = False
        self.aplicar_bordes_tabla(tabla)

        for idx_f, f in enumerate(range(min_f, max_f + 1)):
            fila_tabla = tabla.rows[idx_f]
            fila_tabla.height = tam_celda
            for idx_c, c in enumerate(range(min_c, max_c + 1)):
                celda = fila_tabla.cells[idx_c]
                celda.width = tam_celda
                celda.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

                letra = cuadricula[f][c]
                numero = numeros_celda.get((f, c))
                p = celda.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)

                if letra == "#" and numero is None:
                    self.pintar_celda(celda, "2B2B2B")
                else:
                    self.pintar_celda(celda, "FFFFFF")
                    if solucion:
                        texto = f"{numero} {letra}" if numero is not None else letra
                        run = p.add_run(texto)
                        run.bold = True
                        run.font.size = Pt(9)
                    else:
                        if numero is not None:
                            run = p.add_run(str(numero))
                            run.bold = True
                            run.font.size = Pt(7)

    def _agregar_pistas(self, documento, pistas):
        if not pistas:
            return

        for titulo, clave in (
            ("Pistas horizontales", "horizontales"),
            ("Pistas verticales", "verticales"),
        ):
            items = pistas.get(clave, [])
            if not items:
                continue

            sub = documento.add_paragraph()
            sub.paragraph_format.space_before = Pt(8)
            sub.paragraph_format.space_after = Pt(2)
            r_sub = sub.add_run(titulo)
            r_sub.bold = True
            r_sub.font.size = Pt(11)

            for item in items:
                linea = documento.add_paragraph()
                linea.paragraph_format.space_before = Pt(0)
                linea.paragraph_format.space_after = Pt(2)
                r = linea.add_run(f"{item['numero']}. {item['definicion']}")
                r.font.size = Pt(10)

    def generar_documento(self, resultado, ruta_salida):
        ruta = Path(ruta_salida)
        ruta.parent.mkdir(parents=True, exist_ok=True)

        cuadricula = resultado["cuadricula"]
        palabras = resultado.get("palabras", [])
        pistas = resultado.get("pistas", {})

        doc = Document()
        for seccion in doc.sections:
            seccion.top_margin = Cm(1.5)
            seccion.bottom_margin = Cm(1.5)
            seccion.left_margin = Cm(1.5)
            seccion.right_margin = Cm(1.5)

        # Página 1: Actividad
        titulo = doc.add_paragraph()
        titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_tit = titulo.add_run("Crucigrama - Página de actividad")
        r_tit.bold = True
        r_tit.font.size = Pt(15)

        datos = doc.add_paragraph()
        datos.add_run("Nombre: __________________________    Fecha: ___________________________").font.size = Pt(10)

        self.escribir_cuadricula(doc, cuadricula, solucion=False, palabras=palabras)
        self._agregar_pistas(doc, pistas)

        # Página 2: Solución
        doc.add_page_break()

        titulo_sol = doc.add_paragraph()
        titulo_sol.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_sol = titulo_sol.add_run("Crucigrama resuelto")
        r_sol.bold = True
        r_sol.font.size = Pt(15)

        self.escribir_cuadricula(doc, cuadricula, solucion=True, palabras=palabras)

        doc.save(str(ruta))
        logger.info("Documento Word generado correctamente: %s", ruta)