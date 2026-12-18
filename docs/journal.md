# Journal de bord

[Retour au rapport](../RAPPORT.md)

Chaque ligne est une action, avec son heure de début (heure de Paris) et sa durée. Les durées **mesurées** viennent de notre suivi horodaté (début et fin notés sur le moment). Les durées marquées **≈** sont estimées après coup, à partir des captures et des commits. 

Ce journal a été reconstruit le 18/12 à partir de notre suivi d'origine, pour corriger des heures qui ne correspondaient pas aux captures. Les dates des commits sont celles de la rédaction dans le dépôt, pas celles des actions.

## Lundi 7 décembre 2026

| Heure | Durée | Qui | Action |
|---|---|---|---|
| 10:00 | ≈ 15 min | Alex | Réinitialiser l'iLO du serveur 2 |
| 10:21 | 21 min | Alex | Télécharger l'ISO ESXi 8.0 U3 HPE et vérifier son empreinte SHA256 |
| 10:42 | 27 min | Alex | Installer l'ESXi 8.0.3 par l'iLO |
| 11:09 | 14 min | Alex | Donner son adresse de gestion à l'ESXi et ouvrir l'interface web |
| 11:23 | 18 min | Alex | Envoyer les ISO et passer l'ESXi en 10.202.67.2 après le même conflit d'adresse |
| 11:45 | 1 h 20 | Alex | Mettre à jour le firmware du serveur 2 avec le SPP (pause de midi comprise) |
| 13:05 | 10 min | Alex | Sortir l'ESXi de maintenance et vérifier |
| 13:15 | 1 h 10 | Alex | Créer et installer la VM srv-docker (Debian 13) |
| 13:39 | 1 h 16 | Alex | Créer et installer la VM srv-win (Windows Server 2025) |
| 14:56 | 30 min | Alex | Constater que le vCenter 8.0.1 refuse l'ESXi 8.0.3 et décider de redescendre en 8.0.1 |
| 15:26 | 24 min | Alex | Télécharger l'ESXi 8.0.1 et le vCenter 8.0.1, créer datastore2 |
| 22:20 | 5 min | Alex | Annuler l'installeur 8.0.1 et redémarrer sur l'ESXi existant |
| 22:33 | 11 min | Alex | Copier srv-docker et srv-win sur datastore2 avant la réinstallation |
 
## Mardi 8 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 08:45 | 1 h 15 | Alex | Charger l'installeur ESXi 8.0.1 par l'iLO à travers le VPN |
| 10:03 | 13 min | Alex | Installer l'ESXi 8.0.1 sur le premier SSD |
| 10:33 | 4 min | Alex | Fixer l'adresse, le nom et le SSH de l'ESXi |
| 10:38 | 17 min | Alex | Remettre srv-docker et srv-win dans l'ESXi en matériel v20 |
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
| 16:18 | ≈ 4 h 00 | Alex | Écrire les rôles Ansible windows_exporter et hyperv_vm (non lancés) |
 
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
| 15:00 | ≈ 1 h 00 | Alex | Tester Incus et la mise à jour Proxmox 7.4 vers 9.3 |
 
## Lundi 14 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 08:29 | ≈ 30 min | Alex | Importer srv-veeam à froid dans Proxmox (28 min 18 s de coupure) |
| 11:30 | ≈ 10 min | Alex | Vérifier les sauvegardes Veeam après le déplacement de srv-veeam |
| 13:38 | ≈ 1 h 00 | Alex | Préparer les volumes RAID du serveur 2 dans l'iLO |
| 14:53 | ≈ 10 min | Alex | Lancer l'installation de Windows Server par l'iLO |
| 16:52 | ≈ 20 min | Alex | Installer Windows Server 2025 et Hyper-V |
 
## Mardi 15 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 09:07 | ≈ 40 min | Alex | Copier les disques de srv-win et srv-veeam vers HV-ALEX |
| 11:28 | ≈ 30 min | Alex | Ramener srv-win et srv-veeam sur Hyper-V (environ 15 min de coupure) |
| 14:06 | ≈ 30 min | Alex | Relier le serveur 2 au réseau commun VXLAN (gw-hv) |
| 16:42 | ≈ 10 min | Alex | Créer le domaine taoalex.lan sur srv-win |
| 17:26 | ≈ 5 min | Alex | Joindre srv-veeam au domaine |
 
## Mercredi 16 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 08:15 | ≈ 20 min | Alex | Remplir le DNS de taoalex.lan |
| 08:20 | ≈ 20 min | Alex | Distribuer les adresses du VLAN 120 par DHCP |
| 10:00 | ≈ 20 min | Alex | Déployer l'agent GLPI par GPO |
| 13:45 | ≈ 10 min | Alex | Vérifier l'inventaire GLPI du poste PAPA |
| 16:40 | ≈ 1 h 00 | Alex | Documenter ce qu'on a fait avec Ansible |
| 17:05 | ≈ 1 h 40 | Tao et Alex | Écrire la synthèse et le tableau de bord |
 
## Jeudi 17 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 17:00 | ≈ 1 h 20 | Tao et Alex | Relire et corriger le compte rendu |
 
## Vendredi 18 décembre 2026
 
| Heure | Durée | Qui | Action |
|---|---|---|---|
| 09:00 | ≈ 3 h 00 | Tao et Alex | Restructurer le rendu selon le plan de correction du prof (synthèse, rapport, PDF) |
| 16:30 | ≈ 20 min | Tao et Alex | Remettre à blanc les deux serveurs (suppression des volumes RAID, réinitialisation de l'iLO) |
