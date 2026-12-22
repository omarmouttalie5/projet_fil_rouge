## Conception

### Diagramme de classes

Le modèle cible contient les quatre entités principales définies dans les documents de cadrage.

```mermaid
classDiagram
    class Contributor {
        +int id
        +string name
        +string email
        +string passwordHash
        +string role
        +register()
        +login()
        +createProject()
        +contribute()
    }

    class ProjectCategory {
        +int id
        +string name
        +string slug
        +string description
        +getProjects()
    }

    class Project {
        +int id
        +int categoryId
        +int contributorId
        +string title
        +string summary
        +decimal goalAmount
        +decimal amountRaised
        +string status
        +date deadline
        +fundingProgress()
        +isFunded()
    }

    class RewardDonation {
        +int id
        +int projectId
        +int contributorId
        +string title
        +decimal minimumAmount
        +int availableQuantity
        +date contributionDate
        +validateContribution()
    }

    Contributor "1" --> "0..*" Project : creates
    ProjectCategory "1" --> "0..*" Project : classifies
    Project "1" --> "0..*" RewardDonation : offers
    Contributor "1" --> "0..*" RewardDonation : makes
```

Ce diagramme décrit le modèle conceptuel du Sprint 0. Il ne prouve pas que les tables et relations correspondantes sont déjà créées dans MySQL.

Le diagramme source du dépôt conserve les noms français des entités : `Contributeur`, `CategorieDeProjet`, `Projet` et `ContrepartieDon`. Les noms anglais ci-dessus peuvent être utilisés lors de la conception technique, mais les conventions Laravel et les migrations devront être définies avec cohérence.

### Maquettes

La maquette est située dans `docs/maquettes/index.html`. Elle utilise une interface sombre, des cartes de projets, des badges de catégorie, des barres de progression et des composants arrondis. L'UI kit associe ce langage visuel à des couleurs bleu foncé, bleu vif et bleu clair.

Les interactions réalisées sont :

- recherche d'un projet par titre ou ville ;
- filtrage par catégorie ;
- tri des campagnes ;
- affichage du nombre de résultats ;
- ouverture des détails dans un panneau ;
- sélection d'une contrepartie ;
- saisie d'un montant de donation ;
- affichage d'un aperçu de contribution ;
- activation du menu mobile ;
- changement du thème clair ou sombre ;
- réinitialisation de l'état vide.

Ces interactions ont été vérifiées dans le navigateur sous forme de prototype. Elles ne représentent pas des tests utilisateurs ni des transactions réelles.

Les campagnes, montants, noms de ville et contreparties visibles sont des données d'exemple. L'emplacement principal de la maquette est confirmé dans le dépôt.

### Parcours de conception

Le parcours principal commence sur le catalogue, puis poursuit avec le filtre, la sélection d'un projet, la consultation des détails, le choix d'une contrepartie ou d'un don, puis l'authentification avant confirmation. L'historique personnel constitue une étape prévue dans les sprints suivants.
