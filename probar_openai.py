
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

try:
    cliente = OpenAI()

    respuesta = cliente.responses.create(
        model="gpt-5.5",
        input="Responde únicamente: Conexión exitosa con CrucigramIA."
    )

    print(respuesta.output_text)

except Exception as error:
    print("Error al conectar con OpenAI:")
    print(error)
