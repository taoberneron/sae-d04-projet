# Carte du réseau LibreNMS

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Créer la VM de LibreNMS

![fig33-srv-nms](img/fig33-srv-nms.png)

La VM srv-nms (1), qui fait tourner LibreNMS. Le cadre 3 montre son adresse 10.202.67.19. Le cadre 4 est la note : LibreNMS dans Docker, carte du réseau en SNMP et LLDP.

### 2. Laisser LibreNMS découvrir les machines

LibreNMS interroge le réseau en SNMP et trouve les machines seul.

![fig29b-librenms-devices](img/fig29b-librenms-devices.png)

La liste des machines découvertes (1). Le cadre 2 montre [pve-sae](installation-proxmox.md) et srv-debian, le cadre 3 [srv-mail](serveur-mail-pki.md), le cadre 4 les nœuds du [cluster](cluster.md). Toutes ont un trait vert à gauche : elles répondent.
