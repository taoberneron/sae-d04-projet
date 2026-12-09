# Migration des VM de l'ESXi vers Proxmox

*Auteur : Alex*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Ajouter Proxmox dans Veeam

[Veeam](veeam.md) a besoin d'une petite VM sur [pve-sae](installation-proxmox.md), veeam-worker, pour écrire les disques côté Proxmox.

![veeam-worker-proxmox](img/serveur2/veeam-worker-proxmox.jpg)

Le worker de Veeam sur pve-sae (10.202.67.1) est en ligne (en rouge).
