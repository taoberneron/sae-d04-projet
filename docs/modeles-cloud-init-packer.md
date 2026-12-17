# Modèles de VM : cloud-init et Packer

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Créer un modèle avec cloud-init

Le modèle 9000 part de l'image officielle Debian 13. cloud-init règle chaque clone à son premier démarrage.

![fig22-cloudinit](img/fig22-cloudinit.png)

Le modèle 9000 (1) et ses réglages cloud-init (2 et 3) : utilisateur debian, aucun mot de passe, connexion par clé SSH, adresse en DHCP. Chaque VM clonée reçoit ces réglages à son premier démarrage.

### 2. Construire le même modèle avec Packer

Packer crée le modèle 9001 tout seul, avec l'agent QEMU et node_exporter déjà installés.
