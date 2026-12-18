"""Produit tous les graphiques du dépôt à partir des fichiers CSV de donnees/.

Usage (depuis la racine du dépôt) :
    python3 scripts/graphes.py

Il faut matplotlib (pip install matplotlib). La police Inter est utilisée si elle
est installée, sinon la police par défaut. Les images sont écrites dans
docs/img/synthese/.
"""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch

RACINE = Path(__file__).resolve().parent.parent
DONNEES = RACINE / "donnees"
OUT = RACINE / "docs/img/synthese"
OUT.mkdir(parents=True, exist_ok=True)

for f in ["Inter-Regular.otf", "Inter-SemiBold.otf", "Inter-Bold.otf"]:
    p = Path("/usr/share/fonts/opentype/inter") / f
    if p.exists():
        fm.fontManager.addfont(str(p))

TAO, ALEX, DEUX = "#e8590c", "#1f6feb", "#8c959f"
COULEUR = {"Tao": TAO, "Alex": ALEX, "Les deux": DEUX}
GRIS_CLAIR, FOND_BARRE = "#c9d1d9", "#eef1f4"
TEXTE, TEXTE2, GRILLE = "#1f2328", "#59636e", "#e6e9ed"
VERT = "#00a88a"

plt.rcParams.update({
    "font.family": ["Inter", "DejaVu Sans"], "font.size": 11, "text.color": TEXTE,
    "axes.edgecolor": GRILLE, "axes.labelcolor": TEXTE2, "xtick.color": TEXTE2,
    "ytick.color": TEXTE, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
})


def lire(nom):
    with open(DONNEES / nom, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def epurer(ax, garder_x=False):
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(garder_x and False)
    ax.tick_params(length=0)


def legende(ax, items, **kw):
    h = [plt.Rectangle((0, 0), 1, 1, color=c) for _, c in items]
    ax.legend(h, [l for l, _ in items], frameon=False, fontsize=10,
              loc="upper center", ncol=len(items), **kw)


def h_min(m):
    h, mn = divmod(int(round(m)), 60)
    return f"{h} h {mn:02d}" if h else f"{mn} min"


# 1. Planning
def planning():
    jours = ["lun 07", "mar 08", "mer 09", "jeu 10", "ven 11",
             "lun 14", "mar 15", "mer 16", "jeu 17", "ven 18"]
    lignes, groupe = [], None
    for r in lire("planning.csv"):
        g = r["groupe"]
        c = TAO if g.startswith("Tao") else ALEX if g.startswith("Alex") else DEUX
        if g != groupe:
            lignes.append((g, None, None, c))
            groupe = g
        lignes.append((r["tache"], int(r["debut"]), int(r["fin"]), c))
    n, nj = len(lignes), len(jours)
    fig, ax = plt.subplots(figsize=(12, 0.36 * n + 1.1))
    ax.set_xlim(-5.4, nj)
    ax.set_ylim(n - 0.4, -1.3)
    ax.axis("off")
    for i, j in enumerate(jours):
        ax.text(i + 0.5, -0.9, j, ha="center", va="center", color=TEXTE2, fontsize=10)
    for x in range(nj + 1):
        ax.plot([x, x], [-0.5, n - 0.5], color=GRILLE, lw=1, zorder=0)
    ax.plot([5, 5], [-0.5, n - 0.5], color=TEXTE2, lw=1.2, ls=(0, (3, 3)), zorder=1)
    ax.text(5, n - 0.1, "week-end du 12 et 13/12", ha="center", va="top", fontsize=9, color=TEXTE2)
    for k, (lib, d, f, c) in enumerate(lignes):
        if d is None:
            ax.add_patch(plt.Rectangle((-5.4, k - 0.5), 5.4 + nj, 1, color="#f3f5f7", lw=0, zorder=0))
            ax.add_patch(plt.Rectangle((-5.3, k - 0.18), 0.17, 0.36, color=c, lw=0))
            ax.text(-5.02, k, lib, va="center", fontweight="bold", fontsize=11.5)
        else:
            ax.text(-5.02, k, lib, va="center", fontsize=10.5)
            ax.add_patch(FancyBboxPatch((d + 0.06, k - 0.26), f - d - 0.12, 0.52,
                                        boxstyle="round,pad=0,rounding_size=0.06",
                                        mutation_aspect=1 / 4, lw=0, facecolor=c))
    save(fig, "planning.png")


# 2. Coupures de service
def coupures():
    data = lire("coupures.csv")
    fig, ax = plt.subplots(figsize=(10, 4.2))
    for y, r in enumerate(data):
        v = max(float(r["minutes"]), 0.12)
        c = GRIS_CLAIR if r["meme_hyperviseur"] == "oui" else ALEX
        ax.barh(y, v, height=0.62, color=c, lw=0)
        ax.text(v + 0.4, y, r["libelle"], va="center", fontsize=10.5, fontweight="semibold")
    ax.set_yticks(range(len(data)), [r["mesure"] for r in data], fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 33)
    ax.set_xticks(range(0, 31, 5), [f"{x} min" for x in range(0, 31, 5)])
    ax.grid(axis="x", color=GRILLE, lw=1)
    ax.set_axisbelow(True)
    epurer(ax)
    legende(ax, [("même hyperviseur (la VM ne redémarre pas)", GRIS_CLAIR),
                 ("hyperviseurs différents (la VM redémarre)", ALEX)], bbox_to_anchor=(0.35, -0.1))
    save(fig, "coupures.png")


# 3. Répartition des tâches (issues)
def qui():
    data = lire("avancement.csv")
    vals = [int(r["total"]) for r in data]
    cols = [COULEUR[r["qui"]] for r in data]
    libs = ["Tao, serveur 1 Proxmox VE", "Alex, serveur 2 ESXi puis Hyper-V", "Les deux : plan, réseau, rendu"]
    fig, ax = plt.subplots(figsize=(7.2, 2.6))
    ax.set_position([0.0, 0.0, 0.34, 1.0])
    ax.pie(vals, colors=cols, startangle=90, counterclock=False,
           wedgeprops=dict(width=0.36, edgecolor="white", linewidth=2.5))
    ax.text(0, 0.08, str(sum(vals)), ha="center", va="center", fontsize=20, fontweight="bold")
    ax.text(0, -0.22, "tâches", ha="center", va="center", fontsize=10, color=TEXTE2)
    ax2 = fig.add_axes([0.38, 0.0, 0.62, 1.0])
    ax2.axis("off")
    for k, (v, c, l) in enumerate(zip(vals, cols, libs)):
        y = 0.72 - k * 0.24
        ax2.add_patch(plt.Rectangle((0, y - 0.045), 0.03, 0.09, color=c, transform=ax2.transAxes))
        ax2.text(0.07, y, f"{v}", va="center", fontsize=15, fontweight="bold", transform=ax2.transAxes)
        ax2.text(0.17, y, l, va="center", fontsize=11, transform=ax2.transAxes)
    save(fig, "qui-a-fait-quoi.png")


# 4. Avancement
def avancement():
    data = lire("avancement.csv")
    fig, ax = plt.subplots(figsize=(9, 2.3))
    for y, r in enumerate(data):
        f, t = int(r["faites"]), int(r["total"])
        ax.barh(y, t, height=0.56, color=FOND_BARRE, lw=0)
        ax.barh(y, f, height=0.56, color=COULEUR[r["qui"]], lw=0)
        ax.text(t + 0.3, y, f"{f} / {t}", va="center", fontsize=11, fontweight="semibold")
    ax.set_yticks(range(len(data)), [r["partie"] for r in data], fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 18)
    ax.set_xticks([])
    epurer(ax)
    save(fig, "avancement.png")


# 5. Performances disque
def perfs():
    data = lire("fio.csv")
    fig, ax = plt.subplots(figsize=(9, 3.2))
    h = 0.36
    for i, r in enumerate(data):
        for dy, cle, c in [(-h / 2 - 0.02, "lecture_iops", ALEX), (h / 2 + 0.02, "ecriture_iops", VERT)]:
            v = int(r[cle])
            ax.barh(i + dy, v, height=h, color=c, lw=0)
            ax.text(v + 1500, i + dy, f"{v:,}".replace(",", " "), va="center", fontsize=10)
    ax.set_yticks(range(len(data)), [r["stockage"] for r in data], fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 160000)
    ax.set_xticks(range(0, 160001, 40000), [f"{x // 1000} k" for x in range(0, 160001, 40000)])
    ax.grid(axis="x", color=GRILLE, lw=1)
    ax.set_axisbelow(True)
    epurer(ax)
    legende(ax, [("lecture", ALEX), ("écriture", VERT)], bbox_to_anchor=(0.45, -0.1))
    save(fig, "performances-disque.png")


# 6 et 7. Temps passé, d'après le journal
def heures():
    j = lire("journal.csv")
    # par personne : mesuré / estimé
    fig, ax = plt.subplots(figsize=(9, 2.0))
    for y, qui in enumerate(["Tao", "Alex"]):
        mes = sum(int(r["duree_min"]) for r in j if r["qui"] == qui and r["duree"] == "mesurée")
        est = sum(int(r["duree_min"]) for r in j if r["qui"] == qui and r["duree"] != "mesurée")
        ax.barh(y, mes / 60, height=0.55, color=COULEUR[qui], lw=0)
        ax.barh(y, est / 60, left=mes / 60, height=0.55, color=COULEUR[qui], alpha=0.45, lw=0)
        ax.text((mes + est) / 60 + 0.3, y, f"{h_min(mes + est)}  (dont {h_min(est)} estimées)",
                va="center", fontsize=10.5, fontweight="semibold")
    ax.set_yticks([0, 1], ["Tao", "Alex"], fontsize=11)
    ax.invert_yaxis()
    tot = max(sum(int(r["duree_min"]) for r in j if r["qui"] == q) for q in ["Tao", "Alex"]) / 60
    ax.set_xlim(0, tot * 1.55)
    ax.set_xticks(range(0, int(tot) + 2, 5), [f"{x} h" for x in range(0, int(tot) + 2, 5)])
    ax.grid(axis="x", color=GRILLE, lw=1)
    ax.set_axisbelow(True)
    epurer(ax)
    legende(ax, [("durée mesurée (suivi horodaté)", DEUX), ("durée estimée", GRIS_CLAIR)],
            bbox_to_anchor=(0.4, -0.18))
    save(fig, "heures-par-personne.png")

    # par thème et par personne
    themes = defaultdict(lambda: defaultdict(int))
    for r in j:
        themes[r["theme"]][r["qui"]] += int(r["duree_min"])
    ordre = sorted(themes, key=lambda t: -sum(themes[t].values()))
    fig, ax = plt.subplots(figsize=(9, 0.45 * len(ordre) + 1))
    for y, t in enumerate(ordre):
        left = 0
        for qui in ["Tao", "Alex"]:
            v = themes[t][qui] / 60
            ax.barh(y, v, left=left, height=0.6, color=COULEUR[qui], lw=0)
            left += v
        ax.text(left + 0.15, y, h_min(sum(themes[t].values())), va="center", fontsize=10)
    ax.set_yticks(range(len(ordre)), ordre, fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xlim(0, max(sum(v.values()) for v in themes.values()) / 60 * 1.2)
    ax.xaxis.set_major_formatter(lambda x, _: f"{x:.0f} h")
    ax.grid(axis="x", color=GRILLE, lw=1)
    ax.set_axisbelow(True)
    epurer(ax)
    legende(ax, [("Tao", TAO), ("Alex", ALEX)], bbox_to_anchor=(0.4, -0.06))
    save(fig, "heures-par-theme.png")


# 8. Coût sur 3 ans
def couts():
    data = lire("couts.csv")
    sol = defaultdict(lambda: [0, 0])
    for r in data:
        k = 0 if r["poste"].startswith("Windows") else 1
        sol[r["solution"]][k] += int(r["montant_eur"])
    ordre = sorted(sol, key=lambda s: sum(sol[s]))
    fig, ax = plt.subplots(figsize=(9, 3.0))
    for y, s in enumerate(ordre):
        w, hyp = sol[s]
        ax.barh(y, w, height=0.58, color=DEUX, lw=0)
        ax.barh(y, hyp, left=w, height=0.58, color=ALEX, lw=0)
        ax.text(w + hyp + 300, y, f"{w + hyp:,} €".replace(",", " "), va="center",
                fontsize=10.5, fontweight="semibold")
    ax.set_yticks(range(len(ordre)), ordre, fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 31000)
    ax.xaxis.set_major_formatter(lambda x, _: f"{int(x) // 1000} k€")
    ax.grid(axis="x", color=GRILLE, lw=1)
    ax.set_axisbelow(True)
    epurer(ax)
    legende(ax, [("licences Windows Server (dues pour les VM Windows)", DEUX),
                 ("hyperviseur : licence ou support", ALEX)], bbox_to_anchor=(0.35, -0.12))
    save(fig, "couts-3-ans.png")


def radar():
    import numpy as np
    rows = lire("comparatif.csv")
    sols = list(dict.fromkeys(r["solution"] for r in rows))
    crits = list(dict.fromkeys(r["critere"] for r in rows))
    couleurs = {"VMware vSphere": DEUX, "Proxmox VE": TAO, "Hyper-V": ALEX,
                "XCP-ng": VERT, "KVM seul": "#8250df"}
    ang = np.linspace(0, 2 * np.pi, len(crits), endpoint=False).tolist()
    fig, ax = plt.subplots(figsize=(8.6, 7.4), subplot_kw=dict(polar=True))
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    # léger décalage par solution, sinon les notes égales se cachent l'une l'autre
    decal = {s: 0.08 * (len(sols) // 2 - i) for i, s in enumerate(sols)}
    for s in sols:
        d = {r["critere"]: r for r in rows if r["solution"] == s}
        v = [int(d[c]["note"]) + decal[s] for c in crits]
        ok = [d[c]["verifie_par_nos_tests"] == "oui" for c in crits]
        c = couleurs[s]
        ax.fill(ang + ang[:1], v + v[:1], color=c, alpha=0.08, lw=0)
        ax.plot(ang + ang[:1], v + v[:1], color=c, lw=1.8, label=s)
        for a, n, t in zip(ang, v, ok):
            ax.plot(a, n, "o", ms=7.5, color=c, mfc=c if t else "white", mew=2, zorder=3)
    ax.set_ylim(0, 3.35)
    ax.set_yticks([1, 2, 3], ["1", "2", "3"], fontsize=9, color=TEXTE2)
    ax.set_rlabel_position(360 / len(crits) / 2)
    noms = {"Communauté, documentation": "Documentation", "Interface d'administration": "Interface"}
    ax.set_xticks(ang, [noms.get(k, k) for k in crits], fontsize=11)
    ax.tick_params(axis="x", pad=14)
    ax.grid(color=GRILLE, lw=1)
    ax.spines["polar"].set_color(GRILLE)
    h = [plt.Line2D([], [], color=couleurs[s], lw=3) for s in sols]
    h += [plt.Line2D([], [], marker="o", ls="", ms=8, color=TEXTE2, mfc=TEXTE2, mew=2),
          plt.Line2D([], [], marker="o", ls="", ms=8, color=TEXTE2, mfc="white", mew=2)]
    fig.legend(h[:len(sols)], sols, frameon=False, fontsize=10.5, loc="lower center",
               ncol=len(sols), bbox_to_anchor=(0.5, -0.01), handlelength=1.6, columnspacing=1.4)
    fig.legend(h[len(sols):], ["vérifié par nos tests", "non testé (d'après la documentation)"], frameon=False,
               fontsize=10.5, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.06))
    save(fig, "comparatif-radar.png")



# Répartition du travail : commits et heures
def repartition():
    commits = {r["qui"]: int(r["commits"]) for r in lire("commits.csv")}
    j = lire("journal.csv")
    heures_ = {q: sum(int(r["duree_min"]) for r in j if r["qui"] == q) for q in ["Tao", "Alex"]}
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.6))
    for ax, titre, vals, fmt in [
        (axes[0], "Commits", commits, lambda v: f"{v} commits"),
        (axes[1], "Heures", heures_, h_min),
    ]:
        qui = ["Tao", "Alex"]
        tot = sum(vals[q] for q in qui)
        ax.pie([vals[q] for q in qui], colors=[COULEUR[q] for q in qui], startangle=90, counterclock=False,
               wedgeprops=dict(width=0.38, edgecolor="white", linewidth=2))
        ax.text(0, 0.08, titre, ha="center", va="center", fontsize=11, fontweight="semibold")
        ax.text(0, -0.14, fmt(tot) if fmt is h_min else f"{tot} au total", ha="center", va="center",
                fontsize=9.5, color=TEXTE2)
        for k, q in enumerate(qui):
            ax.text(0, -1.25 - 0.2 * k, f"{q} : {fmt(vals[q])} ({round(100 * vals[q] / tot)} %)",
                    ha="center", va="center", fontsize=10.5, color=COULEUR[q], fontweight="semibold")
        ax.set_xlim(-1.3, 1.3)
        ax.set_ylim(-1.75, 1.15)
        ax.set_aspect("equal")
    save(fig, "repartition.png")

planning()
coupures()
qui()
avancement()
perfs()
heures()
couts()
radar()
repartition()
print("Graphiques écrits dans", OUT)
