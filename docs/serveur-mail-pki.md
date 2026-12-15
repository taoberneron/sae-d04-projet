# Serveur mail et autorité de certification

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Créer le serveur mail

La VM srv-mail reçoit les mails d'[Alertmanager](supervision.md).

![fig31-srv-mail](img/fig31-srv-mail.png)

La VM srv-mail (1). Le cadre 2 montre qu'elle tourne sur [pve-sae](installation-proxmox.md), le cadre 3 son adresse 10.202.67.18. Le cadre 4 est la note : Postfix et Dovecot, pour recevoir les alertes d'Alertmanager.
