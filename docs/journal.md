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
