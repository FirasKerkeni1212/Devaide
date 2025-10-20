import streamlit as st
from src.api_client import call_hf
import os

def load_prompt(prompt_name: str, placeholder: str = "{code}", replacement: str = "") -> str:
    """Charge un prompt et remplace un placeholder par une valeur."""
    try:
        path = f"prompts/{prompt_name}.txt"
        if not os.path.exists(path):
            st.error(f"❌ Fichier manquant : {path}")
            return ""
        
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
            return content.replace(placeholder, replacement)
    except Exception as e:
        st.error(f"❌ Erreur lors du chargement du prompt: {str(e)}")
        return ""

st.set_page_config(page_title="DevAide – IA for Software Engineering", layout="wide")
st.title("🛠️ DevAide – Assistant IA pour développeurs")

# Onglets : Génération de code vs Analyse de code existant
tab1, tab2 = st.tabs(["📝 Générer du code", "🔍 Analyser du code existant"])

# === Onglet 1 : Génération de code à partir d'une description ===
with tab1:
    st.subheader("Génération de code")
    desc = st.text_input(
        "Décrivez la fonction souhaitée en français :",
        "Fonction qui valide si une chaîne est un email au format simple"
    )
    
    if st.button("Générer le code", key="gen_code_btn"):
        if not desc.strip():
            st.warning("Veuillez entrer une description.")
        else:
            with st.spinner("Génération du code en cours..."):
                prompt = load_prompt("generate_code", "{description}", desc)
                if prompt:
                    try:
                        code_output = call_hf(prompt)
                        st.subheader("💻 Code généré")
                        st.code(code_output, language="python")
                        st.success("✅ Code généré avec succès!")
                    except Exception as e:
                        st.error(f"❌ Erreur API : {str(e)}")
                        st.info("💡 Conseil: Vérifiez qu’Ollama est lancé et que le modèle est chargé.")

# === Onglet 2 : Analyse de code existant ===
with tab2:
    st.subheader("Analyse de code existant")
    code_input = st.text_area("Collez votre code Python ici :", height=200, key="code_input")
    
    # Première rangée d'options
    col1, col2, col3 = st.columns(3)
    with col1:
        gen_tests = st.checkbox("Générer des tests", value=True)
    with col2:
        detect_bugs = st.checkbox("Détecter les bugs", value=True)
    with col3:
        explain_code_opt = st.checkbox("Explication pédagogique", value=False)
    
    # Deuxième rangée d'options (nouvelles fonctionnalités)
    col4, col5, col6 = st.columns(3)
    with col4:
        security_check = st.checkbox("Analyse de sécurité", value=False)
    with col5:
        complexity_check = st.checkbox("Complexité", value=False)
    with col6:
        dead_code_check = st.checkbox("Code mort", value=False)

    if st.button("Analyser", key="analyze_btn"):
        if not code_input.strip():
            st.warning("Veuillez coller du code Python.")
        else:
            with st.spinner("Analyse en cours..."):
                results = {}
                
                # Génération des tests
                if gen_tests:
                    test_prompt = load_prompt("generate_tests", "{code}", code_input)
                    if test_prompt:
                        try:
                            tests = call_hf(test_prompt)
                            results["tests"] = tests
                        except Exception as e:
                            st.error(f"❌ Erreur lors de la génération des tests: {str(e)}")
                
                # Détection des bugs
                if detect_bugs:
                    bug_prompt = load_prompt("detect_bugs", "{code}", code_input)
                    if bug_prompt:
                        try:
                            feedback = call_hf(bug_prompt)
                            results["bugs"] = feedback
                        except Exception as e:
                            st.error(f"❌ Erreur lors de la détection des bugs: {str(e)}")
                
                # 🔒 Analyse de sécurité
                if security_check:
                    sec_prompt = load_prompt("security_analysis", "{code}", code_input)
                    if sec_prompt:
                        try:
                            sec_report = call_hf(sec_prompt)
                            results["security"] = sec_report
                        except Exception as e:
                            st.error(f"❌ Erreur lors de l’analyse de sécurité: {str(e)}")

                # 📊 Estimation de complexité
                if complexity_check:
                    comp_prompt = load_prompt("complexity_analysis", "{code}", code_input)
                    if comp_prompt:
                        try:
                            complexity = call_hf(comp_prompt)
                            results["complexity"] = complexity
                        except Exception as e:
                            st.error(f"❌ Erreur lors de l’estimation de la complexité: {str(e)}")

                # 💀 Détection de code mort
                if dead_code_check:
                    dead_prompt = load_prompt("dead_code_detection", "{code}", code_input)
                    if dead_prompt:
                        try:
                            dead_code = call_hf(dead_prompt)
                            results["dead_code"] = dead_code
                        except Exception as e:
                            st.error(f"❌ Erreur lors de la détection de code mort: {str(e)}")

                # 📚 Explication pédagogique (optionnelle dans l’analyse)
                if explain_code_opt:
                    explain_prompt = load_prompt("explain_code", "{code}", code_input)
                    if explain_prompt:
                        try:
                            explanation = call_hf(explain_prompt)
                            results["explanation"] = explanation
                        except Exception as e:
                            st.error(f"❌ Erreur lors de l’explication du code: {str(e)}")
                
                # Affichage des résultats
                if results:
                    st.success("✅ Analyse terminée!")
                    
                    if "tests" in results:
                        st.subheader("🧪 Tests unitaires générés")
                        st.code(results["tests"], language="python")
                        st.download_button(
                            label="📥 Télécharger les tests en .py",
                            data=results["tests"],
                            file_name="generated_tests.py",
                            mime="text/x-python"
                        )
                    
                    if "bugs" in results:
                        st.subheader("🐞 Analyse & Suggestions")
                        st.write(results["bugs"])

                    if "security" in results:
                        st.subheader("🔒 Analyse de sécurité")
                        st.write(results["security"])

                    if "complexity" in results:
                        st.subheader("📊 Complexité estimée")
                        st.write(results["complexity"])

                    if "dead_code" in results:
                        st.subheader("💀 Code mort détecté")
                        st.write(results["dead_code"])

                    if "explanation" in results:
                        st.subheader("📚 Explication pédagogique")
                        st.write(results["explanation"])
    
    # 🔥 SECTION VALEURS AJOUTÉES
    st.markdown("---")
    st.subheader("✨ Valeurs ajoutées")
    st.write("- **Mode pédagogique** : explication simple du code généré")
    st.write("- **Export des tests** : télécharger les tests en fichier `.py`")
    st.write("- **Analyse de sécurité** : détection de command injection, fuites, secrets en clair")
    st.write("- **Qualité du code** : estimation de complexité et repérage de code mort")
    st.write("- **Support multi-langues** : génère du code en Python, JavaScript, etc.")
    
    # Ancien bouton explicatif (optionnel, redondant mais conservé pour UX)
    st.markdown("---")
    if st.button("Expliquer le code (manuel)", key="explain_btn_manual"):
        if not code_input.strip():
            st.warning("Veuillez coller du code Python.")
        else:
            explain_prompt = load_prompt("explain_code", "{code}", code_input)
            try:
                explanation = call_hf(explain_prompt)
                st.subheader("📚 Explication pédagogique")
                st.write(explanation)
            except Exception as e:
                st.error(f"❌ Erreur : {str(e)}")

# 💡 Section d'aide
st.markdown("---")
st.subheader("ℹ️ Aide")
st.write("Pour utiliser ce projet :")
st.write("1. Installez Ollama : [https://ollama.com/](https://ollama.com/)")
st.write("2. Téléchargez un modèle : `ollama pull codellama` (ou `mistral`, `phi3`)")
st.write("3. Lancez l'application : `streamlit run src/main.py`")