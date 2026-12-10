
import logging
from pathlib import Path

from configuracion_logging import configurar_logging

from agentes.agente_analizador import AgenteAnalizador
from agentes.agente_transcriptor import AgenteTranscriptor
from agentes.agente_analisis import AgenteAnalisis
from agentes.agente_conceptos import AgenteConceptos
from generador.generador_crucigramas import GeneradorCrucigramas
from agentes.agente_word import AgenteWord


def main():

    configurar_logging()

    logging.info("Iniciando menú principal.")

    print("====================================")
    print("          SISTEMA CRUCIGRAMIA")
    print("====================================")

    print("\n1. Analizar archivo PDF")
    print("2. Analizar archivo de audio")

    opcion = input("\nSelecciona una opción: ").strip()

    if opcion not in ("1", "2"):
        print("Opción no válida.")
        logging.warning("El usuario seleccionó una opción incorrecta.")
        return

    if opcion == "1":
        ruta = input("\nRuta del archivo PDF: ").strip()
        extension = ".pdf"
    else:
        ruta = input("\nRuta del archivo de audio: ").strip()
        extension = (".mp3", ".wav", ".m4a", ".ogg", ".flac")

    # VALIDAR ARCHIVO

    archivo = Path(ruta)

    if not ruta or not archivo.is_file():
        print("Error: el archivo no existe o la ruta no es válida.")
        logging.error("Archivo inexistente o ruta inválida: %s", ruta)
        return

    if archivo.suffix.lower() not in (
        (extension,) if isinstance(extension, str) else extension
    ):
        print("Error: el formato del archivo no es válido.")
        logging.error("Formato de archivo incorrecto: %s", archivo.suffix)
        return

    if archivo.stat().st_size == 0:
        print("Error: el archivo está vacío.")
        logging.error("Se intentó procesar un archivo vacío: %s", ruta)
        return

    # AGENTE 1: EXTRAER CONTENIDO

    try:
        logging.info("Iniciando extracción del contenido.")

        if opcion == "1":
            agente = AgenteAnalizador()
            texto = agente.extraer_texto_pdf(ruta)
        else:
            agente = AgenteTranscriptor()
            texto = agente.transcribir_audio(ruta)

        if not texto or not texto.strip():
            print("No fue posible obtener contenido del archivo.")
            logging.warning("El archivo no produjo contenido.")
            return

        logging.info("Contenido obtenido correctamente.")

        # AGENTE 2: ANALIZAR CONTENIDO

        print("\nAnalizando contenido...")
        logging.info("Iniciando análisis del contenido.")

        analizador = AgenteAnalisis()
        resultado_analisis = analizador.analizar(texto)

        if not resultado_analisis:
            raise ValueError("El análisis no produjo resultados.")

        resumen = resultado_analisis.get("resumen", "")
        texto_conceptos = resultado_analisis.get("conceptos", "")

        print("\n===== RESUMEN =====")
        print(resumen)

        if not texto_conceptos:
            raise ValueError("No se encontraron conceptos para analizar.")

        # AGENTE 3: SELECCIONAR CONCEPTOS

        print("\nSelecciona la dificultad:")
        print("1. Fácil")
        print("2. Medio")
        print("3. Difícil")

        opcion_dificultad = input("Opción: ").strip()

        dificultades = {
            "1": 1,
            "2": 2,
            "3": 3
        }

        dificultad = dificultades.get(opcion_dificultad)

        if dificultad is None:
            print("Dificultad no válida.")
            logging.warning("Se seleccionó una dificultad incorrecta.")
            return

        constructor = AgenteConceptos()

        if isinstance(texto_conceptos, list):
            texto_conceptos = " ".join(str(item) for item in texto_conceptos)

        elif not isinstance(texto_conceptos, str):
            texto_conceptos = str(texto_conceptos)

        conceptos = constructor.seleccionar_conceptos(
            texto_conceptos,
            dificultad
        )


        if not conceptos:
            print("No se encontraron conceptos disponibles.")
            logging.warning("No se encontraron conceptos.")
            return

        print("\n===== CONCEPTOS SELECCIONADOS =====")

        for concepto in conceptos:
            print("-", concepto["palabra"])

        logging.info("Se seleccionaron %s conceptos.", len(conceptos))

        # AGENTE 4: GENERAR CRUCIGRAMA

        generador = GeneradorCrucigramas()
        resultado = generador.generar(conceptos)

        if not resultado["palabras"]:
            raise ValueError("No fue posible generar el crucigrama.")

        print("\n===== CRUCIGRAMA GENERADO =====")
        generador.mostrar()

        logging.info("Crucigrama generado correctamente.")

        # AGENTE 5: GENERAR DOCUMENTO WORD

        agente_word = AgenteWord()
        ruta_salida = "documentos/crucigrama.docx"

        agente_word.generar_documento(
            resultado,
            ruta_salida
        )

        print("\n====================================")
        print("CRUCIGRAMA GENERADO CORRECTAMENTE")
        print("Archivo:", ruta_salida)
        print("====================================")

        logging.info("Documento Word generado: %s", ruta_salida)

    except Exception as error:
        print("\nOcurrió un error durante el procesamiento.")
        print("Detalle:", error)

        logging.exception("Error durante la ejecución de CrucigramIA.")

    finally:
        logging.info("Finalizó el proceso.")


if __name__ == "__main__":
    main()
