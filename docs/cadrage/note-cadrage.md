# Note de Cadrage — Application de Crowdfunding

## 1. Contexte
Dans le cadre du Projet Fil Rouge, ce projet vise à concevoir et développer une **Application de Crowdfunding** permettant de connecter des porteurs de projets créatifs, sociaux ou technologiques avec une communauté de contributeurs prêts à financer leurs idées.

## 2. Problématique
Les jeunes créateurs et entrepreneurs peinent souvent à trouver un financement initial accessible et une communauté engagée autour de leurs projets. De leur côté, les contributeurs manquent d'une plateforme claire et transparente pour découvrir des projets locaux ou thématiques et suivre l'impact de leurs dons.

## 3. Objectifs du projet
- Permettre la publication et la découverte de campagnes de financement (**Projet**).
- Organiser les campagnes par **Categorie de projet** pour faciliter la recherche.
- Permettre aux **Contributeurs** de soutenir un projet via un **Don** ou en choisissant une **Contrepartie**.
- Assurer un suivi clair de la progression de financement (montant collecté vs objectif).

## 4. Périmètre
### Inclus (In-scope)
- Inscription et authentification des contributeurs.
- Consultation, recherche et filtrage des projets par catégorie.
- Consultation du détail d'un projet et de ses contreparties.
- Simulation de contribution / don et mise à jour de la jauge de financement.
- Interface d'administration de base (gestion des catégories et validation des projets).

### Exclu (Out-of-scope pour le MVP)
- Paiement bancaire réel (Stripe/PayPal en production).
- Messagerie temps réel entre créateurs et contributeurs.
- Application mobile native.

## 5. Contraintes et méthodologie
- **Méthodologie :** Agile / Scrum (Sprint 0 à Sprint N).
- **Environnement :** Windows 10, VS Code, XAMPP (MySQL), PHP/Laravel, Git/GitHub.
- **Qualité :** Tests automatisés avec PHPUnit et versioning rigoureux.

## 6. Livrables du Sprint 0
- Cadrage, vision produit et Product Backlog.
- Empathie, personas, user flow, UI kit et maquette HTML responsive.
- Socle Laravel fonctionnel avec route `/hello`, deux bases MySQL et test `HelloWorldTest.php` au vert.
- Revue et rétrospective du Sprint 0.