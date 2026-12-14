# Veeam Backup & Replication

*Auteur : Alex · Dates : 08/12, 09/12, 14/12 · Temps passé : ≈ 1 h 49 (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Veeam (édition Community, gratuite) tourne dans la VM Windows srv-veeam. Il sauvegarde les VM pendant qu'elles tournent, en passant par le [vCenter](esxi-vcenter.md). C'est aussi lui qui a déplacé les VM de l'ESXi vers Proxmox. Les sauvegardes sont sur un disque de 200 Go en ReFS.

## Ce qu'on a fait

### 1. Installer Veeam

Sur srv-veeam, avec un disque de 200 Go en ReFS pour les sauvegardes.

![veeam-installe](img/serveur2/veeam-installe.png)

Veeam Backup & Replication 13.2 (1) est installé sur srv-veeam (2).

![veeam-depot](img/serveur2/veeam-depot.png)

Le dépôt de sauvegarde est sur le disque V: de srv-veeam (en rouge).

### 2. Sauvegarder les VM à chaud

Veeam passe par le [vCenter](esxi-vcenter.md) pour copier les VM pendant qu'elles tournent.

![veeam-sauvegarde-debian-docker](img/serveur2/veeam-sauvegarde-debian-docker.jpg)

La sauvegarde à chaud de srv-debian et srv-docker réussit (1), en 4 min 43 s (2).

![veeam-sauvegarde-srv-win](img/serveur2/veeam-sauvegarde-srv-win.jpg)

La sauvegarde complète de srv-win (1) réussit en 2 min 52 s (2).

### 3. Vérifier après le déplacement de srv-veeam

srv-veeam a été déplacée vers Proxmox. On a vérifié que ses sauvegardes étaient encore lisibles.

![veeam-point-srv-win](img/serveur2/veeam-point-srv-win.jpg)

Le 14/12, après le déplacement de srv-veeam vers Proxmox. En rouge en haut : Veeam ouvre le point de sauvegarde de srv-win du 10/12. En rouge en bas : les dossiers de srv-win sont lisibles. Les sauvegardes ont donc survécu au déplacement.

## Résultat

| Mesure | Résultat |
|---|---|
| Installation | 26 min |
| Sauvegarde à chaud de srv-docker et srv-debian | 4 min 43 s, aucun ping perdu |
| Sauvegarde à chaud de srv-win | 2 min 52 s |
| Après le déplacement de srv-veeam | sauvegardes saines, fichiers de srv-win lisibles |

La machine n'a pas été renommée, car la base de Veeam est liée à son nom. Les sauvegardes restent sur le même serveur que les VM : une copie ailleurs reste à prévoir.
