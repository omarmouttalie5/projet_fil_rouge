# Review Minutes — Sprint 0

- **Project:** Crowdfunding Application (Fil Rouge Project)
- **Date:** December 22, 2026
- **Sprint 0 Goal:** Set up scoping, UX/UI analysis, HTML mockup, Laravel/MySQL foundation, and initial automated tests.

## Deliverables Presented & Approved
- [x] Git repository initialized and `README.md`
- [x] Scoping & Tech Stack (`docs/cadrage/note-cadrage.md`, `docs/cadrage/stack-technique.md`)
- [x] Product Vision (`docs/produit/vision-produit.md`)
- [x] Product Backlog (`scrum/product-backlog.md`)
- [x] Empathy & Personas (`docs/analyse/empathie.md`, `docs/analyse/personas.md`)
- [x] User Flow, UI Kit, and responsive HTML mockup (`docs/conception/`)
- [x] Laravel setup in `src/`, `.env` / `.env.testing` DBs, `/hello` route, and passing `HelloWorldTest.php`

## Demo Summary
- Walked through the responsive mockup in `docs/conception/maquettes/index.html`.
- Requested `/hello` on the local Laravel server.
- Executed `php artisan test` with green results.

## Next Steps (Sprint 1)
- Create migrations and Eloquent models (`Contributeur`, `Projet`, `Categorie`, `Contrepartie`).
- Implement the project catalog with category filters.