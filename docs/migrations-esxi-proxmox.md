# Migration des VM de l'ESXi vers Proxmox

*Auteur : Alex*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Ajouter Proxmox dans Veeam

[Veeam](veeam.md) a besoin d'une petite VM sur [pve-sae](installation-proxmox.md), veeam-worker, pour écrire les disques côté Proxmox.

![veeam-worker-proxmox](img/serveur2/veeam-worker-proxmox.jpg)

Le worker de Veeam sur pve-sae (10.202.67.1) est en ligne (en rouge).

### 2. Restaurer srv-docker sur Proxmox

srv-debian est passée la première, le 09/12 de 09:54 à 10:14, puis srv-docker de 10:14 à 10:22. Après la dernière sauvegarde, Veeam recrée la VM sur pve-sae.

![veeam-restore-srv-docker](img/serveur2/veeam-restore-srv-docker.jpg)

La restauration de srv-docker sur Proxmox a réussi en 2 min 33 s (1). Veeam a ajouté lui-même les pilotes VirtIO (2).

### 3. Basculer srv-win en Instant Recovery

srv-win démarre sur Proxmox directement depuis la sauvegarde, puis Veeam copie ses disques pendant qu'elle tourne.

![veeam-instant-recovery-srv-win](img/serveur2/veeam-instant-recovery-srv-win.jpg)

L'Instant Recovery de srv-win : les disques sont publiés en 1 min 32 s (2), puis la VM démarre (1).

![veeam-migration-srv-win](img/serveur2/veeam-migration-srv-win.jpg)

La copie finale des disques de srv-win vers Proxmox réussit (1), en 3 min 10 s (2).

![veeam-journaux-srv-win](img/serveur2/veeam-journaux-srv-win.jpg)

Le journal du 10/12 montre l'ordre (en rouge) : sauvegardes de srv-win, Instant Recovery à 10:22, migration à 10:25.

### 4. Éteindre les VM de départ

Côté [vCenter](esxi-vcenter.md), les anciennes VM restent éteintes, pour revenir en arrière si besoin.

![vcenter-vm-eteintes](img/serveur2/vcenter-vm-eteintes.jpg)

Dans le vCenter, srv-debian, srv-docker et srv-win sont hors tension (en rouge). Seuls srv-veeam et le vCenter tournent encore.
