# Serveur mail et autorité de certification

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Créer le serveur mail

La VM srv-mail reçoit les mails d'[Alertmanager](supervision.md).

![fig31-srv-mail](img/fig31-srv-mail.png)

La VM srv-mail (1). Le cadre 2 montre qu'elle tourne sur [pve-sae](installation-proxmox.md), le cadre 3 son adresse 10.202.67.18. Le cadre 4 est la note : Postfix et Dovecot, pour recevoir les alertes d'Alertmanager.

### 2. Recevoir une alerte

On a arrêté un service sur [pve-n4](pve-n4.md) : le mail d'alerte, puis le mail de fin d'alerte, sont arrivés dans Thunderbird.

![fig32-thunderbird](img/fig32-thunderbird.png)

Les deux mails reçus dans Thunderbird. À gauche, l'alerte (FIRING, cadres 1 et 3) reçue le 14/12 à 10:09, pour pve-n4 (4). À droite, la fin d'alerte (RESOLVED, cadres 5 et 7) reçue à 10:14.
