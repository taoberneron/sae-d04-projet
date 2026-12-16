# Carte du réseau LibreNMS

*Auteur : Tao · Dates : 14/12 · Temps passé : ≈ 35 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

En plus du schéma dessiné, LibreNMS découvre le réseau tout seul, en SNMP et en LLDP, et tient la carte à jour. Il tourne dans la VM srv-nms.

## Ce qu'on a fait

### 1. Créer la VM de LibreNMS

![fig33-srv-nms](img/fig33-srv-nms.png)

La VM srv-nms (1), qui fait tourner LibreNMS. Le cadre 3 montre son adresse 10.202.67.19. Le cadre 4 est la note : LibreNMS dans Docker, carte du réseau en SNMP et LLDP.

### 2. Laisser LibreNMS découvrir les machines

LibreNMS interroge le réseau en SNMP et trouve les machines seul.

![fig29b-librenms-devices](img/fig29b-librenms-devices.png)

La liste des machines découvertes (1). Le cadre 2 montre [pve-sae](installation-proxmox.md) et srv-debian, le cadre 3 [srv-mail](serveur-mail-pki.md), le cadre 4 les nœuds du [cluster](cluster.md). Toutes ont un trait vert à gauche : elles répondent.

### 3. Obtenir la carte des liens

Avec LLDP, il dessine qui est branché à qui.

![fig29-librenms](img/fig29-librenms.png)

La carte que LibreNMS a dessinée seul à partir de LLDP. Le cadre 1 est pve-sae, au centre. Les autres cadres sont les nœuds du cluster (.51 à .54), [srv-monitor](supervision.md) (.14), srv-mail (.18) et lab-dhcp (.13). Chaque flèche est un lien réseau découvert.

## Résultat

| Mesure | Résultat |
|---|---|
| Création de srv-nms | 7 s |
| Découverte | 8 machines en SNMP, 3 en ping, 34 liens, en 3 min 37 s |
| Sécurité | SNMP accepté seulement depuis srv-nms |
