
from agentes.agente_conceptos import AgenteConceptos

agente = AgenteConceptos()

palabras = [
    "sistemas",
    "inteligencia",
    "artificial",
    "algoritmos",
    "datos",
    "informacion",
    "programacion",
    "computador",
    "software",
    "hardware"
]

resultado = agente.seleccionar_conceptos(
    palabras,
    "medio"
)

print("\n===== CONCEPTOS SELECCIONADOS =====")

for concepto in resultado:

    print("\nPalabra:", concepto["palabra"])
    print("Definición:", concepto["definicion"])
    print("Dificultad:", concepto["dificultad"])
