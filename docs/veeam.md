# Veeam Backup & Replication

*Auteur : Alex*

[Retour au rapport](../RAPPORT.md)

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
