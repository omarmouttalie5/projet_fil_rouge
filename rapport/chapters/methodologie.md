## Méthodologie de travail

Le projet suit une démarche de cadrage puis de construction incrémentale. Les premières étapes ont consisté à définir le contexte, les utilisateurs, les objectifs, les contraintes et les livrables attendus. Elles ont été suivies par l'identification des parcours, la priorisation du backlog, la conception de l'UI kit et la réalisation de la maquette interactive.

Chaque incrément doit être démontré, revu et comparé aux critères d'acceptation définis dans le backlog. Cette approche permet de distinguer une hypothèse, une conception, une maquette et une fonctionnalité implémentée.

### Méthodologie Scrum

Scrum organise le travail autour de la transparence, de l'inspection et de l'adaptation. Le **Product Owner** traduit les besoins dans le backlog, l'équipe réalise les incréments et le **Scrum Master** facilite le déroulement du processus.

Le sprint planning permet de sélectionner les éléments prioritaires. Le daily rassemble brièvement l'équipe autour de l'avancement, des obstacles et du travail suivant. La revue présente les résultats aux parties prenantes. La rétrospective identifie les améliorations du mode de fonctionnement.

Pour le Sprint 0, les livrables ont été approuvés lors de la revue du 22 décembre 2026. Ils comprennent le cadrage, les analyses UX, la maquette, les documents de conception et le socle documentaire et technique initial. Le Sprint 1 reste prévu ; il doit porter sur les migrations, les modèles Eloquent, le catalogue filtré et les premiers écrans dynamiques.

![Cycle Scrum](Assets_presentation/scrum-cycle.png)

### Processus 2TUP

Le processus 2TUP sépare l'analyse fonctionnelle de l'analyse technique. La branche fonctionnelle formalise les besoins, les acteurs, les cas d'utilisation et les parcours. La branche technique étudie la stack, l'architecture, les modèles de données et les contraintes d'intégration.

Les deux branches convergent vers la conception, la réalisation, les tests et la validation. Dans le dépôt, cette convergence est visible entre les personas, le parcours utilisateur, le backlog et la maquette d'une part, puis l'analyse technique, le diagramme de classes et le socle Laravel d'autre part.

![Processus 2TUP](Assets_presentation/2tup-process-en.svg)

### Design Thinking

Le Design Thinking structure le travail en cinq étapes : empathie, définition du problème, idéation, prototype et test. La carte d'empathie a permis de formuler des hypothèses sur les besoins des contributeurs et des créateurs. Elle ne constitue pas le résultat d'une enquête avec des participants.

La maquette HTML représente le prototype. Elle vérifie visuellement la recherche, les filtres, le catalogue et le parcours de contribution. Les tests utilisateurs approfondis restent à planifier afin de valider les hypothèses, les libellés et la simplicité du parcours.

![Design Thinking](Assets_presentation/design-thinking.png)
