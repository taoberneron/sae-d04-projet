# Installation de Proxmox VE sur pve-sae

*Auteur : Tao · Dates : 07/12 · Temps passé : 4 h 36 (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Le serveur 1 (HPE DL360 Gen10 Plus) a été préparé dans l'iLO, puis Proxmox VE 9.3.1 a été installé sur deux SSD en miroir ZFS. Les quatre autres SSD forment le pool vmdata, en RAID 10 ZFS, pour les disques des VM. On est passé sur les dépôts gratuits de Proxmox, puis on a créé deux ponts réseau : vmbr0 pour la salle, vmbr1 isolé pour le labo.

## Ce qu'on a fait

### 1. Installer Proxmox sur deux SSD en miroir

On a installé Proxmox VE sur les deux premiers SSD, en miroir ZFS : si un disque lâche, le système tourne encore.

![fig02-pve-sae-summary](img/fig02-pve-sae-summary.png)

On ouvre le serveur pve-sae (1) puis son résumé (2). Le cadre 3 montre la version installée : Proxmox VE 9.3.1. En haut, on voit aussi le processeur (48 cœurs) et les 125 Gio de mémoire du serveur.

### 2. Passer sur les dépôts gratuits

La première mise à jour a échoué : les dépôts par défaut demandent un abonnement payant. On les a désactivés et on a mis le dépôt gratuit.

![fig03-depots](img/fig03-depots.png)

Dans la liste des dépôts (1 et 2), les dépôts payants « enterprise » sont désactivés. Le cadre 3 confirme que les mises à jour arrivent bien par le dépôt gratuit. L'avertissement jaune dit seulement que ce dépôt n'est pas conseillé en production.

### 3. Créer le stockage des VM en RAID 10

Les quatre autres SSD forment le pool vmdata, où vont les disques des VM.

![fig05-zfs-vmdata](img/fig05-zfs-vmdata.png)

Le cadre 1 montre que vmdata est en ligne, sans erreur. Les cadres 2 et 3 sont les deux miroirs de deux SSD : c'est le RAID 10. Un disque de chaque miroir peut tomber sans perte.

### 4. Créer les réseaux

Un pont pour la salle, un pont isolé pour le labo et le [cluster de test](cluster.md).

![fig06-reseau](img/fig06-reseau.png)

Les cadres 1 et 2 montrent les deux ponts. vmbr0 est branché sur la carte nic0, reliée au switch de la salle. vmbr1 n'a aucune carte : c'est un réseau interne au serveur, pour le labo. Les deux acceptent les VLAN.

## Résultat

| Mesure | Résultat |
|---|---|
| Système | Proxmox VE 9.3.1, miroir ZFS sur 2 SSD |
| Mise à jour | refusée avec les dépôts payants, réussie avec le dépôt gratuit |
| vmdata | RAID 10 ZFS, 1,73 Tio, créé en 1 s |
| Réseau | vmbr0 sur la salle, vmbr1 sans port physique, les deux VLAN aware |

## Preuves

- Code [Ansible](ansible.md) : [pve_base](../roles/pve_base) · [02-pve-base.yml](../playbooks/02-pve-base.yml)
