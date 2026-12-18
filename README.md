# Sortir de VMware : notre recommandation

SAÉ 3.DevCloud.04 · Tao Berneron et Alexandre Dimopoulos · BUT R&T 2e année, IUT de Béziers · décembre 2026

**La demande.** L'entreprise veut sortir de VMware, dont les licences augmentent. On nous a demandé de tester des alternatives sur deux serveurs et de recommander la moins chère qui fasse le même travail.

**Notre recommandation : Proxmox VE pour les serveurs Linux, [Hyper-V](docs/hyper-v.md) pour les serveurs Windows.**

| Solution | Coût sur 3 ans¹ | Facilité | Résiste aux pannes | Notre avis |
|---|---:|---|---|---|
| VMware (situation actuelle) | 27 100 € | bonne | bonne (non testée) | trop cher |
| **Proxmox VE + [Hyper-V](docs/hyper-v.md)** | **5 500 €** | bonne | bonne, prouvée | **recommandé** |
| Proxmox VE seul | 7 700 € | bonne | bonne, prouvée | bon choix si peu de Windows |
| Hyper-V seul | 4 900 € | bonne | non testée | paie Windows même pour Linux |
| [XCP-ng](docs/essais-xcpng-incus-pve7.md) | 9 300 € | moyenne | bonne (non testée) | rien de plus que Proxmox, plus cher |
| [KVM seul](docs/kvm-seul.md) | 3 300 € | faible | faible | tout se fait à la main |

**L'économie.** Passer de VMware à Proxmox VE + Hyper-V économise environ **21 700 € sur 3 ans** pour 2 serveurs, support compris. Les licences Windows (3 300 €) restent dues dans tous les cas, quel que soit le choix.

<p align="center"><img src="docs/img/synthese/comparatif-radar.png" alt="Comparatif des hyperviseurs testés" width="520"></p>

*Notes de 1 à 3 par critère. Rond plein : vérifié par nos tests ; rond vide : non testé. Détail dans le [rapport](RAPPORT.md#7-comparatif-technique).*

**Ce que nous avons prouvé**

- Les 4 serveurs virtuels sont sortis de VMware sans perte de données, avec une coupure de 5 à 30 minutes chacun.
- Si un serveur tombe en panne, ses machines redémarrent seules ailleurs en 3 minutes.
- Une panne de disque ne coupe rien : aucun service n'a été interrompu pendant le test.
- Une machine peut être déplacée d'un serveur à l'autre sans être arrêtée (coupure de 11 millièmes de seconde).

**Risques et limites**

- Le stockage réparti a été testé sur un seul serveur physique ; en production, il en faut trois.
- Le support payant de Proxmox est conseillé en production, et l'équipe devra être formée à Proxmox.
- Le prix de VMware est une estimation : Broadcom ne publie pas de tarif, seul un devis le confirmera.

**Le coût du projet en temps** : environ 55 heures de travail à deux, du 7 au 18 décembre (dont 35 heures estimées après coup).

![Heures passées par thème et par personne](docs/img/synthese/heures-par-theme.png)

<p align="center"><img src="docs/img/synthese/repartition.png" alt="Répartition des commits et des heures entre Tao et Alex" width="520"></p>

*Qui a fait quoi : nombre de commits de chacun (hors commit de fusion) et heures du [journal](docs/journal.md).*

¹ Scénario : 2 serveurs de 24 cœurs, 3 ans, 10 serveurs virtuels dont 3 Windows. Prix publics de Proxmox, Microsoft et Vates relevés en décembre 2026 ; estimation publique pour VMware. Hypothèses et sources dans le rapport technique, partie 8.

---

## Le rendu complet

| Niveau | Contenu |
|---|---|
| 1. Cette synthèse | la recommandation, en une page |
| 2. [Rapport technique](RAPPORT.md) | ce qui a été fait et mesuré, les comparatifs technique et financier, la gestion de projet, l'usage de l'IA |
| 3. [Annexes](docs) | une page par sujet, avec les captures, le code et les preuves |
| [Rendu en PDF](rendu/rendu-sae-d04.pdf) | les trois niveaux dans un seul fichier |

Code Ansible : [inventory](inventory), [playbooks](playbooks), [roles](roles). Données et scripts des graphiques : [donnees](donnees), [scripts](scripts).
