# Hyper-V sur le serveur 2

*Auteur : Alex*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Préparer les disques

Dans l'iLO : un disque pour le système, un RAID 1 pour les VM en service, un RAID 5 pour le reste.

![ilo-avant-raid](img/serveur2/ilo-avant-raid.jpg)

Avant le RAID, l'iLO voit 6 disques et 6 volumes, un par disque (en rouge).

![ilo-raid-volumes](img/serveur2/ilo-raid-volumes.jpg)

Les volumes créés dans l'iLO le 14/12. En rouge : le disque système (MR Volume 1, 960 Go), VM-SECOND en RAID 5 (1,92 To, 3 disques) et VM-ACTIVES en RAID 1 (960 Go, 2 disques).

![hv-alex-disques](img/serveur2/hv-alex-disques.png)

Vu de Windows : D: VM-ACTIVES et E: VM-SECOND en ReFS (1). En bas (2), chaque volume RAID apparaît comme un seul disque.

### 2. Installer Windows Server et Hyper-V

HV-ALEX reçoit son adresse et un accès SSH pour l'administrer à distance. Un commutateur virtuel relie les VM au réseau de la salle.

![hv-alex-ip-ssh](img/serveur2/hv-alex-ip-ssh.png)

Dans la console de HV-ALEX. En haut, le ping vers [pve-sae](installation-proxmox.md) passe. En rouge : l'adresse 10.202.67.3 de HV-ALEX, puis le service SSH (sshd) qui tourne, pour l'administrer à distance.

![hyperv-vswitch](img/serveur2/hyperv-vswitch.png)

Le commutateur vSwitch-SAE (1) est branché sur la carte 10 GbE du serveur, en réseau externe (2).

### 3. Ramener srv-win et srv-veeam

Leurs disques ont été convertis et copiés directement depuis pve-sae, puis elles ont redémarré sur Hyper-V.

![hyperv-vm](img/serveur2/hyperv-vm.png)

Sur HV-ALEX (2), les trois VM tournent (1) : gw-hv, srv-veeam et srv-win.

![proxmox-vm-253-254](img/serveur2/proxmox-vm-253-254.jpg)

Sur pve-sae, les copies de srv-win et srv-veeam (1) sont arrêtées (2) depuis leur retour sur Hyper-V.
