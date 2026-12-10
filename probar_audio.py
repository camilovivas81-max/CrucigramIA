
from agentes.agente_transcriptor import AgenteTranscriptor

transcriptor = AgenteTranscriptor()

ruta = input("Escribe la ruta del archivo MP3,M4A: ")

texto = transcriptor.transcribir_audio(ruta)

if texto:
    print("\n===== TRANSCRIPCIÓN =====")
    print(texto)
    print("\nAudio transcrito correctamente.")
else:
    print("No se pudo transcribir el audio.")
