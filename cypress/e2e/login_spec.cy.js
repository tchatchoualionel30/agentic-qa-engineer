describe('Test Connexion User Story', () => {
  it('Doit connecter un utilisateur avec les bons identifiants', () => {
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
  });
});