import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.api_client import call_hf

code = '''
import math

def unused_function():
    return "Je ne sers à rien"

def helper():
    return 42

def main():
    x = 10
    y = helper()
    print("Résultat :", y)

# Fin du script
'''

prompt = f"""[INST] Tu es un ingénieur logiciel expérimenté. Identifie dans ce script :
- Fonctions définies mais jamais appelées
- Variables ou imports inutilisés
- Blocs de code inaccessibles (ex: après un return ou dans un if False)

Note : Tu ne fais pas d’analyse statique réelle, mais tu repères les cas évidents.

Ne donne que la liste des éléments suspects, sans code supplémentaire.

Code :
{code}

Code mort détecté : [/INST]"""

result = call_hf(prompt)
print("💀 Code mort détecté :\n", result)