# Schéma Isomesh

*Auteur : Tao · Dates : 14/12, 16/12 · Temps passé : ≈ 45 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Le sujet demandait un schéma de l'infrastructure avec Isomesh. Il tourne dans Docker sur [srv-monitor](supervision.md). Le schéma part de l'inventaire réel, puis on y a ajouté le serveur 2, le domaine et un poste client.

## Ce qu'on a fait

### 1. Relever le réseau

Isomesh a d'abord relevé tout seul les machines du réseau du serveur 1.

![fig28b-isomesh-scan](img/fig28b-isomesh-scan.png)

Le relevé automatique du réseau (1), fait avec Nmap. Le cadre 2 montre les machines trouvées dans 10.202.67.0/24, le cadre 3 en donne le nombre (15). Le cadre 4 : 0 erreur.

### 2. Dessiner le schéma

On a fait le premier schéma à partir de cet inventaire.

![fig28-isomesh](img/fig28-isomesh.png)

Le premier schéma Isomesh, fait le 14/12 à partir de l'inventaire du serveur 1 (1). Le cadre 2 compte 23 éléments, 22 liaisons et 4 zones. Le cadre 3 montre les outils : inventaire, plan IP, baies, documentation.

### 3. Ajouter le serveur 2

Le 16/12, on a ajouté [HV-ALEX](hyper-v.md), ses VM et les trois réseaux communs.

![20261216-0809_isomesh-serveurs-1-et-2](img/20261216-0809_isomesh-serveurs-1-et-2.png)

Le schéma du 16/12 au matin : le serveur 1 et ses VM, le serveur 2 (HV-ALEX) et ses VM, et les trois réseaux communs SERVEURS, CLIENTS et ADMIN.

### 4. Ajouter le domaine et un poste client

![20261216-1410_isomesh-papa-srv-debian](img/20261216-1410_isomesh-papa-srv-debian.png)

Le même schéma l'après-midi : le poste d'Alex est ajouté dans le VLAN 120 CLIENTS, avec le domaine [taoalex.lan](domaine-ad-dhcp-gpo.md).

### 5. Refaire le schéma plus lisible

Le schéma du 16/12 mettait tout sur une seule grande zone : 35 liaisons qui se croisaient et des étiquettes illisibles. Le 18/12, on l'a redessiné dans Isomesh pour qu'il se lise de haut en bas :

- en haut, le switch de la salle 202 (10.202.0.0/16, notre plage 10.202.67.0/24), relié aux deux serveurs ;
- à gauche, le serveur 1 [pve-sae](installation-proxmox.md) (10.202.67.1, Proxmox VE 9.3.1) et ses VM : srv-debian .10 (NFS), srv-docker .11 ([GLPI](glpi-nfs.md)), lab-dhcp .13, [srv-monitor](supervision.md) .14 (supervision, Isomesh), kvm-nu .15, [srv-mail](serveur-mail-pki.md) .18, srv-nms .19 ([LibreNMS](librenms.md)), pve-n1 à n4 .51 à .54 ([cluster](cluster.md) [CEPH](ceph.md)) ;
- à droite, le serveur 2 HV-ALEX (10.202.67.3, Windows Server 2025 et Hyper-V) avec srv-win .12 (AD, DNS, DHCP) et srv-veeam .16 dans le domaine taoalex.lan, et la passerelle gw-hv .21 ;
- entre les deux, un seul tunnel [VXLAN](sdn-vxlan.md) `saez` (UDP 4789) de pve-sae vers gw-hv ;
- en bas, les trois VLAN portés par gw-hv : 110 SERVEURS (10.10.110.0/24, passerelle .254), 120 CLIENTS (10.10.120.0/24, DHCP par srv-win, poste PAPA) et 130 ADMIN (10.10.130.0/24, passerelle .254).

Chaque VM est posée dans la zone de son serveur au lieu d'y être reliée par un câble : il ne reste que 7 liaisons, toutes utiles.

![20261218-1100_isomesh-refait](img/20261218-1100_isomesh-refait.png)

Le schéma refait du 18/12 : le switch de la salle 202, les deux serveurs, le tunnel VXLAN et les trois VLAN.

## Résultat

| Mesure | Résultat |
|---|---|
| Schéma du 16/12 | 7 zones, 35 liaisons, 0 erreur |
| Schéma refait du 18/12 | 18 éléments, 7 zones, 7 liaisons, 0 erreur, 3 avertissements |
| Conteneur | lecture seule, droits réduits, 512 Mo au plus |
