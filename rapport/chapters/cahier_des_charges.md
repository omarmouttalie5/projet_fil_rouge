## Cahier des charges

### Objectifs fonctionnels

Le produit doit permettre la publication et la découverte des campagnes, leur organisation par catégorie, la contribution sous forme de don ou de contrepartie, ainsi que le suivi de la progression du financement. L'accès aux actions liées au compte doit être réservé aux utilisateurs authentifiés lorsque les fonctionnalités correspondantes seront implémentées.

### Périmètre réalisé au Sprint 0

Le Sprint 0 comprend la note de cadrage, la vision produit, le Product Backlog, la carte d'empathie, les personas, le user flow, l'UI kit et une maquette HTML responsive. La maquette présente un catalogue d'exemple, une recherche, des filtres, un tri, une vue détaillée de campagne et un aperçu de contribution. Elle ne prend aucun paiement réel.

Les livrables techniques vérifiés comprennent l'initialisation du dépôt, le socle Laravel documenté, la configuration des bases de développement et de test, la route `/hello`, le test `HelloWorldTest.php` et la revue Sprint 0. Ces éléments doivent être interprétés selon les preuves présentes dans le dépôt.

### Périmètre Must Have prévu

- Parcourir les projets et filtrer par catégorie ;
- consulter les détails d'un projet, son objectif et ses contreparties ;
- créer un compte, se connecter et se déconnecter ;
- effectuer une contribution et mettre automatiquement à jour le montant collecté.

Ces fonctionnalités constituent les priorités du Sprint 1 et du Sprint 2. Elles restent à implémenter.

### Périmètre Should Have

- Permettre au porteur de projet de créer et modifier une campagne ;
- gérer les contreparties associées à un projet ;
- permettre à l'administrateur de gérer les catégories ;
- permettre l'approbation ou la modération des projets.

### Périmètre Could Have

- Ajouter une recherche améliorée ;
- proposer des campagnes mises en avant ;
- enrichir l'historique des contributions ;
- proposer des notifications ou des mises à jour de campagnes.

Ces possibilités ne sont pas confirmées comme fonctionnalités livrées au Sprint 0.

### Périmètre Won't Have initial

- Paiement bancaire réel ;
- intégration d'un fournisseur externe de paiement ;
- messagerie temps réel ;
- application mobile native ;
- communication en temps réel avancée ;
- analyses automatisées supplémentaires.

### Contraintes techniques vérifiables

Le choix documentaire du projet prévoit PHP avec Laravel selon une architecture MVC, MySQL, HTML5, Tailwind CSS, JavaScript, Blade ou une vue serveur, Alpine.js, Vite et PHPUnit ou Pest. XAMPP est retenu comme environnement local Windows.

La maquette actuelle est indépendante du backend : elle utilise HTML, Tailwind CSS chargé côté navigateur et JavaScript pour ses interactions d'exemple.
