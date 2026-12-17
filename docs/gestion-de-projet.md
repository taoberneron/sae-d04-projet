# Gestion de projet

*Auteurs : Tao et Alex · Dates : du 07/12 au 17/12*

[Retour au rapport](../RAPPORT.md)

## Méthode

- **Tâches** : chaque tâche a un responsable et une étiquette (serveur 1, serveur 2, commun).
- **Journal** : chaque action est notée avec son heure et sa durée dans le [journal](journal.md). Les durées des 07 au 10/12 ont été notées sur le moment ; les autres sont estimées et marquées « ≈ ».
- **Git** : chacun a fait ses commits en local sur GitHub Desktop, un commit par étape, avec son auteur. Rien n'a été envoyé sur GitHub pendant le projet. À la fin, chacun a poussé (push) son travail une seule fois, de son côté : Tao sur la branche main, Alex sur la branche alexandre. C'est pour cela que GitHub ne montre que deux push, alors que les commits sont étalés sur toute la durée du projet : les dates des commits sont celles de leur création en local. Les deux branches ont ensuite été fusionnées.
- **Journal et commits** : le journal donne la date de l'action, le commit celle où la page a été écrite, souvent plus tard. Par exemple, le cluster formé le 07/12 est décrit dans un commit du 08/12, le test de haute disponibilité du 08/12 dans un commit du 09/12, les mesures fio du 08/12 dans un commit du 11/12, et le modèle cloud-init créé le 09/12 n'a été documenté que le 17/12.
- **Outil de suivi** : pas de Jira ni de tableau kanban. Le suivi s'est fait avec le tableau des tâches ci-dessous et le journal.
- **Rédaction après coup** : certaines pages ont été écrites plusieurs jours après l'action. Le journal a alors deux lignes : l'action (par exemple le modèle cloud-init et Packer le 09/12) et la rédaction de la page (le 17/12). Ce ne sont pas des doublons : la seconde ligne est du temps de rédaction.
- **Relecture croisée** : chacun relit les pages de l'autre avant le rendu.

## Répartition et avancement

![Répartition des tâches](img/synthese/qui-a-fait-quoi.png)

![Avancement](img/synthese/avancement.png)

## Temps passé

![Heures par personne](img/synthese/heures-par-personne.png)

![Heures par thème](img/synthese/heures-par-theme.png)

Les heures viennent de [donnees/journal.csv](../donnees/journal.csv). Les graphiques sont produits par [scripts/graphes.py](../scripts/graphes.py) : `python3 scripts/graphes.py` depuis la racine du dépôt.

## Liste des tâches

| N° | Tâche | Responsable | Réalisée | État |
|---|---|---|---|---|
| 1 | Préparer les deux serveurs HPE | les deux | 07/12 | faite |
| 2 | Faire le plan du projet | les deux | 07/12 | faite |
| 3 | Installer Proxmox VE sur le serveur 1 | Tao | 07/12 | faite |
| 4 | Installer ESXi 8.0.1 sur le serveur 2 | Alex | 07/12 et 08/12 | faite |
| 5 | Définir le plan d'adressage | les deux | 07/12 et 09/12 | faite |
| 6 | Créer les VM de l'infra de départ | Alex | 07/12 et 08/12 | faite |
| 7 | Monter le labo VLAN et DHCP isolé | Tao | 07/12 | faite |
| 8 | Monter le cluster Proxmox et CEPH | Tao | 07/12 | faite |
| 9 | Tester migration à chaud, HA et pannes | Tao | 08/12 | faite |
| 10 | Synchroniser l'heure des nœuds | Tao | 08/12 | faite |
| 11 | Tester sauvegarde et restauration | Tao | 08/12 et 09/12 | faite |
| 12 | Superviser l'infra | Tao | 08/12 et 09/12 | faite |
| 13 | Migrer une VM de KVM vers Proxmox | Tao | 08/12 | faite |
| 14 | Comparer les performances du stockage | Tao | 08/12 | faite |
| 15 | Déployer GLPI et le partage NFS | Alex | 08/12 | faite |
| 16 | Déployer vCenter 8.0.1 | Alex | 08/12 | faite |
| 17 | Installer Veeam B&R | Alex | 08/12 | faite |
| 18 | Migrer srv-debian et srv-docker | Alex | 09/12 | faite |
| 19 | Migrer srv-win en Instant Recovery | Alex | 10/12 | faite |
| 20 | Écrire les rôles Ansible Windows | Alex | 09/12 | faite |
| 21 | Installer Hyper-V sur le serveur 2 | Alex | 14/12 et 15/12 | faite |
| 22 | Ajouter le SDN et le nœud pve-n4 | Tao | 09/12 | faite |
| 23 | Documenter et rendre compte au prof | Alex | 10/12 et 11/12 | faite |
| 24 | Monter le serveur mail et la PKI | Tao | 14/12 | faite |
| 25 | Migrer srv-veeam à froid vers Proxmox | Alex | 14/12 | faite |
| 26 | Relier Proxmox et Hyper-V par VXLAN (gw-hv) | les deux | 14/12 et 15/12 | faite |
| 27 | Créer le domaine taoalex.lan, DHCP et GPO | Alex | 15/12 et 16/12 | faite |
| 29 | Superviser les Windows (windows_exporter) | Tao | 16/12 | faite |
| 32 | Rédiger le guide et les annexes du serveur 1 | Tao | 14/12 au 16/12 | faite |
| 33 | Cartographier le réseau (Isomesh, LibreNMS) | Tao | 14/12 et 16/12 | faite |
| 34 | Tester d'autres hyperviseurs (XCP-ng, Incus, Proxmox 7 vers 9) | Alex | 11/12 | faite |
| 35 | Automatiser le serveur 1 avec Ansible | Tao | 09/12 au 16/12 | faite |
