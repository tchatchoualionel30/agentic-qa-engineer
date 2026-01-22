import os
import re
from bs4 import BeautifulSoup
from openai import OpenAI

# --- CONFIGURATION ---
# Si vous avez une clé, mettez-la ici. Sinon, laissez None pour le mode SIMULATION.
API_KEY = None 
# API_KEY = "sk-..." 

def analyser_structure_page(fichier_html):
    """
    C'est la brique 'GraphRAG'.
    Au lieu de laisser l'IA deviner, on scanne la page pour trouver les vrais IDs.
    """
    with open(fichier_html, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'html.parser')
    
    # On extrait les formulaires et les champs
    elements_trouves = []
    inputs = soup.find_all(['input', 'button'])
    
    print(f"🔍 [Agent] Analyse du DOM de {fichier_html}...")
    for tag in inputs:
        info = {
            'tag': tag.name,
            'id': tag.get('id'),
            'type': tag.get('type'),
            'name': tag.get('name')
        }
        elements_trouves.append(str(info))
        print(f"   -> Trouvé : {info}")
    
    return "\n".join(elements_trouves)

def generer_test_cypress(user_story, contexte_technique):
    """
    C'est la brique 'Agentic Generation'.
    On combine la demande métier (User Story) avec la réalité technique (Contexte).
    """
    prompt = f"""
    ROLE: Tu es un ingénieur QA expert en Cypress.
    TACHE: Écris un test Cypress complet pour la User Story suivante.
    
    USER STORY: "{user_story}"
    
    CONTEXTE TECHNIQUE (DOM RÉEL):
    {contexte_technique}
    
    RÈGLES:
    1. Utilise UNIQUEMENT les IDs fournis dans le contexte (ex: user_id_x99).
    2. Le test doit visiter 'index.html'.
    3. Ne mets pas de commentaires explicatifs, juste le code JavaScript.
    """

    print("\n [Agent] Génération du code de test...")

    # MODE SIMULATION (Si pas de clé API)
    if not API_KEY:
        print(" Mode SIMULATION activé (Pas d'appel API réel)")
        # On simule une réponse parfaite d'une IA
        return f"""
describe('Test Connexion User Story', () => {{
  it('Doit connecter un utilisateur avec les bons identifiants', () => {{
    // 1. Ouvrir la page (User Story)
    cy.visit('index.html');

    // 2. Remplir le formulaire en utilisant les IDs détectés dans le contexte
    // L'IA a "lu" que l'ID n'est pas 'username' mais 'user_id_x99'
    cy.get('#user_id_x99').type('admin');
    cy.get('#pwd_secure_123').type('supersecret');

    // 3. Valider l'action
    cy.get('#btn-login-action').click();

    // 4. Vérifier le résultat
    cy.get('#msg-success').should('be.visible');
    cy.get('#msg-error').should('not.be.visible');
  }});
}});
"""

    # MODE RÉEL (Si clé API présente)
    client = OpenAI(api_key=API_KEY)
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "Tu es un générateur de code Cypress strict."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

# --- MAIN ---
if __name__ == "__main__":
    # 1. La demande métier (Comme dans un ticket Jira)
    user_story = "En tant qu'admin, je veux me connecter avec le login 'admin' et le mdp 'supersecret' pour accéder au dashboard."
    
    # 2. Extraction du contexte (GraphRAG)
    contexte = analyser_structure_page("index.html")
    
    # 3. Génération du code
    code_cypress = generer_test_cypress(user_story, contexte)
    
    # 4. Nettoyage et Écriture du fichier
    # On enlève les balises markdown si l'IA en a mis
    code_propre = code_cypress.replace("```javascript", "").replace("```", "").strip()
    
    output_path = "cypress/e2e/login_spec.cy.js"
    with open(output_path, "w", encoding='utf-8') as f:
        f.write(code_propre)
        
    print(f"\n [Succès] Test généré dans : {output_path}")
    print(" Lancez 'npx cypress open' pour le voir tourner !")