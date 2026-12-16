# Domaine taoalex.lan

*Auteur : Alex · Dates : 15/12, 16/12 · Temps passé : ≈ 1 h 15 (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Les deux serveurs partagent un même domaine Active Directory, taoalex.lan. srv-win en est le contrôleur : elle porte l'annuaire, le DNS, le DHCP du VLAN 120 (clients) et l'heure du domaine, qu'elle prend sur [pve-sae](installation-proxmox.md) car le réseau de l'école bloque le [NTP](ntp.md) de Windows. Une GPO déploie l'agent [GLPI](glpi-nfs.md).

## Ce qu'on a fait

### 1. Créer le domaine sur srv-win

srv-win devient contrôleur du domaine taoalex.lan. Les serveurs et le poste PAPA y sont joints.

![ad-ordinateurs](img/serveur2/ad-ordinateurs.png)

Dans le dossier Computers (2), on voit les machines jointes au domaine (1) : PAPA, SRV-DEBIAN et srv-veeam (nom WIN-M1U01…).

### 2. Remplir le DNS

Chaque serveur a son nom dans la zone taoalex.lan.

![dns-zone-taoalex](img/serveur2/dns-zone-taoalex.png)

La zone taoalex.lan (1) contient les adresses de tous les serveurs (2) : hv-alex, [pve-sae](installation-proxmox.md), srv-debian, srv-docker, srv-veeam et srv-win.

### 3. Distribuer les adresses du VLAN 120

Le DHCP de srv-win donne les adresses aux postes clients.

![dhcp-etendue-vlan120](img/serveur2/dhcp-etendue-vlan120.png)

L'étendue 10.10.120.0 du VLAN 120 est active (en rouge).

![dhcp-options-vlan120](img/serveur2/dhcp-options-vlan120.png)

Les options données aux clients (en rouge) : la passerelle 10.10.120.254, le DNS et le [NTP](ntp.md) sur srv-win (10.202.67.12), et le domaine taoalex.lan.

### 4. Déployer l'agent GLPI par GPO

Au démarrage, chaque poste du domaine installe l'agent [GLPI](glpi-nfs.md).

![gpo-agent-glpi](img/serveur2/gpo-agent-glpi.png)

La GPO Agent GLPI (2) est liée au domaine, en deuxième position (1).

![gpo-agent-glpi-script](img/serveur2/gpo-agent-glpi-script.png)

Dans les paramètres de la GPO, un script de démarrage (1) : install-glpi-agent.cmd (2).

## Résultat

| Mesure | Résultat |
|---|---|
| srv-veeam | jointe au domaine sans changer de nom |
| DHCP du VLAN 120 | un client de test reçoit 10.10.120.50 |
| DNS | les noms des serveurs répondent depuis [pve-sae](installation-proxmox.md) |
| srv-debian | jointe au domaine le 16/12 |
| GPO Agent [GLPI](glpi-nfs.md) | PAPA inventorié dans GLPI le 16/12 |

Incident : la commande de création du domaine a d'abord été lancée sur [HV-ALEX](hyper-v.md) au lieu de srv-win. On a retiré les rôles de HV-ALEX et refait la création sur srv-win.
