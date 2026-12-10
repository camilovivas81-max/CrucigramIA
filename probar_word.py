
from generador.generador_crucigramas import GeneradorCrucigramas
from agentes.agente_word import AgenteWord

conceptos = [
    {"palabra": "sistemas", "definicion": "Elementos relacionados."},
    {"palabra": "inteligencia", "definicion": "Capacidad de aprender."},
    {"palabra": "artificial", "definicion": "Creado por máquinas."},
    {"palabra": "algoritmos", "definicion": "Pasos para resolver problemas."},
    {"palabra": "datos", "definicion": "Información procesable."},
    {"palabra": "software", "definicion": "Programas de un computador."}
]

generador = GeneradorCrucigramas()
resultado = generador.generar(conceptos)

agente_word = AgenteWord()

agente_word.generar_documento(
    resultado,
    "documentos/crucigrama.docx"
)
