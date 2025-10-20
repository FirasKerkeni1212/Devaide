# 🛠️ DevAide – Assistant IA pour développeurs

## 🎯 Objectif
Générer du code, des tests unitaires, et analyser les bugs via une API d’IA.

## 📌 Fonctionnalités
- Génération de code Python à partir de descriptions
- Génération automatique de tests unitaires (Pytest, AAA)
- Détection de bugs (ex: division par zéro, injection SQL)
- Suggestions de refactoring (PEP8, DRY)

## 🛠️ Technologies
- **Langage** : Python
- **API IA** : OpenAI (`gpt-3.5-turbo`) ou Hugging Face
- **Interface** : Streamlit
- **Tests** : Pytest

## ▶️ Installation
1. `git clone https://github.com/votre-groupe/devaide.git`
2. `cd devaide`
3. `pip install -r requirements.txt`
4. Copier `.env.example` en `.env` et y mettre votre clé API
5. `streamlit run src/main.py`

## 📂 Prompts
Voir le dossier `/prompts/` :
- `generate_code.txt` → Chap. 3
- `generate_tests.txt` → Chap. 5 (**3 pts**)
- `detect_bugs.txt` → Chap. 6 (**2,5 pts**)

Chaque prompt suit les bonnes pratiques du **Chapitre 2** :
- Rôle explicite
- Contexte fourni
- Exemples implicites
- Format de sortie contrôlé

## 🎥 Démo
Voir `demo/devaide_demo.mp4`