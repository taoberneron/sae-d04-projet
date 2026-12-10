# Journal de bord

[Retour au rapport](../RAPPORT.md)

Chaque ligne est une action, avec son heure de début (heure de Paris) et sa durée. Les durées **mesurées** sont notées sur le moment (début et fin). Les durées marquées **≈** sont estimées.

## Lundi 7 décembre 2026

| Heure | Durée | Qui | Action |
|---|---|---|---|
| 09:12 | 1 h 10 | Tao | Inventorier le serveur 1 dans l'iLO et installer Proxmox VE sur deux SSD en miroir ZFS |
| 10:22 | 21 min | Tao | Passer pve-sae de 10.202.8.1 à 10.202.67.1 après un conflit d'adresse |
| 10:35 | ≈ 30 min | Tao | Faire le plan d'adressage du groupe (10.202.67.0/24) |
| 11:46 | 2 h 19 | Tao | Tenter la mise à jour SPP du serveur 1, abandonnée (outil bloqué à l'inventaire) |
| 14:20 | 20 min | Tao | Passer sur les dépôts gratuits et mettre Proxmox à jour (9.3.1) |
| 14:45 | 12 min | Tao | Créer le stockage des VM vmdata en RAID 10 ZFS |
| 14:58 | 4 min | Tao | Créer les ponts réseau vmbr0 (VLAN) et vmbr1 (isolé) |
| 15:07 | 10 min | Tao | Télécharger l'ISO des pilotes VirtIO |
| 15:18 | 4 min | Tao | Installer node_exporter sur pve-sae et créer le compte de lecture prometheus@pve |
| 15:28 | 11 min | Tao | Créer le conteneur lab-dhcp, tester le DHCP des VLAN 10 et 20 et l'isolement |
| 15:40 | 51 min | Tao | Créer les VM pve-n1 à pve-n3 et y installer Proxmox |
| 16:31 | 8 min | Tao | Former le cluster sae-cluster |
| 16:39 | 6 min | Tao | Installer CEPH (3 moniteurs, 6 OSD) et créer le pool vm-ceph |
| 16:45 | ≈ 10 min | Tao | Créer la VM de test 900 sur CEPH |
 
## Mardi 8 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 08:40 | 6 min | Tao | Ouvrir l'accès SSH par clé et relever l'état du cluster |
| 08:46 | 1 min | Tao | Prendre un snapshot des nœuds avant les tests |
| 08:48 | ≈ 4 min | Tao | Migrer à chaud la VM 900 (10,8 s, 11 ms d'arrêt) |
| 08:52 | 3 min | Tao | Corriger le décalage d'heure qui mettait CEPH en alerte |
| 09:07 | 6 min | Tao | Mettre la VM 900 en HA et couper pve-n2 à 09:08:59 (relance en 2 min 59 s) |
| 09:16 | 2 min | Tao | Faire de pve-sae le serveur d'heure des nœuds |
| 09:17 | 15 min | Tao | Couper un disque puis un nœud CEPH (0 ping perdu) |
| 09:36 | 4 min | Tao | Sauvegarder puis restaurer la VM 900 (11,9 s puis 6,7 s) |
| 09:43 | 20 min | Tao | Monter srv-monitor : Prometheus, Grafana et 4 règles d'alerte |
| 10:07 | 58 min | Tao | Installer KVM seul, cloner une VM et la migrer vers Proxmox |
| 10:51 | 54 min | Tao | Mesurer les disques avec fio (ZFS VirtIO, SATA émulé, CEPH) |
 
## Mercredi 9 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 16:07 | ≈ 5 min | Tao | Créer le stockage veeam-ir (300 Go) sur pve-sae |
| 16:25 | ≈ 7 min | Tao | Créer le modèle de VM 9000 avec cloud-init |
| 16:32 | ≈ 10 min | Tao | Créer la zone SDN VXLAN saevx et y migrer une VM à chaud (14 ms d'arrêt) |
| 16:44 | ≈ 5 min | Tao | Construire le même modèle avec Packer (VM 9001) |
| 16:51 | ≈ 13 min | Tao | Installer pve-n4 sans intervention et l'ajouter au cluster par Ansible |
| 17:00 | ≈ 10 min | Tao | Superviser srv-docker et srv-debian (19 cibles) |
| 17:09 | ≈ 5 min | Tao | Ajouter Alertmanager et tester une alerte de bout en bout |
| 17:15 | ≈ 10 min | Tao | Planifier la sauvegarde de nuit des VM de pve-sae (03:00) |
