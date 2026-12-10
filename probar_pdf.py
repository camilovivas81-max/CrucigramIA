
from agentes.agente_analizador import AgenteAnalizador

analizador = AgenteAnalizador()

ruta = input("Escribe la ruta del archivo PDF: ")

texto = analizador.extraer_texto_pdf(ruta)

if texto:
    print("\n===== TEXTO EXTRAÍDO =====")
    print(texto)
    print("\nPDF leído correctamente.")
else:
    print("No se pudo leer el PDF.")
