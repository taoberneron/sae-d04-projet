# Installation de Proxmox VE sur pve-sae

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Installer Proxmox sur deux SSD en miroir

On a installé Proxmox VE sur les deux premiers SSD, en miroir ZFS : si un disque lâche, le système tourne encore.

### 2. Passer sur les dépôts gratuits

La première mise à jour a échoué : les dépôts par défaut demandent un abonnement payant. On les a désactivés et on a mis le dépôt gratuit.

### 3. Créer le stockage des VM en RAID 10

Les quatre autres SSD forment le pool vmdata, où vont les disques des VM.
