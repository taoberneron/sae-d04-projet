# Domaine taoalex.lan

*Auteur : Alex*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Créer le domaine sur srv-win

srv-win devient contrôleur du domaine taoalex.lan. Les serveurs et le poste PAPA y sont joints.

![ad-ordinateurs](img/serveur2/ad-ordinateurs.png)

Dans le dossier Computers (2), on voit les machines jointes au domaine (1) : PAPA, SRV-DEBIAN et srv-veeam (nom WIN-M1U01…).

### 2. Remplir le DNS

Chaque serveur a son nom dans la zone taoalex.lan.

![dns-zone-taoalex](img/serveur2/dns-zone-taoalex.png)

La zone taoalex.lan (1) contient les adresses de tous les serveurs (2) : hv-alex, [pve-sae](installation-proxmox.md), srv-debian, srv-docker, srv-veeam et srv-win.
