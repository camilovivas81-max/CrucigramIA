
from agentes.agente_analizador import AgenteAnalizador
from agentes.agente_transcriptor import AgenteTranscriptor
from agentes.agente_analisis import AgenteAnalisis
from agentes.agente_conceptos import AgenteConceptos
from generador.generador_crucigramas import GeneradorCrucigramas
from agentes.agente_word import AgenteWord


def main():

    print("====================================")
    print("          SISTEMA CRUCIGRAMIA")
    print("====================================")

    print("\n1. Analizar archivo PDF")
    print("2. Analizar archivo de audio")

    opcion = input("\nSelecciona una opción: ")

    texto = None

    # AGENTE 1: EXTRAER CONTENIDO

    if opcion == "1":

        ruta = input("\nRuta del archivo PDF: ")

        agente = AgenteAnalizador()
        texto = agente.extraer_texto_pdf(ruta)

    elif opcion == "2":

        ruta = input("\nRuta del archivo de audio: ")

        agente = AgenteTranscriptor()
        texto = agente.transcribir_audio(ruta)

    else:
        print("Opción no válida.")
        return

    if not texto:
        print("No fue posible obtener el contenido.")
        return

    # AGENTE 2: ANALIZAR CONTENIDO

    print("\nAnalizando contenido...")

    analizador = AgenteAnalisis()
    resultado_analisis = analizador.analizar(texto)

    print("\n===== RESUMEN =====")
    print(resultado_analisis["resumen"])

    # AGENTE 3: CONSTRUIR CONCEPTOS

    print("\nSelecciona la dificultad:")
    print("1. Fácil")
    print("2. Medio")
    print("3. Difícil")

    opcion_dificultad = input("Opción: ")

    dificultades = {
        "1": "facil",
        "2": "medio",
        "3": "dificil"
    }

    dificultad = dificultades.get(opcion_dificultad)

    if not dificultad:
        print("Dificultad no válida.")
        return

    constructor = AgenteConceptos()

    conceptos = constructor.seleccionar_conceptos(
        resultado_analisis["conceptos"],
        dificultad
    )

    if not conceptos:
        print("No se encontraron conceptos disponibles.")
        return

    print("\n===== CONCEPTOS SELECCIONADOS =====")

    for concepto in conceptos:
        print("-", concepto["palabra"])

    # AGENTE 4: GENERAR CRUCIGRAMA

    generador = GeneradorCrucigramas()
    resultado = generador.generar(conceptos)

    print("\n===== CRUCIGRAMA GENERADO =====")
    generador.mostrar()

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


if __name__ == "__main__":
    main()
