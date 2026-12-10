
from agentes.agente_analisis import AgenteAnalisis

agente = AgenteAnalisis()

texto = """
La inteligencia artificial permite desarrollar sistemas
capaces de analizar información y resolver problemas.
Los sistemas informáticos utilizan algoritmos y datos
para realizar diferentes tareas.
"""

resultado = agente.analizar(texto)

print("\n===== RESUMEN =====")
print(resultado["resumen"])

print("\n===== CONCEPTOS =====")

for concepto in resultado["conceptos"]:
    print("-", concepto)
