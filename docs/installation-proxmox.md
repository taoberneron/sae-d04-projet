# Installation de Proxmox VE sur pve-sae

*Auteur : Tao · Dates : 07/12 · Temps passé : 4 h 36 (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Le serveur 1 (HPE DL360 Gen10 Plus) a été préparé dans l'iLO, puis Proxmox VE 9.3.1 a été installé sur deux SSD en miroir ZFS. Les quatre autres SSD forment le pool vmdata, en RAID 10 ZFS, pour les disques des VM. On est passé sur les dépôts gratuits de Proxmox, puis on a créé deux ponts réseau : vmbr0 pour la salle, vmbr1 isolé pour le labo.

## Ce qu'on a fait

### 1. Installer Proxmox sur deux SSD en miroir

On a installé Proxmox VE sur les deux premiers SSD, en miroir ZFS : si un disque lâche, le système tourne encore.

### 2. Passer sur les dépôts gratuits

La première mise à jour a échoué : les dépôts par défaut demandent un abonnement payant. On les a désactivés et on a mis le dépôt gratuit.

### 3. Créer le stockage des VM en RAID 10

Les quatre autres SSD forment le pool vmdata, où vont les disques des VM.

### 4. Créer les réseaux

Un pont pour la salle, un pont isolé pour le labo et le [cluster de test](cluster.md).

## Résultat

| Mesure | Résultat |
|---|---|
| Système | Proxmox VE 9.3.1, miroir ZFS sur 2 SSD |
| Mise à jour | refusée avec les dépôts payants, réussie avec le dépôt gratuit |
| vmdata | RAID 10 ZFS, 1,73 Tio, créé en 1 s |
| Réseau | vmbr0 sur la salle, vmbr1 sans port physique, les deux VLAN aware |

## Preuves

- Code [Ansible](ansible.md) : [pve_base](../roles/pve_base) · [02-pve-base.yml](../playbooks/02-pve-base.yml)
