---
layout: default
title: Rapport
---

# Rapport de Projet : CrowdFund

> Document consolidé du projet.

> Date : 22 décembre 2026

## Table des matières

1. [Remerciements](#remerciements)
2. [Introduction](#introduction)
3. [Contexte du projet](#contexte-du-projet)
4. [Cahier des charges](#cahier-des-charges)
5. [Méthodologie de travail](#méthodologie-de-travail)
6. [Planification](#planification)
7. [Branche fonctionnelle](#branche-fonctionnelle)
8. [Branche technique](#branche-technique)
9. [Conception](#conception)
10. [Réalisation](#réalisation)
11. [Conclusion](#conclusion)

## Remerciements

Nous remercions l'encadrant pédagogique pour son accompagnement tout au long du cadrage du projet. Nous exprimons également notre gratitude envers l'équipe pédagogique du centre Solicode Tanger pour les ressources, les conseils et les conditions de travail mis à notre disposition.

Nous remercions les personnes ayant contribué aux échanges autour du besoin, ainsi que les membres de l'équipe ayant participé à la documentation, à la conception de la maquette et à la préparation du Sprint 0.
## Introduction

Le centre Solicode Tanger accueille des projets de formation fondés sur une démarche progressive de conception et de développement. Dans ce contexte, **CrowdFund** est une application web de financement participatif destinée à mettre en relation des porteurs de projets avec des contributeurs. Elle vise à centraliser la découverte des campagnes, la présentation des contreparties et le suivi du financement.

Ce rapport porte sur le **Sprint 0**, réalisé à partir des sources disponibles dans le dépôt au 22 décembre 2026. Les utilisateurs principaux sont le visiteur, le contributeur, le porteur de projet et l'administrateur. Le sprint a produit le cadrage, la vision produit, le backlog, les analyses d'empathie et de personas, le parcours utilisateur, l'UI kit, une maquette HTML responsive, ainsi que les bases documentaires du socle Laravel.

Le document distingue les livrables effectivement réalisés des fonctionnalités prévues pour les sprints suivants. Scrum, 2TUP et Design Thinking ont servi à organiser le travail, à formaliser les besoins et à préparer les prochaines étapes.
## Contexte du projet

Les jeunes créateurs et entrepreneurs rencontrent fréquemment des difficultés pour obtenir un financement initial et mobiliser une communauté autour de leurs projets. Les initiatives sont souvent présentées au travers de publications dispersées, de liens privés ou de processus peu lisibles. Les contributeurs peuvent alors manquer d'informations claires sur l'objectif, la progression et l'usage possible de leur soutien.

CrowdFund répond à ce besoin avec un catalogue centralisé de projets créatifs, sociaux ou technologiques. Chaque projet doit présenter sa catégorie, sa description, son objectif financier, le montant déjà collecté, sa date limite et les contreparties proposées. Cette organisation vise à rendre la prise de décision plus simple et à améliorer la transparence du financement participatif.

### Utilisateurs principaux

#### Contributeur

Yassine représente un contributeur régulièrement actif sur les plateformes numériques. Il souhaite découvrir des projets innovants ou communautaires, soutenir des initiatives avec de petits montants et recevoir éventuellement une contrepartie symbolique. Ses principaux freins sont le nombre d'étapes du parcours de contribution et l'absence de filtres efficaces.

#### Porteur de projet

Salma représente un créateur souhaitant financer une initiative culturelle ou technologique. Elle a besoin d'une interface simple pour publier un projet, sélectionner une catégorie et définir des paliers de contrepartie. Son principal enjeu est de présenter clairement sa demande de financement.

#### Administrateur

L'administrateur doit conserver la qualité du catalogue. Ses responsabilités comprennent la gestion des catégories de projets et la validation ou la modération des campagnes soumises.

#### Visiteur

Le visiteur peut parcourir le catalogue, filtrer les projets et consulter leurs informations avant de s'inscrire. Cette activité constitue le premier point d'entrée vers la contribution.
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
## Méthodologie de travail

Le projet suit une démarche de cadrage puis de construction incrémentale. Les premières étapes ont consisté à définir le contexte, les utilisateurs, les objectifs, les contraintes et les livrables attendus. Elles ont été suivies par l'identification des parcours, la priorisation du backlog, la conception de l'UI kit et la réalisation de la maquette interactive.

Chaque incrément doit être démontré, revu et comparé aux critères d'acceptation définis dans le backlog. Cette approche permet de distinguer une hypothèse, une conception, une maquette et une fonctionnalité implémentée.

### Méthodologie Scrum

Scrum organise le travail autour de la transparence, de l'inspection et de l'adaptation. Le **Product Owner** traduit les besoins dans le backlog, l'équipe réalise les incréments et le **Scrum Master** facilite le déroulement du processus.

Le sprint planning permet de sélectionner les éléments prioritaires. Le daily rassemble brièvement l'équipe autour de l'avancement, des obstacles et du travail suivant. La revue présente les résultats aux parties prenantes. La rétrospective identifie les améliorations du mode de fonctionnement.

Pour le Sprint 0, les livrables ont été approuvés lors de la revue du 22 décembre 2026. Ils comprennent le cadrage, les analyses UX, la maquette, les documents de conception et le socle documentaire et technique initial. Le Sprint 1 reste prévu ; il doit porter sur les migrations, les modèles Eloquent, le catalogue filtré et les premiers écrans dynamiques.

![Cycle Scrum](../presentation/Assets_presentation/scrum-cycle.png)

### Processus 2TUP

Le processus 2TUP sépare l'analyse fonctionnelle de l'analyse technique. La branche fonctionnelle formalise les besoins, les acteurs, les cas d'utilisation et les parcours. La branche technique étudie la stack, l'architecture, les modèles de données et les contraintes d'intégration.

Les deux branches convergent vers la conception, la réalisation, les tests et la validation. Dans le dépôt, cette convergence est visible entre les personas, le parcours utilisateur, le backlog et la maquette d'une part, puis l'analyse technique, le diagramme de classes et le socle Laravel d'autre part.

![Processus 2TUP](../presentation/Assets_presentation/2tup-process-en.svg)

### Design Thinking

Le Design Thinking structure le travail en cinq étapes : empathie, définition du problème, idéation, prototype et test. La carte d'empathie a permis de formuler des hypothèses sur les besoins des contributeurs et des créateurs. Elle ne constitue pas le résultat d'une enquête avec des participants.

La maquette HTML représente le prototype. Elle vérifie visuellement la recherche, les filtres, le catalogue et le parcours de contribution. Les tests utilisateurs approfondis restent à planifier afin de valider les hypothèses, les libellés et la simplicité du parcours.

![Design Thinking](../presentation/Assets_presentation/design-thinking.png)
## Planification

### Sprint 0 — Cadrage et prototype

Le Sprint 0 est terminé selon les preuves de revue disponibles. Il a permis de produire :

- le README et la note de cadrage ;
- la vision produit et le Product Backlog ;
- les cartes d'empathie et les personas ;
- le user flow, l'UI kit et la maquette ;
- les diagrammes de cas d'utilisation et de classes ;
- les documents de revue et de rétrospective.

La décision de revue est un **GO conditionnel** pour le passage aux développements suivants.

### Sprint 1 — Découverte des projets

Le Sprint 1 est prévu pour créer les migrations et les modèles Eloquent, mettre en place les catégories, les projets et les contreparties, puis réaliser le catalogue avec des filtres fonctionnels. L'inscription, l'authentification et la contribution doivent être développées selon les priorités du backlog.

### Sprint 2 — Contribution et suivi

Le Sprint 2 est prévu pour compléter le parcours de contribution, mettre à jour automatiquement le montant collecté, gérer l'historique du contributeur et permettre la publication et la modification des projets par leurs créateurs.

### Sprint 3 — Administration

Le Sprint 3 est prévu pour mettre en place la gestion des catégories, l'approbation des projets et les outils de modération destinés à l'administrateur.

Aucune date future au-delà du 22 décembre 2026 n'est déduite dans ce rapport.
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
## Réalisation

### Livrables du Sprint 0

Les livrables vérifiables du Sprint 0 sont les suivants :

- `README.md` présentant le projet et sa structure ;
- la note de cadrage ;
- la vision produit ;
- le Product Backlog ;
- la carte d'empathie et les personas ;
- le user flow ;
- l'UI kit ;
- la maquette HTML responsive ;
- les diagrammes de cas d'utilisation et de classes ;
- les comptes rendus de revue et de rétrospective ;
- les bases documentaires du socle Laravel.

Les tests de revue indiquent qu'un socle Laravel, les bases MySQL de développement et de test, la route `/hello` et le test PHPUnit doivent être présents. Ils ne sont pas à confondre avec l'ensemble des fonctionnalités métier du produit.

### Interfaces

La maquette contient une page d'accueil, une section de découverte, un catalogue de projets, des filtres de catégories, une recherche, un sélecteur de tri et un panneau de détails. Elle propose aussi une fenêtre d'authentification simulée, des récompenses en exemple et un formulaire d'aperçu de contribution.

Les écrans suivants ne sont pas présents dans la maquette comme interfaces backend fonctionnelles :

- tableau de bord contributeur ;
- historique réel des contributions ;
- formulaire de création de projet ;
- gestion des contreparties ;
- administration des catégories ;
- écran d'approbation des projets ;
- authentification réelle ;
- paiement ;
- traitement des fichiers.

Leur implémentation est prévue dans les sprints ultérieurs.

### Éléments non implémentés

La maquette n'intègre pas encore l'authentification réelle, les utilisateurs, les modèles Laravel métier, les migrations finales, les contributions persistantes, l'espace administrateur ou le paiement. Les règles de progression, la gestion des campagnes et les vérifications côté serveur restent à développer.

Les fonctionnalités décrites dans les sources de cadrage doivent donc être considérées comme des objectifs futurs, sauf lorsqu'elles sont explicitement représentées dans la maquette ou approuvées dans les livrables du Sprint 0.
## Conclusion

Le Sprint 0 a permis de cadrer CrowdFund, de formaliser ses quatre acteurs principaux et de transformer les besoins des contributeurs et des créateurs en parcours, priorités et maquettes. Le dépôt contient une base documentaire cohérente, une maquette responsive interactive et des éléments de préparation technique pour Laravel et MySQL.

La revue du 22 décembre 2026 a approuvé les livrables présentés et a fixé une décision **GO conditionnel**. Le passage au développement doit rester accompagné d'une validation des hypothèses initiales auprès des utilisateurs.

Les prochaines étapes sont :

- créer les migrations et les modèles Eloquent ;
- implémenter les catégories et le catalogue des projets ;
- développer les pages détaillées ;
- ajouter l'inscription, l'authentification et les autorisations ;
- intégrer les contributions et l'historique ;
- permettre la création des projets et la gestion des contreparties ;
- développer les fonctions d'administration ;
- écrire les tests avec chaque fonctionnalité.

Avant l'extension du produit, nous recommandons de confirmer le niveau de complexité du parcours de contribution, les besoins réels des porteurs de projet, les catégories pertinentes, le comportement sur mobile et les exigences d'accessibilité.

Les principaux risques restent la qualité des données saisies, la validation des projets soumis, la clarté des contreparties, la sécurité des comptes et l'ajustement du périmètre à chaque sprint. Le prototype réduit ces risques au niveau de la conception, mais ne remplace pas les validations techniques et utilisateurs nécessaires.
