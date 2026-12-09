# Sauvegarde et restauration

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Créer un stockage de sauvegarde hors de CEPH

Si [CEPH](ceph.md) tombe, les sauvegardes doivent rester lisibles. On les met sur un partage NFS des disques de [pve-sae](installation-proxmox.md).

### 2. Sauvegarder et restaurer

On a sauvegardé la VM 900 pendant qu'elle tournait, puis restauré la copie en VM 901 et vérifié qu'elle démarre.
