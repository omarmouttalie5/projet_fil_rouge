# Crowdfunding Application — Fil Rouge Project

A web-based crowdfunding platform enabling project creators to showcase their initiatives and contributors to support them through donations or rewards.

## Sprint 0 Objective
Set up the documentary, UX/UI, organizational (Scrum), and technical (Laravel, MySQL, PHPUnit) foundations of the project.

## Core Entities
- **Contributeur** (user / donor / project creator)
- **Projet** (crowdfunding campaign)
- **Categorie de projet** (thematic categorization)
- **Contrepartie / Don** (financial support and associated rewards)

## Repository Structure
- `docs/cadrage/`: Scoping note and technical stack
- `docs/produit/`: Product vision
- `docs/analyse/`: Empathy map and personas
- `docs/conception/`: User flow, UI kit, and responsive HTML mockup
- `scrum/`: Product Backlog
- `sprints/`: Sprint 0 review minutes and retrospective
- `src/`: Laravel application

## Quick Setup (Laravel)
```bash
cd src
composer install
cp .env.example .env
php artisan key:generate
php artisan migrate
php artisan serve