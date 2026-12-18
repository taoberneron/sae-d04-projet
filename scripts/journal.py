"""Écrit docs/journal.md à partir de donnees/journal.csv.

Usage (depuis la racine du dépôt) : python3 scripts/journal.py
"""
import csv
import datetime as dt
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]


def duree(m):
    h, mn = divmod(m, 60)
    return f"{h} h {mn:02d}" if h else f"{mn} min"


lignes = list(csv.DictReader(open(RACINE / "donnees/journal.csv", encoding="utf-8"), delimiter=";"))
out = [
    "# Journal de bord", "",
    "[Retour au rapport](../RAPPORT.md)", "",
    "Chaque ligne est une action, avec son heure de début (heure de Paris) et sa durée. "
    "Les durées **mesurées** viennent de notre suivi horodaté (début et fin notés sur le moment). "
    "Les durées marquées **≈** sont estimées après coup, à partir des captures et des commits. "
    "Ce journal a été reconstruit le 18/12 à partir de notre suivi d'origine, pour corriger des heures "
    "qui ne correspondaient pas aux captures. Les dates des commits sont celles de la rédaction "
    "dans le dépôt, pas celles des actions.", "",
]
jour = None
totaux = defaultdict(int)
for r in sorted(lignes, key=lambda r: (r["date"], r["heure"])):
    d = dt.date.fromisoformat(r["date"])
    if d != jour:
        if jour:
            out.append("")
        jour = d
        out += [f"## {JOURS[d.weekday()]} {d.day} décembre {d.year}", "",
                "| Heure | Durée | Qui | Action |", "|---|---|---|---|"]
    m = int(r["duree_min"])
    totaux[r["qui"]] += m
    dur = duree(m) if r["duree"] == "mesurée" else "≈ " + duree(m)
    out.append(f"| {r['heure']} | {dur} | {r['qui']} | {r['action']} |")
out += ["", "## Total", "", "| Qui | Temps passé |", "|---|---|"]
out += [f"| {q} | {duree(totaux[q])} |" for q in ["Tao", "Alex"]]
out += ["", "Les données sont dans [donnees/journal.csv](../donnees/journal.csv), les graphiques sont "
        "produits par [scripts/graphes.py](../scripts/graphes.py)."]
(RACINE / "docs/journal.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("docs/journal.md écrit,", len(lignes), "lignes")
