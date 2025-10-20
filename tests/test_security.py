import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.api_client import call_hf

# Exemple de code vulnérable
code = '''
import os
user_input = input("Entrez une commande : ")
os.system(user_input)
'''

prompt = f"""[INST] Tu es un expert en sécurité logicielle. Analyse le code Python suivant. Recherche :
- Injection de commandes (ex: os.system, subprocess avec entrée non filtrée)
- Fuites de données sensibles (ex: print de mots de passe, logs non masqués)
- Mauvaise gestion de secrets (ex: clés en dur dans le code)
- Autres vulnérabilités courantes (ex: désérialisation non sécurisée)

Ne donne que le rapport d’analyse, sans code supplémentaire.

Code :
{code}

Rapport : [/INST]"""

result = call_hf(prompt)
print("🔒 Analyse de sécurité :\n", result)