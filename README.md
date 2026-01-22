#  Autonomous AI QA Engineer (Agentic Testing PoC)

##  Résumé 
Ce projet est une preuve de concept (PoC) démontrant l'utilisation de l'**IA Générative (GenAI)** pour automatiser l'écriture de tests fonctionnels (E2E).

Contrairement à une génération de code naïve (qui invente souvent des sélecteurs CSS invalides), cet agent utilise une approche **GraphRAG-Light** : il analyse d'abord le DOM (Document Object Model) de l'application cible pour extraire le contexte technique réel avant de générer le test.


##  Architecture Technique

* **Cerveau (Agent):** Python + BeautifulSoup (Analyse du Context) + OpenAI API (Simulation).
* **Exécution (Runner):** Cypress (Framework de test E2E standard du marché).
* **Cible (SUT):** Application Web locale avec IDs dynamiques/complexes pour piéger les IA classiques.

##  Fonctionnement du Workflow Agentique

1.  **Context Retrieval (GraphRAG):**
    * L'agent scanne le fichier `index.html`.
    * Il identifie les nœuds critiques : `<input id="user_id_x99">`.
    * *Pourquoi ?* Pour éviter les hallucinations courantes des LLMs qui inventent `id="login"`.

2.  **Code Generation:**
    * L'agent combine la User Story ("Je veux me connecter") avec le contexte technique extrait.
    * Il produit un script `login_spec.cy.js` syntaxiquement parfait.

3.  **Validation:**
    * Le test est exécuté automatiquement par Cypress.

##  Comment tester ce projet

```bash
# 1. Cloner le repo
git clone [https://github.com/tchatchoualionel30/agentic-qa-project.git](https://github.com/tchatchoualionel30/agentic-qa-project.git)
cd agentic-qa-project

# 2. Installer le Runner (Node.js)
npm install

# 3. Installer l'Agent (Python)
# (Optionnel : créer un venv avant)
pip install beautifulsoup4 openai python-dotenv

# 4. Lancer la génération
python agent_qa.py
# -> Cela va créer le fichier cypress/e2e/login_spec.cy.js

# 5. Voir le résultat
npx cypress open
