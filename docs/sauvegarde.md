# Sauvegarde et restauration

*Auteur : Tao · Dates : 08/12, 09/12 · Temps passé : ≈ 14 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Les VM sont sauvegardées hors de [CEPH](ceph.md), sur un partage NFS des disques ZFS de [pve-sae](installation-proxmox.md), puis restaurées pour vérifier que la sauvegarde marche. Une tâche de nuit sauvegarde aussi les VM de pve-sae.

## Ce qu'on a fait

### 1. Créer un stockage de sauvegarde hors de CEPH

Si [CEPH](ceph.md) tombe, les sauvegardes doivent rester lisibles. On les met sur un partage NFS des disques de [pve-sae](installation-proxmox.md).

![fig20-stockage](img/fig20-stockage.png)

Dans les stockages du [cluster](cluster.md) (1), le cadre 2 montre backup-sae : c'est le partage NFS de pve-sae où vont les sauvegardes, hors de CEPH.

### 2. Sauvegarder et restaurer

On a sauvegardé la VM 900 pendant qu'elle tournait, puis restauré la copie en VM 901 et vérifié qu'elle démarre.

### 3. Planifier les sauvegardes

Une tâche sauvegarde le cluster chaque nuit à 02:00, une autre les VM de pve-sae à 03:00.

![fig21-sauvegarde](img/fig21-sauvegarde.png)

Dans Backup (1), le cadre 3 montre la tâche planifiée tous les jours à 02:00. Le cadre 4, en bas, montre qu'elle a bien tourné le 15/12 à 02:00 (VM 900, OK).

![fig21b-sauvegarde-pvesae](img/fig21b-sauvegarde-pvesae.png)

La tâche de nuit de pve-sae (cadre 3) : toutes les VM, chaque jour à 03:00, sur le stockage local. Dans la liste en bas, on voit le « Backup Job » du 15/12 à 03:00, terminé OK.

## Résultat

| Mesure | Résultat |
|---|---|
| Sauvegarde à chaud de la VM 900 | 11,9 s, 512 Mo, aucun ping perdu |
| Restauration | 6,7 s, VM joignable 18 s après son démarrage |
| Tâche du [cluster](cluster.md) | chaque nuit, VM 900, 5 versions gardées |
| Tâche de [pve-sae](installation-proxmox.md) | chaque nuit à 3 h, 6 VM et conteneurs en 3 min 38 s |

Limite : toutes les sauvegardes restent sur le serveur 1. Il manque une copie hors du serveur.

## Preuves

- Code [Ansible](ansible.md) : [backup](../roles/backup) · [05-backup.yml](../playbooks/05-backup.yml)
