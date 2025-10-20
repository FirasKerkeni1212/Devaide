import requests
import logging
from typing import Optional

# Configuration du logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# URL locale d'Ollama
OLLAMA_API_URL = "http://localhost:11434/api/generate"

# Modèle recommandé pour le code
DEFAULT_MODEL = "codellama"  # ou "mistral", "phi3"

def call_ollama(prompt: str, model: str = DEFAULT_MODEL, timeout: int = 900) -> str:
    """
    Appelle l'API locale d'Ollama pour générer une réponse.
    """
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2,
            "num_ctx": 4096,
        }
    }

    try:
        logger.info(f"Appel à Ollama avec le modèle '{model}'...")
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=timeout)
        response.raise_for_status()

        result = response.json()
        generated_text = result.get("response", "").strip()

        if not generated_text:
            raise ValueError("Ollama a renvoyé une réponse vide.")

        logger.info("Réponse reçue avec succès.")
        return generated_text

    except requests.exceptions.ConnectionError:
        raise Exception("❌ Impossible de se connecter à Ollama. Vérifiez qu’Ollama est lancé en arrière-plan.")
    except requests.exceptions.Timeout:
        raise Exception(f"❌ Délai d’attente dépassé ({timeout}s).")
    except Exception as e:
        raise Exception(f"❌ Erreur inattendue avec Ollama : {e}")


# Alias pour compatibilité avec le reste du code
def call_hf(prompt: str) -> str:
    return call_ollama(prompt)