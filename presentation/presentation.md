---
marp: true
theme: default
size: 16:9
paginate: true
footer: "CrowdFund — Fil Rouge Project"
style: |
  section {
    font-family: "Aptos", "Segoe UI", sans-serif;
    background: #f5f8ff;
    color: #0b1f44;
    padding: 46px 58px;
  }
  h1, h2 {
    color: #155eef;
  }
  h1 { font-size: 2.35em; }
  h2 {
    font-size: 1.65em;
    margin-bottom: 0.55em;
  }
  h3 { color: #123d79; }
  ul, ol {
    font-size: 1.08em;
    line-height: 1.45;
  }
  strong { color: #155eef; }
  table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    font-size: 0.82em;
  }
  th {
    background: #155eef;
    color: #ffffff;
  }
  th, td {
    padding: 8px 10px;
    border: 1px solid #cbdcff;
  }
  td { background: #ffffff; }
  section.title {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    background:
      radial-gradient(circle at 85% 15%, #dbe8ff 0, transparent 24%),
      linear-gradient(135deg, #f8fbff 0%, #edf4ff 100%);
  }
  section.title h1 { font-size: 3.2em; margin: 12px 0 8px; }
  section.title h3 { color: #5d7296; }
  section.section-slide {
    display: flex;
    align-items: flex-end;
    background: linear-gradient(135deg, #0b2e66 0%, #155eef 100%);
  }
  section.section-slide h1 {
    color: #ffffff;
    font-size: 2.8em;
    border-left: 10px solid #69a7ff;
    padding-left: 22px;
  }
  section.image-slide {
    display: flex;
    flex-direction: column;
  }
  section.image-slide img {
    max-width: 100%;
    max-height: 520px;
    object-fit: contain;
    margin: auto;
  }
  .logos {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 28px;
    margin-bottom: 20px;
  }
  .logos img { max-height: 82px; max-width: 180px; }
  .grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 18px;
  }
  .card {
    background: #ffffff;
    border: 1px solid #cbdcff;
    border-radius: 14px;
    padding: 16px 18px;
  }
  .kpi {
    display: inline-block;
    background: #dbe8ff;
    color: #155eef;
    border-radius: 999px;
    padding: 6px 12px;
    font-weight: 700;
  }
  footer { color: #7187ad; font-size: 0.72em; }
---

<!-- _class: title -->

<div class="logos">
  <img src="Assets_presentation/ofppt.png" alt="OFPPT">
  <img src="Assets_presentation/solicode.png" alt="Solicode">
</div>

# CrowdFund

### Crowdfunding Platform

**Student:** Omar Mouttalie
**Supervisor:** ES-SARRAJ Fouad

---

# Contents

1. Context and Problem Statement
2. Scrum Methodology
3. Functional Analysis
4. Technical Analysis
5. Design
6. Sprint 0 Implementation
7. Demonstration
8. Conclusion

---

<!-- _class: section-slide -->

# 1 — Context and Problem Statement

---

# Project Context

CrowdFund is a web-based **crowdfunding** platform for creators of creative, social, or technology projects.

<div class="grid">
  <div class="card">
    <h3>Creator Needs</h3>
    Present an idea clearly, along with its funding goal and rewards.
  </div>
  <div class="card">
    <h3>Contributor Needs</h3>
    Discover relevant projects, support an initiative, and track its progress.
  </div>
</div>

**Core problem:** existing solutions can be complex or lack transparency for local communities.

---

# Value Proposition

<div class="grid">
  <div class="card">
    <h3>For Contributors</h3>
    Category search, clear rewards, visible progress, and contribution history.
  </div>
  <div class="card">
    <h3>For Project Creators</h3>
    Simple publishing, reward management, and funding tracking.
  </div>
  <div class="card">
    <h3>For Administrators</h3>
    Category management and validation of submitted projects.
  </div>
  <div class="card">
    <h3>Our Difference</h3>
    A modern, simple, and transparent interface for student and community projects.
  </div>
</div>

---

# Empathy — Contributor

<div class="grid">
  <div class="card">
    <strong>Need</strong><br>
    Know exactly how their support will be used.
  </div>
  <div class="card">
    <strong>Pain Point</strong><br>
    Cluttered interfaces and overly long contribution flows.
  </div>
  <div class="card">
    <strong>Expectation</strong><br>
    A clear funding meter and easy-to-understand rewards.
  </div>
  <div class="card">
    <strong>Gain</strong><br>
    A simple, fast platform with accessible contribution history.
  </div>
</div>

---

# Personas

| Persona | Role | Main Goal | Main Difficulty |
|---|---|---|---|
| **Yassine, 24** | Regular Contributor | Discover and support projects | Too many steps; few filters |
| **Salma, 28** | Project Creator | Present and fund her project | Clearly defining the goal and rewards |
| **Administrator** | Moderator | Maintain a reliable catalog | Validating campaigns and managing categories |

---

# Product Vision

> A participatory platform that centralizes project discovery, reward management, and real-time funding tracking.

- **MVP scope:** catalog, details, authentication, contributions, and history
- **Administrator scope:** categories and campaign approval
- **Out of scope:** real banking payments, real-time messaging, and a native mobile app

---

<!-- _class: section-slide -->

# 2 — Scrum Methodology

---

# Agile Organization

- Work divided into **sprints**
- Prioritization using **MoSCoW**
- Incremental delivery with a review at the end of each sprint
- Adjustments based on test results and user feedback
- Tracking through GitHub and the Product Backlog

---

<!-- _class: image-slide -->

# Scrum Cycle

<img src="Assets_presentation/scrum-cycle.png" alt="Cycle Scrum">

---

# Sprint 0

<div class="grid">
  <div class="card">
    <h3>Objective</h3>
    Build the documentation, UX/UI, organizational, and technical foundations.
  </div>
  <div class="card">
    <h3>Deliverables</h3>
    Scope, vision, backlog, empathy, personas, mockup, Laravel foundation, and tests.
  </div>
</div>

**Review of December 22, 2026:** all Sprint 0 deliverables were approved.

**Decision:** proceed to Sprint 1 with migrations, models, and a filtered catalog.

---

<!-- _class: section-slide -->

# 3 — Functional Analysis

---

# Main Requirements

| Actor | Main Features |
|---|---|
| **Visitor** | Browse, filter, and view projects |
| **Contributor** | Sign up, contribute, choose a reward, and view history |
| **Project Creator** | Create a project and define reward tiers |
| **Administrator** | Manage categories and approve or moderate projects |

---

<!-- _class: image-slide -->

# Use Case Diagram

<img src="Assets_presentation/use_case.png" alt="Use case diagram">

---

# Main User Flow

1. The visitor opens the catalog
2. Filters projects by category
3. Views the project detail page
4. Chooses a reward or free donation
5. Signs in or creates an account
6. Confirms the contribution
7. The funding meter is updated
8. The contributor views their history

---

# Product Backlog — Sprint 1

| ID | User Story | Priority |
|---|---|---|
| US-01 | Browse projects and filter by category | Must |
| US-02 | View project details, goals, and rewards | Must |
| US-03 | Register, sign in, and sign out | Must |
| US-04 | Make a contribution and update the amount raised | Must |
| US-05 | Create and edit a project with reward tiers | Should |
| US-06 | Manage categories and approve projects | Should |

---

<!-- _class: section-slide -->

# 4 — Technical Analysis

---

# Technology Stack

| Layer | Technology |
|---|---|
| Front-end | HTML5, Tailwind CSS, Blade / Alpine.js |
| Back-end | PHP 8 + Laravel |
| Database | MySQL |
| Local Server | XAMPP |
| Quality | PHPUnit |
| Tools | Git, GitHub, VS Code |

---

<!-- _class: image-slide -->

# 2TUP Process

<img src="Assets_presentation/2tup-process-en.svg" alt="2TUP process">

---

<!-- _class: image-slide -->

# Data Architecture

<img src="Assets_presentation/class_diageamme.png" alt="Class diagram">

---

# Main Entities

- **Contributor** — identity, role, created projects, and contributions
- **ProjectCategory** — name, slug, and description
- **Project** — goal, amount raised, status, and deadline
- **RewardDonation** — project, contributor, amount, reward, or donation

**Relationships:** a contributor creates projects; a category contains several projects; a project offers several rewards.

---

<!-- _class: section-slide -->

# 5 — Design

---

# UI Kit

<div class="grid">
  <div class="card">
    <h3>Main Colors</h3>
    Primary blue <span class="kpi">#155EEF</span><br>
    Light blue <span class="kpi">#69A7FF</span><br>
    Background <span class="kpi">#F5F8FF</span>
  </div>
  <div class="card">
    <h3>Components</h3>
    Project cards, badges, buttons, search, filters, and funding meters.
  </div>
</div>

- Typography: Inter / System UI
- Responsive desktop and mobile interface
- States: normal, hover, active, and confirmed
- Clear messages for contribution actions

---

# Interactive Mockup

- Project catalog with sample data
- Filtering by category
- Search by title or city
- Campaign sorting
- Side panel for project details
- Reward or free-donation selection
- Contribution preview without real payment

---

<!-- _class: section-slide -->

# 6 — Sprint 0 Implementation

---

# Technical Achievements

- Git repository initialized
- Laravel foundation configured
- Two MySQL databases: development and testing
- `/hello` route working
- PHPUnit test `HelloWorldTest.php` passing
- Complete documentation and UX/UI structure
- Functional responsive HTML mockup

---

# Quality and Validation

<div class="grid">
  <div class="card">
    <h3>Tests</h3>
    PHPUnit installed and the initial test passing.
  </div>
  <div class="card">
    <h3>Configuration</h3>
    Separate `.env` and `.env.testing` files.
  </div>
  <div class="card">
    <h3>Version Control</h3>
    GitHub used to track deliverables.
  </div>
  <div class="card">
    <h3>Improvement</h3>
    Make smaller, more frequent commits.
  </div>
</div>

---

<!-- _class: section-slide -->

# 7 — Demonstration

---

# Sprint 0 Demonstration

1. Navigate the responsive mockup
2. Filter projects by category
3. Open a campaign's details
4. Select a reward or donation amount
5. Confirm that the contribution remains a simulation
6. Launch `/hello` with Laravel
7. Run `php artisan test`

**Expected result:** a navigable interface and validated technical foundation.

---

<!-- _class: section-slide -->

# 8 — Conclusion

---

# Conclusion

Sprint 0 transformed a real problem into a structured solution:

- Scope and product vision validated
- Personas and user journeys defined
- Data architecture proposed
- Interactive mockup completed
- Laravel, MySQL, and PHPUnit foundation operational

---

# Next Steps — Sprint 1

- Create migrations and Eloquent models
- Implement the catalog and filters
- Develop project detail pages
- Set up registration and authentication
- Add contributions and history
- Write PHPUnit tests with each feature

---

<!-- _class: title -->

# Thank You

