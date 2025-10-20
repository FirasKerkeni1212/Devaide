import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.api_client import call_hf

code = '''
def process_data(data):
    if not data:
        return []
    result = []
    for item in data:
        if isinstance(item, dict):
            if "status" in item:
                if item["status"] == "active":
                    for sub in item.get("items", []):
                        if sub and len(sub) > 3:
                            if sub.isalpha():
                                result.append(sub.upper())
    return result
'''

prompt = f"""[INST] Tu es un développeur senior soucieux de la qualité logicielle. Estime la complexité cyclomatique de cette fonction ou de ce script :
- Réponds par "faible", "moyenne" ou "élevée"
- Explique brièvement pourquoi (ex: nombreux if/else, boucles imbriquées, récursion)

Ne donne que l’estimation et l’explication, sans code.

Code :
{code}

Complexité : [/INST]"""

result = call_hf(prompt)
print("📊 Complexité estimée :\n", result)