from pathlib import Path
import re
import shutil


ROOT = Path(__file__).resolve().parent
SKELETON = ROOT / "skeleton.md"
CHAPTERS = ROOT / "chapters"
OUTPUT = ROOT / "rapport-final.md"

FRONT_MATTER = """---
layout: default
title: Rapport
---

# Rapport de Projet : CrowdFund

> Document consolidé du projet.

> Date : 22 décembre 2026

## Table des matières

"""

SECTIONS = [
    ("remerciements", "Remerciements"),
    ("introduction", "Introduction"),
    ("contexte", "Contexte du projet"),
    ("cahier_des_charges", "Cahier des charges"),
    ("methodologie", "Méthodologie de travail"),
    ("planification", "Planification"),
    ("branche_fonctionnelle", "Branche fonctionnelle"),
    ("branche_technique", "Branche technique"),
    ("conception", "Conception"),
    ("realisation", "Réalisation"),
    ("conclusion", "Conclusion"),
]


def anchor(title):
    value = title.lower()
    value = re.sub(r"[^\w\s-]", "", value, flags=re.UNICODE)
    value = re.sub(r"\s+", "-", value)
    return value


def main():
    skeleton = SKELETON.read_text(encoding="utf-8")
    replacements = {}

    for key, title in SECTIONS:
        chapter = CHAPTERS / f"{key}.md"
        if not chapter.exists():
            replacements[f"{{{{{key}}}}}"] = f"## {title}\n\n*Section à compléter.*"
            continue

        content = chapter.read_text(encoding="utf-8").strip()
        content = content.replace("Assets_presentation/", "../presentation/Assets_presentation/")
        replacements[f"{{{{{key}}}}}"] = content

    body = skeleton
    for placeholder, content in replacements.items():
        body = body.replace(placeholder, content)

    body = body.replace("# Rapport de Projet : CrowdFund\n\n", "", 1)

    toc = "\n".join(
        f"{i}. [{title}](#{anchor(title)})"
        for i, (_, title) in enumerate(SECTIONS, start=1)
    )

    if OUTPUT.exists():
        shutil.copy2(OUTPUT, OUTPUT.with_suffix(".md.bak"))

    OUTPUT.write_text(FRONT_MATTER + toc + "\n\n" + body.strip() + "\n", encoding="utf-8")
    print(f"Rapport généré : {OUTPUT}")


if __name__ == "__main__":
    main()
