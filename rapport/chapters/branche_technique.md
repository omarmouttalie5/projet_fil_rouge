## Branche technique

### Stack technologique

Les choix documentaires sont les suivants :

- PHP et Laravel pour le backend cible ;
- architecture MVC ;
- MySQL pour les données ;
- Blade ou vues serveur ;
- HTML5, Tailwind CSS et JavaScript pour le frontend ;
- Alpine.js comme option d'interactivité ;
- Vite pour les ressources frontend ;
- PHPUnit ou Pest pour les tests ;
- API JSON dans l'architecture cible ;
- XAMPP comme environnement local Windows ;
- NativePHP uniquement comme option à étudier pour Android.

Ces technologies appartiennent au cadrage technique ou au backlog. Elles ne doivent pas toutes être présentées comme intégrées au Sprint 0. La maquette actuellement disponible est une page HTML/CSS/JavaScript sans intégration Laravel réalisée.

### Architecture logicielle

L'architecture cible suit une séparation MVC et peut être organisée en couches contrôleur, service, modèle ou repository, puis base de données. Les contrôleurs réceptionnent les requêtes, les services portent les règles métier, les modèles représentent les entités et les repositories ou accès Eloquent assurent la persistance.

Le frontend doit envoyer les requêtes vers les routes Laravel et peut recevoir des données JSON pour certains échanges d'interface. La base MySQL centralise les projets, catégories, utilisateurs, contreparties et contributions.

Cette architecture est une cible documentaire du projet. Elle ne décrit pas les tables ou contrôleurs déjà créés dans l'application actuelle du dépôt.

### Prototype et modèle conceptuel

La maquette interactive constitue un prototype. Elle contient des données d'exemple et simule les principaux parcours de découverte et de contribution. Les classes **Contributor**, **ProjectCategory**, **Project** et **RewardDonation** représentent un modèle conceptuel destiné aux sprints suivants.

Ces entités ne sont pas présentées comme déjà implémentées dans MySQL ou sous forme de modèles Laravel.
