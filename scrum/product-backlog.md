# Product Backlog — Crowdfunding Application

| ID | User Story | Priority (MoSCoW) | Acceptance Criteria | Target Sprint |
| :--- | :--- | :--- | :--- | :--- |
| **US-00** | As a developer, I want to initialize the Laravel foundation, Git, MySQL, and PHPUnit so I can start development on a clean baseline. | Must | `/hello` route returns 200, dev and test DBs configured, `HelloWorldTest.php` passes. | Sprint 0 |
| **US-01** | As a visitor, I want to browse the project list and filter by category so I can discover campaigns that interest me. | Must | Home page displays a project grid with working `Categorie de projet` filter. | Sprint 1 |
| **US-02** | As a visitor, I want to view a project's details so I can see its goal, progress, and rewards. | Must | Complete project page showing description, progress bar, and `Contrepartie / Don` list. | Sprint 1 |
| **US-03** | As a contributor, I want to create an account and sign in so I can back projects and track my contributions. | Must | Secure sign-up, sign-in, and sign-out with redirect to the personal area. | Sprint 1 |
| **US-04** | As a contributor, I want to make a donation or choose a reward on a project so I can help it reach its goal. | Must | Donation/reward form saves to DB and updates the amount raised automatically. | Sprint 2 |
| **US-05** | As a project creator, I want to create and edit a project with its rewards so I can launch a campaign. | Should | Creation form linked to a `Categorie de projet` plus reward tier management. | Sprint 2 |
| **US-06** | As an administrator, I want to manage project categories and approve campaigns so I can maintain platform quality. | Should | CRUD for `Categorie de projet` and approval status on `Projet`. | Sprint 3 |