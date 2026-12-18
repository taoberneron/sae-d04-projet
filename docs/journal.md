# Journal de bord

[Retour au rapport](../RAPPORT.md)

Chaque ligne est une action, avec son heure de début (heure de Paris) et sa durée. Les durées **mesurées** viennent de notre suivi horodaté (début et fin notés sur le moment). Les durées marquées **≈** sont estimées après coup, à partir des captures et des commits. 

Ce journal a été reconstruit le 18/12 à partir de notre suivi d'origine, pour corriger des heures qui ne correspondaient pas aux captures. Les dates des commits sont celles de la rédaction dans le dépôt, pas celles des actions.

## Lundi 7 décembre 2026

| Heure | Durée | Qui | Action |
|---|---|---|---|
| 09:12 | 1 h 10 | Tao | Inventorier le serveur 1 dans l'iLO et installer Proxmox VE sur deux SSD en miroir ZFS |
| 10:00 | ≈ 15 min | Alex | Réinitialiser l'iLO du serveur 2 |
| 10:21 | 21 min | Alex | Télécharger l'ISO ESXi 8.0 U3 HPE et vérifier son empreinte SHA256 |
| 10:22 | 21 min | Tao | Passer pve-sae de 10.202.8.1 à 10.202.67.1 après un conflit d'adresse |
| 10:35 | ≈ 30 min | Tao | Faire le plan d'adressage du groupe (10.202.67.0/24) |
| 10:42 | 27 min | Alex | Installer l'ESXi 8.0.3 par l'iLO |
| 11:09 | 14 min | Alex | Donner son adresse de gestion à l'ESXi et ouvrir l'interface web |
| 11:23 | 18 min | Alex | Envoyer les ISO et passer l'ESXi en 10.202.67.2 après le même conflit d'adresse |
| 11:45 | 1 h 20 | Alex | Mettre à jour le firmware du serveur 2 avec le SPP (pause de midi comprise) |
| 11:46 | 2 h 19 | Tao | Tenter la mise à jour SPP du serveur 1, abandonnée (outil bloqué à l'inventaire) |
| 13:05 | 10 min | Alex | Sortir l'ESXi de maintenance et vérifier |
| 13:15 | 1 h 10 | Alex | Créer et installer la VM srv-docker (Debian 13) |
| 13:39 | 1 h 16 | Alex | Créer et installer la VM srv-win (Windows Server 2025) |
| 14:20 | 20 min | Tao | Passer sur les dépôts gratuits et mettre Proxmox à jour (9.3.1) |
| 14:45 | 12 min | Tao | Créer le stockage des VM vmdata en RAID 10 ZFS |
| 14:56 | 30 min | Alex | Constater que le vCenter 8.0.1 refuse l'ESXi 8.0.3 et décider de redescendre en 8.0.1 |
| 14:58 | 4 min | Tao | Créer les ponts réseau vmbr0 (VLAN) et vmbr1 (isolé) |
| 15:07 | 10 min | Tao | Télécharger l'ISO des pilotes VirtIO |
| 15:18 | 4 min | Tao | Installer node_exporter sur pve-sae et créer le compte de lecture prometheus@pve |
| 15:26 | 24 min | Alex | Télécharger l'ESXi 8.0.1 et le vCenter 8.0.1, créer datastore2 |
| 15:28 | 11 min | Tao | Créer le conteneur lab-dhcp, tester le DHCP des VLAN 10 et 20 et l'isolement |
| 15:40 | 51 min | Tao | Créer les VM pve-n1 à pve-n3 et y installer Proxmox |
| 16:31 | 8 min | Tao | Former le cluster sae-cluster |
| 16:39 | 6 min | Tao | Installer CEPH (3 moniteurs, 6 OSD) et créer le pool vm-ceph |
| 16:45 | ≈ 10 min | Tao | Créer la VM de test 900 sur CEPH |
| 22:20 | 5 min | Alex | Annuler l'installeur 8.0.1 et redémarrer sur l'ESXi existant |
| 22:33 | 11 min | Alex | Copier srv-docker et srv-win sur datastore2 avant la réinstallation |
 
## Mardi 8 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 08:40 | 6 min | Tao | Ouvrir l'accès SSH par clé et relever l'état du cluster |
| 08:45 | 1 h 15 | Alex | Charger l'installeur ESXi 8.0.1 par l'iLO à travers le VPN |
| 08:46 | 1 min | Tao | Prendre un snapshot des nœuds avant les tests |
| 08:48 | ≈ 4 min | Tao | Migrer à chaud la VM 900 (10,8 s, 11 ms d'arrêt) |
| 08:52 | 3 min | Tao | Corriger le décalage d'heure qui mettait CEPH en alerte |
| 09:07 | 6 min | Tao | Mettre la VM 900 en HA et couper pve-n2 à 09:08:59 (relance en 2 min 59 s) |
| 09:16 | 2 min | Tao | Faire de pve-sae le serveur d'heure des nœuds |
| 09:17 | 15 min | Tao | Couper un disque puis un nœud CEPH (0 ping perdu) |
| 09:36 | 4 min | Tao | Sauvegarder puis restaurer la VM 900 (11,9 s puis 6,7 s) |
| 09:43 | 20 min | Tao | Monter srv-monitor : Prometheus, Grafana et 4 règles d'alerte |
| 10:03 | 13 min | Alex | Installer l'ESXi 8.0.1 sur le premier SSD |
| 10:07 | 58 min | Tao | Installer KVM seul, cloner une VM et la migrer vers Proxmox |
| 10:33 | 4 min | Alex | Fixer l'adresse, le nom et le SSH de l'ESXi |
| 10:38 | 17 min | Alex | Remettre srv-docker et srv-win dans l'ESXi en matériel v20 |
| 10:51 | 54 min | Tao | Mesurer les disques avec fio (ZFS VirtIO, SATA émulé, CEPH) |
| 11:05 | ≈ 20 min | Alex | Créer la VM srv-debian |
| 14:25 | 2 min | Alex | Lancer un premier déploiement du vCenter, interrompu (VPN trop lent) |
| 14:44 | 1 min | Alex | Poser la clé SSH root sur srv-docker |
| 14:45 | 15 min | Alex | Déployer GLPI et MariaDB sur srv-docker |
| 15:00 | 21 min | Alex | Télécharger le vCenter 8.0.1 depuis srv-docker |
| 15:12 | ≈ 10 min | Alex | Partager 100 Go en NFS depuis srv-debian |
| 15:24 | 14 min | Alex | Déployer et configurer le vCenter 8.0.1 (10.202.67.4) |
| 15:45 | ≈ 5 min | Alex | Créer le datacenter DC-SAE et y rattacher l'ESXi |
| 16:25 | ≈ 5 min | Alex | Choisir Veeam B&R Community et télécharger son ISO |
| 17:00 | 17 min | Alex | Créer et installer la VM srv-veeam |
| 17:18 | 26 min | Alex | Configurer srv-veeam (disque V: ReFS, adresse, RDP) |
| 20:44 | 26 min | Alex | Installer Veeam Backup & Replication 13.2 |
 
## Mercredi 9 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 08:25 | ≈ 5 min | Alex | Décider de ne pas tester Hyper-V en imbriqué |
| 09:20 | 17 min | Alex | Ajouter le vCenter puis pve-sae dans Veeam |
| 09:45 | 5 min | Alex | Sauvegarder à chaud srv-docker et srv-debian (4 min 43 s, 0 ping perdu) |
| 09:54 | 20 min | Alex | Basculer srv-debian vers pve-sae (19 min 52 s de coupure) |
| 10:14 | 7 min | Alex | Basculer srv-docker vers pve-sae (7 min 20 s de coupure) |
| 12:48 | ≈ 30 min | Alex | Mettre le plan d'adressage au propre dans un tableur |
| 15:29 | 3 min | Alex | Sauvegarder à chaud srv-win (2 min 52 s) |
| 16:07 | ≈ 5 min | Tao | Créer le stockage veeam-ir (300 Go) sur pve-sae |
| 16:18 | ≈ 4 h 00 | Alex | Écrire les rôles Ansible windows_exporter et hyperv_vm (non lancés) |
| 16:25 | ≈ 7 min | Tao | Créer le modèle de VM 9000 avec cloud-init |
| 16:32 | ≈ 10 min | Tao | Créer la zone SDN VXLAN saevx et y migrer une VM à chaud (14 ms d'arrêt) |
| 16:44 | ≈ 5 min | Tao | Construire le même modèle avec Packer (VM 9001) |
| 16:51 | ≈ 13 min | Tao | Installer pve-n4 sans intervention et l'ajouter au cluster par Ansible |
| 17:00 | ≈ 10 min | Tao | Superviser srv-docker et srv-debian (19 cibles) |
| 17:09 | ≈ 5 min | Tao | Ajouter Alertmanager et tester une alerte de bout en bout |
| 17:15 | ≈ 10 min | Tao | Planifier la sauvegarde de nuit des VM de pve-sae (03:00) |
 
## Jeudi 10 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 10:15 | 13 min | Alex | Basculer srv-win en Instant Recovery (environ 5 min 30 s de coupure) |
| 10:25 | 3 min | Alex | Lancer Migrate to production pour srv-win (3 min 10 s, VM allumée) |
| 10:30 | ≈ 5 min | Alex | Passer le worker Veeam en adresse fixe 10.202.67.17 |
| 10:35 | ≈ 5 min | Alex | Éteindre les VM de départ sur l'ESXi |
| 10:40 | ≈ 30 min | Tao et Alex | Rassembler les captures du serveur 2 et écrire le guide « serveur 2 en clics » |
| 15:38 | ≈ 30 min | Tao et Alex | Envoyer le point d'avancement au prof |
 
## Vendredi 11 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 08:35 | ≈ 10 min | Tao et Alex | Noter le retour du prof |
| 09:30 | ≈ 1 h 00 | Alex | Installer XCP-ng 8.3 sur pve-sae |
| 09:54 | ≈ 20 min | Tao | Écrire le rôle Ansible du serveur NTP |
| 11:32 | ≈ 20 min | Tao | Écrire le rôle Ansible de base des nœuds |
| 13:49 | ≈ 42 min | Tao | Rédiger la page KVM : la machine KVM seule (testée le 08/12) |
| 14:42 | ≈ 40 min | Tao | Rédiger la page KVM : VM, snapshot et clone |
| 15:00 | ≈ 1 h 00 | Alex | Tester Incus et la mise à jour Proxmox 7.4 vers 9.3 |
| 15:29 | ≈ 40 min | Tao | Rédiger la page KVM : migration vers Proxmox |
 
## Samedi 12 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 11:56 | ≈ 20 min | Tao | Écrire le rôle Ansible du cluster |
| 16:28 | ≈ 20 min | Tao | Écrire le rôle Ansible de CEPH |
 
## Dimanche 13 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 12:42 | ≈ 20 min | Tao | Écrire le rôle Ansible de la sauvegarde |
| 16:04 | ≈ 20 min | Tao | Écrire le rôle Ansible de la haute disponibilité |
| 17:43 | ≈ 20 min | Tao | Écrire le rôle Ansible du SDN |
 
## Lundi 14 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 08:29 | ≈ 30 min | Alex | Importer srv-veeam à froid dans Proxmox (28 min 18 s de coupure) |
| 09:28 | ≈ 20 min | Tao | Créer la zone SDN saez vers le serveur 2 |
| 10:00 | ≈ 15 min | Tao | Créer srv-mail et recevoir les alertes par mail (1 min 38 s) |
| 10:50 | ≈ 30 min | Tao | Relever le réseau et dessiner le schéma Isomesh |
| 10:55 | ≈ 25 min | Tao | Créer la VM de LibreNMS |
| 11:30 | ≈ 10 min | Alex | Vérifier les sauvegardes Veeam après le déplacement de srv-veeam |
| 13:38 | ≈ 1 h 00 | Alex | Préparer les volumes RAID du serveur 2 dans l'iLO |
| 13:50 | ≈ 10 min | Tao | Laisser LibreNMS découvrir les machines et obtenir la carte des liens |
| 14:53 | ≈ 10 min | Alex | Lancer l'installation de Windows Server par l'iLO |
| 15:00 | ≈ 10 min | Tao | Signer les certificats des Proxmox avec notre autorité de certification |
| 16:52 | ≈ 20 min | Alex | Installer Windows Server 2025 et Hyper-V |
 
## Mardi 15 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 09:07 | ≈ 40 min | Alex | Copier les disques de srv-win et srv-veeam vers HV-ALEX |
| 10:16 | ≈ 20 min | Tao | Écrire le rôle Ansible de la supervision |
| 11:28 | ≈ 30 min | Alex | Ramener srv-win et srv-veeam sur Hyper-V (environ 15 min de coupure) |
| 11:38 | ≈ 20 min | Tao | Écrire le rôle Ansible de l'hôte KVM |
| 14:01 | ≈ 20 min | Tao | Écrire le rôle Ansible du labo DHCP |
| 14:06 | ≈ 30 min | Alex | Relier le serveur 2 au réseau commun VXLAN (gw-hv) |
| 15:16 | ≈ 17 min | Tao | Enchaîner les playbooks |
| 16:42 | ≈ 10 min | Alex | Créer le domaine taoalex.lan sur srv-win |
| 17:26 | ≈ 5 min | Alex | Joindre srv-veeam au domaine |
 
## Mercredi 16 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 08:09 | ≈ 5 min | Tao | Ajouter le serveur 2 au schéma Isomesh |
| 08:15 | ≈ 20 min | Alex | Remplir le DNS de taoalex.lan |
| 08:20 | ≈ 20 min | Alex | Distribuer les adresses du VLAN 120 par DHCP |
| 09:04 | ≈ 10 min | Tao | Supprimer pve-n4 puis le recréer par Ansible (5 min 24 s) |
| 10:00 | ≈ 20 min | Alex | Déployer l'agent GLPI par GPO |
| 13:36 | ≈ 15 min | Tao | Superviser les machines Windows du serveur 2 |
| 13:45 | ≈ 10 min | Alex | Vérifier l'inventaire GLPI du poste PAPA |
| 13:59 | ≈ 10 min | Tao | Ajouter le domaine et PAPA au schéma Isomesh |
| 16:40 | ≈ 1 h 00 | Alex | Documenter ce qu'on a fait avec Ansible |
| 17:05 | ≈ 1 h 40 | Tao et Alex | Écrire la synthèse et le tableau de bord |
 
## Jeudi 17 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 08:33 | ≈ 1 h 05 | Tao | Rédiger la page du modèle cloud-init créé le 09/12 (texte et captures) |
| 10:41 | ≈ 15 min | Tao | Écrire le rôle Ansible du modèle cloud-init |
| 11:19 | ≈ 1 h 05 | Tao | Rédiger la partie Packer de la page (modèle construit le 09/12) |
| 12:44 | ≈ 1 h 04 | Tao | Rédiger la partie clone du modèle et relancer un clone pour les captures |
| 15:47 | ≈ 15 min | Tao | Écrire le rôle Ansible pour créer un nœud |
| 17:00 | ≈ 1 h 20 | Tao et Alex | Relire et corriger le compte rendu |
| 17:06 | ≈ 15 min | Tao | Ajouter pve-n4 au cluster par Ansible |
| 17:29 | ≈ 15 min | Tao | Mettre à jour les cibles de la supervision |
 
## Vendredi 18 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 09:00 | ≈ 3 h 00 | Tao et Alex | Restructurer le rendu selon le plan de correction du prof (synthèse, rapport, PDF) |
| 16:30 | ≈ 20 min | Tao et Alex | Remettre à blanc les deux serveurs (suppression des volumes RAID, réinitialisation de l'iLO) |

## Total

| Qui | Temps passé |
|---|---|
| Tao | 26 h 42 |
| Alex | 29 h 05 |

Les données sont dans [donnees/journal.csv](../donnees/journal.csv), les graphiques sont produits par [scripts/graphes.py](../scripts/graphes.py).
