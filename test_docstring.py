from src.api_client import call_hf

prompt = "[INST] Tu es un développeur Python senior. Génère une docstring au format Google pour cette fonction. \n\ndef divide(a, b):\n    return a / b\n[/INST]"
docstring = call_hf(prompt)
print("📝 Docstring :\n", docstring)