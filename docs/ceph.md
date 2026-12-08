# CEPH : stockage partagé et pannes

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Monter CEPH

On a installé CEPH sur les trois premiers nœuds : 3 moniteurs, et 2 disques (OSD) par nœud.

### 2. Créer le pool des VM

Le pool vm-ceph garde trois copies de chaque donnée.
