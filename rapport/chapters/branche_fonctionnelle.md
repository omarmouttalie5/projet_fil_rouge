## Branche fonctionnelle

### Carte d'empathie

La carte d'empathie disponible dans le dépôt décrit principalement les situations suivantes.

- **Dits :** le contributeur apprécie les idées utiles et créatives, mais souhaite connaître précisément l'utilisation de son soutien.
- **Pensées :** il se demande si un projet est légitime et si son objectif sera atteint.
- **Actions :** il parcourt les réseaux sociaux, compare les contreparties et lit la description avant de contribuer.
- **Émotions :** il peut être enthousiaste face à une initiative intéressante tout en restant prudent sur sa fiabilité.
- **Douleurs :** interfaces chargées, manque de visibilité sur la progression et parcours de contribution trop long.
- **Besoins :** jauge claire, contreparties compréhensibles, étapes limitées et historique accessible.

Ces observations constituent des hypothèses de travail issues du cadrage. Elles doivent être confirmées auprès de contributeurs réels avant d'être considérées comme des résultats d'enquête.

### Définition du problème

**Comment permettre à des contributeurs de découvrir et soutenir des projets en toute transparence, tout en offrant aux créateurs un moyen simple de présenter leur objectif et leurs contreparties ?**

Une gestion centralisée peut réduire la dispersion entre les réseaux sociaux, les formulaires privés et les informations incomplètes. Elle facilite l'accès aux objectifs, aux récompenses, aux montants collectés et aux délais.

### Idéation

Les pistes retenues au Sprint 0 sont les suivantes :

- catalogue de projets filtrable par catégorie ;
- recherche par titre, ville ou mots-clés ;
- page détaillée avec objectif, montant collecté et contreparties ;
- parcours de contribution avec don libre ou contrepartie ;
- espace personnel pour consulter l'historique ;
- interface d'administration pour les catégories et les campagnes ;
- interface de publication pour les porteurs de projet.

Le catalogue, la recherche, les filtres, le tri, la vue détaillée et l'aperçu de contribution sont représentés dans la maquette. L'authentification, les écrans backend, l'enregistrement réel des contributions et l'historique restent à concevoir et implémenter.

### Diagramme de cas d'utilisation

```mermaid
flowchart LR
    Visitor([Visiteur])
    Contributor([Contributeur])
    Creator([Porteur de projet])
    Admin([Administrateur])

    subgraph CrowdFund["Application CrowdFund"]
        UC1([Consulter les projets])
        UC2([Rechercher et filtrer])
        UC3([Voir les détails])
        UC4([Créer un compte])
        UC5([Faire une contribution])
        UC6([Voir l'historique])
        UC7([Créer ou modifier un projet])
        UC8([Gérer les contreparties])
        UC9([Gérer les catégories])
        UC10([Approuver ou modérer])
    end

    Visitor --> UC1
    Visitor --> UC2
    Visitor --> UC3
    Visitor --> UC4
    Contributor --> UC1
    Contributor --> UC2
    Contributor --> UC3
    Contributor --> UC5
    Contributor --> UC6
    Creator --> UC7
    Creator --> UC8
    Admin --> UC9
    Admin --> UC10

    UC5 -.->|nécessite| UC4
    UC7 -.->|inclut| UC8
```
