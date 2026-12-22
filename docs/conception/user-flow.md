# User Flow — Main Journey

```mermaid
flowchart TD
    A[Home: Project Catalog] --> B{Filter by Categorie de projet}
    B --> C[Select a Projet]
    C --> D[Projet Detail Page]
    D --> E{Choose a Contrepartie / Don}
    E --> F{Contributeur signed in?}
    F -- No --> G[Sign In / Sign Up]
    G --> H[Donation Confirmation]
    F -- Yes --> H
    H --> I[Funding Meter Updated]
    I --> J[Contributeur Area: Donation History]