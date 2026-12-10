
import whisper
import os


class AgenteTranscriptor:

    def transcribir_audio(self, ruta_audio):

        try:
            # Ubicación de FFmpeg
            os.environ["PATH"] += os.pathsep + (
                r"C:\Users\KEVIN VIVAS\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
            )

            print("Cargando modelo de transcripción...")

            modelo = whisper.load_model("base")

            print("Transcribiendo audio...")

            resultado = modelo.transcribe(
                ruta_audio,
                language="es",
                fp16=False
            )

            texto = resultado["text"]

            if not texto.strip():
                raise ValueError("El audio no contiene voz reconocible.")

            return texto

        except Exception as error:
            print("Error al transcribir el audio:", error)
            return None
