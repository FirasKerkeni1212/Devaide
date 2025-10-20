from src.api_client import call_hf

prompt = "[INST] Écris une fonction Python qui retourne le carré d'un nombre. [/INST]"
result = call_hf(prompt)
print(result)