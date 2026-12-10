
from generador.generador_crucigramas import GeneradorCrucigramas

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

print("\n===== CRUCIGRAMA =====\n")

generador.mostrar()

print("\n===== PALABRAS COLOCADAS =====")

for palabra in resultado["palabras"]:
    print(palabra)
print("\n===== PISTAS HORIZONTALES =====")

for pista in resultado["pistas"]["horizontales"]:
    print(f'{pista["numero"]}. {pista["definicion"]}')

print("\n===== PISTAS VERTICALES =====")

for pista in resultado["pistas"]["verticales"]:
    print(f'{pista["numero"]}. {pista["definicion"]}')