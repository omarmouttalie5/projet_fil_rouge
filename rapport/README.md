# Rapport CrowdFund

Ce dossier contient les sources modulaires du rapport de projet et le rapport consolidé.

## Génération

```powershell
python rapport/build_rapport.py
```

Le script lit `rapport/skeleton.md`, assemble les fichiers modulaires et met à jour `rapport/rapport-final.md`. Avant chaque modification, il crée `rapport/rapport-final.md.bak`.

## Structure

- `skeleton.md` : ordre officiel des sections
- `chapters/*.md` : contenus modulaires
- `rapport-final.md` : document consolidé
